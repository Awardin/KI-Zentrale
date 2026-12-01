"""Gesichtsaufträge mit lokalen Testdateien und gefälschten Diensten prüfen."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import threading
import time
from types import SimpleNamespace
import unittest
from unittest import mock
import uuid

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parents[1]))
from werkstatt import studio


def testordner(test):
    pfad = TESTS / ('_gesicht-test-' + uuid.uuid4().hex)
    pfad.mkdir()
    test.addCleanup(shutil.rmtree, pfad)
    return pfad


class GesichtTests(unittest.TestCase):
    def setUp(self):
        self.root = testordner(self)
        self.wurzel = self.root / 'Studio'
        self.cfg = json.loads((TESTS.parent / 'config.json').read_text(encoding='utf-8'))
        self.cfg['studio']['ordner'] = str(self.wurzel)
        self.v = self.cfg['studio']['video']
        comfy = self.root / 'ComfyUI'
        self.zcfg = {'eintraege': [dict(art='comfy', comfy_ordner=str(comfy), studio_ordner=str(self.root),
                                        name='Test-Comfy', comfy_port=8188)]}
        self.z = mock.Mock()
        self.z.halten.return_value = (200, {'ok': True})
        self.s = self.studio_starten()
        self.s.comfy_zustand = mock.Mock(return_value={'laeuft': True, 'ordner_ok': True})
        self.geraete = studio.verteilungen(dict(haupt=22528, neben=10240), [0, 1])[0]['geraete']
        self.s._platz = mock.Mock(return_value=({'id': 'alt'}, None, self.geraete))
        python = Path(self.s._gesicht_python())
        python.parent.mkdir(parents=True)
        python.touch()
        v, m = self.v, self.v['modelle']
        self.modelle = {}
        for rolle, ordner, name in (
                ('sam', 'checkpoints', v['gesicht']['sam']['modell']), ('lora', 'loras', v['acc8']['lora']),
                ('modell', 'diffusion_models', m['ref2va']), ('clip', 'text_encoders', m['clip']),
                ('video', 'vae', m['vae_video']), ('ton', 'vae', m['vae_audio']),
                ('dek', 'vae', v['dekoder']['int8_v1']['datei'])):
            pfad = comfy / 'models' / ordner / name
            pfad.parent.mkdir(parents=True, exist_ok=True)
            pfad.write_bytes(rolle.encode())
            self.modelle[rolle] = pfad
        v['dekoder']['int8_v1']['sha256'] = studio.datei_pruefsumme(self.modelle['dek'])
        self.quelle = self.wurzel / 'Video.mp4'
        self.quelle.write_bytes(b'Originalvideo')
        self.portraet = self.wurzel / 'Bild.png'
        self.portraet.write_bytes(b'Originalportraet')
        self.info = dict(art='video_referenz', vorlagen=[dict(rolle='bild', pfad='Bild.png')], variation=7,
                         prompt='Sie sagt <d>Hallo</d>', ton_behalten=True)
        self.info_schreiben()
        self.mp4 = mock.Mock(return_value=dict(breite=960, hoehe=544, bilder=124, fps=24))
        patch = mock.patch.object(studio, 'mp4_info', self.mp4)
        patch.start()
        self.addCleanup(patch.stop)
        self.d = dict(art='video_gesicht', vorlagen=[dict(art='bibliothek', pfad='Video.mp4', rolle='original')])

    def studio_starten(self):
        with mock.patch.object(studio.threading, 'Thread'):
            return studio.Studio(self.cfg, self.zcfg, str(self.root), mock.Mock(), self.z)

    def info_schreiben(self):
        self.s._schreiben(str(self.quelle) + '.json', self.info)

    def anlegen(self, **felder):
        a = self.s._anlegen(self.s._pruefen(dict(self.d, **felder)))
        a['zustand'] = 'laeuft'
        return a

    def test_gemeinsamer_quellpruefer(self):
        self.assertTrue(self.s.gesicht_verfuegbar())
        self.assertEqual(self.s.gesicht_pruefstand('Video.mp4'), (200, {'moeglich': True}))
        a = self.anlegen()
        self.assertEqual((a['variation'], a['portraet'], a['gesicht']['fuehrung']), (7, 'Bild.png', 'ton'))
        self.assertEqual(self.s._pruefen(dict(self.d, variation=0))['variation'], 0)
        for rollen, grund in (([], studio.GESICHT_QUELLE), (['clip'], studio.GESICHT_REFERENZ),
                              (['bild', 'clip'], studio.GESICHT_REFERENZ),
                              (['bild', 'bild'], studio.GESICHT_REFERENZ)):
            with self.subTest(rollen=rollen):
                self.info['vorlagen'] = [dict(rolle=r, pfad='Bild.png') for r in rollen]
                self.info_schreiben()
                self.assertEqual(self.s.gesicht_pruefstand('Video.mp4')[1]['grund'], grund)
                with self.assertRaisesRegex(ValueError, grund):
                    self.anlegen()
        self.info.update(art='video_bild', vorlagen=[dict(rolle='start', pfad='Bild.png')], prompt='Stumm')
        self.info_schreiben()
        a = self.anlegen()
        self.assertTrue(a['startbild'])
        self.assertEqual(a['gesicht']['fuehrung'], 'stille')

    def test_dateigrenzen_und_pruefsumme(self):
        for key, wert in [('breite', 768), ('bilder', 141), ('fps', 30)]:
            self.mp4.return_value[key], alt = wert, self.mp4.return_value[key]
            with self.assertRaisesRegex(ValueError, '5-s-Videos'):
                self.anlegen()
            self.mp4.return_value[key] = alt
        self.mp4.side_effect = ValueError('keine Tonspur')
        with self.assertRaisesRegex(ValueError, 'mit Ton'):
            self.anlegen()
        self.mp4.side_effect = None
        for pfad in ('Video.mov', str(self.quelle), '_gesicht/Video.mp4'):
            self.assertFalse(self.s.gesicht_pruefstand(pfad)[1]['moeglich'])
        (self.wurzel / 'Ohne.mp4').write_bytes(b'kein Begleiter')
        self.assertEqual(self.s.gesicht_pruefstand('Ohne.mp4')[1]['grund'], studio.GESICHT_QUELLE)
        self.info['vorlagen'][0]['pfad'] = 'Fehlt.png'
        self.info_schreiben()
        with self.assertRaisesRegex(ValueError, 'Porträt.*nicht'):
            self.anlegen()
        self.info['vorlagen'][0]['pfad'] = 'Bild.png'
        self.info['gesicht_portraet_sha256'] = 'alt'
        self.info_schreiben()
        with self.assertRaisesRegex(ValueError, 'Porträt wurde'):
            self.anlegen()

    def test_haken_prueft_dasselbe_portraet(self):
        basis = dict(self.d, art='video_referenz', prompt='Test', breite=960, hoehe=544, bilder=124, gesicht=True)
        bild = dict(art='bibliothek', pfad='Bild.png', rolle='bild')
        clip = dict(art='bibliothek', pfad='Video.mp4', rolle='clip')
        self.assertEqual(self.s._pruefen(dict(basis, vorlagen=[bild]))['gesicht_folge'], 'offen')
        for vorlagen in ([bild, bild], [bild, clip], [clip]):
            with self.assertRaisesRegex(ValueError, studio.GESICHT_REFERENZ):
                self.s._pruefen(dict(basis, vorlagen=vorlagen))
        with self.assertRaisesRegex(ValueError, '5-s-Videos'):
            self.s._pruefen(dict(basis, vorlagen=[bild], bilder=141))

    def test_rezept_nochmal_und_modelldateien(self):
        a = self.anlegen(variation=1)
        g = a['gesicht']
        self.v['gesicht']['sigmas'] = g['sigmas'].replace('0.923077', '0.95')
        self.v['gesicht']['glaettung']['mitte'] = 23
        self.assertEqual(g['glaettung']['mitte'], 21)
        wieder = {k: a[k] for k in ('gesicht', 'quell_sha256', 'portraet', 'portraet_sha256', 'variation')}
        b = self.anlegen(**wieder, spur_fingerabdruck='0' * 64)
        self.assertEqual(b['gesicht'], a['gesicht'])
        for name, pfad, phase, text in (
                ('Quelle', self.quelle, 'suche', 'Ausgangsvideo'),
                ('Porträt', self.portraet, 'suche', 'Porträt'),
                ('SAM', self.modelle['sam'], 'suche', 'Modelldatei'),
                ('LoRA', self.modelle['lora'], 'rechnen', 'Modelldatei'),
                ('INT8', self.modelle['dek'], 'rechnen', 'Modelldatei')):
            with self.subTest(name=name):
                inhalt = pfad.read_bytes()
                pfad.write_bytes(inhalt + b'ersetzt')
                with self.assertRaisesRegex(studio.Fehler, text):
                    self.s._gesicht_dateien(b, phase)
                if name == 'SAM':
                    with self.assertRaisesRegex(ValueError, 'Modelldatei'):
                        self.anlegen(**wieder, spur_fingerabdruck='0' * 64)
                pfad.write_bytes(inhalt)

    def test_graphen(self):
        a = self.anlegen()
        g = studio.gesicht_finden_graph(a['gesicht'], 'Video.mp4 [output]', '_gesicht/aa/vorlage.png [output]', '_gesicht/aa')
        self.assertEqual(len(g), 23)
        self.assertEqual(g['5']['inputs']['max_objects'], 4)
        self.assertEqual(g['4']['inputs']['text'], 'face')
        self.assertEqual(g['203']['inputs']['source'], ['201', 1])
        self.assertEqual(g['204']['inputs']['source'], ['202', 0])
        self.assertEqual(g['205']['inputs']['source'], ['202', 1])
        for n in range(4):
            self.assertEqual(g[str(100 + n * 3)]['inputs']['object_indices'], str(n))
            self.assertEqual(g[str(102 + n * 3)]['inputs']['filename_prefix'], f'_gesicht/aa/objekt-{n}')
        h = studio.gesicht_rechnen_graph(a, self.v, '_gesicht/aa', 'crop [output]', 'ton [output]', 'bild [output]')
        self.assertEqual(h['5']['class_type'], 'MiniMaxH3ReferenceToVideo')
        self.assertEqual(h['5']['inputs']['prompt'], '')
        self.assertEqual(h['5']['inputs']['ref_images.ref_image_0'], ['400', 0])
        self.assertEqual(h['5']['inputs']['audio_vae'], ['23', 0])
        self.assertEqual(h['5']['inputs']['width'], 768)
        self.assertEqual(h['43']['inputs'], dict(pixels=['41', 0], vae=['22', 0]))
        self.assertEqual(h['14']['inputs']['vae'], ['35', 0])
        self.assertEqual(h['50']['inputs']['audio'], ['51', 0])
        self.assertEqual(h['50']['inputs']['frame_idx'], 0)
        self.assertEqual(h['10']['inputs']['sigmas'], a['gesicht']['sigmas'])
        self.assertEqual(h['9']['inputs']['sampler_name'], 'euler')
        self.assertEqual(h['12']['inputs']['noise_seed'], 7)
        self.assertEqual(h['61']['inputs']['filename_prefix'], '_gesicht/aa/h3')
        self.assertFalse(any(n['class_type'] in ('SaveVideo', 'TrimAudioDuration') for n in h.values()))

    @staticmethod
    def rahmen_aus(rahmen):
        return {'203': {'text': [json.dumps([rahmen])]}, '204': {'text': ['320']}, '205': {'text': ['240']}}

    def history_pngs(self, arbeit, praefix):
        rel = studio.relativ(arbeit, self.wurzel)
        bilder = []
        for i in range(1, 125):
            name = f'{praefix}_{i:05d}_.png'
            (Path(arbeit) / name).touch()
            bilder.append(dict(filename=name, subfolder=rel, type='output'))
        return {'images': bilder}

    def test_history_rahmen_und_bildfolge(self):
        r = dict(x=4.5, y=1, width=97.5, height=98, score=0.98)
        for n in range(3):
            self.assertEqual(studio.gesicht_portraet_rahmen(self.rahmen_aus([r] * n))['rahmen'],
                             [[4.5, 1, 97.5, 98]] * n)
        with self.assertRaisesRegex(studio.Fehler, 'Porträtrahmen'):
            studio.gesicht_portraet_rahmen({})
        arbeit = self.root / 'Teil'
        arbeit.mkdir()
        rel = studio.relativ(arbeit, self.wurzel)
        aus = {'61': self.history_pngs(arbeit, 'h3'), '999': {'images': [{}]}}
        bilder = aus['61']['images']
        self.assertEqual(len(self.s._gesicht_pngs(aus, '61', arbeit, rel, 'h3', 124)), 124)
        for reihe in (bilder[:-1], bilder + bilder[-1:], bilder[::-1],
                      [dict(bilder[0], type='temp'), *bilder[1:]],
                      [dict(bilder[0], subfolder='fremd'), *bilder[1:]],
                      [dict(bilder[0], filename='fremd_00001_.png'), *bilder[1:]]):
            with self.assertRaises(studio.Fehler):
                self.s._gesicht_pngs({'61': {'images': reihe}}, '61', arbeit, rel, 'h3', 124)

    def fakes(self, stopp='', nichts=False):
        aufrufe = []

        def abbruch(a):
            if a['gesicht_phase'] == stopp:
                self.s._abbruch.add(a['id'])
                self.s._pruefe_abbruch(a)

        def comfy(a, graph, meta, anmeldung):
            aufrufe.append((a['gesicht_phase'], anmeldung['id']))
            abbruch(a)
            arbeit = a['gesicht_arbeit']
            a.setdefault('prompt_ids', []).append(str(len(aufrufe)))
            if '5' in graph and graph['5']['class_type'] == 'SAM3_VideoTrack':
                aus = self.rahmen_aus([] if nichts else [dict(x=0, y=0, width=200, height=160)])
                aus.update({str(102 + 3 * n): self.history_pngs(arbeit, f'objekt-{n}') for n in range(4)})
            else:
                aus = {'61': self.history_pngs(arbeit, 'h3')}
            return {'outputs': aus}

        def tool(a, arbeit, befehl, *args):
            aufrufe.append((a['gesicht_phase'], befehl))
            abbruch(a)
            if befehl == 'ausschnitt':
                if nichts:
                    self.assertEqual(self.s._lesen(args[args.index('--portraet-rahmen') + 1])['rahmen'], [])
                    return dict(ergebnis='nichts', grund='Im Porträt ist kein ausreichend großes Gesicht – nichts geändert.')
                return dict(ergebnis='rechnen', portraet_rahmen=[0, 0, 200, 160], objekt=0,
                            spur_fingerabdruck='a' * 64, wirksamkeit={'auswertbar': True})
            Path(args[args.index('--ziel') + 1]).write_bytes(b'Geprueftes Video')
            return dict(ergebnis='fertig', mux={})

        self.s._comfy_rechnen = mock.Mock(side_effect=comfy)
        self.s._gesicht_werkzeug = mock.Mock(side_effect=tool)
        return aufrufe

    def test_ablauf_mit_platz_und_abweichender_spur(self):
        a = self.anlegen()
        a['spur_vorbild'] = 'b' * 64
        aufrufe = self.fakes()
        self.s._durchfuehren(a)
        self.assertEqual(aufrufe, [('Gesicht suchen', 'alt'), ('Ausschnitt vorbereiten', 'ausschnitt'),
                                   ('Gesicht neu rechnen', 'alt'), ('Einsetzen', 'einsetzen')])
        self.assertEqual(a['zustand'], 'fertig')
        self.assertEqual(a['hinweis'], studio.GESICHT_SPUR)
        self.assertEqual(self.s._platz.call_count, 1)
        self.z.halten.assert_called_once_with('alt', 120)
        self.z.abmelden.assert_called_once_with('alt')
        self.assertFalse(Path(a['gesicht_arbeit']).exists())
        ziel = self.wurzel / a['dateien'][0]
        self.assertEqual(ziel.read_bytes(), b'Geprueftes Video')
        info = self.s._lesen(str(ziel) + '.json')
        for feld in ('gesicht', 'spur_fingerabdruck', 'portraet_sha256', 'quell_sha256', 'variation', 'wirksamkeit'):
            self.assertEqual(info[feld], a[feld])
        self.assertEqual(self.quelle.read_bytes(), b'Originalvideo')
        self.assertEqual(self.portraet.read_bytes(), b'Originalportraet')

    def test_ticket_erneuern(self):
        a = self.anlegen()
        aufrufe = self.fakes()
        alt = {'id': 'alt'}
        self.s._platz.side_effect = [(alt, None, self.geraete), (None, 'Wartet', None),
                                     ({'id': 'neu'}, None, self.geraete)]
        self.s._warten = mock.Mock()
        self.z.halten.return_value = (404, {})
        with mock.patch.object(studio.threading, 'Thread') as thread:
            self.s._durchfuehren(a)
            self.assertIs(thread.call_args.kwargs['args'][0], alt)
            self.assertEqual(thread.call_args.kwargs['args'][0]['id'], 'neu')
        self.assertIn(('Gesicht neu rechnen', 'neu'), aufrufe)
        self.assertEqual(self.z.abmelden.call_args_list, [mock.call('alt'), mock.call('neu')])

    def test_nichts_und_versuche(self):
        a = self.anlegen()
        self.fakes(nichts=True)
        a['zustand'] = 'wartet'
        self.s._lage_auffrischen = mock.Mock()
        self.s._naechster = mock.Mock(side_effect=[a, StopIteration])
        with self.assertRaises(StopIteration):
            self.s._schleife()
        self.assertEqual(a['zustand'], 'fertig')
        self.assertEqual(self.s._comfy_rechnen.call_count, 1)
        self.assertFalse(a['dateien'])
        self.assertIn('Im Porträt', a['hinweis'])
        alt = a['gesicht_arbeit']
        self.assertFalse(Path(alt).exists())
        a.update(zustand='abgebrochen')
        self.assertEqual(self.s.aktion(a['id'], 'wiederholen')[0], 200)
        self.s._durchfuehren(a)
        self.assertNotEqual(a['gesicht_arbeit'], alt)
        self.assertFalse(Path(a['gesicht_arbeit']).exists())

    def test_abbruch_in_jeder_phase_und_fehler(self):
        for phase in ('Gesicht suchen', 'Ausschnitt vorbereiten', 'Gesicht neu rechnen', 'Einsetzen'):
            with self.subTest(phase=phase):
                a = self.anlegen()
                self.fakes(stopp=phase)
                with self.assertRaises(studio.Abgebrochen):
                    self.s._durchfuehren(a)
                self.assertFalse(Path(a['gesicht_arbeit']).exists())
                self.z.abmelden.assert_called_with('alt')
                self.assertFalse(a['dateien'])
        a = self.anlegen()
        self.fakes()
        self.s._gesicht_werkzeug.side_effect = studio.Fehler('Fehler im Werkzeug')
        with self.assertRaisesRegex(studio.Fehler, 'Fehler im Werkzeug'):
            self.s._durchfuehren(a)
        self.assertFalse(Path(a['gesicht_arbeit']).exists())

    def test_werkzeug_prozessgruppe_abbruch_und_ergebniszeile(self):
        a = self.anlegen()
        arbeit = self.s._gesicht_arbeit_anlegen(a)
        gruppe = mock.Mock()
        gruppe.prozess.returncode = 0
        with mock.patch.object(studio.winapi, 'Prozessgruppe', return_value=gruppe) as start:
            gruppe.prozess.communicate.return_value = (b'{"ergebnis":"nichts"}\n', b'')
            self.assertEqual(self.s._gesicht_werkzeug(a, arbeit, 'ausschnitt')['ergebnis'], 'nichts')
            self.assertIn('-I', start.call_args.args[0])
            gruppe.prozess.communicate.return_value = (b'{}\n{}\n', b'')
            with self.assertRaisesRegex(studio.Fehler, 'kein gültiges Ergebnis'):
                self.s._gesicht_werkzeug(a, arbeit, 'ausschnitt')

            def abbruch(timeout=None):
                if timeout:
                    self.s._abbruch.add(a['id'])
                    raise subprocess.TimeoutExpired('Werkzeug', timeout)
                return b'', b''
            gruppe.prozess.communicate.side_effect = abbruch
            with self.assertRaises(studio.Abgebrochen):
                self.s._gesicht_werkzeug(a, arbeit, 'ausschnitt')
            gruppe.beenden.assert_called_once()
            gruppe.schliessen.assert_called()

    def test_arbeitsordner_und_verbotene_zugriffe(self):
        a = self.anlegen()
        arbeit = Path(self.s._gesicht_arbeit_anlegen(a))
        intern = arbeit / 'Bild.png'
        intern.write_bytes(b'intern')
        rel = studio.relativ(intern, self.wurzel)
        self.assertIsNone(self.s.datei(rel))
        self.assertIsNone(self.s.vorlage_datei(str(intern)))
        self.assertEqual(self.s.verschieben([rel], '')[1]['verschoben'], [])
        with mock.patch.object(studio.winapi, 'in_papierkorb') as werfen:
            self.assertEqual(self.s.papierkorb([rel])[1]['anzahl'], 0)
            werfen.assert_not_called()
        for typ, p in [('datei', str(intern)), ('bibliothek', rel)]:
            with self.assertRaises(ValueError):
                self.s._vorlage(dict(art=typ, pfad=p), studio.BILD_ENDUNGEN)
        for falsch in (dict(a, id='fremd'), dict(a, gesicht_arbeit=str(self.wurzel)), dict(a, versuch='ffff')):
            self.s._gesicht_arbeit_entfernen(falsch)
            self.assertTrue(intern.exists())
        with mock.patch.object(studio.os, 'lstat', return_value=SimpleNamespace(
                st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)):
            self.s._gesicht_arbeit_entfernen(a)
        self.assertTrue(intern.exists())
        self.s._speichern()
        neu = self.studio_starten()._finden(a['id'])
        self.assertEqual(neu['zustand'], 'abgebrochen')
        self.assertTrue(intern.exists())

    def entwurf(self):
        a = self.anlegen()
        a['rechnen_ab'] = time.time()
        arbeit = Path(self.s._gesicht_arbeit_anlegen(a))
        mp4 = arbeit / 'ergebnis.mp4'
        mp4.write_bytes(b'neu')
        return a, str(mp4)

    def test_veroeffentlichung_kollisionen(self):
        a, mp4 = self.entwurf()
        vorhandene = self.wurzel / 'Gesicht_00001_.mp4'
        vorhandene.write_bytes(b'vorhanden')
        fremde_json = self.wurzel / 'Gesicht_00002_.mp4.json'
        fremdes_mp4 = self.wurzel / 'Gesicht_00003_.mp4'
        rename = os.rename

        def kollision(q, z):
            if z == str(fremde_json):
                fremde_json.write_bytes(b'fremde JSON')
            if z == str(fremdes_mp4):
                fremdes_mp4.write_bytes(b'fremdes MP4')
            rename(q, z)
        with mock.patch.object(studio.os, 'rename', side_effect=kollision):
            self.s._gesicht_veroeffentlichen(a, mp4)
        self.assertEqual(a['dateien'], ['Gesicht_00004_.mp4'])
        self.assertEqual(vorhandene.read_bytes(), b'vorhanden')
        self.assertEqual(fremde_json.read_bytes(), b'fremde JSON')
        self.assertEqual(fremdes_mp4.read_bytes(), b'fremdes MP4')
        self.assertFalse(Path(str(fremdes_mp4) + '.json').exists())

    def test_veroeffentlichung_mp4_fehler(self):
        a, mp4 = self.entwurf()
        rename = os.rename

        def fehler(q, z):
            if q == mp4:
                raise PermissionError('gesperrt')
            rename(q, z)
        with mock.patch.object(studio.os, 'rename', side_effect=fehler), self.assertRaisesRegex(
                studio.Fehler, 'nicht veröffentlicht'):
            self.s._gesicht_veroeffentlichen(a, mp4)
        self.assertTrue(Path(mp4).exists())
        self.assertFalse((self.wurzel / 'Gesicht_00001_.mp4.json').exists())
        self.assertNotIn('veroeffentlichen', a)

    def test_startabgleich_beider_absturzstellen(self):
        for n, zustand in enumerate(('nur Begleiter', 'fertig', 'fremdes Video'), 1):
            with self.subTest(zustand=zustand):
                a, mp4 = self.entwurf()
                ziel = self.wurzel / f'Gesicht_{n:05d}_.mp4'
                json_pfad = str(ziel) + '.json'
                a['veroeffentlichen'] = dict(ziel=ziel.name, versuch=a['versuch'])
                self.s._schreiben(json_pfad, dict(auftrag=a['id'], versuch=a['versuch']))
                if zustand == 'fertig':
                    os.rename(mp4, ziel)
                elif zustand == 'fremdes Video':
                    ziel.write_bytes(b'fremd')
                self.s._speichern()
                neu = self.studio_starten()._finden(a['id'])
                self.assertEqual(neu['zustand'], 'fertig' if zustand == 'fertig' else 'abgebrochen')
                self.assertEqual(Path(json_pfad).exists(), zustand == 'fertig')
                self.assertTrue(Path(a['gesicht_arbeit']).exists())
                self.assertNotIn('veroeffentlichen', neu)
                if zustand == 'fremdes Video':
                    self.assertEqual(ziel.read_bytes(), b'fremd')
                if zustand == 'fertig':
                    fertig, ausgabe = neu, ziel
        self.s.auftraege = [fertig]
        self.s._speichern()
        os.rename(ausgabe, self.wurzel / 'Verschoben.mp4')
        self.assertEqual(self.studio_starten()._finden(fertig['id'])['zustand'], 'fertig')
        self.assertTrue(Path(str(ausgabe) + '.json').exists())

    def test_folgeauftrag_und_start_nachholen(self):
        def eltern(zustand):
            a = self.s._anlegen(dict(art='video_referenz', gesicht=True, gesicht_folge='offen', projekt='',
                                     variation=9, gesicht_portraet_sha256=studio.datei_pruefsumme(self.portraet)))
            a.update(zustand=zustand, dateien=['Video.mp4'])
            return a
        a = eltern('abgebrochen')
        self.s._gesicht_folge_anlegen(a)
        self.assertEqual(a['gesicht_folge'], 'offen')
        self.s._speichern()
        a = eltern('fertig')
        self.s._speichern()
        neu = self.studio_starten()
        a = neu._finden(a['id'])
        neu._gesicht_folge_anlegen(a, nur_vorhanden=True)
        neu._gesicht_folge_anlegen(a, nur_vorhanden=True)
        kinder = [x for x in neu.auftraege if x.get('eltern') == a['id']]
        self.assertEqual(len(kinder), 1)
        self.assertEqual(a['gesicht_auftrag'], kinder[0]['id'])
        self.assertEqual(kinder[0]['variation'], 9)
        a.update(gesicht_folge='offen')
        neu._gesicht_folge_anlegen(a)
        self.assertEqual(a['gesicht_auftrag'], kinder[0]['id'])
        a = eltern('fertig')
        self.portraet.write_bytes(b'veraendert')
        self.s._gesicht_folge_anlegen(a)
        self.assertEqual(a['gesicht_folge'], 'abgelehnt')
        self.assertIn('Gesicht verbessern ließ sich nicht starten:', a['hinweis'])
        with mock.patch.object(self.s, '_gesicht_pruefen') as pruefen:
            self.s._gesicht_folge_anlegen(a)
            pruefen.assert_not_called()

    def test_portraethash_aus_tatsaechlichem_upload(self):
        bild = self.root / 'Externe Vorlage.png'
        bild.write_bytes(b'vor Upload')
        a = self.s._anlegen(self.s._pruefen(dict(
            art='video_bild', gesicht=True, breite=960, hoehe=544, bilder=124, prompt='Video',
            vorlagen=[dict(art='datei', pfad=str(bild), rolle='start')])))

        def senden(daten, name):
            self.assertEqual(daten, b'vor Upload')
            bild.write_bytes(b'nach Upload')
            return name

        self.s._hochladen_daten = mock.Mock(side_effect=senden)
        self.s._comfy_rechnen = mock.Mock(side_effect=studio.Abgebrochen)
        with self.assertRaises(studio.Abgebrochen):
            self.s._rechnen(a, {'id': 'alt'})
        h = hashlib.sha256(b'vor Upload').hexdigest()
        self.assertEqual(a['gesicht_portraet_sha256'], h)
        self.assertEqual(self.s._comfy_rechnen.call_args.args[2]['gesicht_portraet_sha256'], h)

    def test_karten_nur_prozess_eins_und_ohne_monitor(self):
        a = self.anlegen()
        b = self.s._bedarf(a)
        self.assertEqual(b, {'haupt': 22528, 'neben': 10240, 'standard_zusatz': 8192})
        self.assertEqual(self.s._erwartet(a), 224)
        for monitor in (0, 1):
            zustand = {'karten': [dict(index=i, frei=24000, monitor=i == monitor) for i in (0, 1)]}
            verteilung, fehlend, _ = studio.karten_waehlen(zustand, b, self.s._inst(), haupt_ohne_monitor=True)
            self.assertEqual(verteilung['haupt'], 1 - monitor)
            self.assertFalse(fehlend)
        self.assertFalse(studio.Instanz(2, 8189, 'bild-video-2', 'Test 2', karten=[1]).kann(b))
        verteilungen = studio.verteilungen(dict(b, neben=4096), [0, 1], 0)
        self.assertEqual(next(v for v in verteilungen if v['haupt'] == 1)['mib'][0], 8192)


if __name__ == '__main__':
    unittest.main()
