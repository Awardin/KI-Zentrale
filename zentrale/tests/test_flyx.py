import json
import os
import sys
import unittest
from itertools import count
from unittest.mock import Mock, call, patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from zentrale.aktionen import Aktionen  # noqa: E402
from zentrale.erfassung import Erfassung  # noqa: E402

with open(os.path.join(os.path.dirname(__file__), '..', 'config.json'), encoding='utf-8') as f:
    KONFIG = json.load(f)


class Flyx(unittest.TestCase):
    def setUp(self):
        with patch('gemeinsam.winapi.VramJeProzess'), patch('gemeinsam.winapi.adapter_pci_busse', return_value={}):
            self.erf = Erfassung(KONFIG)
        self.e = self.erf.llamacpp['flyx-concept-27b']
        self.akt = Aktionen(KONFIG, self.erf, 'logs', Mock())
        self.argv = [self.e['programm'], 'serve', self.e['modelldatei'], '--host', '127.0.0.1', '--port', '8116',
                     '--name', 'qwen-concept-27b-flyx', '--no-browser', '--no-monitor', '--no-request-log']

        cmd = f'"{self.e["programm"]}" serve "{self.e["modelldatei"]}" --port 8116 --ctx 262144'
        self.procs = {pid: (0, 'flyx.exe') for pid in (30, 31, 32, 33)}
        self.infos = {
            30: (self.e['programm'], cmd),
            31: (self.e['programm'], cmd.replace('--port 8116', '--port 8117')),
            32: (r'C:\Fremd\flyx.exe', cmd),
            33: (self.e['programm'], cmd.replace('Q4_K_M.gguf', 'Q8_0.gguf')),
        }
        self.enterContext(patch('gemeinsam.winapi.prozess_details', side_effect=self.infos.__getitem__))
        self.roh = {'dienste': {eid: {'zustand': 'aus'} for eid in self.erf.llamacpp}, 'procs': self.procs}
        self.enterContext(patch.object(self.erf, 'messen', return_value=self.roh))
        self.start = self.enterContext(patch('gemeinsam.winapi.starte_losgeloest',
                                             return_value=Mock(pid=30, poll=Mock(return_value=None))))
        self.health_start = self.enterContext(patch('zentrale.aktionen.http_json',
                                                    return_value={'status': 'ok', 'load': 'ready'}))
        self.health_zustand = self.enterContext(patch('zentrale.erfassung.http_json'))
        self.enterContext(patch('zentrale.aktionen.os.path.exists', return_value=True))
        self.enterContext(patch('zentrale.aktionen.time.time', side_effect=count()))
        self.schlafen = self.enterContext(patch('zentrale.aktionen.time.sleep'))

    def test_startzeile_je_variante_und_umgebung(self):
        for variante, kontext in (('64k', '65536'), (None, '131072'), ('256k', '262144')):
            with self.subTest(variante=variante), patch.dict(os.environ, HF_HUB_OFFLINE='0'):
                self.start.reset_mock()
                self.akt.starten(self.e['id'], karte=1, variante=variante)
                argv = self.argv + ['--mmproj', self.e['mmproj'], '--sessions', '1', '--ctx', kontext, '--drafter', 'mtp']
                env = dict(os.environ, CUDA_DEVICE_ORDER='PCI_BUS_ID', CUDA_VISIBLE_DEVICES='1', HF_HUB_OFFLINE='1')
                self.start.assert_called_once_with(argv, os.path.dirname(self.e['programm']), env,
                                                   log_basis=os.path.join('logs', self.e['id']))

    def test_startzeile_ohne_bildteil(self):
        with patch.dict(self.e, mmproj=None):
            self.akt.starten(self.e['id'], karte=1)
        self.assertEqual(self.start.call_args.args[0],
                         self.argv + ['--sessions', '1', '--ctx', '131072', '--drafter', 'mtp'])

    def test_llama_server_startzeile_und_umgebung(self):
        e = self.erf.llamacpp['lightonocr']
        self.assertNotIn('starter', e)
        self.health_start.return_value = {'status': 'ok'}
        argv = [e['programm'], '-m', e['modelldatei'], '--mmproj', e['mmproj'], '--host', '127.0.0.1',
                '--port', '8096', '--alias', 'lightonocr-3-4b'] + e['argumente']
        for felder in ({}, {'starter': 'llama-server'}):
            with self.subTest(felder=felder), patch.dict(e, felder), patch.dict(os.environ, HF_HUB_OFFLINE='0'):
                self.start.reset_mock()
                env = dict(os.environ, CUDA_DEVICE_ORDER='PCI_BUS_ID', CUDA_VISIBLE_DEVICES='2')
                self.assertIn('ist bereit', self.akt.starten(e['id'], karte=2))
                self.start.assert_called_once_with(argv, os.path.dirname(e['programm']), env,
                                                   log_basis=os.path.join('logs', 'lightonocr'))

    def test_start_wartet_bis_flyx_bereit_ist(self):
        self.health_start.side_effect = [{'status': 'ok', 'load': 'loading'}, {'status': 'ok', 'load': 'ready'}]
        self.assertIn('ist bereit', self.akt.starten(self.e['id'], karte=1))
        self.assertEqual(self.health_start.call_args_list, [call('http://127.0.0.1:8116/health', timeout=1.0)] * 2)
        self.schlafen.assert_called_once_with(1)

    def test_dienstzustand_und_laufende_variante(self):
        for antwort, zustand in (
            ({'status': 'ok', 'load': 'loading', 'loaded': True}, 'startet'),
            ({'status': 'ok', 'load': 'ready'}, 'bereit'),
            ({'status': 'ok', 'load': None, 'loaded': True}, 'startet'),
            ({'status': 'ok', 'loaded': True}, 'bereit'),
            ({'status': 'ok', 'loaded': False}, 'startet'),
            ({'status': 'ok', 'loaded': 1}, 'startet'),
            ({'status': 'ok'}, 'startet'),
            ({'status': 'error', 'load': 'ready'}, 'startet'),
        ):
            with self.subTest(antwort=antwort):
                self.health_zustand.return_value = antwort
                s = self.erf._dienste(self.procs, {8116: 30})[self.e['id']]
                self.assertEqual((s['zustand'], s['variante'], s['pids']), (zustand, '256k', [30]))
                self.health_zustand.assert_called_with('http://127.0.0.1:8116/health', timeout=1.0)

    def test_erkennung_nur_mit_programm_port_und_modelldatei(self):
        self.assertEqual(self.erf.ist_llamacpp(30, self.procs), 'flyx-concept-27b')
        for pid in (31, 32, 33):
            with self.subTest(pid=pid):
                self.assertIsNone(self.erf.ist_llamacpp(pid, self.procs))

    def test_beenden_nur_eigener_prozess(self):
        verbleibend = {pid: self.procs[pid] for pid in (31, 32, 33)}
        with (patch('gemeinsam.winapi.beenden') as beenden,
              patch('gemeinsam.winapi.prozesse', return_value=verbleibend),
              patch('gemeinsam.winapi.lauschende_ports', return_value=[])):
            self.assertEqual(self.akt.stoppen(self.e['id']), f"{self.e['name']} beendet.")
        beenden.assert_called_once_with(30)

    def test_konfiguration(self):
        e = self.e
        self.assertEqual((e['art'], e['starter'], e['port'], e['feste_karte'], e['karten'], e['startzeit_max_s']),
                         ('llamacpp', 'flyx', 8116, 1, ['RTX 3090'], 180))
        ids = [eintrag['id'] for eintrag in KONFIG['eintraege']]
        self.assertEqual(ids[ids.index('qwen-concept-27b') + 1], e['id'])
        self.assertEqual(sum(eintrag.get('port') == e['port'] for eintrag in KONFIG['eintraege']), 1)
        varianten = e['varianten']
        self.assertEqual([(v['id'], v['kennung'], v['bedarf_je_karte_mib']) for v in varianten],
                         [('64k', '--ctx 65536', 20500), ('128k', '--ctx 131072', 23000), ('256k', '--ctx 262144', 23500)])
        self.assertEqual([v['id'] for v in varianten if v.get('standard')], ['128k'])
        for feld in ('argumente', 'bedarf_je_karte_mib'):
            self.assertEqual(e[feld], varianten[1][feld])
