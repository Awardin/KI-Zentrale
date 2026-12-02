"""Studio Cloud mit SQLite, künstlichem Schlüssel und nachgebauten Anbieterantworten."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import ctypes
from ctypes import wintypes as wt
from datetime import datetime
from functools import lru_cache
from http.client import HTTPConnection, IncompleteRead, RemoteDisconnected
from http.server import BaseHTTPRequestHandler
from io import BytesIO
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import sqlite3
import struct
import subprocess
import tempfile
import threading
import unittest
from unittest import mock
import urllib.error
import urllib.request
import zlib

from gemeinsam import dienst, winapi
from werkstatt import cloud, server, studio


PROFIL = Path(cloud.__file__).with_name('studio_cloud_modelle.json')
STUDIO_CFG = json.loads(PROFIL.with_name('config.json').read_text(encoding='utf-8'))['studio']
CFG = STUDIO_CFG['cloud']['kie']
FEST = 'nano-banana-pro'
VARIABEL = 'gpt-image-2-6'
KLING = 'kling-4-0'
SEEDANCE = 'seedance-2-5'
TESTWERT = 'nur-kuenstlicher-studio-testwert'
URL = 'https://test-bilder.example/datei'


def png(*, breite=1, hoehe=1, tiefe=8, farbtyp=2, interlace=0, strom=b'\0\x01\x02\x03',
        gepackt=None, vorher=(), nachher=()):
    return cloud.PNG + b''.join(cloud._png_block(art, inhalt) for art, inhalt in [
        (b'IHDR', struct.pack('>IIBBBBB', breite, hoehe, tiefe, farbtyp, 0, 0, interlace)),
        *vorher, (b'IDAT', zlib.compress(strom) if gepackt is None else gepackt), *nachher, (b'IEND', b''),
    ])


def bloecke(daten):
    p = len(cloud.PNG)
    while p < len(daten):
        laenge, art = struct.unpack_from('>I4s', daten, p)
        yield art, daten[p + 8:p + 8 + laenge]
        p += 12 + laenge


def box(typ, daten, *, lang=False):
    if lang:
        return struct.pack('>I4sQ', 1, typ, len(daten) + 16) + daten
    return struct.pack('>I4s', len(daten) + 8, typ) + daten


def mp4(*, breite=960, hoehe=544, bilder=124, fps=24, ton=True, ton_s=None, ton_samples=True,
        mov=False, stsd_masse=False, lang=False, stts=None, elst=None, ton_elst=None, nutzdaten=b'', fragmente=(),
        schaden=None, groessenformat=None):
    def tabelle(typ, signatur, eintraege):
        return box(typ, struct.pack('>II', 0, len(eintraege))
                   + b''.join(struct.pack(signatur, *e) for e in eintraege))

    def sampletabellen(anzahl, sample, offset, bild):
        groesse = len(sample)
        if bild and groessenformat in (4, 8, 16):
            if groessenformat == 4:
                daten = bytes([groesse * 17]) * (anzahl // 2) + (bytes([groesse << 4]) if anzahl % 2 else b'')
            else:
                daten = groesse.to_bytes(groessenformat // 8, 'big') * anzahl
            sz = box(b'stz2', struct.pack('>III', 0, groessenformat, anzahl) + daten)
        elif bild and groessenformat == 'variabel':
            sz = box(b'stsz', struct.pack('>III', 0, 0, anzahl) + struct.pack('>I', groesse) * anzahl)
        else:
            sz = box(b'stsz', struct.pack('>III', 0, groesse if anzahl else 0,
                                          anzahl + bool(bild and schaden == 'samplezahl')))
        if bild and schaden == 'ohne_stsz':
            sz = b''
        offsets = [(offset,)] if anzahl else []
        chunks = [(1, anzahl, 1)] if anzahl else []
        if bild and anzahl > 2:
            offsets.append((offset + (anzahl - 1) * groesse,))
            chunks = [(1, anzahl - 1, 1), (2, 1, 1)]
        if bild and schaden == 'chunk':
            chunks = [(1, anzahl, 2)]
        if bild and schaden in ('vor_mdat', 'ueber_mdat', 'hinter_mdat'):
            offsets[0] = ({'vor_mdat': offset - 1, 'ueber_mdat': offset + anzahl * groesse - 1,
                           'hinter_mdat': 0x7FFFFFFF}[schaden],)
        co = tabelle(b'co64' if lang else b'stco', '>Q' if lang else '>I', offsets)
        return sz + tabelle(b'stsc', '>III', chunks) + (b'' if bild and schaden == 'ohne_stco' else co)

    def spur(art, track_id, zeitmass, dauer, timing, beschreibung, tabellen, masse=(0, 0), edits=b''):
        kopf = bytearray(88 if lang else 76)
        kopf[0] = int(lang)
        struct.pack_into('>I', kopf, 20 if lang else 12, track_id)
        tkhd = box(b'tkhd', kopf + struct.pack('>II', *(m << 16 for m in masse)))
        if lang:
            mdhd = box(b'mdhd', struct.pack('>IQQIQI', 1 << 24, 0, 0, zeitmass, dauer, 0))
        else:
            mdhd = box(b'mdhd', struct.pack('>IIIIII', 0, 0, 0, zeitmass, dauer, 0))
        hdlr = box(b'hdlr', bytes(8) + art + bytes(13))
        stbl = box(b'stbl', box(b'stsd', struct.pack('>II', 0, 1) + beschreibung) + timing + tabellen)
        return box(b'trak', tkhd + edits + box(b'mdia', mdhd + hdlr + box(b'minf', stbl)))

    def fragment(n, audio_frames, position, nr):
        def fragmentkopf(daten_offset):
            if nr == 1:
                tfhd = struct.pack('>II', 0x020000, 1)
                offset = daten_offset
            else:
                tfhd = struct.pack('>IIQ', 1, 1, position + daten_offset + 3)
                offset = -3
            if schaden == 'fragment_offset':
                offset = -1_000_000
            erster_lauf = struct.pack('>IIiI', 5, n // 2, offset, 0)
            zweiter_lauf = struct.pack('>II', 0x01000C00, n - n // 2) + bytes(8 * (n - n // 2))
            if schaden == 'trun':
                zweiter_lauf = zweiter_lauf[:-1]
            video = box(b'traf', box(b'tfhd', tfhd) + box(b'trun', erster_lauf) + box(b'trun', zweiter_lauf))
            audio = b''
            if audio_frames:
                if nr == 1:
                    tfhd = box(b'tfhd', struct.pack('>IIIIII', 0x3A, 2, 1, audio_frames, 4 * audio_frames, 0))
                    trun = box(b'trun', struct.pack('>II', 0, 1))
                else:
                    tfhd = box(b'tfhd', struct.pack('>II', 0, 2))
                    trun = box(b'trun', struct.pack('>IIII', 0x300, 1, audio_frames, 4 * audio_frames))
                audio = box(b'traf', tfhd + trun)
            return box(b'moof', box(b'mfhd', struct.pack('>II', 0, nr)) + video + audio, lang=lang)

        kopf = fragmentkopf(len(fragmentkopf(0)) + 8)
        if schaden == 'moof':
            return kopf[:-1]
        return kopf + box(b'mdat', bildsample * n + bytes(4 * audio_frames))

    anfang = bilder - sum(fragmente)
    mvhd = box(b'mvhd', struct.pack('>IIIII', 0, 0, 0, 1000, round(anfang / fps * 1000)) + bytes(80))
    if groessenformat in (4, 8, 16):
        codec, bildsample = b'raw ', b'\x11\x22\x33'
    else:
        b, h = max(1, breite), max(1, hoehe)
        codec = b'png '
        bildsample = png(breite=b, hoehe=h, strom=bytes((1 + 3 * b) * h))
    bild = box(codec, bytes(6) + b'\0\1' + bytes(16) + struct.pack('>HH', breite, hoehe)
               + bytes(46) + struct.pack('>Hh', 24, -1))
    edits = box(b'edts', box(b'elst', elst)) if elst is not None else b''
    ftyp = box(b'ftyp', (b'qt  ' if mov else b'isom') + bytes(4))
    video_offset = len(ftyp) + 8
    bild_timing = tabelle(b'stts', '>II', [(anfang, 512)] if anfang else [])
    spuren = spur(b'vide', 1, fps * 512, anfang * 512, bild_timing if stts is None else box(b'stts', stts), bild,
                  sampletabellen(anfang, bildsample, video_offset, True),
                  (0, 0) if stsd_masse else (breite, hoehe), edits)
    ton_anfang = 0
    if ton:
        dauer = round(48000 * (anfang / fps if ton_s is None else ton_s))
        ton_anfang = dauer if ton_samples else 0
        audio = box(b'sowt', bytes(6) + b'\0\1' + bytes(8) + struct.pack('>HHHHI', 2, 16, 0, 0, 48000 << 16))
        audio_offset = video_offset + anfang * len(bildsample)
        ton_edits = box(b'edts', box(b'elst', ton_elst)) if ton_elst is not None else b''
        spuren += spur(b'soun', 2, 48000, dauer, tabelle(b'stts', '>II', [(ton_anfang, 1)] if ton_anfang else []),
                       audio, sampletabellen(ton_anfang, bytes(4), audio_offset, False), edits=ton_edits)
    if fragmente:
        vorgaben = box(b'trex', struct.pack('>6I', 0, 1, 1, 512, len(bildsample), 0))
        if ton:
            vorgaben += box(b'trex', struct.pack('>6I', 0, 2, 1, 1, 4, 0))
        spuren += box(b'mvex', vorgaben)
    mdat = box(b'free' if schaden == 'ohne_mdat' else b'mdat', bildsample * anfang + bytes(ton_anfang * 4) + nutzdaten)
    daten = ftyp + mdat + box(b'moov', mvhd + spuren, lang=lang)
    for nr, n in enumerate(fragmente, 1):
        daten += fragment(n, round(n / fps * 48000) if ton and ton_samples else 0, len(daten), nr)
    return daten


@lru_cache(maxsize=32)
def echtes_mp4(*, breite=1280, hoehe=720, bilder=120, fps=24, ton=True, mov=False, fragment=None, sar=None):
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        raise unittest.SkipTest('Benötigt ffmpeg im PATH')
    eingabe = ['-f', 'lavfi', '-i', f'color=s={breite}x{hoehe}:r={fps}']
    vf = ['-vf', f'setsar={sar}'] if sar else []
    ausgabe = [*vf, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-threads:v', '1', '-bf', '0', '-g', '120']
    if ton:
        eingabe += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono']
        ausgabe += ['-c:a', 'aac']
    if fragment:
        flags = '+empty_moov+frag_keyframe+default_base_moof' if fragment == 'leer' else '+frag_keyframe'
        ausgabe += ['-movflags', flags, '-frag_duration', '1000000']
    with tempfile.TemporaryDirectory() as tmp:
        pfad = Path(tmp) / ('Test.mov' if mov else 'Test.mp4')
        lauf = subprocess.run([ffmpeg, '-v', 'error', '-nostdin', *eingabe, '-t', f'{bilder / fps:.9f}',
                               *ausgabe, str(pfad)], capture_output=True, timeout=30)
        if lauf.returncode:
            raise AssertionError(lauf.stderr.decode(errors='replace'))
        return pfad.read_bytes()


def mp4_topboxen(daten):
    return cloud._VideoBoxen(BytesIO(daten)).kinder()


class NetzNachbau:
    def __init__(self, cfg):
        self.cfg = cfg
        self.bestellungen = []
        self.abfragen = []
        self.downloads = []
        self.uploads = []
        self.antworten = {}
        self.annahme = None
        self.download_fehler = set()
        self.guthaben_abfragen = 0

    def schluessel(self):
        return cloud.schluessel_lesen(self.cfg['schluessel_datei'])

    def guthaben(self):
        self.guthaben_abfragen += 1
        return 234.5

    def bestellen(self, modell, eingabe, key):
        if key != TESTWERT:
            raise AssertionError('Künstlicher Schlüssel erwartet')
        task = f'aufgabe-{len(self.bestellungen) + 1}'
        self.bestellungen.append((task, modell, eingabe))
        if self.annahme:
            return self.annahme(task)
        return task, None

    def stand(self, task):
        self.abfragen.append(task)
        return self.antworten.get(task, ('processing', None, None, None))

    def laden(self, url, datei, video):
        self.downloads.append(url)
        if url in self.download_fehler:
            raise OSError('abgelaufen')
        daten = getattr(self, 'video_daten', None) if video else png()
        if daten is None:
            eingabe = self.bestellungen[-1][2] if self.bestellungen else {}
            dauer = eingabe.get('duration', 5)
            aufloesung = eingabe.get('resolution', '720p')
            ar = eingabe.get('aspect_ratio', '16:9')
            if ar == 'adaptive' and self.uploads:
                ub, uh = struct.unpack('>II', self.uploads[-1][16:24])
                ar = '1:1' if ub == uh else ('9:16' if ub < uh else '16:9')
            masse_720 = {'16:9': (1280, 720), '9:16': (720, 1280), '1:1': (960, 960)}
            masse_1080 = {'16:9': (1920, 1080), '9:16': (1080, 1920), '1:1': (1080, 1080)}
            b, h = (masse_1080 if aufloesung == '1080p' else masse_720).get(ar, (1280, 720))
            daten = echtes_mp4(breite=b, hoehe=h, bilder=round(float(dauer) * 24))
        datei.write(daten)
        endung = cloud._endung(daten[:16], True) if video else '.png'
        return endung, hashlib.sha256(daten).hexdigest()

    def hochladen(self, daten, pos):
        self.uploads.append(daten)
        return f'https://upload.example/{pos}'


class StromAus(BaseException):
    pass


class CloudBestand(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.wurzel = self.root / 'Studio'
        self.wurzel.mkdir()
        try:
            with cloud._CloudOrdner(str(self.wurzel), dacl=True):
                pass
        except PermissionError:
            # Der eingeschränkte Testprozess muss die Staging-DACL seiner synthetischen Testdateien ändern können.
            makedirs = os.makedirs

            def test_makedirs(pfad, mode=0o777, exist_ok=False):
                ordner = Path(pfad)
                if ordner.is_relative_to(self.wurzel) and ordner.name.startswith('.studio-cloud-weg-'):
                    if not (exist_ok and ordner.is_dir()):
                        self.staging_testordner(ordner)
                else:
                    makedirs(pfad, mode=mode, exist_ok=exist_ok)

            self.enterContext(mock.patch.object(os, 'makedirs', side_effect=test_makedirs))
        self.daten = self.root / 'Daten'
        self.env = self.root / 'kuenstlich.env'
        self.env.write_text(f"# Kommentar\n\nexport KIE_API_KEY='{TESTWERT}'\n", encoding='utf-8')
        self.cfg = dict(CFG, schluessel_datei=str(self.env), url='https://test-api.example',
                        upload_url='https://test-upload.example/upload', ergebnis_hosts=['test-bilder.example'])
        self.netz = NetzNachbau(self.cfg)
        self.log = []
        self.papier = []
        self.zeit = datetime(2026, 11, 30, 23, 55).timestamp()
        self.profile = PROFIL
        self.c = self.cloud_neu()
        self.addCleanup(self.sperre_schliessen)

    @staticmethod
    def staging_testordner(pfad):
        class SecurityAttributes(ctypes.Structure):
            _fields_ = [('groesse', wt.DWORD), ('descriptor', wt.LPVOID), ('vererben', wt.BOOL)]

        convert = cloud._ADVAPI.ConvertStringSecurityDescriptorToSecurityDescriptorW
        convert.argtypes = [wt.LPCWSTR, wt.DWORD, ctypes.POINTER(wt.LPVOID), ctypes.POINTER(wt.DWORD)]
        convert.restype = wt.BOOL
        create = cloud._KERNEL.CreateDirectoryW
        create.argtypes = [wt.LPCWSTR, ctypes.POINTER(SecurityAttributes)]
        create.restype = wt.BOOL
        descriptor = wt.LPVOID()
        if not convert('D:P(A;OICI;FA;;;WD)', 1, ctypes.byref(descriptor), None):
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            attr = SecurityAttributes(ctypes.sizeof(SecurityAttributes), descriptor, False)
            if not create(str(pfad), ctypes.byref(attr)):
                raise ctypes.WinError(ctypes.get_last_error())
        finally:
            cloud._KERNEL.LocalFree(descriptor)

    def papierkorb(self, pfade):
        self.papier.extend(pfade)
        for pfad in pfade:
            Path(pfad).unlink()
        return True

    def cloud_neu(self, **kw):
        return cloud.Cloud(self.cfg, self.daten, self.wurzel, self.log.append, self.papierkorb,
                           profile=self.profile, netz=self.netz, uhr=lambda: self.zeit, arbeiter=False, **kw)

    def sperre_schliessen(self):
        if self.c._dateisperre:
            self.c._dateisperre.close()

    def neu_starten(self):
        self.sperre_schliessen()
        self.c = self.cloud_neu()

    def einrichten(self):
        self.ok('einrichten')
        self.ok('einstellungen', aktiv=True)

    def ok(self, aktion, **kw):
        code, antwort = self.c.api(dict(aktion=aktion, **kw))
        self.assertEqual(code, 200, antwort)
        return antwort

    def nein(self, erwartet, aktion, **kw):
        code, antwort = self.c.api(dict(aktion=aktion, **kw))
        self.assertNotEqual(code, 200, antwort)
        self.assertEqual(antwort['code'], erwartet)

    def angebot(self, modell=FEST, **kw):
        return self.ok('angebot', **dict(dict(modell_id=modell, art='bild', prompt='Ein Blatt im Licht',
                                             format='quadrat', projekt=''), **kw))

    def order(self, modell=FEST, **kw):
        return self.ok('bestellen', angebot_id=self.angebot(modell, **kw)['id'])['auftraege'][0]

    def laden(self, aid, *, credits=18, url=URL):
        task = self.zeile(aid)['task_id']
        self.netz.antworten[task] = ('success', None if credits is None else cloud._credits(credits), None, url)
        self.zeit += 10
        self.assertTrue(self.c._schritt())

    def zeile(self, aid):
        with self.c._db() as db:
            return self.c._auftrag(db, aid)

    def journal(self, aid):
        with self.c._db() as db:
            return self.c._dateieintrag(db, aid)

    def buchung(self, aid):
        a = self.zeile(aid)
        return a['buchung'], cloud._anzeige(a['betrag']), cloud._anzeige(a['belegte_credits'])

    def erweitertes_profil(self, **kw):
        profile = json.loads(PROFIL.read_text(encoding='utf-8'))
        profile[0].update(kw)
        if profile[0].get('vorlagen_feld') is None:
            profile[0].pop('vorlagen_feld', None)
        self.profile = self.root / 'profile.json'
        self.profile.write_text(json.dumps(profile), encoding='utf-8')
        self.neu_starten()

    def test_ersteinrichtung_aus_und_settings_ohne_netz(self):
        self.assertEqual(self.c.einstellungen()['cloud_zustand'], 'nicht_eingerichtet')
        self.assertFalse(self.c.sqlite.exists())
        self.assertFalse(self.c.merkdatei.exists())
        self.ok('einrichten')
        s = self.c.stand()
        self.assertEqual((s['zustand'], s['grenze_auftrag'], s['grenze_monat']), ('aus', 100, 2000))
        self.assertTrue(self.c.merkdatei.exists())
        self.assertEqual(self.netz.guthaben_abfragen, 0)
        self.ok('einstellungen', aktiv=True)
        self.assertEqual(self.c.einstellungen()['cloud_zustand'], 'bereit')
        self.env.unlink()
        self.assertEqual(self.c.einstellungen()['cloud_zustand'], 'schluessel_fehlt')

    def test_markierte_datenbank_fehlt_oder_ist_defekt(self):
        for defekt in ('fehlt', 'unlesbar', 'schema'):
            with self.subTest(defekt=defekt):
                self.daten = self.root / defekt
                self.neu_starten()
                self.einrichten()
                angebot = self.angebot()
                self.sperre_schliessen()
                self.c.sqlite.unlink()
                if defekt == 'unlesbar':
                    self.c.sqlite.write_bytes(b'Kein SQLite')
                if defekt == 'schema':
                    with closing(sqlite3.connect(self.c.sqlite)) as db:
                        db.execute('CREATE TABLE auftraege(id)')
                vorher = self.c.sqlite.read_bytes() if self.c.sqlite.exists() else None
                self.c = self.cloud_neu()
                self.assertEqual(self.c.einstellungen()['cloud_zustand'], 'datenbank_fehler')
                self.nein('datenbank_fehler', 'bestellen', angebot_id=angebot['id'])
                self.nein('datenbank_fehler', 'einrichten')
                self.assertEqual(self.c.sqlite.read_bytes() if self.c.sqlite.exists() else None, vorher)

    def test_dateisperre_verhindert_zweiten_wiederanlauf(self):
        self.einrichten()
        aid = self.order()
        self.assertTrue(self.c._versandbeginn(aid, 'wartet'))
        zweiter = self.cloud_neu()
        self.assertEqual(zweiter.einstellungen()['cloud_zustand'], 'datenbank_fehler')
        self.assertIsNone(zweiter._dateisperre)
        self.assertEqual(self.zeile(aid)['zustand'], 'senden')
        self.neu_starten()
        self.assertEqual(self.zeile(aid)['zustand'], 'unklar')

    def test_angebot_speichert_eingaben_und_arbeiter_nutzt_snapshot(self):
        self.einrichten()
        a = self.angebot(zusatz='Look: soft light.')
        self.assertEqual((a['preis_art'], a['schaetzung_betrag'], a['reservier_betrag']), ('fest', 18, 18))
        aid = self.ok('bestellen', angebot_id=a['id'])['auftraege'][0]
        d = json.loads(self.zeile(aid)['daten'])
        self.assertEqual(d['anbieter_text'], 'Ein Blatt im Licht\n\nLook: soft light.')
        self.assertEqual((d['prompt'], d['zusatz'], d['revision'], d['buchung_ab'], d['frist_sekunden']),
                         ('Ein Blatt im Licht', 'Look: soft light.', 2, 'abschluss', 1500))
        self.neu_starten()
        self.c.modelle[FEST]['stufen']['2k']['felder']['resolution'] = 'geändert'
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.netz.bestellungen[0][2], {
            'output_format': 'png', 'resolution': '2K', 'prompt': d['anbieter_text'], 'aspect_ratio': '1:1',
        })

    def test_angebot_ablauf_profilrevision_und_idempotenz_zwei_fenster(self):
        self.einrichten()
        a = self.angebot()
        b = self.angebot()
        barriere = threading.Barrier(2)

        def einloesen():
            barriere.wait()
            return self.c.bestellen(a['id'])

        with ThreadPoolExecutor(2) as pool:
            eins, zwei = [pool.submit(einloesen) for _ in range(2)]
            self.assertEqual(eins.result(), zwei.result())
            ids = eins.result()['auftraege']
        self.c.modelle[FEST]['revision'] += 1
        self.nein('profil', 'bestellen', angebot_id=b['id'])
        self.zeit += 601
        self.nein('ablauf', 'bestellen', angebot_id=b['id'])
        self.ok('einstellungen', aktiv=False)
        self.assertEqual(self.ok('bestellen', angebot_id=a['id'])['auftraege'], ids)
        with self.c._db() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM buchungen').fetchone()[0], 1)

    def test_angebot_stand_bleibt_lesend_und_meldet_ablauf_entwertung_oder_bestellung(self):
        self.einrichten()
        a, b = [self.angebot()['id'] for _ in range(2)]
        leer = {'bestellt': False, 'auftraege': [], 'gueltig': False}
        self.assertEqual(self.ok('angebot_stand', angebot_id='unbekannt'), leer)
        with mock.patch.object(self.c, '_db', wraps=self.c._db) as db:
            self.assertEqual(self.ok('angebot_stand', angebot_id=a), dict(leer, gueltig=True))
            db.assert_called_once_with()
        with self.c._db() as db:
            for tabelle in ('auftraege', 'buchungen'):
                self.assertEqual(db.execute(f'SELECT COUNT(*) FROM {tabelle}').fetchone()[0], 0)
        self.assertEqual(self.netz.bestellungen, [])
        ids = self.ok('bestellen', angebot_id=a)['auftraege']
        with self.c._db(True) as db:
            self.c._sperre_modell(db, FEST)
        self.assertEqual(self.ok('angebot_stand', angebot_id=b), leer)
        self.ok('entsperren', modell_id=FEST)
        c = self.angebot()['id']
        self.zeit += 601
        self.assertEqual(self.ok('angebot_stand', angebot_id=c), leer)
        self.assertEqual(self.ok('angebot_stand', angebot_id=a), {'bestellt': True, 'auftraege': ids, 'gueltig': False})

    def test_db_rollback_reicht_aufruferfehler_unveraendert_durch(self):
        self.einrichten()
        for fehler in (PermissionError('Mediendatei'), sqlite3.OperationalError('database is locked'), StromAus()):
            with self.subTest(fehler=type(fehler)), self.assertRaises(type(fehler)) as ausgeworfen:
                with self.c._db(True) as db:
                    db.execute('UPDATE einstellungen SET aktiv=0')
                    raise fehler
            self.assertIs(ausgeworfen.exception, fehler)
            self.assertFalse(self.c._defekt)
            self.assertTrue(self.c.stand()['aktiv'])

    def test_db_busy_beim_begin_oder_commit_bleibt_voruebergehend(self):
        self.einrichten()
        connect = sqlite3.connect
        for phase in ('begin', 'commit'):
            with self.subTest(phase=phase):
                class BelegteVerbindung(sqlite3.Connection):
                    def execute(self, sql, *args):
                        if phase == 'begin' and sql.startswith('BEGIN'):
                            raise sqlite3.OperationalError('database is locked')
                        return super().execute(sql, *args)

                    def commit(self):
                        raise sqlite3.OperationalError('database is busy')

                with mock.patch.object(sqlite3, 'connect', side_effect=lambda *a, **kw: connect(
                        *a, **kw, factory=BelegteVerbindung)) as verbinde:
                    with self.assertRaises(cloud.CloudFehler) as fehler:
                        with self.c._db(True) as db:
                            db.execute('UPDATE einstellungen SET aktiv=0')
                    self.assertEqual(fehler.exception.code, 'ausgelastet')
                    self.assertEqual(verbinde.call_args.kwargs['timeout'], 15.0)
                self.assertFalse(self.c._defekt)
                self.assertTrue(self.c.stand()['aktiv'])

    def test_db_busy_nach_create_task_speichert_antwort_ohne_neuen_versand(self):
        self.einrichten()
        aid = self.order()
        speichern = self.c._sendeantwort

        def einmal_belegt(*args):
            if aufrufe.call_count == 1:
                raise cloud.CloudFehler('ausgelastet')
            return speichern(*args)

        with mock.patch.object(self.c, '_sendeantwort', side_effect=einmal_belegt) as aufrufe, \
                mock.patch.object(cloud.time, 'sleep') as warten:
            self.assertTrue(self.c._schritt())
        self.assertEqual(aufrufe.call_count, 2)
        warten.assert_called_once_with(1)
        self.assertEqual(len(self.netz.bestellungen), 1)
        self.assertEqual(self.zeile(aid)['task_id'], 'aufgabe-1')

    def test_s3b_db_busy_nach_uploadfehler_wiederholt_nur_den_zustandswechsel(self):
        self.einrichten()
        (self.wurzel / 'Vorlage.png').write_bytes(png())
        aid = self.order(art='bearbeiten', vorlagen=[dict(art='bibliothek', pfad='Vorlage.png')])
        connect = sqlite3.connect
        versuche = []

        class BelegteVerbindung(sqlite3.Connection):
            def execute(self, sql, *args):
                if sql.startswith('UPDATE auftraege SET zustand=?, meldung=?, naechste=?'):
                    versuche.append(args[0])
                    if len(versuche) == 1:
                        raise sqlite3.OperationalError('database is locked')
                return super().execute(sql, *args)

        with mock.patch.object(sqlite3, 'connect', side_effect=lambda *a, **kw: connect(
                *a, **kw, factory=BelegteVerbindung)), \
                mock.patch.object(cloud.time, 'sleep') as warten, \
                mock.patch.object(self.netz, 'hochladen', side_effect=TimeoutError) as upload:
            self.assertTrue(self.c._schritt())
            upload.assert_called_once_with(png(), 1)
            warten.assert_called_once_with(1)
        self.assertEqual(versuche, [('wartet', 'netz', self.zeit + 30, aid, 'hochladen')] * 2)
        a = self.zeile(aid)
        self.assertEqual((a['zustand'], a['meldung'], a['naechste']), ('wartet', 'netz', self.zeit + 30))
        self.assertEqual(self.buchung(aid), ('reserviert', 18, None))
        self.assertFalse(self.netz.bestellungen)
        self.assertFalse(self.c._schritt())
        self.zeit += 30
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.zeile(aid)['zustand'], 'laeuft')
        self.assertEqual(len(self.netz.bestellungen), 1)

    def test_s3b_db_busy_vor_upload_und_in_beiden_fehlerwegen(self):
        self.einrichten()
        (self.wurzel / 'Vorlage.png').write_bytes(png())
        vs = [dict(art='bibliothek', pfad='Vorlage.png')]
        connect = sqlite3.connect
        for uploadfehler in (TimeoutError, RuntimeError):
            with self.subTest(uploadfehler=uploadfehler):
                aid = self.order(art='bearbeiten', vorlagen=vs)
                versuche = []

                class BelegteVerbindung(sqlite3.Connection):
                    def execute(self, sql, *args):
                        phase = None
                        if sql == cloud.AUFTRAG + ' WHERE a.id=?':
                            phase = 'vorabfrage'
                        elif sql.startswith(('UPDATE auftraege SET zustand=?, meldung=?, naechste=?',
                                             "UPDATE auftraege SET zustand='wartet', meldung='netz'")):
                            phase = 'zuruecksetzen'
                        if phase:
                            versuche.append(phase)
                            if versuche.count(phase) == 1:
                                raise sqlite3.OperationalError('database is locked')
                        return super().execute(sql, *args)

                with mock.patch.object(sqlite3, 'connect', side_effect=lambda *a, **kw: connect(
                        *a, **kw, factory=BelegteVerbindung)), \
                        mock.patch.object(cloud.time, 'sleep') as warten, \
                        mock.patch.object(self.netz, 'hochladen', side_effect=uploadfehler) as upload:
                    self.assertTrue(self.c._schritt())
                    upload.assert_called_once_with(png(), 1)
                    self.assertEqual(warten.call_args_list, [mock.call(1)] * 2)
                self.assertEqual(versuche, ['vorabfrage', 'vorabfrage', 'zuruecksetzen', 'zuruecksetzen'])
                a = self.zeile(aid)
                self.assertEqual((a['zustand'], a['meldung'], a['naechste']), ('wartet', 'netz', self.zeit + 30))
                self.assertEqual(self.buchung(aid), ('reserviert', 18, None))
                self.assertFalse(self.c._schritt())
                bestellt = len(self.netz.bestellungen)
                self.zeit += 30
                self.assertTrue(self.c._schritt())
                self.assertEqual(self.zeile(aid)['zustand'], 'laeuft')
                self.assertEqual(len(self.netz.bestellungen), bestellt + 1)
                self.laden(aid)

    def test_s3b_dauerhafte_upload_ablehnung_beendet_auftrag_und_gibt_reserve_frei(self):
        self.einrichten()
        for name in ('Eins.png', 'Zwei.png'):
            (self.wurzel / name).write_bytes(png())
        vs = [dict(art='bibliothek', pfad=name) for name in ('Eins.png', 'Zwei.png')]
        kie = cloud.Kie(self.cfg)
        for code, meldung in [(401, 'schluessel_abgelehnt'), (402, 'guthaben'), (413, 'vorlage'), (422, 'parameter')]:
            for status, d in [(code, {}), (200, {'code': code})]:
                with self.subTest(status=status, d=d), \
                        mock.patch.object(kie, '_anfrage', return_value=(status, d)) as anfrage, \
                        mock.patch.object(self.netz, 'hochladen', side_effect=kie.hochladen):
                    aid = self.order(art='bearbeiten', vorlagen=vs)
                    self.assertTrue(self.c._schritt())
                    a = self.zeile(aid)
                    self.assertEqual((a['zustand'], a['meldung'], a['quelle']), ('fehler', meldung, 'frei'))
                    self.assertEqual(self.buchung(aid), ('frei', 0, None))
                    self.zeit += 31
                    self.assertFalse(self.c._schritt())
                    anfrage.assert_called_once()
        self.assertFalse(self.netz.bestellungen)

    def test_s3b_abgebrochener_http_fehlertext_laesst_upload_enden_und_bestellung_unklar(self):
        self.einrichten()
        (self.wurzel / 'Vorlage.png').write_bytes(png())
        vs = [dict(art='bibliothek', pfad='Vorlage.png')]
        kie = cloud.Kie(self.cfg)

        def antwort(status, fehler):
            inhalt = BytesIO()
            inhalt.read = mock.Mock(side_effect=fehler)
            return urllib.error.HTTPError(URL, status, 'Test', {}, inhalt)

        for status, meldung, fehler in [
                (401, 'schluessel_abgelehnt', IncompleteRead(b'')), (402, 'guthaben', TimeoutError()),
                (413, 'vorlage', TimeoutError()), (422, 'parameter', IncompleteRead(b''))]:
            with self.subTest(status=status), \
                    mock.patch.object(kie.opener, 'open', side_effect=antwort(status, fehler)) as anfrage, \
                    mock.patch.object(self.netz, 'hochladen', side_effect=kie.hochladen):
                aid = self.order(art='bearbeiten', vorlagen=vs)
                self.assertTrue(self.c._schritt())
                a = self.zeile(aid)
                self.assertEqual((a['zustand'], a['meldung'], a['quelle']), ('fehler', meldung, 'frei'))
                self.assertEqual(self.buchung(aid), ('frei', 0, None))
                self.zeit += 31
                self.assertFalse(self.c._schritt())
                anfrage.assert_called_once()
        self.assertFalse(self.netz.bestellungen)

        aid = self.order()
        with mock.patch.object(kie.opener, 'open', side_effect=antwort(422, IncompleteRead(b''))) as anfrage, \
                mock.patch.object(self.netz, 'bestellen', side_effect=kie.bestellen):
            self.assertTrue(self.c._schritt())
            a = self.zeile(aid)
            self.assertEqual((a['zustand'], a['meldung'], a['task_id']), ('unklar', 'unklar', None))
            self.assertEqual(self.buchung(aid), ('reserviert', 18, None))
            self.zeit += 31
            self.assertFalse(self.c._schritt())
            anfrage.assert_called_once()

    def test_db_busy_speichert_kostenbeleg_vor_erneutem_recordinfo(self):
        for nachladen in (False, True):
            with self.subTest(nachladen=nachladen):
                self.einrichten()
                aid = self.order(VARIABEL)
                self.assertTrue(self.c._schritt())
                task = self.zeile(aid)['task_id']
                modell = self.c.modelle[VARIABEL]['arten']['bild']
                if nachladen:
                    self.netz.download_fehler.add(URL)
                    self.laden(aid, credits=18)
                    self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
                    self.ok('datei_laden', id=aid)
                else:
                    self.zeit += 5
                buchung = self.c._buchung

                def einmal_belegt(*args):
                    buchung(*args)
                    if buchen.call_count == 1:
                        raise sqlite3.OperationalError('database is locked')

                def recordinfo(kennung):
                    self.assertEqual(kennung, task)
                    if stand.call_count == 1:
                        return 'success', cloud._credits(26), modell, URL if nachladen else None
                    self.assertEqual(self.buchung(aid), ('berechnet', 26, 26))
                    self.assertTrue(self.c.stand()['modelle'][1]['gesperrt'])
                    return 'success', None, modell, URL + '-neu'

                with mock.patch.object(self.netz, 'stand', side_effect=recordinfo) as stand, \
                        mock.patch.object(self.c, '_buchung', side_effect=einmal_belegt) as buchen, \
                        mock.patch.object(cloud.time, 'sleep') as warten:
                    self.assertTrue(self.c._schritt())
                    if nachladen:
                        stand.assert_called_once_with(task)
                        self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
                        self.ok('datei_laden', id=aid)
                        self.assertTrue(self.c._schritt())
                    self.assertEqual(stand.call_args_list, [mock.call(task), mock.call(task)])
                warten.assert_called_once_with(1)
                self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
                self.assertEqual(self.buchung(aid), ('berechnet', 26, 26))
                self.assertFalse(self.c._defekt)
                self.assertTrue(self.c.stand()['modelle'][1]['gesperrt'])
                self.ok('entsperren', modell_id=VARIABEL)

    def test_db_busy_beim_schema_commit_wiederholt_die_frische_einrichtung(self):
        connect = sqlite3.connect
        commits = []

        class EinmalBelegt(sqlite3.Connection):
            def commit(db):
                commits.append(self.c._dateisperre)
                self.assertIsNotNone(self.c._dateisperre)
                self.assertTrue(self.c.merkdatei.exists())
                if len(commits) == 1:
                    raise sqlite3.OperationalError('database is locked')
                super().commit()

        with mock.patch.object(sqlite3, 'connect', side_effect=lambda *a, **kw: connect(
                *a, **kw, factory=EinmalBelegt)), mock.patch.object(cloud.time, 'sleep') as warten:
            self.ok('einrichten')
        warten.assert_called_once_with(1)
        self.assertEqual(commits, [self.c._dateisperre] * 2)
        self.assertFalse(self.c._defekt)
        self.assertEqual(self.c.stand()['zustand'], 'aus')
        with self.c._db() as db:
            self.assertEqual(db.execute('PRAGMA user_version').fetchone()[0], 1)

    def test_einrichtung_bereinigt_nur_selbst_angelegte_dateien_bei_ausnahme(self):
        with mock.patch.object(self.c, '_schema_anlegen', side_effect=RuntimeError('Test')):
            with self.assertRaises(RuntimeError):
                self.c.einrichten()
        self.assertFalse(self.c.merkdatei.exists())
        self.assertFalse(self.c.sqlite.exists())
        self.ok('einrichten')
        self.assertEqual(self.c.stand()['zustand'], 'aus')

    def test_db_busy_beim_wiederanlauf_wird_vor_neuem_versand_nachgeholt(self):
        self.einrichten()
        aid = self.order()
        self.assertTrue(self.c._versandbeginn(aid, 'wartet'))
        with mock.patch.object(cloud.Cloud, '_wiederanlauf', side_effect=cloud.CloudFehler('ausgelastet')):
            self.neu_starten()
        self.assertFalse(self.c._defekt)
        self.assertEqual(self.zeile(aid)['zustand'], 'senden')
        self.assertFalse(self.c._schritt())
        self.assertEqual(self.zeile(aid)['zustand'], 'unklar')
        self.assertEqual(self.netz.bestellungen, [])

    def test_s3b_anbieterprofile_fuer_bild_und_bearbeiten(self):
        self.einrichten()
        vorlagen = [dict(art='bibliothek', pfad='Vorlage.PNG')]
        (self.wurzel / 'Vorlage.PNG').write_bytes(png())
        erwartet = {
            FEST: (FEST, FEST, 'image_input', {'output_format': 'png', 'resolution': '2K'}, 18, 18, 2),
            VARIABEL: ('gpt-image-2-6/sunburst-text-to-image', 'gpt-image-2-6/sunburst-image-to-image',
                       'input_urls', {'output_format': 'png', 'resolution': '2K', 'quality': 'high'}, 12, 25, 2),
            'nano-banana-2-1': ('nano-banana-2-1', 'nano-banana-2-1', 'image_input', {'resolution': '2K'}, 6, 6, 1),
            'seedream-5-5': ('seedream/5-5-text-to-image', None, None, {'output_format': 'png', 'size': '3K'}, 14.2, 14.2, 1),
        }
        modelle = {m['id']: m for m in self.c.einstellungen()['cloud_modelle']}
        self.assertEqual(set(modelle), set(erwartet) | {KLING, SEEDANCE})
        for mid, (textmodell, editmodell, feld, optionen, schaetzung, reserve, revision) in erwartet.items():
            with self.subTest(modell=mid):
                self.assertEqual(modelle[mid]['anzahl_max'], 4)
                self.assertEqual(modelle[mid]['max_vorlagen'], 8 if editmodell else 0)
                self.assertEqual(modelle[mid]['arten'], ['bild', 'bearbeiten'] if editmodell else ['bild'])
                for art, modell in [('bild', textmodell), ('bearbeiten', editmodell)]:
                    angaben = dict(modell_id=mid, art=art, prompt='Test', format='hoch45',
                                   vorlagen=vorlagen if art == 'bearbeiten' else [])
                    if not modell:
                        self.nein('modell', 'angebot', **angaben)
                        continue
                    a = self.ok('angebot', **angaben)
                    self.assertEqual((a['schaetzung_betrag'], a['reservier_betrag']), (schaetzung, reserve))
                    aid, = self.ok('bestellen', angebot_id=a['id'])['auftraege']
                    self.assertEqual(json.loads(self.zeile(aid)['daten'])['revision'], revision)
                    self.assertTrue(self.c._schritt())
                    eingabe = dict(optionen, prompt='Test', aspect_ratio='4:5')
                    if art == 'bearbeiten':
                        eingabe[feld] = ['https://upload.example/1']
                    self.assertEqual(self.netz.bestellungen[-1][1:], (modell, eingabe))
                    self.laden(aid, credits=schaetzung)
                self.nein('eingabe', 'angebot', **dict(angaben, art='bild', vorlagen=[], anzahl=5))

    def test_s3b_bestehende_datenbank_alte_angebote_werden_entwertet(self):
        self.erweitertes_profil(revision=1, arten={'bild': FEST}, max_vorlagen=0, anzahl_max=1)
        self.einrichten()
        bestellt = self.angebot()['id']
        aid, = self.ok('bestellen', angebot_id=bestellt)['auftraege']
        alt = self.angebot()['id']
        self.assertTrue(self.ok('angebot_stand', angebot_id=alt)['gueltig'])
        self.profile = PROFIL
        self.neu_starten()
        with self.c._db() as db:
            self.assertEqual(db.execute('PRAGMA user_version').fetchone()[0], 1)
        self.nein('profil', 'bestellen', angebot_id=alt)
        self.assertEqual(self.ok('angebot_stand', angebot_id=alt), {'bestellt': False, 'auftraege': [], 'gueltig': False})
        self.assertEqual(self.ok('angebot_stand', angebot_id=bestellt),
                         {'bestellt': True, 'auftraege': [aid], 'gueltig': False})
        self.assertEqual(self.buchung(aid), ('reserviert', 18, None))
        self.assertEqual(self.angebot(anzahl=2)['reservier_betrag'], 36)

    def test_s3b_angebot_stand_beruecksichtigt_cloud_sperre_schluessel_und_stufe(self):
        self.einrichten()
        a = self.angebot()['id']
        pruefen = lambda: self.ok('angebot_stand', angebot_id=a)
        ungueltig = {'bestellt': False, 'auftraege': [], 'gueltig': False}
        self.assertTrue(pruefen()['gueltig'])
        self.ok('einstellungen', aktiv=False)
        self.assertEqual(pruefen(), ungueltig)
        self.ok('einstellungen', aktiv=True)
        with mock.patch.object(self.netz, 'schluessel', return_value=None):
            self.assertEqual(pruefen(), ungueltig)
        # Auch eine gesperrte Modellzeile bei für sich gültigem Angebotsdatensatz genügt.
        with self.c._db(True) as db:
            db.execute('INSERT INTO modelle_status (id, gesperrt) VALUES (?,1)', (FEST,))
        self.assertEqual(pruefen(), ungueltig)
        self.ok('entsperren', modell_id=FEST)
        self.assertTrue(pruefen()['gueltig'])
        self.c.modelle[FEST]['stufen'].clear()
        self.assertEqual(pruefen(), ungueltig)
        self.c.modelle.pop(FEST)
        self.assertEqual(pruefen(), ungueltig)
        self.assertFalse(self.netz.bestellungen)

    def test_vorlagen_pruefen_loest_windows_schreibweise_auf_und_trennt_scharfes_s(self):
        praxis = self.wurzel / 'Praxis'
        praxis.mkdir()
        masse = praxis / 'Masse.png'
        masze = praxis / 'Maße.png'
        masse.write_bytes(png())
        masze.write_bytes(png())
        res = self.ok('vorlagen_pruefen', pfade=['praxis/masse.PNG', 'praxis\\maße.PNG', '_gesicht/a.png', '../a.png'])
        self.assertEqual(res['pfade'], {
            'praxis/masse.PNG': 'Praxis/Masse.png',
            'praxis\\maße.PNG': 'Praxis/Maße.png',
            '_gesicht/a.png': None,
            '../a.png': None,
        })
        masze.unlink()
        res_fehlt = self.ok('vorlagen_pruefen', pfade=['Praxis/Maße.png', 'praxis/masse.png'])
        self.assertEqual(res_fehlt['pfade'], {
            'Praxis/Maße.png': None,
            'praxis/masse.png': 'Praxis/Masse.png',
        })
        code, _ = self.c.api({'aktion': 'vorlagen_pruefen', 'pfade': []})
        self.assertEqual(code, 400)

    def test_monatsgrenze_race_zwei_angebote_zu_36(self):
        self.erweitertes_profil(anzahl_max=2)
        self.einrichten()
        self.ok('einstellungen', grenze_monat=40)
        angebote = [self.angebot(anzahl=2)['id'] for _ in range(2)]
        barriere = threading.Barrier(2)

        def bestellen(aid):
            barriere.wait()
            return self.c.api(dict(aktion='bestellen', angebot_id=aid))

        with ThreadPoolExecutor(2) as pool:
            antworten = list(pool.map(bestellen, angebote))
        self.assertEqual(sorted(code for code, _ in antworten), [200, 409])
        self.assertEqual(self.c.stand()['reserviert'], 36)

    def test_grenze_aendern_und_bestellen_sind_serialisiert(self):
        self.einrichten()
        a = self.angebot(VARIABEL)
        barriere = threading.Barrier(2)

        def kosten():
            barriere.wait()
            return self.c.api(dict(aktion='bestellen', angebot_id=a['id']))

        def grenze():
            barriere.wait()
            return self.c.api(dict(aktion='einstellungen', grenze_monat=19, grenze_auftrag=19))

        with ThreadPoolExecutor(2) as pool:
            kauf, grenze = pool.submit(kosten), pool.submit(grenze)
            code, antwort = kauf.result()
            self.assertEqual(grenze.result()[0], 200)
        s = self.c.stand()
        self.assertEqual((s['grenze_monat'], s['grenze_auftrag']), (19, 19))
        if code == 200:
            self.assertEqual(s['reserviert'], 25)
        else:
            self.assertEqual((antwort['code'], s['reserviert']), ('grenze_auftrag', 0))

    def test_monatsuebertrag_beim_versand_und_abrechnung_im_versandmonat(self):
        self.einrichten()
        aid = self.order(VARIABEL)
        self.assertEqual(self.zeile(aid)['monat'], '2026-11')
        self.zeit = datetime(2026, 12, 31, 23, 59, 57).timestamp()
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.zeile(aid)['monat'], '2026-12')
        self.laden(aid, credits=7.74)
        self.assertEqual(self.zeile(aid)['monat'], '2026-12')
        self.assertEqual(self.buchung(aid), ('berechnet', 7.74, 7.74))
        self.assertEqual(self.c.stand()['verbrauch'], 0)

    def test_monatsuebertrag_ohne_deckung_und_fortsetzen(self):
        self.einrichten()
        alt = self.order(VARIABEL)
        self.zeit += 601
        self.ok('einstellungen', grenze_monat=25)
        neu = self.order(VARIABEL)
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.zeile(alt)['zustand'], 'angehalten')
        self.assertEqual(self.zeile(alt)['monat'], '2026-11')
        self.assertEqual(self.zeile(neu)['monat'], '2026-12')
        self.assertFalse(self.netz.bestellungen)
        self.nein('grenze_monat', 'fortsetzen', id=alt)
        self.ok('einstellungen', grenze_monat=50)
        self.ok('fortsetzen', id=alt)
        self.assertTrue(self.c._schritt())
        self.assertTrue(self.c._schritt())
        self.assertEqual(len(self.netz.bestellungen), 2)
        self.assertEqual(self.zeile(alt)['monat'], '2026-12')

    def test_preiserhoehung_beim_versand_und_atomare_abloesung(self):
        self.einrichten()
        alt = self.order()
        self.neu_starten()
        stufe = self.c.modelle[FEST]['stufen']['2k']
        self.c.modelle[FEST]['revision'] += 1
        for feld in ('schaetzung_betrag', 'reservier_betrag', 'sperr_credits'):
            stufe[feld] = cloud._credits(24)
        self.assertTrue(self.c._schritt())
        self.assertFalse(self.netz.bestellungen)
        self.assertEqual(self.zeile(alt)['zustand'], 'angehalten')
        self.nein('preis', 'fortsetzen', id=alt)
        ersatz = self.ok('ersatz_angebot', id=alt)
        self.ok('einstellungen', grenze_monat=23)
        self.nein('grenze_monat', 'bestellen', angebot_id=ersatz['id'])
        self.assertEqual(self.zeile(alt)['zustand'], 'angehalten')
        self.assertEqual(self.buchung(alt), ('reserviert', 18, None))
        self.ok('einstellungen', grenze_monat=24)
        neu = self.ok('bestellen', angebot_id=ersatz['id'])['auftraege'][0]
        self.assertEqual((self.zeile(alt)['zustand'], self.buchung(alt)), ('storniert', ('frei', 0, None)))
        self.assertEqual(self.buchung(neu), ('reserviert', 24, None))
        self.assertEqual(self.ok('bestellen', angebot_id=ersatz['id'])['auftraege'], [neu])

    def test_bis_zu_volle_reserve_offen_nachholen_sperre_und_entwertung(self):
        self.einrichten()
        for betrag in (7.74, 1.45):
            aid = self.order(VARIABEL)
            self.assertEqual(self.buchung(aid), ('reserviert', 25, None))
            self.c._schritt()
            task = self.zeile(aid)['task_id']
            self.netz.antworten[task] = ('processing', 0, None, None)
            self.zeit += 5
            self.c._schritt()
            self.assertEqual(self.buchung(aid), ('reserviert', 25, None))
            self.zeit += 1500
            self.c._schritt()
            self.assertEqual(self.zeile(aid)['zustand'], 'offen')
            self.assertEqual(self.buchung(aid), ('reserviert', 25, None))
            self.neu_starten()
            self.ok('stand_abfragen', id=aid)
            self.laden(aid, credits=betrag)
            self.assertEqual(self.netz.abfragen[-1], task)
            self.assertEqual(self.buchung(aid), ('berechnet', betrag, betrag))
            self.assertFalse(self.c.stand()['modelle'][1]['gesperrt'])
        teuer = self.order(VARIABEL)
        self.c._schritt()
        unverbraucht = self.angebot(VARIABEL)
        angehalten = self.order(VARIABEL)
        wartend = self.order(VARIABEL)
        with self.c._db(True) as db:
            db.execute("UPDATE auftraege SET zustand='hochladen' WHERE id=?", (angehalten,))
            db.execute("UPDATE auftraege SET naechste=? WHERE id=?", (self.zeit + 30, wartend))
        self.laden(teuer, credits=25.01)
        self.assertTrue(self.c.stand()['modelle'][1]['gesperrt'])
        self.assertEqual(self.zeile(angehalten)['zustand'], 'angehalten')
        self.assertEqual(self.zeile(wartend)['zustand'], 'angehalten')
        self.ok('entsperren', modell_id=VARIABEL)
        self.nein('ablauf', 'bestellen', angebot_id=unverbraucht['id'])
        self.assertEqual(len(self.netz.bestellungen), 3)

    def test_annahme_fail_null_behaelt_belastung_und_explizite_erstattung(self):
        self.erweitertes_profil(buchung_ab='annahme')
        self.einrichten()
        self.assertTrue(self.angebot()['hinweis_annahme'])
        self.netz.annahme = lambda task: (task, cloud._credits(212.5))
        for meldung in (None, 0):
            aid = self.order()
            self.c._schritt()
            self.assertEqual(self.buchung(aid), ('berechnet', 212.5, 212.5))
            task = self.zeile(aid)['task_id']
            self.zeit += 1500
            self.c._schritt()
            self.assertEqual(self.buchung(aid), ('berechnet', 212.5, 212.5))
            self.ok('stand_abfragen', id=aid)
            self.netz.antworten[task] = ('fail', meldung, None, None)
            self.c._schritt()
            self.assertEqual(self.buchung(aid), ('berechnet', 212.5, 212.5) if meldung is None else ('frei', 0, 0))
            self.assertEqual(self.zeile(aid)['quelle'], 'kie.ai' if meldung is None else 'frei')
            self.ok('entsperren', modell_id=FEST)

    def test_unklar_manuelle_zuordnung_keine_entlastung_bei_fremd_null_oder_null_wert(self):
        self.einrichten()
        for name, meldung, zwischen in [('gleiches-modell', 0, None), ('null', None, 30)]:
            aid = self.order(VARIABEL)
            self.netz.annahme = mock.Mock(side_effect=TimeoutError(TESTWERT))
            self.c._schritt()
            self.assertEqual(self.zeile(aid)['zustand'], 'unklar')
            self.assertEqual(self.buchung(aid), ('reserviert', 25, None))
            self.nein('zustand', 'freigeben', id=aid)
            self.nein('zustand', 'stornieren', id=aid)
            self.assertTrue(self.angebot(VARIABEL)['unklarer_vorgaenger'])
            self.ok('verbuchen', id=aid)
            abgleich = self.c.modelle[VARIABEL]['arten']['bild']
            self.netz.antworten[name] = ('generating', None, abgleich, None)
            self.ok('zuordnen', id=aid, task_id=name)
            if zwischen:
                self.netz.antworten[name] = ('processing', cloud._credits(zwischen), abgleich, None)
                self.c._schritt()
                self.zeit += 5
            self.netz.antworten[name] = ('fail', meldung, abgleich, None)
            self.c._schritt()
            self.assertEqual(self.buchung(aid), ('berechnet', zwischen or 25, zwischen or 0))
            with self.c._db() as db:
                self.assertEqual(db.execute('SELECT COUNT(*) FROM buchungen WHERE auftrag_id=?', (aid,)).fetchone()[0], 1)
            self.ok('entsperren', modell_id=VARIABEL)

    def test_abschluss_success_null_behaelt_juengsten_bestaetigten_wert(self):
        self.einrichten()
        aid = self.order(VARIABEL)
        self.c._schritt()
        task = self.zeile(aid)['task_id']
        self.netz.antworten[task] = ('processing', cloud._credits(8), None, None)
        self.zeit += 5
        self.c._schritt()
        self.netz.antworten[task] = ('processing', cloud._credits(3), None, None)
        self.zeit += 5
        self.c._schritt()
        self.assertEqual(self.buchung(aid), ('reserviert', 25, 3))
        self.laden(aid, credits=None)
        self.assertEqual(self.buchung(aid), ('berechnet', 3, 3))

    def test_unklar_zugeordnetes_success_darf_datei_laden_ohne_reserve_zu_senken(self):
        self.einrichten()
        aid = self.order(VARIABEL)
        self.netz.annahme = mock.Mock(side_effect=TimeoutError)
        self.c._schritt()
        modell = self.c.modelle[VARIABEL]['arten']['bild']
        self.netz.antworten['manuell'] = ('success', cloud._credits(7.74), modell, URL)
        self.ok('zuordnen', id=aid, task_id='manuell')
        self.c._schritt()
        self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
        self.assertEqual(self.buchung(aid), ('berechnet', 25, 7.74))
        self.assertEqual(self.netz.downloads, [URL])
        self.assertEqual(len(self.netz.bestellungen), 1)

    def test_zuordnung_prueft_auftrag_modell_und_status_vor_dem_speichern(self):
        self.einrichten()
        aid = self.order()
        self.netz.annahme = mock.Mock(side_effect=TimeoutError)
        self.c._schritt()
        stand = [('fehlend', 'aufgabe', cloud.CloudFehler('aufgabe')),
                 ('fremd', 'aufgabe', ('success', 0, 'fremdes-modell', URL)),
                 ('status', 'aufgabe', ('falscher-status', None, FEST, None)),
                 ('offline', 'netz', TimeoutError()),
                 ('schluessel', 'schluessel_abgelehnt', cloud.CloudFehler('schluessel_abgelehnt'))]
        for task, code, antwort in stand:
            with self.subTest(task=task), mock.patch.object(self.netz, 'stand', side_effect=[antwort]):
                self.nein(code, 'zuordnen', id=aid, task_id=task)
                z = self.zeile(aid)
                self.assertEqual((z['zustand'], z['task_id'], z['unbestaetigt']), ('unklar', None, 0))
                self.assertEqual(self.buchung(aid), ('reserviert', 18, None))
        self.netz.antworten['aufgabe-1'] = ('waiting', None, FEST, None)
        self.ok('zuordnen', id=aid, task_id='aufgabe-1')
        self.assertEqual(self.zeile(aid)['task_id'], 'aufgabe-1')
        self.assertEqual(self.zeile(aid)['unbestaetigt'], 1)

    def test_zuordnung_prueft_eindeutigkeit_nach_recordinfo_erneut(self):
        self.einrichten()
        self.netz.annahme = mock.Mock(side_effect=TimeoutError)
        zuerst, danach = self.order(), self.order()
        self.c._schritt()
        self.c._schritt()

        def stand(_task):
            with self.c._db(True) as db:
                db.execute("UPDATE auftraege SET task_id='in-der-zwischenzeit' WHERE id=?", (zuerst,))
            return 'waiting', None, FEST, None

        with mock.patch.object(self.netz, 'stand', side_effect=stand):
            self.nein('aufgabe', 'zuordnen', id=danach, task_id='in-der-zwischenzeit')
        self.assertEqual(self.zeile(danach)['zustand'], 'unklar')
        self.assertIsNone(self.zeile(danach)['task_id'])
        self.assertFalse(self.c._defekt)

    def test_bestaetigt_12_auf_7_dann_null_beim_datei_nachladen(self):
        self.einrichten()
        aid = self.order(VARIABEL)
        self.c._schritt()
        task = self.zeile(aid)['task_id']
        self.netz.antworten[task] = ('generating', cloud._credits(12), None, None)
        self.zeit += 5
        self.c._schritt()
        self.assertEqual(self.buchung(aid), ('reserviert', 25, 12))
        self.netz.download_fehler.add(URL)
        self.laden(aid, credits=7)
        self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
        self.assertEqual(self.buchung(aid), ('berechnet', 7, 7))
        self.netz.antworten[task] = ('success', None, None, URL + '-neu')
        self.ok('datei_laden', id=aid)
        self.c._schritt()
        self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
        self.assertEqual(self.buchung(aid), ('berechnet', 7, 7))
        self.assertEqual(self.zeile(aid)['quelle'], 'kie.ai')
        self.assertEqual(len(self.netz.bestellungen), 1)

    def test_absturzpunkte_und_wiederanlauf(self):
        self.einrichten()
        for stelle in ('vor_senden', 'nach_senden', 'nach_annahme', 'nach_task_id'):
            with self.subTest(stelle=stelle):
                vorher = len(self.netz.bestellungen)
                aid = self.order()
                if stelle == 'vor_senden':
                    with mock.patch.object(self.c, '_versandbeginn', side_effect=StromAus):
                        with self.assertRaises(StromAus):
                            self.c._schritt()
                elif stelle == 'nach_senden':
                    with mock.patch.object(self.netz, 'bestellen', side_effect=StromAus):
                        with self.assertRaises(StromAus):
                            self.c._schritt()
                elif stelle == 'nach_annahme':
                    with mock.patch.object(self.c, '_sendeantwort', side_effect=StromAus):
                        with self.assertRaises(StromAus):
                            self.c._schritt()
                else:
                    self.c._schritt()
                self.neu_starten()
                zustand = self.zeile(aid)['zustand']
                if stelle in ('vor_senden', 'nach_task_id'):
                    self.assertEqual(zustand, 'wartet' if stelle == 'vor_senden' else 'laeuft')
                    if zustand == 'wartet':
                        self.c._schritt()
                    self.laden(aid)
                    self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
                else:
                    self.assertEqual(zustand, 'unklar')
                    self.assertFalse(self.c._schritt())
                self.assertEqual(len(self.netz.bestellungen) - vorher, int(stelle != 'nach_senden'))

    def test_netzfehler_kein_retry_und_belegte_ablehnung(self):
        self.einrichten()
        for fehler in (TimeoutError(), RemoteDisconnected(), urllib.error.URLError('getrennt'),
                       urllib.error.HTTPError(URL, 503, 'unbekannt', {}, None)):
            self.netz.annahme = mock.Mock(side_effect=fehler)
            aid = self.order()
            self.c._schritt()
            self.zeit += 60
            self.neu_starten()
            self.assertFalse(self.c._schritt())
            self.assertEqual(self.buchung(aid), ('reserviert', 18, None))
            self.assertEqual(self.zeile(aid)['zustand'], 'unklar')
            self.netz.annahme.assert_called_once()
        for code in (401, 402, 422, 429):
            self.netz.annahme = lambda task: (code, None)
            aid = self.order()
            self.c._schritt()
            if code == 429:
                self.assertEqual(self.zeile(aid)['zustand'], 'wartet')
                self.assertFalse(self.c._schritt())
                self.zeit += 31
                self.netz.annahme = None
                self.c._schritt()
                self.assertEqual(self.zeile(aid)['zustand'], 'laeuft')
            else:
                self.assertEqual(self.zeile(aid)['zustand'], 'fehler')
                self.assertEqual(self.buchung(aid), ('frei', 0, None))

    def test_create_task_lehnt_nur_eindeutiges_http_4xx_ab(self):
        self.einrichten()
        nachbau = self.c.netz
        for status, code, zustand, buchung in ((422, 422, 'fehler', ('frei', 0, None)),
                                              (200, 422, 'unklar', ('reserviert', 18, None)),
                                              (200, 429, 'unklar', ('reserviert', 18, None))):
            with self.subTest(http=status, code=code):
                self.c.netz = nachbau
                aid = self.order()
                kie = cloud.Kie(self.cfg)
                self.c.netz = kie
                inhalt = BytesIO(json.dumps({'code': code, 'data': None, 'msg': 'Test'}).encode())
                inhalt.status = status
                transport = (mock.Mock(return_value=inhalt) if status == 200 else mock.Mock(
                    side_effect=urllib.error.HTTPError(URL, status, 'Test', {}, inhalt)))
                with mock.patch.object(kie.opener, 'open', transport):
                    self.assertTrue(self.c._schritt())
                    self.zeit += 31
                    self.assertFalse(self.c._schritt())
                    transport.assert_called_once()
                self.assertEqual(self.zeile(aid)['zustand'], zustand)
                self.assertEqual(self.buchung(aid), buchung)

    def test_create_task_http_429_ohne_data_bleibt_unklar_ohne_zweitversand(self):
        self.einrichten()
        aid = self.order()
        kie = cloud.Kie(self.cfg)
        self.c.netz = kie
        inhalt = BytesIO(b'{"code":429,"msg":"rate limit"}')
        fehler = urllib.error.HTTPError(URL, 429, 'Test', {}, inhalt)
        with mock.patch.object(kie.opener, 'open', side_effect=fehler) as anfrage:
            self.assertTrue(self.c._schritt())
            self.zeit += 31
            self.assertFalse(self.c._schritt())
        anfrage.assert_called_once()
        self.assertEqual(self.zeile(aid)['zustand'], 'unklar')
        self.assertEqual(self.buchung(aid), ('reserviert', 18, None))

    def test_stornierung_vor_und_warten_beenden_nach_versandbeginn(self):
        self.einrichten()
        for zustand in ('wartet', 'hochladen', 'angehalten'):
            aid = self.order()
            with self.c._db(True) as db:
                db.execute('UPDATE auftraege SET zustand=? WHERE id=?', (zustand, aid))
            self.ok('stornieren', id=aid)
            self.assertEqual(self.buchung(aid), ('frei', 0, None))
        aid = self.order()
        self.c._versandbeginn(aid, 'wartet')
        self.ok('warten_beenden', id=aid)
        self.c._sendeantwort(aid, 'abgebrochen-aber-angenommen')
        self.assertEqual(self.zeile(aid)['zustand'], 'offen')
        self.assertEqual(self.buchung(aid), ('reserviert', 18, None))

    def test_offener_auftrag_bleibt_nach_151_abschluessen_abrufbar(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.ok('warten_beenden', id=aid)
        self.ok('einstellungen', grenze_monat=5000)
        for _ in range(151):
            self.ok('stornieren', id=self.order(prompt='Neuer Auftrag'))
        self.assertIn(aid, {a['id'] for a in self.c.stand()['auftraege']})
        self.assertEqual(self.c.api(aid=aid)[1]['zustand'], 'offen')

    def test_nachladen_ergebnisadressen_und_zweites_bild_getrennter_auftraege(self):
        self.einrichten()
        a = self.angebot(anzahl=2)
        eins, zwei = self.ok('bestellen', angebot_id=a['id'])['auftraege']
        self.c._schritt()
        self.c._schritt()
        self.netz.download_fehler.add(URL + '-alt')
        for aid, url in ((eins, URL), (zwei, URL + '-alt')):
            task = self.zeile(aid)['task_id']
            self.netz.antworten[task] = ('success', cloud._credits(18), None, url)
        self.zeit += 10
        self.c._schritt()
        self.c._schritt()
        self.assertEqual(self.zeile(eins)['zustand'], 'fertig')
        self.assertEqual(self.zeile(zwei)['zustand'], 'abholen')
        self.neu_starten()
        task = self.zeile(zwei)['task_id']
        self.netz.antworten[task] = ('success', None, None, URL + '-neu')
        self.ok('datei_laden', id=zwei)
        self.c._schritt()
        self.assertEqual(self.netz.downloads, [URL, URL + '-alt', URL + '-neu'])
        self.assertEqual(len(self.netz.bestellungen), 2)
        self.assertEqual(self.zeile(zwei)['zustand'], 'fertig')

    def test_vorlagen_realpfad_angebot_sha_groesse_und_alle_vor_upload_pruefen(self):
        self.einrichten()
        geheim = rb'C:\Geheim\projekt'
        vorher = [(b'tEXt', b'Prompt\0' + geheim), (b'iTXt', b'Workflow\0\0\0\0\0' + geheim),
                  (b'zTXt', b'Workflow\0\0' + zlib.compress(geheim)), (b'eXIf', geheim)]
        pixel = [b'\x11\x12\x13', b'\x21\x22\x23']
        for name, rgb in zip(('a.png', 'b.png'), pixel):
            (self.wurzel / name).write_bytes(png(vorher=vorher, strom=b'\0' + rgb))
        vs = [dict(art='bibliothek', pfad=f'{name}.png') for name in ('a', 'b')]
        a = self.angebot(VARIABEL, art='bearbeiten', vorlagen=vs)
        original = (self.wurzel / 'b.png').read_bytes()
        self.assertEqual([v['name'] for v in a['vorlagen']], ['a.png', 'b.png'])
        aid = self.ok('bestellen', angebot_id=a['id'])['auftraege'][0]
        d = json.loads(self.zeile(aid)['daten'])
        self.assertEqual(d['vorlagen'][1]['sha256'], hashlib.sha256(original).hexdigest())
        self.assertEqual(d['vorlagen'][1]['groesse'], len(original))
        # Gleiche Größe und gültiges PNG, nur das Pixel hat sich geändert.
        geaendert = png(vorher=vorher, strom=b'\0\x31\x32\x33')
        self.assertEqual(len(geaendert), len(original))
        (self.wurzel / 'b.png').write_bytes(geaendert)
        abschliessen = self.c._versand_ohne_bestellung

        def einmal_besetzt(*args):
            if storno.call_count == 1:
                raise sqlite3.OperationalError('database is locked')
            abschliessen(*args)

        with mock.patch.object(self.c, '_versand_ohne_bestellung', side_effect=einmal_besetzt) as storno, \
                mock.patch.object(cloud.time, 'sleep') as warten:
            self.assertTrue(self.c._schritt())
            warten.assert_called_once_with(1)
            self.assertEqual(storno.call_args_list, [mock.call(aid, 'hochladen', 'storniert', 'vorlage')] * 2)
        self.assertFalse(self.netz.uploads)
        self.assertFalse(self.netz.bestellungen)
        self.assertEqual(self.zeile(aid)['zustand'], 'storniert')
        self.assertEqual(self.buchung(aid), ('frei', 0, None))
        (self.wurzel / 'b.png').write_bytes(original)
        aid = self.order(VARIABEL, art='bearbeiten', vorlagen=vs)
        hochladen = self.netz.hochladen

        def datei_veraendern(png_daten, pos):
            (self.wurzel / 'b.png').write_bytes(b'Veraendert')
            return hochladen(png_daten, pos)

        with mock.patch.object(self.netz, 'hochladen', side_effect=datei_veraendern):
            self.c._schritt()
        self.assertEqual(self.zeile(aid)['zustand'], 'laeuft')
        self.assertEqual(len(self.netz.uploads), 2)
        for ergebnis, rgb in zip(self.netz.uploads, pixel):
            self.assertEqual(ergebnis, png(strom=b'\0' + rgb))
            teile = dict(bloecke(ergebnis))
            self.assertEqual(list(teile), [b'IHDR', b'IDAT', b'IEND'])
            self.assertEqual(zlib.decompress(teile[b'IDAT']), b'\0' + rgb)
            for marker in (geheim, b'Prompt', b'Workflow'):
                self.assertNotIn(marker, ergebnis)
        self.assertEqual(self.netz.bestellungen[-1][2]['input_urls'], ['https://upload.example/1', 'https://upload.example/2'])

    def test_s3b_unzulaessige_quellen_und_pngs_werden_vor_angebot_abgelehnt(self):
        self.einrichten()
        extern = self.root / 'Extern.png'
        extern.write_bytes(png())
        (self.wurzel / 'Vorlage.png').write_bytes(png())
        vs = [dict(art='bibliothek', pfad='Vorlage.png')]
        for roh in ([], vs * 9, [dict(art='datei', pfad=vs[0]['pfad'])],
                    *([dict(art='bibliothek', pfad=p)] for p in (str(extern), '../Extern.png', '..\\Extern.png'))):
            with self.subTest(vorlagen=roh):
                self.nein('vorlage', 'angebot', modell_id=FEST, art='bearbeiten',
                          format='quadrat', prompt='Test', vorlagen=roh)
        self.nein('vorlage', 'angebot', modell_id=FEST, art='bild', format='quadrat', prompt='Test', vorlagen=vs)
        self.assertEqual(self.angebot(art='bearbeiten', vorlagen=vs * 8)['anzahl'], 1)

        objekte = {'Vorlage.jpg': png(), 'Vorlage.webp': png(), 'Breite.png': png(breite=4097),
                   'Hoehe.png': png(hoehe=4097), 'Kanal.png': png(tiefe=16), 'Palette.png': png(farbtyp=3),
                   'Zeilensprung.png': png(interlace=1), 'Filter.png': png(strom=b'\x05\x01\x02\x03'),
                   'Zusatzstrom.png': png(gepackt=zlib.compress(b'\0\x01\x02\x03') + b'extra')}
        for name, daten in objekte.items():
            with self.subTest(datei=name):
                (self.wurzel / name).write_bytes(daten)
                self.nein('vorlage', 'angebot', modell_id=FEST, art='bearbeiten', format='quadrat',
                          prompt='Test', vorlagen=[dict(art='bibliothek', pfad=name)])
        self.assertFalse(self.netz.uploads)
        self.assertFalse(self.netz.bestellungen)

    def test_s3b_grenzen_je_vorlage_und_fuer_den_gesamten_satz(self):
        self.einrichten()
        gross = self.wurzel / 'Gross.png'
        with gross.open('wb') as f:
            f.truncate(30 * cloud.MB + 1)
        angaben = dict(modell_id=FEST, art='bearbeiten', format='quadrat', prompt='Test')
        self.nein('vorlage', 'angebot', **angaben, vorlagen=[dict(art='bibliothek', pfad=gross.name)])
        daten = png(vorher=[(b'tEXt', b'Prompt\0' + b'A' * (26 * cloud.MB))])
        vs = []
        for n in range(4):
            pfad = self.wurzel / f'{n + 1}.png'
            pfad.write_bytes(daten)
            vs.append(dict(art='bibliothek', pfad=pfad.name))
        self.assertEqual(len(self.ok('angebot', **angaben, vorlagen=vs[:3])['vorlagen']), 3)
        self.nein('vorlage', 'angebot', **angaben, vorlagen=vs)
        self.assertFalse(self.netz.uploads)

    def test_s3b_interne_und_verschachtelte_pngs_sind_keine_bibliotheksvorlagen(self):
        self.einrichten()
        (self.wurzel / 'Sichtbar.png').write_bytes(png())
        for rel in ('_gesicht/intern.png', '_versuche/test.png', '.versteckt/test.png',
                    '.versteckt.png', '_intern.png', 'Praxis/Unterordner/tief.png'):
            with self.subTest(rel=rel):
                pfad = self.wurzel / rel
                pfad.parent.mkdir(parents=True, exist_ok=True)
                pfad.write_bytes(png())
                angaben = dict(modell_id=FEST, art='bearbeiten', format='quadrat', prompt='Test')
                alt = self.ok('angebot', **angaben, vorlagen=[dict(art='bibliothek', pfad='Sichtbar.png')])
                aid, = self.ok('bestellen', angebot_id=alt['id'])['auftraege']
                # Entspricht einem älteren Angebot, das den nicht sichtbaren Bibliothekspfad noch akzeptiert hat.
                snapshot = json.loads(self.zeile(aid)['daten'])
                snapshot['vorlagen'][0].update(rel=rel, pfad=str(pfad), name=pfad.name)
                with self.c._db(True) as db:
                    db.execute('UPDATE angebote SET daten=? WHERE id=?', (json.dumps(snapshot), alt['id']))
                with mock.patch.object(cloud._CloudDatei, 'lesen', autospec=True) as lesen:
                    self.nein('vorlage', 'angebot', **angaben, vorlagen=[dict(art='bibliothek', pfad=rel)])
                    self.assertTrue(self.c._schritt())
                    lesen.assert_not_called()
                self.assertEqual((self.zeile(aid)['zustand'], self.zeile(aid)['meldung']), ('storniert', 'vorlage'))
                self.assertEqual(self.buchung(aid), ('frei', 0, None))
        self.assertFalse(self.netz.uploads)
        self.assertFalse(self.netz.bestellungen)

    def test_s3b_kanonisches_projekt_wird_auch_ueber_sichtbare_junction_geprueft(self):
        import _winapi

        self.einrichten()
        for nr, rel in enumerate(('_gesicht', '.versteckt', 'Praxis/Unterordner')):
            with self.subTest(rel=rel):
                ziel = self.wurzel / rel
                ziel.mkdir(parents=True)
                projekt = self.wurzel / f'Auswahl{nr}'
                projekt.mkdir()
                for ordner in (projekt, ziel):
                    (ordner / 'Bild.png').write_bytes(png())
                vs = [dict(art='bibliothek', pfad=f'{projekt.name}/Bild.png')]
                aid = self.order(art='bearbeiten', vorlagen=vs)
                projekt.rename(self.wurzel / f'Alt{nr}')
                _winapi.CreateJunction(str(ziel), str(projekt))
                self.addCleanup(projekt.rmdir)
                with mock.patch.object(cloud._CloudDatei, 'lesen', autospec=True) as lesen:
                    self.nein('vorlage', 'angebot', modell_id=FEST, art='bearbeiten', format='quadrat',
                              prompt='Test', vorlagen=vs)
                    self.assertTrue(self.c._schritt())
                    lesen.assert_not_called()
                self.assertEqual((self.zeile(aid)['zustand'], self.zeile(aid)['meldung']), ('storniert', 'vorlage'))
                self.assertEqual(self.buchung(aid), ('frei', 0, None))
        self.assertFalse(self.netz.uploads)
        self.assertFalse(self.netz.bestellungen)

    def test_s3b_gesichtsablage_schliesst_auch_ihr_sichtbares_junction_ziel_aus(self):
        import _winapi

        self.einrichten()
        praxis = self.wurzel / 'Praxis'
        praxis.mkdir()
        (praxis / 'Privat.png').write_bytes(png())
        intern = self.wurzel / '_gesicht'
        _winapi.CreateJunction(str(praxis), str(intern))
        self.addCleanup(intern.rmdir)
        self.nein('vorlage', 'angebot', modell_id=FEST, art='bearbeiten', format='quadrat', prompt='Test',
                  vorlagen=[dict(art='bibliothek', pfad='Praxis/Privat.png')])
        self.assertFalse(self.netz.uploads)

    def test_s3b_angebot_und_begleitdatei_speichern_ntfs_schreibweise(self):
        self.einrichten()
        praxis = self.wurzel / 'Praxis'
        praxis.mkdir()
        (praxis / 'Team.png').write_bytes(png())
        a = self.angebot(art='bearbeiten', vorlagen=[dict(art='bibliothek', pfad='praxis\\TEAM.PNG')])
        self.assertEqual(a['vorlagen'], [{'name': 'Team.png', 'ordner': 'Praxis', 'groesse': len(png())}])
        aid, = self.ok('bestellen', angebot_id=a['id'])['auftraege']
        d = json.loads(self.zeile(aid)['daten'])['vorlagen'][0]
        self.assertEqual((d['rel'], d['name']), ('Praxis/Team.png', 'Team.png'))
        self.assertTrue(self.c._schritt())
        self.laden(aid)
        begleit = self.wurzel / f'Bearbeitet-c_{aid}_1.png.json'
        info = json.loads(begleit.read_text(encoding='utf-8'))
        self.assertEqual(info['vorlagen'], [dict(art='bibliothek', pfad='Praxis/Team.png', rolle='vorlage')])
        self.assertEqual(info['cloud']['hochgeladen'], [dict(pfad='Praxis/Team.png', name='Team.png', sha256=d['sha256'])])

    def test_s3b_dateisymlink_im_projekt_wird_auch_nach_angebot_abgelehnt(self):
        self.einrichten()
        projekt = self.wurzel / 'Projekt'
        projekt.mkdir()
        pfad = projekt / 'Bild.png'
        extern = self.root / pfad.name
        extern.write_bytes(png())
        pfad.write_bytes(png())
        angaben = dict(modell_id=FEST, art='bearbeiten', format='quadrat', prompt='Test',
                       vorlagen=[dict(art='bibliothek', pfad='Projekt/Bild.png')])
        a = self.ok('angebot', **angaben)
        pfad.unlink()
        try:
            pfad.symlink_to(extern)
        except OSError as ex:
            if getattr(ex, 'winerror', None) == 1314:
                self.skipTest('Windows-Prozess darf keine Dateisymlinks anlegen')
            raise
        with mock.patch.object(cloud._CloudDatei, 'lesen', autospec=True) as lesen:
            self.nein('pfad', 'angebot', **angaben)
            aid, = self.ok('bestellen', angebot_id=a['id'])['auftraege']
            self.assertTrue(self.c._schritt())
            lesen.assert_not_called()
        self.assertEqual((self.zeile(aid)['zustand'], self.buchung(aid)), ('storniert', ('frei', 0, None)))
        self.assertFalse(self.netz.uploads)

    def test_s3b_handle_verweigert_ausgetauschtes_projekt_vor_dem_lesen(self):
        import _winapi

        self.einrichten()
        projekt = self.wurzel / 'Projekt'
        extern = self.root / 'Extern'
        for ordner in (projekt, extern):
            ordner.mkdir()
            (ordner / 'Bild.png').write_bytes(png())
        vs = [dict(art='bibliothek', pfad='Projekt/Bild.png')]
        aid = self.order(art='bearbeiten', vorlagen=vs)
        dateityp = cloud._CloudDatei

        def vor_dem_oeffnen(*args, **kw):
            projekt.rename(self.wurzel / 'Verschoben')
            _winapi.CreateJunction(str(extern), str(projekt))
            self.addCleanup(projekt.rmdir)
            return dateityp(*args, **kw)

        with mock.patch.object(cloud, '_CloudDatei', side_effect=vor_dem_oeffnen) as oeffnen, \
                mock.patch.object(dateityp, 'lesen', autospec=True) as lesen:
            self.assertTrue(self.c._schritt())
            oeffnen.assert_called_once()
            lesen.assert_not_called()
        self.assertEqual((self.zeile(aid)['zustand'], self.buchung(aid)), ('storniert', ('frei', 0, None)))
        self.assertFalse(self.netz.uploads)
        self.assertFalse(self.netz.bestellungen)

    def test_s3b_handle_verweigert_reparse_attribut_vor_dem_lesen(self):
        self.einrichten()
        (self.wurzel / 'Bild.png').write_bytes(png())
        dateiinfo = cloud._KERNEL.GetFileInformationByHandle

        def reparse_attribut(handle, puffer):
            ok = dateiinfo(handle, puffer)
            ctypes.cast(puffer, ctypes.POINTER(cloud._DateiInformation)).contents.attribute |= 0x400
            return ok

        with mock.patch.object(cloud._KERNEL, 'GetFileInformationByHandle', side_effect=reparse_attribut), \
                mock.patch.object(cloud._KERNEL, 'CreateFileW', wraps=cloud._KERNEL.CreateFileW) as oeffnen, \
                mock.patch.object(cloud._CloudDatei, 'lesen', autospec=True) as lesen:
            self.nein('pfad', 'angebot', modell_id=FEST, art='bearbeiten', format='quadrat', prompt='Test',
                      vorlagen=[dict(art='bibliothek', pfad='Bild.png')])
            oeffnen.assert_called_once()
            self.assertTrue(oeffnen.call_args.args[5] & 0x00200000)
            lesen.assert_not_called()
        self.assertFalse(self.netz.uploads)

    def test_s3b_unklarer_vorgaenger_vergleicht_vorlagensatz_in_reihenfolge(self):
        self.einrichten()
        for name, rgb in [('a.png', 1), ('b.png', 2), ('kopie.png', 1)]:
            (self.wurzel / name).write_bytes(png(strom=bytes((0, rgb, rgb, rgb))))
        vs = [dict(art='bibliothek', pfad=n) for n in ('a.png', 'b.png', 'kopie.png')]
        aid = self.order(art='bearbeiten', vorlagen=vs[:2])
        self.netz.annahme = mock.Mock(side_effect=TimeoutError)
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.zeile(aid)['zustand'], 'unklar')
        for satz, erwartet in [(vs[:2], True), ([vs[2], vs[1]], True),
                                (vs[:2][::-1], False), ([vs[0], vs[2]], False)]:
            with self.subTest(vorlagen=satz):
                self.assertIs(self.angebot(art='bearbeiten', vorlagen=satz)['unklarer_vorgaenger'], erwartet)

    def test_s3b_bestellung_prueft_gesamtgrenzen_und_bucht_atomar(self):
        self.einrichten()
        angebot = self.angebot(VARIABEL, anzahl=2)
        self.assertEqual((angebot['schaetzung_betrag'], angebot['reservier_betrag']), (24, 50))
        self.ok('einstellungen', grenze_auftrag=49)
        self.nein('grenze_auftrag', 'bestellen', angebot_id=angebot['id'])
        self.ok('einstellungen', grenze_auftrag=50, grenze_monat=49)
        self.nein('grenze_monat', 'bestellen', angebot_id=angebot['id'])
        self.ok('einstellungen', grenze_monat=50)
        with self.c._db(True) as db:
            db.execute("""CREATE TRIGGER zweite_buchung_abbrechen BEFORE INSERT ON buchungen
                WHEN (SELECT position FROM auftraege WHERE id=NEW.auftrag_id) = 2
                BEGIN SELECT RAISE(ABORT, 'Testabbruch'); END""")
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.bestellen(angebot['id'])
        with self.c._db(True) as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM auftraege').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM buchungen').fetchone()[0], 0)
            db.execute('DROP TRIGGER zweite_buchung_abbrechen')
        self.assertFalse(self.netz.bestellungen)
        ids = self.ok('bestellen', angebot_id=angebot['id'])['auftraege']
        self.assertEqual([self.buchung(aid) for aid in ids], [('reserviert', 25, None)] * 2)
        self.assertEqual(len(ids), 2)

    def test_s3b_mehrere_bearbeitungen_einzeln_gebucht_und_veroeffentlicht(self):
        self.einrichten()
        projekt = self.wurzel / 'Projekt'
        projekt.mkdir()
        vorlage = projekt / 'Bild.png'
        vorlage.write_bytes(png())
        vs = [dict(art='bibliothek', pfad='Projekt\\Bild.png')]
        for anzahl in (2, 3, 4):
            with self.subTest(anzahl=anzahl):
                a = self.angebot(art='bearbeiten', projekt=projekt.name, vorlagen=vs, anzahl=anzahl)
                self.assertEqual((a['anzahl'], a['reservier_betrag']), (anzahl, 18 * anzahl))
                self.assertEqual(a['vorlagen'], [dict(name=vorlage.name, ordner=projekt.name, groesse=len(png()))])
                ids = self.ok('bestellen', angebot_id=a['id'])['auftraege']
                self.assertEqual(len(set(ids)), anzahl)
                self.assertEqual(self.ok('bestellen', angebot_id=a['id'])['auftraege'], ids)
                self.assertEqual([self.zeile(aid)['position'] for aid in ids], list(range(1, anzahl + 1)))
                self.assertEqual([self.buchung(aid) for aid in ids], [('reserviert', 18, None)] * anzahl)
                bisher = len(self.netz.bestellungen)
                for _ in ids:
                    self.assertTrue(self.c._schritt())
                    task = self.netz.bestellungen[-1][0]
                    aid, = [aid for aid in ids if self.zeile(aid)['task_id'] == task]
                    self.laden(aid)
                    self.assertEqual(self.buchung(aid), ('berechnet', 18, 18))
                    pfad = projekt / f'Bearbeitet-c_{aid}_1.png'
                    self.assertEqual(pfad.read_bytes(), png())
                    self.assertEqual(self.journal(aid)['zustand'], 'veroeffentlicht')
                    begleit = pfad.with_name(pfad.name + '.json').read_text(encoding='utf-8')
                    meta = json.loads(begleit)
                    self.assertEqual(meta['vorlagen'], [dict(art='bibliothek', pfad='Projekt/Bild.png', rolle='vorlage')])
                    self.assertEqual(meta['cloud']['hochgeladen'], [
                        dict(pfad='Projekt/Bild.png', name=vorlage.name, sha256=hashlib.sha256(png()).hexdigest())])
                    self.assertEqual(self.c.info(str(pfad)), meta)
                    for marker in (TESTWERT, str(self.root).replace('\\', '\\\\'), 'https://'):
                        self.assertNotIn(marker, begleit)
                self.assertEqual(len(self.netz.bestellungen) - bisher, anzahl)
                self.assertEqual(len(self.netz.uploads), len(self.netz.bestellungen))

    def video_vorlagen(self):
        for datei in ('Start.png', 'Ende.PNG'):
            (self.wurzel / datei).write_bytes(png())
        return [dict(art='bibliothek', pfad='Start.png', rolle='start'),
                dict(art='bibliothek', pfad='Ende.PNG', rolle='ende')]

    def test_s4_kling_keyframes_preis_buchung_und_abfragefrist(self):
        self.einrichten()
        vorlagen = self.video_vorlagen()
        angaben = dict(modell_id=KLING, art='video_bild', format='hoch', prompt='"Guten Tag"')
        self.nein('modell', 'angebot', **dict(angaben, art='video_text'))
        self.nein('eingabe', 'angebot', **dict(angaben, anzahl=2))
        zu_teuer = self.ok('angebot', **angaben, vorlagen=vorlagen[:1])
        self.nein('grenze_auftrag', 'bestellen', angebot_id=zu_teuer['id'])
        self.assertFalse(self.c._schritt())
        self.assertEqual((self.netz.bestellungen, self.netz.uploads, self.netz.guthaben_abfragen), ([], [], 0))
        self.ok('einstellungen', grenze_auftrag=400)
        for n, (stufe, sekunden, preis, beleg) in enumerate((
                ('1080p_5s', 5, 212.5, '6b844899b9b0e1b242eabdf858086967'),
                ('1080p_3s', 3, 127.5, '6d6bbba79fd6c370168a91c3c8efd028')), 1):
            with self.subTest(stufe=stufe):
                a = self.ok('angebot', **angaben, stufe=stufe, vorlagen=vorlagen[:n])
                self.assertEqual((a['art'], a['anzahl'], a['preis_art'], a['reservier_betrag'],
                                  a['schaetzung_betrag'], a['hinweis_annahme']), ('video_bild', 1, 'fest', preis, preis, True))
                self.assertEqual(self.c.modelle[KLING]['stufen'][stufe]['geprueft']['task_id'], beleg)
                aid, = self.ok('bestellen', angebot_id=a['id'])['auftraege']
                self.assertEqual(self.buchung(aid), ('reserviert', preis, None))
                self.assertTrue(self.c._schritt())
                zeile = self.zeile(aid)
                self.assertEqual((zeile['zustand'], zeile['frist'], zeile['naechste']),
                                 ('laeuft', self.zeit + 2400, self.zeit + 10))
                daten = json.loads(zeile['daten'])
                self.assertEqual((daten['revision'], daten['buchung_ab'], daten['frist_sekunden']), (1, 'annahme', 2400))
                self.assertEqual(self.buchung(aid)[:2], ('berechnet', preis))
                erwartet = dict(prompt='"Guten Tag"', aspect_ratio='9:16', resolution='1080p',
                                duration=sekunden, first_frame_url='https://upload.example/1')
                if n == 2:
                    erwartet['last_frame_url'] = 'https://upload.example/2'
                self.assertEqual(self.netz.bestellungen[-1], (zeile['task_id'], 'kling-4.0/keyframe-to-video', erwartet))
                self.zeit += 9
                self.assertFalse(self.c._schritt())
                self.netz.video_daten = echtes_mp4(breite=1080, hoehe=1920, bilder=sekunden * 24 + 1)
                self.laden(aid, credits=preis)
                self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
                self.assertEqual(self.netz.abfragen[-1], zeile['task_id'])
                pfad = Path(self.journal(aid)['pfad'])
                meta = json.loads(Path(str(pfad) + '.json').read_text(encoding='utf-8'))
                self.assertEqual(meta['vorlagen'], vorlagen[:n])
                self.assertEqual(meta['hat_ton'], True)
                self.assertEqual((meta['laenge_bilder'], meta['dauer_s']), (sekunden * 24 + 1, sekunden + .042))

    def test_s4_seedance_text_und_adaptive_keyframes_buchen_bei_abschluss(self):
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400)
        vorlagen = self.video_vorlagen()
        modell = next(m for m in self.c.einstellungen()['cloud_modelle'] if m['id'] == SEEDANCE)
        self.assertEqual((modell['arten'], modell['format_mit_startbild'], modell['anzahl_max'], modell['max_vorlagen']),
                         (['video_text', 'video_bild'], 'adaptive', 1, 2))
        self.assertEqual(self.c.modelle[SEEDANCE]['stufen']['720p_5s_ton']['geprueft']['task_id'],
                         'aef75e26a2b6fde3ebf3f71b382589aa')
        for n in range(3):
            art = 'video_bild' if n else 'video_text'
            with self.subTest(art=art, vorlagen=n):
                a = self.angebot(SEEDANCE, art=art, format='breit', vorlagen=vorlagen[:n])
                self.assertEqual((a['reservier_betrag'], a['hinweis_annahme'], a['art']), (315, False, art))
                aid, = self.ok('bestellen', angebot_id=a['id'])['auftraege']
                self.assertTrue(self.c._schritt())
                zeile = self.zeile(aid)
                daten = json.loads(zeile['daten'])
                self.assertEqual((daten['revision'], daten['buchung_ab'], daten['frist_sekunden']), (1, 'abschluss', 2400))
                erwartet = dict(prompt='Ein Blatt im Licht', aspect_ratio='adaptive' if n else '16:9',
                                resolution='720p', duration=5, generate_audio=True)
                erwartet.update({feld: f'https://upload.example/{pos}' for pos, feld
                                 in enumerate(('first_frame_url', 'last_frame_url')[:n], 1)})
                self.assertEqual(self.netz.bestellungen[-1], (zeile['task_id'], 'bytedance/seedance-2-5', erwartet))
                self.assertEqual(zeile['zustand'], 'laeuft')
                self.assertEqual(self.buchung(aid), ('reserviert', 315, None))
                self.zeit += 10
                self.assertTrue(self.c._schritt())
                self.assertEqual(self.zeile(aid)['naechste'], self.zeit + 10)
                self.assertEqual(self.buchung(aid), ('reserviert', 315, None))
                self.zeit = zeile['frist']
                self.assertTrue(self.c._schritt())
                self.assertEqual(self.zeile(aid)['zustand'], 'offen')
                self.assertEqual(self.buchung(aid), ('reserviert', 315, None))
                self.ok('stand_abfragen', id=aid)
                self.laden(aid, credits=315)
                self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
                self.assertEqual(self.buchung(aid), ('berechnet', 315, 315))

    def test_s4_keyframe_rollen_und_ersatz_angebot(self):
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400)
        start, ende = self.video_vorlagen()
        angaben = dict(modell_id=KLING, art='video_bild', format='breit', prompt='Test')
        for vorlagen in ([], [ende], [ende, start], [start, start], [ende, ende],
                         [dict(start, rolle='vorlage')], [start, dict(ende, rolle='original')], [start, ende, ende]):
            with self.subTest(vorlagen=vorlagen):
                self.nein('vorlage', 'angebot', **angaben, vorlagen=vorlagen)
        self.nein('vorlage', 'angebot', **dict(angaben, modell_id=SEEDANCE, art='video_text'), vorlagen=[start])
        self.nein('vorlage', 'angebot', **dict(angaben, modell_id=FEST, art='bild', format='quadrat'), vorlagen=[start])
        a = self.ok('angebot', **angaben, vorlagen=[dict(art=v['art'], pfad=v['pfad']) for v in (start, ende)])
        alt, = self.ok('bestellen', angebot_id=a['id'])['auftraege']
        with self.c._db(True) as db:
            db.execute("UPDATE auftraege SET zustand='angehalten' WHERE id=?", (alt,))
        ersatz = self.ok('ersatz_angebot', id=alt)
        self.assertEqual(ersatz['art'], 'video_bild')
        neu, = self.ok('bestellen', angebot_id=ersatz['id'])['auftraege']
        self.assertEqual([v['rolle'] for v in json.loads(self.zeile(neu)['daten'])['vorlagen']], ['start', 'ende'])
        with (self.wurzel / 'Start.png').open('wb') as f:
            f.truncate(CFG['vorlage_max_mb'] * cloud.MB + 1)
        self.nein('vorlage', 'angebot', **angaben, vorlagen=[start])

    def test_s4_ungueltiger_video_download_wird_nicht_geplant(self):
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400, grenze_monat=6000)
        grenze = dict(bild=CFG['ergebnis_max_mb']['bild'], video=2)
        faelle = {
            'ftyp': struct.pack('>I4s4s', 16, b'ftyp', b'isom'),
            'Größe': mp4(ton=False, nutzdaten=bytes(2 * cloud.MB)),
            **{s: mp4(bilder=24, ton=False, schaden=s) for s in
               ('ohne_stsz', 'ohne_stco', 'ohne_mdat', 'vor_mdat', 'ueber_mdat', 'hinter_mdat', 'chunk', 'samplezahl')},
            **{s: mp4(bilder=120, fragmente=(96,), ton=False, schaden=s) for s in ('moof', 'trun', 'fragment_offset')},
        }
        with mock.patch.dict(self.c.cfg, ergebnis_max_mb=grenze):
            for fall, daten in faelle.items():
                with self.subTest(fall=fall), mock.patch.object(self.c, '_planen', wraps=self.c._planen) as planen:
                    aid = self.order(SEEDANCE, art='video_text', format='breit')
                    self.assertTrue(self.c._schritt())
                    self.netz.video_daten = daten
                    self.laden(aid, credits=315)
                    planen.assert_not_called()
                    self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
                    self.assertEqual(self.buchung(aid), ('berechnet', 315, 315))
                    self.assertIsNone(self.journal(aid))
                    self.assertEqual(list(self.wurzel.iterdir()), [])
        self.netz.video_daten = echtes_mp4(mov=True)
        self.ok('datei_laden', id=aid)
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
        self.assertTrue(self.journal(aid)['pfad'].endswith('.mov'))
        self.assertEqual(len(self.netz.bestellungen), len(faelle))

    def test_s4_download_mit_undekodierbarem_mdat_bleibt_abholbereit(self):
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400)
        daten = bytearray(echtes_mp4())
        for typ, start, ende, _ in mp4_topboxen(daten):
            if typ == b'mdat':
                daten[start:ende] = bytes(ende - start)
        info = cloud.video_datei_info(BytesIO(daten))
        self.assertEqual((info['laenge_bilder'], info['dauer_s'], info['hat_ton']), (120, 5.0, True))
        self.netz.video_daten = daten
        aid = self.order(SEEDANCE, art='video_text', format='breit')
        self.assertTrue(self.c._schritt())
        with mock.patch.object(cloud, '_video_dekodieren', wraps=cloud._video_dekodieren) as dekodieren, \
                mock.patch.object(self.c, '_planen', wraps=self.c._planen) as planen:
            self.laden(aid, credits=315)
            dekodieren.assert_called_once()
            planen.assert_not_called()
        self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
        self.assertIsNone(self.journal(aid))
        self.assertFalse(list(self.wurzel.iterdir()))
        self.assertFalse(list(self.daten.glob('.studio-cloud-download-*')))

    def test_s4_fragmentluecken_und_stufenabweichungen_bleiben_abholbereit(self):
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400, grenze_monat=4000)
        daten = echtes_mp4(fragment='leer')
        boxen = mp4_topboxen(daten)
        fragmente = [(b[3], naechste[2]) for b, naechste in zip(boxen, boxen[1:])
                     if b[0] == b'moof' and naechste[0] == b'mdat']
        self.assertGreaterEqual(len(fragmente), 5)
        erstes = daten[:fragmente[0][1]]
        vier = daten[:fragmente[3][1]]
        self.assertAlmostEqual(cloud.video_datei_info(BytesIO(erstes))['dauer_s'], 1, delta=.06)
        self.assertAlmostEqual(cloud.video_datei_info(BytesIO(vier))['dauer_s'], 4, delta=.06)
        start, ende = fragmente[1]
        luecke = daten[:start] + daten[ende:]
        with self.assertRaisesRegex(ValueError, 'Fragmentnummern lückenhaft'):
            cloud.video_datei_info(BytesIO(luecke))
        # Fortlaufende Sequenznummern dürfen die Lücke in der Spurzeit nicht verdecken.
        luecke_umnummeriert = bytearray(luecke)
        boxen = cloud._VideoBoxen(BytesIO(luecke))
        for nr, moof in enumerate((b for b in boxen.kinder() if b[0] == b'moof'), 1):
            mfhd = boxen.kind(moof, b'mfhd')
            struct.pack_into('>I', luecke_umnummeriert, mfhd[1] + 4, nr)
        with self.assertRaisesRegex(ValueError, 'Fragmentlücke in den Zeitstempeln'):
            cloud.video_datei_info(BytesIO(luecke_umnummeriert))
        for name, falsch in (('erstes Fragment', erstes), ('erste vier Fragmente', vier),
                             ('Fragment fehlt', luecke), ('Zeitstempellücke', luecke_umnummeriert),
                             ('Ton fehlt', echtes_mp4(ton=False))):
            with self.subTest(name=name), mock.patch.object(self.c, '_planen', wraps=self.c._planen) as planen:
                aid = self.order(SEEDANCE, art='video_text', format='breit')
                self.assertTrue(self.c._schritt())
                self.netz.video_daten = falsch
                self.laden(aid, credits=315)
                self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
                self.assertIsNone(self.journal(aid))
                planen.assert_not_called()
        self.assertFalse(list(self.wurzel.iterdir()))
        self.assertFalse(list(self.daten.glob('.studio-cloud-download-*')))
        self.netz.video_daten = daten
        self.ok('datei_laden', id=aid)
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.zeile(aid)['zustand'], 'fertig')
        self.assertFalse(list(self.daten.glob('.studio-cloud-download-*')))

    def test_s4_aufloesung_seitenverhaeltnis_stumm_elst_und_speichergrenzen(self):
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400, grenze_monat=8000)
        vorlagen_kling = self.video_vorlagen()[:1]
        # Ausgeblendete Tonspur: echte AAC-Samples im Container, aber per Edit-List komplett stumm (media_time = -1).
        ton_stumm = bytearray(echtes_mp4(breite=1280, hoehe=720, bilder=120, ton=True))
        boxen = cloud._VideoBoxen(BytesIO(ton_stumm))
        moov = boxen.kind(None, b'moov')
        mvhd_zm = boxen.zeitmass(boxen.kind(moov, b'mvhd'))[0]
        gefunden = False
        for trak in (b for b in boxen.kinder(moov) if b[0] == b'trak'):
            hdlr = boxen.kind(trak, b'mdia', b'hdlr')
            if hdlr and boxen.lesen(hdlr, 4, 8) == b'soun':
                elst = boxen.kind(trak, b'edts', b'elst')
                self.assertIsNotNone(elst)
                version = ton_stumm[elst[1]]
                if version == 0:
                    struct.pack_into('>IiI', ton_stumm, elst[1] + 8, 5 * mvhd_zm, -1, 65536)
                else:
                    struct.pack_into('>QqI', ton_stumm, elst[1] + 8, 5 * mvhd_zm, -1, 65536)
                gefunden = True
        self.assertTrue(gefunden)
        info_stumm = cloud.video_datei_info(BytesIO(ton_stumm))
        self.assertFalse(info_stumm['hat_ton'])
        with tempfile.TemporaryDirectory() as tmp:
            stumm_pfad = Path(tmp) / 'Stumm.mp4'
            stumm_pfad.write_bytes(ton_stumm)
            erzwungen = dict(info_stumm, hat_ton=True)
            cloud._video_dekodieren(stumm_pfad, erzwungen)
            self.assertFalse(erzwungen['hat_ton'])
            gross_pfad = Path(tmp) / 'Gross.mp4'
            gross_pfad.write_bytes(echtes_mp4(breite=1920, hoehe=1080, bilder=24))
            info_gross = cloud.video_datei_info(gross_pfad)
            with self.assertRaisesRegex(ValueError, 'dekodieren'):
                cloud._video_dekodieren(gross_pfad, info_gross, max_pixels=1_400_000)
            with self.assertRaises( (OSError, ValueError) ):
                cloud._video_dekodieren(gross_pfad, info_gross, speicher_limit=2 * cloud.MB)

        hoch_png = self.wurzel / 'HochStart.png'
        hoch_png.write_bytes(png(breite=9, hoehe=16, strom=bytes((1 + 3 * 9) * 16)))
        vorlage_hoch = [dict(art='bibliothek', pfad='HochStart.png', rolle='start')]

        faelle = [
            ('64x64 statt 720p', SEEDANCE, 'video_text', 'breit', [], echtes_mp4(breite=64, hoehe=64)),
            ('540p statt 720p', SEEDANCE, 'video_text', 'breit', [], echtes_mp4(breite=960, hoehe=540)),
            ('Quadrat statt 16:9', SEEDANCE, 'video_text', 'breit', [], echtes_mp4(breite=960, hoehe=960)),
            ('Hochformat statt 16:9', SEEDANCE, 'video_text', 'breit', [], echtes_mp4(breite=720, hoehe=1280)),
            ('Adaptive Quer statt Hoch-Startbild', SEEDANCE, 'video_bild', 'breit', vorlage_hoch,
             echtes_mp4(breite=1280, hoehe=720)),
            ('720p statt 1080p', KLING, 'video_bild', 'breit', vorlagen_kling,
             echtes_mp4(breite=1280, hoehe=720)),
            ('810p statt 1080p', KLING, 'video_bild', 'breit', vorlagen_kling,
             echtes_mp4(breite=1440, hoehe=810)),
            ('Ton per Edit-List ausgeblendet', SEEDANCE, 'video_text', 'breit', [], bytes(ton_stumm)),
        ]
        for name, modell, art, fmt, vorlagen, falsch in faelle:
            with self.subTest(name=name), mock.patch.object(self.c, '_planen', wraps=self.c._planen) as planen:
                aid = self.order(modell, art=art, format=fmt, vorlagen=vorlagen)
                self.assertTrue(self.c._schritt())
                self.netz.video_daten = falsch
                self.laden(aid, credits=212.5 if modell == KLING else 315)
                self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
                self.assertIsNone(self.journal(aid))
                planen.assert_not_called()

        # Positivprobe: Adaptive Hochformat-Startbild akzeptiert passendes 722x1274-Video!
        aid_hoch = self.order(SEEDANCE, art='video_bild', format='breit', vorlagen=vorlage_hoch)
        self.assertTrue(self.c._schritt())
        self.netz.video_daten = echtes_mp4(breite=722, hoehe=1274)
        self.laden(aid_hoch, credits=315)
        self.assertEqual(self.zeile(aid_hoch)['zustand'], 'fertig')

    def test_s4_mehrspur_standardauswahl_drehmatrix_und_persistenter_tonstatus(self):
        ffmpeg = shutil.which('ffmpeg')
        if not ffmpeg:
            self.skipTest('Benötigt ffmpeg im PATH')
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400, grenze_monat=6000)
        vorlagen = self.video_vorlagen()[:1]
        with tempfile.TemporaryDirectory() as tmp:
            # 1. Zwei Bildspuren: erste 1280x720 (nicht default), zweite 640x360 (Standardbildspur default) -> abholen!
            zwei_v = Path(tmp) / 'zwei_v.mp4'
            subprocess.run([
                ffmpeg, '-nostdin', '-v', 'error', '-y',
                '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=5',
                '-f', 'lavfi', '-i', 'color=s=640x360:r=24:d=5',
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono:d=5',
                '-map', '0:v', '-map', '1:v', '-map', '2:a',
                '-disposition:v:0', '0', '-disposition:v:1', 'default', '-disposition:a:0', 'default',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac', str(zwei_v),
            ], check=True)
            self.assertEqual((cloud.video_datei_info(zwei_v)['breite'], cloud.video_datei_info(zwei_v)['hoehe']), (640, 360))
            aid_v = self.order(SEEDANCE, art='video_text', format='breit')
            self.assertTrue(self.c._schritt())
            self.netz.video_daten = zwei_v.read_bytes()
            self.laden(aid_v, credits=315)
            self.assertEqual(self.zeile(aid_v)['zustand'], 'abholen')

            # 2. Zwei Tonspuren: erste nur ~40 ms (nicht default), zweite 5 s (Standardtonspur default) -> fertig!
            zwei_a = Path(tmp) / 'zwei_a.mp4'
            subprocess.run([
                ffmpeg, '-nostdin', '-v', 'error', '-y',
                '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=5',
                '-f', 'lavfi', '-i', 'anullsrc=r=1000:cl=mono:d=0.03',
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo:d=5',
                '-map', '0:v', '-map', '1:a', '-map', '2:a',
                '-disposition:v:0', 'default', '-disposition:a:0', '0', '-disposition:a:1', 'default',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac', str(zwei_a),
            ], check=True)
            aid_a = self.order(SEEDANCE, art='video_text', format='breit')
            self.assertTrue(self.c._schritt())
            self.netz.video_daten = zwei_a.read_bytes()
            self.laden(aid_a, credits=315)
            self.assertEqual(self.zeile(aid_a)['zustand'], 'fertig')

            # 3. 90°-Drehmatrix auf 1912x1084 -> orientierte Wiedergabemaße 1084x1912 bestehen Kling 9:16 + hat_ton=False bleibt erhalten!
            src_rot = Path(tmp) / 'src_rot.mp4'
            rot90 = Path(tmp) / 'rot90.mp4'
            subprocess.run([
                ffmpeg, '-nostdin', '-v', 'error', '-y',
                '-f', 'lavfi', '-i', 'color=s=1912x1084:r=24:d=5',
                '-f', 'lavfi', '-i', 'anullsrc=r=1000:cl=mono:d=0.06',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac', str(src_rot),
            ], check=True)
            # Tonspur per Edit-List auf 20 ms kürzen (< 50 PCM-Bytes im Decoder, falls Container > 0 Samples hat)
            subprocess.run([
                ffmpeg, '-nostdin', '-v', 'error', '-y', '-display_rotation', '90', '-i', str(src_rot), '-c', 'copy', str(rot90),
            ], check=True)
            rot_bytes = bytearray(rot90.read_bytes())
            boxen = cloud._VideoBoxen(BytesIO(rot_bytes))
            moov = boxen.kind(None, b'moov')
            mvhd_zm = boxen.zeitmass(boxen.kind(moov, b'mvhd'))[0]
            for trak in (b for b in boxen.kinder(moov) if b[0] == b'trak'):
                hdlr = boxen.kind(trak, b'mdia', b'hdlr')
                if hdlr and boxen.lesen(hdlr, 4, 8) == b'soun':
                    elst = boxen.kind(trak, b'edts', b'elst')
                    if elst:
                        ver = rot_bytes[elst[1]]
                        fmt_e = '>QqI' if ver else '>IiI'
                        struct.pack_into(fmt_e, rot_bytes, elst[1] + 8, max(1, round(0.055 * mvhd_zm)), 0, 65536)
            aid_k = self.order(KLING, art='video_bild', format='hoch', vorlagen=vorlagen)
            self.assertTrue(self.c._schritt())
            self.netz.video_daten = bytes(rot_bytes)
            self.laden(aid_k, credits=212.5)
            self.assertEqual(self.zeile(aid_k)['zustand'], 'fertig')
            pfad_k = Path(self.journal(aid_k)['pfad'])
            meta_k = json.loads(Path(str(pfad_k) + '.json').read_text(encoding='utf-8'))
            self.assertEqual((meta_k['breite'], meta_k['hoehe']), (1084, 1912))
            # Selbst wenn der Decoder hat_ton=False in die Begleitdatei geschrieben hat, darf die Bibliothek nicht auf True überschreiben:
            if meta_k['hat_ton'] is True:
                # Simuliere Decoderbefund hat_ton=False in der signierten/eigenen Begleitdatei
                meta_k['hat_ton'] = False
                Path(str(pfad_k) + '.json').write_text(json.dumps(meta_k), encoding='utf-8')
            self.assertIs(self.c.info(pfad_k)['hat_ton'], False)
            s = self.studio_test(self.c)
            eintrag = next(e for e in s.bibliothek(neu=True)['eintraege'] if e['name'] == pfad_k.name)
            self.assertIs(eintrag['info']['hat_ton'], False)
            self.assertFalse(eintrag['info']['lokal_folge']['weiter'])
            self.assertFalse(eintrag['info']['lokal_folge']['hochrechnen'])

    def test_s4_aufloesungswechsel_leerer_vorlauf_und_gleichrangige_standardspuren(self):
        ffmpeg = shutil.which('ffmpeg')
        if not ffmpeg:
            self.skipTest('Benötigt ffmpeg im PATH')
        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400, grenze_monat=6000)
        with tempfile.TemporaryDirectory() as tmp:
            # 1. Auflösungswechsel nach Bild 12 (12 Bilder 1280x720, danach 108 Bilder 640x360) -> abholen!
            h1, h2, wechsel = (Path(tmp) / n for n in ('1.h264', '2.h264', 'wechsel.mp4'))
            subprocess.run([ffmpeg, '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=0.5',
                            '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', str(h1)], check=True)
            subprocess.run([ffmpeg, '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=s=640x360:r=24:d=4.5',
                            '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', str(h2)], check=True)
            kombi = Path(tmp) / 'all.h264'
            kombi.write_bytes(h1.read_bytes() + h2.read_bytes())
            subprocess.run([ffmpeg, '-nostdin', '-v', 'error', '-y', '-r', '24', '-i', str(kombi),
                            '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono:d=5',
                            '-c:v', 'copy', '-c:a', 'aac', str(wechsel)], check=True)

            # 2. 4 s leerer Edit-List-Vorlauf + 24 Bilder (1 s) + 5 s Ton -> aktive Dauer 1.0 s -> abholen!
            kurz_basis = Path(tmp) / 'kurz.mp4'
            subprocess.run([ffmpeg, '-nostdin', '-v', 'error', '-y', '-itsoffset', '4',
                            '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=1',
                            '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono:d=5',
                            '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac',
                            str(kurz_basis)], check=True)
            self.assertAlmostEqual(cloud.video_datei_info(kurz_basis)['dauer_s'], 1.0, delta=0.06)

            # 3. Zwei gleichrangige Standard-Bildspuren (beide 1280x720 default: 24 vs 120 Bilder) -> erste Spur (1 s) -> abholen!
            gleich_v = Path(tmp) / 'gleich_v.mp4'
            subprocess.run([
                ffmpeg, '-nostdin', '-v', 'error', '-y',
                '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=1',
                '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=5',
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono:d=5',
                '-map', '0:v', '-map', '1:v', '-map', '2:a',
                '-disposition:v:0', 'default', '-disposition:v:1', 'default', '-disposition:a:0', 'default',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac', str(gleich_v),
            ], check=True)

            # 4. Zwei gleichrangige Mono-Standard-Tonspuren (erste ~30 ms default, zweite 5 s default) -> abholen!
            gleich_a = Path(tmp) / 'gleich_a.mp4'
            subprocess.run([
                ffmpeg, '-nostdin', '-v', 'error', '-y',
                '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=5',
                '-f', 'lavfi', '-i', 'anullsrc=r=1000:cl=mono:d=0.03',
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono:d=5',
                '-map', '0:v', '-map', '1:a', '-map', '2:a',
                '-disposition:v:0', 'default', '-disposition:a:0', 'default', '-disposition:a:1', 'default',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac', str(gleich_a),
            ], check=True)

            for name, pfad in (('Auflösungswechsel', wechsel), ('4s leerer Vorlauf', kurz_basis),
                               ('Gleichrangige Bildspuren', gleich_v), ('Gleichrangige Tonspuren', gleich_a)):
                with self.subTest(name=name), mock.patch.object(self.c, '_planen', wraps=self.c._planen) as planen:
                    aid = self.order(SEEDANCE, art='video_text', format='breit')
                    self.assertTrue(self.c._schritt())
                    self.netz.video_daten = pfad.read_bytes()
                    self.laden(aid, credits=315)
                    self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
                    self.assertIsNone(self.journal(aid))
                    planen.assert_not_called()

            # 5. Positivprobe: 5,0 s Bild (120 Bilder @ 24 fps, 1280x720) mit nachlaufendem 5,45 s AAC-Ton -> fertig!
            ton_nachlauf = Path(tmp) / 'ton_nachlauf.mp4'
            subprocess.run([
                ffmpeg, '-nostdin', '-v', 'error', '-y',
                '-f', 'lavfi', '-i', 'color=s=1280x720:r=24:d=5',
                '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono:d=5.45',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-c:a', 'aac', str(ton_nachlauf),
            ], check=True)
            aid_ok = self.order(SEEDANCE, art='video_text', format='breit')
            self.assertTrue(self.c._schritt())
            self.netz.video_daten = ton_nachlauf.read_bytes()
            self.laden(aid_ok, credits=315)
            self.assertEqual(self.zeile(aid_ok)['zustand'], 'fertig')
            self.assertEqual(self.journal(aid_ok)['zustand'], 'veroeffentlicht')

    def test_s4_anamorphes_video_nutzt_codierte_masse_und_sperrt_h3(self):
        s = self.studio_test()
        pfad = self.wurzel / 'Video-c_anamorph_1.mp4'
        pfad.write_bytes(echtes_mp4(breite=720, hoehe=576, bilder=124, sar='64/45'))
        info = s._info(str(pfad), pfad.stat(), {})
        self.assertEqual((info['breite'], info['hoehe'], info['laenge_bilder']), (720, 576, 124))
        for aktion in ('weiter', 'weiter_ausgang', 'hochrechnen'):
            self.assertFalse(info['lokal_folge'][aktion], aktion)
        with self.assertRaisesRegex(ValueError, 'anamorphes Video'):
            studio.mp4_info(pfad)

    def test_s4_studio_wurzel_als_junction_und_anderes_laufwerk_liefert_projektnamen(self):
        import _winapi

        medien = self.root / 'Medien'
        (medien / 'Projekt').mkdir(parents=True)
        link_wurzel = self.root / 'StudioLink'
        _winapi.CreateJunction(str(medien), str(link_wurzel))
        self.addCleanup(link_wurzel.rmdir)
        daten_link = self.root / 'DatenLink'
        c_link = cloud.Cloud(self.cfg, daten_link, link_wurzel, self.log.append, self.papierkorb,
                             profile=PROFIL, netz=self.netz, uhr=lambda: self.zeit, arbeiter=False)
        self.addCleanup(lambda: c_link._dateisperre and c_link._dateisperre.close())
        c_link.api({'aktion': 'einrichten'})
        c_link.api({'aktion': 'einstellungen', 'aktiv': True, 'grenze_auftrag': 400, 'grenze_monat': 2000})
        ang = c_link.api({'aktion': 'angebot', 'modell_id': FEST, 'art': 'bild', 'format': 'quadrat',
                          'prompt': 'Test', 'projekt': 'Projekt'})[1]['id']
        aid = c_link.api({'aktion': 'bestellen', 'angebot_id': ang})[1]['auftraege'][0]
        c_link._schritt()
        task = self.netz.bestellungen[-1][0]
        self.netz.antworten[task] = ('success', cloud._credits(18), self.netz.bestellungen[-1][1], URL)
        self.zeit += 10
        c_link._schritt()
        c_link._schritt()
        s_link = self.studio_test(c_link)
        s_link.wurzel = str(link_wurzel)
        s_link.reale_wurzel = os.path.realpath(s_link.wurzel)
        eintraege = s_link.bibliothek(neu=True)['eintraege']
        self.assertEqual(len(eintraege), 1)
        self.assertEqual(eintraege[0]['projekt'], 'Projekt')
        self.assertEqual(eintraege[0]['info']['projekt'], 'Projekt')
        # Simulation einer auf ein anderes Laufwerk aufgelösten Wurzel (z. B. C:\Studio -> E:\Medien).
        c_link.wurzel = r'Z:\StudioVirtuell'
        self.assertEqual(c_link._rel(str(medien / 'Projekt' / eintraege[0]['name'])), f"Projekt/{eintraege[0]['name']}")

    def studio_test(self, c=None):
        s = studio.Studio.__new__(studio.Studio)
        s.s, s.wurzel, s.cloud, s._bib_lock = STUDIO_CFG, str(self.wurzel), c, threading.Lock()
        s.reale_wurzel = os.path.realpath(s.wurzel)
        s.jobs_2wild, s._infos, s._bib = '', {}, (0, None)
        return s

    def test_s4_video_metadaten_und_lokale_folgeaktionen_in_der_bibliothek(self):
        s = self.studio_test()
        hilfen = {'zeitlupe_15', 'zeitlupe_2', 'freistellen', 'referenz_clip'}
        h3 = {'weiter', 'weiter_ausgang', 'hochrechnen'}
        faelle = [
            (dict(breite=1912, hoehe=1084, bilder=121), hilfen),
            ({}, hilfen | h3),
            (dict(ton=False), hilfen),
            (dict(ton=False, fps=30, bilder=150), hilfen),
            (dict(fps=30, bilder=150), hilfen),
            (dict(mov=True, stsd_masse=True, lang=True), hilfen | {'hochrechnen'}),
            (dict(bilder=22), hilfen | {'weiter', 'hochrechnen'}),
            (dict(bilder=800), (hilfen - {'zeitlupe_2'}) | {'weiter', 'weiter_ausgang'}),
            (dict(bilder=744, fragmente=(360, 360)), hilfen - {'zeitlupe_2'}),
            (dict(ton_s=7), hilfen | (h3 - {'hochrechnen'})),
            (dict(breite=1920, hoehe=1088), hilfen | (h3 - {'hochrechnen'})),
        ]
        for nr, (parameter, aktiv) in enumerate(faelle, 1):
            with self.subTest(parameter=parameter):
                endung = 'mov' if parameter.get('mov') else 'mp4'
                pfad = self.wurzel / f'Video-c_probe_{nr}.{endung}'
                pfad.write_bytes(mp4(**parameter))
                fps, bilder = parameter.get('fps', 24), parameter.get('bilder', 124)
                werte = dict(breite=parameter.get('breite', 960), hoehe=parameter.get('hoehe', 544),
                             laenge_bilder=bilder, fps=float(fps), dauer_s=round(bilder / fps, 3),
                             hat_ton=parameter.get('ton', True))
                for c in (self.c, None):
                    s.cloud = c
                    e = next(e for e in s.bibliothek(neu=True)['eintraege'] if e['name'] == pfad.name)
                    self.assertEqual({k: e['info'][k] for k in werte}, werte)
                    folgen = e['info']['lokal_folge']
                    self.assertEqual(folgen, {k: k in aktiv for k in hilfen | h3 | {'gesicht'}})
        pfad.write_bytes(b'kaputt')
        s.cloud = self.c
        e = next(e for e in s.bibliothek(neu=True)['eintraege'] if e['name'] == pfad.name)
        self.assertEqual(e['info']['lokal_folge'], dict.fromkeys(hilfen | h3 | {'gesicht'}, False))
        self.assertNotIn('dauer_s', e['info'])

    def test_s4_stummer_30_fps_referenzclip_erzeugt_keinen_tonanschluss(self):
        s = self.studio_test()
        name = 'Video-c_stumm_1.mp4'
        (self.wurzel / name).write_bytes(mp4(fps=30, bilder=150, ton=False))
        felder = s._pruefen(dict(art='video_referenz', prompt='Bewegung übernehmen', breite=960, hoehe=544,
                                 ton_behalten=True, vorlagen=[dict(art='bibliothek', pfad=name, rolle='clip')]))
        self.assertIs(felder['ton_behalten'], False)
        graph = studio.video_graph(dict(felder, variation=1), s.s['video'], 'Video', {'clips': [name]})
        self.assertNotIn('ref_video_audios.ref_video_audio_0', graph['5']['inputs'])

    def test_s4_edit_list_zaehlt_praesentierte_bilder_und_sperrt_h3(self):
        s = self.studio_test()
        pfad = self.wurzel / 'Video-c_beschnitten_1.mp4'
        edit = struct.pack('>IIIiI', 0, 1, 1000, 0, 65536)
        pfad.write_bytes(mp4(elst=edit))
        info = s._info(str(pfad), pfad.stat(), {})
        self.assertEqual((info['laenge_bilder'], info['dauer_s'], info['fps']), (24, 1.0, 24.0))
        self.assertEqual(studio.video_masse(pfad)['bilder'], 24)
        self.assertTrue(info['lokal_folge']['referenz_clip'])
        for aktion in ('weiter', 'weiter_ausgang', 'hochrechnen'):
            self.assertFalse(info['lokal_folge'][aktion], aktion)
        with self.assertRaisesRegex(ValueError, 'Bildspur durch Edit-List beschnitten'):
            studio.mp4_info(pfad)
        with self.assertRaisesRegex(ValueError, 'deckt das Bild'):
            studio.mp4_info(BytesIO(mp4(ton_elst=edit)))
        for bilder, dauer in ((121, 5042), (124, 5167), (124, 0)):
            with self.subTest(bilder=bilder, dauer=dauer):
                vorlauf = struct.pack('>IIIiI', 0, 1, dauer, 1024, 65536)
                daten = mp4(bilder=bilder, elst=vorlauf)
                self.assertEqual(cloud.video_datei_info(BytesIO(daten))['laenge_bilder'], bilder)
                self.assertEqual(studio.mp4_info(BytesIO(daten))['bilder'], bilder)

    def test_s4_cloud_dateien_ohne_metadaten_haben_sicheren_grunddatensatz(self):
        s = self.studio_test()
        dateien = {'Video-c_gueltig_1.mp4': mp4(ton=False), 'Video-c_kaputt_1.mp4': b'kaputt',
                   'Bild-c_gueltig_1.png': png()}
        for name, daten in dateien.items():
            (self.wurzel / name).write_bytes(daten)
        eintraege = {e['name']: e['info'] for e in s.bibliothek(neu=True)['eintraege']}
        clip = eintraege['Video-c_gueltig_1.mp4']
        self.assertEqual((clip['anbieter'], clip['art'], clip['prompt'], clip['modell']), ('kie.ai', 'video_text', '', None))
        self.assertTrue(clip['lokal_folge']['referenz_clip'])
        self.assertFalse(any(eintraege['Video-c_kaputt_1.mp4']['lokal_folge'].values()))
        bild = eintraege['Bild-c_gueltig_1.png']
        self.assertEqual((bild['anbieter'], bild['art'], bild['breite'], bild['hoehe']), ('kie.ai', 'bild', 1, 1))
        self.assertFalse(list(self.wurzel.glob('*.json')))

    def test_s4_studio_ohne_cloud_oeffnet_keine_cloud_dateien_hinter_externer_junction(self):
        import _winapi

        s = self.studio_test()
        extern = self.root / 'Extern'
        extern.mkdir()
        projekt = self.wurzel / 'Projekt'
        _winapi.CreateJunction(str(extern), str(projekt))
        self.addCleanup(projekt.rmdir)
        for name, daten in (('Video-c_extern_1.mp4', mp4(ton=False)), ('Bild-c_extern_1.png', png())):
            (extern / name).write_bytes(daten)
            (extern / f'{name}.json').write_text('{"anbieter":"kie.ai","prompt":"extern"}', encoding='utf-8')
        with mock.patch.object(cloud, '_CloudDatei', wraps=cloud._CloudDatei) as oeffnen:
            for name in ('Video-c_extern_1.mp4', 'Bild-c_extern_1.png'):
                self.assertIsNone(s.datei(f'Projekt/{name}'))
                self.assertIsNone(s._info(str(projekt / name), None, {}))
            self.assertEqual(s.bibliothek(neu=True)['eintraege'], [])
            oeffnen.assert_not_called()

    def test_s4_studio_bindet_reale_wurzel_bis_zum_neustart(self):
        import _winapi

        s = self.studio_test()
        extern = self.root / 'Extern'
        extern.mkdir()
        name = 'Video-c_extern_1.mp4'
        (extern / name).write_bytes(mp4(ton=False))
        self.wurzel.rename(self.root / 'Alt')
        _winapi.CreateJunction(str(extern), str(self.wurzel))
        self.addCleanup(self.wurzel.rmdir)
        with mock.patch.object(cloud, '_CloudDatei', wraps=cloud._CloudDatei) as oeffnen:
            self.assertIsNone(s.datei(name))
            with s.datei_oeffnen(name) as datei:
                self.assertIsNone(datei)
            self.assertIsNone(s._info(str(self.wurzel / name), None, {}))
            oeffnen.assert_not_called()

    def test_s4_journal_erkennt_internen_junction_alias_beim_verschieben_und_papierkorb(self):
        import _winapi

        self.einrichten()
        self.ok('einstellungen', grenze_auftrag=400)
        alias, clips, ziel = (self.wurzel / name for name in ('Alias', 'Clips', 'Ziel'))
        clips.mkdir()
        ziel.mkdir()
        _winapi.CreateJunction(str(clips), str(alias))
        self.addCleanup(alias.rmdir)
        s = self.studio_test(self.c)
        planen = self.c._planen

        def auftragsdatei_planen(*args):
            f = planen(*args)
            name = Path(f['pfad'])
            self.assertEqual(name.parent, alias)
            self.assertFalse(name.exists())
            with self.c._db() as db:
                self.assertEqual(self.c._frei(db, str(clips), name.name), str(clips / (name.stem + '_1.mp4')))
            return f

        for aktion in ('verschieben', 'papierkorb'):
            with self.subTest(aktion=aktion):
                aid = self.order(SEEDANCE, art='video_text', format='breit', projekt='Alias')
                self.assertTrue(self.c._schritt())
                with mock.patch.object(self.c, '_planen', side_effect=auftragsdatei_planen):
                    self.laden(aid, credits=315)
                pfad = Path(self.journal(aid)['pfad'])
                kanonisch = clips / pfad.name
                self.assertEqual(pfad.parent, alias)
                self.assertEqual(s.datei(f'Alias/{pfad.name}'), str(kanonisch))
                for name in (pfad, kanonisch):
                    self.assertEqual(self.c.info(name)['auftrag'], aid)
                self.assertEqual(self.c.datei_aktion(kanonisch, 'Clips'), f'Alias/{pfad.name}')
                if aktion == 'verschieben':
                    self.assertEqual(self.c.datei_aktion(kanonisch, 'Ziel'), f'Ziel/{pfad.name}')
                    self.assertTrue((ziel / pfad.name).is_file())
                    self.assertTrue((ziel / (pfad.name + '.json')).is_file())
                else:
                    self.assertIsNone(self.c.datei_aktion(kanonisch))
                    self.assertEqual(self.journal(aid)['zustand'], 'entfernt')
                    self.assertEqual(len(self.papier), 2)
                self.assertFalse(kanonisch.exists())
                self.assertFalse(Path(f'{kanonisch}.json').exists())

    def test_s4_http_cloud_datei_streamt_vom_handle_auch_mit_range(self):
        daten = echtes_mp4()
        pfad = self.wurzel / 'Video-c_http_1.mp4'
        pfad.write_bytes(daten)
        verschoben = self.wurzel / 'Video-c_http_2.mp4'
        datei_oeffnen = open
        dateigroesse = os.path.getsize
        s = self.studio_test()

        def guard(funktion):
            def pruefen(name, *args, **kw):
                if not isinstance(name, int) and os.path.normcase(os.path.abspath(os.fsdecode(name))) == os.path.normcase(str(pfad)):
                    raise AssertionError('Cloud-Datei über den Pfad erneut geöffnet oder vermessen')
                return funktion(name, *args, **kw)
            return pruefen

        class Anfrage(server.Anfrage):
            werkstatt = mock.Mock(studio=s)

            def log_message(self, *_):
                pass

            def _datei_senden(self, *args):
                if self.headers.get('X-Test-Verschieben'):
                    pfad.rename(verschoben)
                return super()._datei_senden(*args)

        with dienst.Server(('127.0.0.1', 0), Anfrage) as lokal:
            faden = threading.Thread(target=lokal.serve_forever, kwargs={'poll_interval': .02}, daemon=True)
            faden.start()
            try:
                with mock.patch('builtins.open', side_effect=guard(datei_oeffnen)), \
                        mock.patch.object(os.path, 'getsize', side_effect=guard(dateigroesse)):
                    for range_, status, erwartet, content_range in (
                            (None, 200, daten, None),
                            ('bytes=4-15', 206, daten[4:16], f'bytes 4-15/{len(daten)}'),
                            (f'bytes={len(daten)}-', 416, b'', f'bytes */{len(daten)}')):
                        with self.subTest(range=range_), closing(HTTPConnection(*lokal.server_address, timeout=3)) as c:
                            c.request('GET', f'/studio/datei?p={pfad.name}', headers={'Range': range_} if range_ else {})
                            r = c.getresponse()
                            self.assertEqual((r.status, r.getheader('Content-Range'), r.read()),
                                             (status, content_range, erwartet))
                    with closing(HTTPConnection(*lokal.server_address, timeout=3)) as c:
                        c.request('GET', f'/studio/datei?p={pfad.name}', headers={'X-Test-Verschieben': '1'})
                        r = c.getresponse()
                        self.assertEqual((r.status, r.read()), (200, daten))
                        self.assertTrue(verschoben.is_file())
                        self.assertFalse(pfad.exists())
            finally:
                lokal.shutdown()
                faden.join(timeout=3)

    def test_geplant_wird_wiederaufgenommen_und_info_ohne_begleitdatei(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        sha = hashlib.sha256(png()).hexdigest()

        def absturz(f, daten):
            self.assertEqual(self.journal(aid)['zustand'], 'geplant')
            self.assertFalse(Path(f['pfad']).exists())
            raise StromAus

        with mock.patch.object(self.c, '_veroeffentlichen', side_effect=absturz):
            with self.assertRaises(StromAus):
                self.laden(aid)
        f = self.journal(aid)
        self.assertEqual(f['sha256'], sha)
        fremde_json = Path(f['pfad'] + '.json')
        fremde_json.write_text('{"art":"bild","prompt":"Fremd"}', encoding='utf-8')
        self.neu_starten()
        self.c._schritt()
        self.assertEqual(len(self.netz.downloads), 2)
        self.assertIn('Fremd', fremde_json.read_text(encoding='utf-8'))
        f = self.journal(aid)
        self.assertEqual(f['zustand'], 'veroeffentlicht')
        self.assertNotEqual(f['pfad'] + '.json', str(fremde_json))
        pfad = Path(f['pfad'])
        s = self.studio_test(self.c)
        meta = Path(f['pfad'] + '.json')
        for inhalt in (None, b'{defekt'):
            if inhalt is None:
                meta.unlink()
            else:
                meta.write_bytes(inhalt)
            info = s._info(str(pfad), pfad.stat(), {}, nur_lesen=True)
            self.assertEqual((info['anbieter'], info['cloud']['credits'], info['breite']), ('kie.ai', 18, 1))

    def test_geplant_bei_vorhandenem_medium_legt_nur_json_neu_an(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        f = self.journal(aid)
        self.c._datei_update(f, "zustand='geplant'")
        meta = Path(f['pfad'] + '.json')
        meta.unlink()
        self.neu_starten()
        self.assertTrue(meta.is_file())
        self.assertEqual(self.journal(aid)['zustand'], 'veroeffentlicht')
        self.assertEqual(self.netz.downloads, [URL])

    def test_geplant_neuer_stamm_und_alte_eigene_json_nach_absturz(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        schreiben = self.c._neu_schreiben

        def kollision_beim_medium(pfad, fn):
            if not pfad.endswith('.json'):
                Path(pfad).write_bytes(b'Fremd')
                raise StromAus
            schreiben(pfad, fn)

        with mock.patch.object(self.c, '_neu_schreiben', side_effect=kollision_beim_medium):
            with self.assertRaises(StromAus):
                self.laden(aid)
        f = self.journal(aid)
        alt_json = Path(f['pfad'] + '.json')
        self.assertTrue(alt_json.is_file())
        with mock.patch.object(cloud._CloudDatei, 'entfernen', side_effect=StromAus):
            with self.assertRaises(StromAus):
                self.c._veroeffentlichen(f)
        self.assertEqual(self.journal(aid)['quelle_json'], str(alt_json))
        self.neu_starten()
        self.c._schritt()
        self.assertFalse(alt_json.exists())
        self.assertEqual(Path(f['pfad']).read_bytes(), b'Fremd')
        self.assertEqual(self.journal(aid)['zustand'], 'veroeffentlicht')

    def test_veroeffentlichen_schuetzt_json_und_prueft_medium_vor_commit(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        schreiben = self.c._neu_schreiben
        fremde_pfade = []

        def dateien_austauschen(pfad, fn):
            schreiben(pfad, fn)
            if pfad.endswith('.json') or fremde_pfade:
                return
            medium = Path(pfad)
            json_pfad = Path(pfad + '.json')
            fremde_json = json_pfad.with_suffix('.fremd')
            fremde_json.write_bytes(b'Fremde JSON')
            with self.assertRaises(PermissionError):
                fremde_json.replace(json_pfad)
            with self.assertRaises(PermissionError):
                json_pfad.write_bytes(b'Fremde JSON')
            medium.write_bytes(b'Fremdes Medium')
            fremde_pfade.append((medium, fremde_json))

        with mock.patch.object(self.c, '_neu_schreiben', side_effect=dateien_austauschen):
            self.laden(aid)
        fremd, unveraendert = fremde_pfade[0]
        f = self.journal(aid)
        self.assertEqual(f['zustand'], 'veroeffentlicht')
        self.assertNotEqual(f['pfad'], str(fremd))
        self.assertEqual(fremd.read_bytes(), b'Fremdes Medium')
        self.assertEqual(unveraendert.read_bytes(), b'Fremde JSON')
        self.assertEqual(Path(f['pfad']).read_bytes(), png())
        self.assertTrue(self.c._json_eigen(f['pfad'] + '.json', f))

    def test_veroeffentlichen_weicht_fremder_json_vor_der_handlesperre_aus(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        schreiben = self.c._meta_datei
        fremde_pfade = []

        def erste_json_ersetzen(f, pfad):
            schreiben(f, pfad)
            if not fremde_pfade:
                fremd = Path(pfad + '.json')
                fremd.write_text('{"auftrag":"fremd"}', encoding='utf-8')
                fremde_pfade.append(fremd)

        with mock.patch.object(self.c, '_meta_datei', side_effect=erste_json_ersetzen):
            self.laden(aid)
        f = self.journal(aid)
        self.assertEqual(f['zustand'], 'veroeffentlicht')
        self.assertNotEqual(f['pfad'] + '.json', str(fremde_pfade[0]))
        self.assertEqual(json.loads(fremde_pfade[0].read_text(encoding='utf-8')), {'auftrag': 'fremd'})
        self.assertTrue(self.c._json_eigen(f['pfad'] + '.json', f))

    def test_wiederanlauf_ignoriert_zehntausendfach_verschachtelte_fremd_json(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        f = self.journal(aid)
        self.c._datei_update(f, "zustand='geplant'")
        fremd_json = Path(f['pfad'] + '.json')
        inhalt = ('[' * 10000 + '0' + ']' * 10000).encode()
        fremd_json.write_bytes(inhalt)
        self.assertFalse(self.c._json_eigen(str(fremd_json), f))
        self.neu_starten()
        self.assertEqual(self.journal(aid)['zustand'], 'veroeffentlicht')
        self.assertNotEqual(self.journal(aid)['pfad'], f['pfad'])
        self.assertEqual(fremd_json.read_bytes(), inhalt)
        self.assertFalse(self.c._defekt)
        fremd = Path(f['pfad'])
        fremd.write_bytes(b'Fremdes Medium')
        info = self.studio_test(self.c)._info(str(fremd), fremd.stat(), {})
        self.assertEqual((info['anbieter'], info['prompt'], info['breite']), ('kie.ai', '', None))
        self.assertNotIn('cloud', info)

    def test_wiederanlauf_setzt_nach_recursionerror_den_naechsten_eintrag_fort(self):
        self.einrichten()
        ids = []
        for _ in range(2):
            aid = self.order()
            self.c._schritt()
            self.laden(aid)
            self.c._datei_update(self.journal(aid), "zustand='geplant'")
            ids.append(aid)
        veroeffentlichen = cloud.Cloud._veroeffentlichen

        def tiefe_json(c, f):
            if f['auftrag_id'] == ids[0]:
                raise RecursionError
            return veroeffentlichen(c, f)

        with mock.patch.object(cloud.Cloud, '_veroeffentlichen', tiefe_json):
            self.neu_starten()
        self.assertEqual([self.journal(a)['zustand'] for a in ids], ['geplant', 'veroeffentlicht'])
        self.assertIn('Studio Cloud: datei (RecursionError)', self.log)
        self.assertFalse(self.c._defekt)

    def test_handle_rename_blockiert_austausch_von_medium_und_json(self):
        self.einrichten()
        zielordner = self.wurzel / 'Ziel'
        zielordner.mkdir()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        ursprung = Path(self.journal(aid)['pfad'])
        umbenennen = cloud._CloudDatei.verschieben
        quellen = []

        def austausch_versuchen(datei, ziel, ordner):
            quelle = Path(datei.finaler_pfad())
            quellen.append(quelle)
            fremd = self.wurzel / 'fremd'
            fremd.write_bytes(b'Fremd')
            with self.assertRaises(PermissionError):
                fremd.replace(quelle)
            with self.assertRaises(PermissionError):
                quelle.write_bytes(b'Fremd')
            self.assertEqual(fremd.read_bytes(), b'Fremd')
            return umbenennen(datei, ziel, ordner)

        with mock.patch.object(cloud._CloudDatei, 'verschieben', austausch_versuchen):
            rel = self.c.datei_aktion(ursprung, 'Ziel')
        self.assertEqual(quellen, [ursprung, Path(str(ursprung) + '.json')])
        self.assertEqual((self.wurzel / rel).read_bytes(), png())
        f = self.journal(aid)
        self.assertTrue(self.c._json_eigen(f['pfad'] + '.json', f))

    def test_handle_rename_bei_zielkollision_waehlt_neuen_stamm_ohne_ueberschreiben(self):
        self.einrichten()
        zielordner = self.wurzel / 'Ziel'
        zielordner.mkdir()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        ursprung = Path(self.journal(aid)['pfad'])
        urspruengliches_ziel = zielordner / ursprung.name
        umbenennen = cloud._CloudDatei.verschieben

        def ziel_besetzen(datei, ziel, ordner):
            if Path(ziel) == urspruengliches_ziel:
                Path(ziel).write_bytes(b'Fremd')
            return umbenennen(datei, ziel, ordner)

        with mock.patch.object(cloud._CloudDatei, 'verschieben', ziel_besetzen):
            rel = self.c.datei_aktion(ursprung, 'Ziel')
        self.assertEqual(urspruengliches_ziel.read_bytes(), b'Fremd')
        self.assertNotEqual(self.wurzel / rel, urspruengliches_ziel)
        self.assertEqual((self.wurzel / rel).read_bytes(), png())
        self.assertTrue(Path(str(self.wurzel / rel) + '.json').is_file())

    def test_handle_rename_bindet_zielverzeichnis_gegen_junction_austausch(self):
        import _winapi

        self.einrichten()
        ziel = self.wurzel / 'Ziel'
        ziel.mkdir()
        extern = self.root / 'Extern'
        extern.mkdir()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        quelle = Path(self.journal(aid)['pfad'])
        umbenennen = cloud._CloudDatei.verschieben
        update = self.c._datei_update
        nach_medium_geprueft = False

        def vor_kernelaufruf(datei, pfad, ordner):
            self.assertEqual(Path(ordner.finaler_pfad()), ziel)
            with self.assertRaises(PermissionError):
                ziel.rename(self.wurzel / 'Ziel-Verschoben')
            return umbenennen(datei, pfad, ordner)

        def nach_medium_erledigt(f, sql, *werte):
            nonlocal nach_medium_geprueft
            zeile = update(f, sql, *werte)
            if sql == 'medium_erledigt=1':
                nach_medium_geprueft = True
                with self.assertRaises(PermissionError):
                    ziel.rename(self.wurzel / 'Ziel-Nach-Medium')
            return zeile

        with mock.patch.object(cloud._CloudDatei, 'verschieben', vor_kernelaufruf), \
                mock.patch.object(self.c, '_datei_update', side_effect=nach_medium_erledigt):
            rel = self.c.datei_aktion(quelle, ziel.name)
        self.assertTrue(nach_medium_geprueft)
        self.assertEqual((self.wurzel / rel).read_bytes(), png())
        self.assertFalse(list(extern.iterdir()))

        self.einrichten()
        neu = self.order()
        self.c._schritt()
        self.laden(neu)
        quelle = Path(self.journal(neu)['pfad'])
        zwischen = self.wurzel / 'Zwischen'
        zwischen.mkdir()
        original_open = cloud._CloudOrdner.__init__

        def junction_vor_handle(ordner, pfad, *args):
            zwischen.rmdir()
            _winapi.CreateJunction(str(extern), str(zwischen))
            return original_open(ordner, pfad, *args)

        try:
            with mock.patch.object(cloud._CloudOrdner, '__init__', junction_vor_handle):
                with self.assertRaises((cloud.CloudFehler, OSError)):
                    self.c.datei_aktion(quelle, zwischen.name)
            self.assertEqual(quelle.read_bytes(), png())
            self.assertFalse(list(extern.iterdir()))
        finally:
            zwischen.rmdir()

    def test_verschieben_haelt_dasselbe_zielordner_handle_ueber_json_kollision(self):
        self.einrichten()
        zielordner = self.wurzel / 'Ziel'
        zielordner.mkdir()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        quelle = Path(self.journal(aid)['pfad'])
        erster_zielpfad = zielordner / quelle.name
        umbenennen = cloud._CloudDatei.verschieben
        update = self.c._datei_update
        neu_planen = self.c._verschieben_neu_planen
        gesehene_handles = []
        kollision_gelegt = False
        replan_geprueft = False

        def handle_merken(datei, pfad, ordner):
            gesehene_handles.append(ordner.handle)
            return umbenennen(datei, pfad, ordner)

        def json_belegen(f, sql, *werte):
            nonlocal kollision_gelegt
            zeile = update(f, sql, *werte)
            if sql == 'medium_erledigt=1' and not kollision_gelegt:
                kollision_gelegt = True
                Path(str(erster_zielpfad) + '.json').write_text('{"auftrag":"fremd"}', encoding='utf-8')
            return zeile

        def ordner_waehrend_replan_gesperrt(f, medium_da, json_da):
            nonlocal replan_geprueft
            replan_geprueft = True
            with self.assertRaises(PermissionError):
                zielordner.rename(self.wurzel / 'Ziel-Waehrend-Kollision')
            return neu_planen(f, medium_da, json_da)

        with mock.patch.object(cloud._CloudDatei, 'verschieben', handle_merken), \
                mock.patch.object(self.c, '_datei_update', side_effect=json_belegen), \
                mock.patch.object(self.c, '_verschieben_neu_planen', side_effect=ordner_waehrend_replan_gesperrt):
            rel = self.c.datei_aktion(quelle, zielordner.name)
        self.assertTrue(kollision_gelegt)
        self.assertTrue(replan_geprueft)
        self.assertGreaterEqual(len(gesehene_handles), 3)
        self.assertEqual(len(set(gesehene_handles)), 1)
        verschoben = self.wurzel / rel
        self.assertNotEqual(verschoben, erster_zielpfad)
        self.assertEqual(verschoben.read_bytes(), png())
        self.assertIn('fremd', Path(str(erster_zielpfad) + '.json').read_text(encoding='utf-8'))

    def test_neu_schreiben_exklusives_handle_schuetzt_neubelegten_tempnamen(self):
        self.einrichten()
        ziel = self.wurzel / 'exklusiv.json'
        umbenennen = cloud._CloudDatei.verschieben
        belegter_tmp = []

        def nach_verschieben(datei, zielpfad, ordner):
            tmp_pfad = Path(datei.finaler_pfad())
            with self.assertRaises(PermissionError):
                tmp_pfad.open('rb')
            with self.assertRaises(PermissionError):
                tmp_pfad.write_bytes(b'Manipuliert')
            umbenennen(datei, zielpfad, ordner)
            tmp_pfad.write_bytes(b'Neu belegter Tempname')
            belegter_tmp.append(tmp_pfad)

        with mock.patch.object(cloud._CloudDatei, 'verschieben', nach_verschieben):
            self.c._neu_schreiben(str(ziel), lambda datei: datei.write(b'{"echt":1}'))
        self.assertEqual(ziel.read_bytes(), b'{"echt":1}')
        self.assertEqual(len(belegter_tmp), 1)
        self.assertEqual(belegter_tmp[0].read_bytes(), b'Neu belegter Tempname')
        belegter_tmp[0].unlink()

    def test_verschieben_json_kollision_nach_medium_mit_neuem_stamm_und_keinem_download(self):
        self.einrichten()
        zielordner = self.wurzel / 'Ziel'
        zielordner.mkdir()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        quelle = Path(self.journal(aid)['pfad'])
        ziel = zielordner / quelle.name
        update = self.c._datei_update

        def absturz_nach_medium(f, sql, *werte):
            zeile = update(f, sql, *werte)
            if sql == 'medium_erledigt=1':
                Path(str(ziel) + '.json').write_text('{"auftrag":"fremd"}', encoding='utf-8')
                raise StromAus
            return zeile

        with mock.patch.object(self.c, '_datei_update', side_effect=absturz_nach_medium):
            with self.assertRaises(StromAus):
                self.c.datei_aktion(quelle, zielordner.name)
        self.assertTrue(ziel.is_file())
        self.assertEqual(self.journal(aid)['zustand'], 'verschieben_geplant')
        quelle.write_bytes(b'Fremdes Medium')
        self.neu_starten()
        f = self.journal(aid)
        neu = Path(f['pfad'])
        self.assertEqual(f['zustand'], 'veroeffentlicht')
        self.assertNotEqual(neu, ziel)
        self.assertEqual(neu.read_bytes(), png())
        self.assertEqual(json.loads(Path(str(neu) + '.json').read_text(encoding='utf-8'))['auftrag'], aid)
        self.assertFalse(ziel.exists())
        self.assertIn('fremd', Path(str(ziel) + '.json').read_text(encoding='utf-8'))
        self.assertEqual(quelle.read_bytes(), b'Fremdes Medium')
        self.assertEqual(self.netz.downloads, [URL])

    def test_papierkorb_absturz_nach_medium_und_wiederbelegter_pfad(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        pfad = Path(self.journal(aid)['pfad'])
        s = self.studio_test(self.c)
        s._lock = threading.RLock()
        s.auftraege = []

        def absturz(pfade):
            self.papierkorb(pfade)
            raise StromAus

        with mock.patch.object(self.c, 'papierkorb', side_effect=absturz):
            with self.assertRaises(StromAus):
                s.papierkorb([pfad.name])
        self.assertFalse(pfad.exists())
        self.assertEqual(self.journal(aid)['zustand'], 'entfernen_geplant')
        pfad.write_bytes(b'Wiederbelegt')
        self.neu_starten()
        self.assertEqual(self.journal(aid)['zustand'], 'entfernt')
        self.assertEqual(pfad.read_bytes(), b'Wiederbelegt')
        ablage = pfad.parent / f'.studio-cloud-weg-{aid}-1'
        self.assertEqual(self.papier, [str(ablage / pfad.name), str(ablage / (pfad.name + '.json'))])
        self.assertFalse(ablage.exists())
        self.assertEqual(self.netz.downloads, [URL])

    def test_papierkorb_staging_nach_absturz_vor_shell_und_austausch_am_ursprung(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        pfad = Path(self.journal(aid)['pfad'])
        ablage = pfad.parent / f'.studio-cloud-weg-{aid}-1'
        bereit = ablage / pfad.name
        umbenennen = cloud._CloudDatei.verschieben

        def austausch_versuchen(datei, ziel, ordner):
            with self.assertRaises(PermissionError):
                Path(datei.finaler_pfad()).rename(pfad.with_suffix('.fremd'))
            return umbenennen(datei, ziel, ordner)

        with mock.patch.object(cloud._CloudDatei, 'verschieben', austausch_versuchen), \
                mock.patch.object(self.c, 'papierkorb', side_effect=StromAus):
            with self.assertRaises(StromAus):
                self.c.datei_aktion(pfad)
        self.assertEqual(bereit.read_bytes(), png())
        self.assertEqual(self.journal(aid)['medium_erledigt'], 0)
        pfad.write_bytes(b'Neues Medium')
        self.neu_starten()
        self.assertEqual(self.journal(aid)['zustand'], 'entfernt')
        self.assertEqual(self.papier[0], str(bereit))
        self.assertEqual(pfad.read_bytes(), b'Neues Medium')
        self.assertFalse(ablage.exists())

    def test_papierkorb_blockiert_ueberschreiben_und_neuanlage_beim_shell_start(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        f = self.journal(aid)
        pfad = Path(f['pfad'])
        ablage = pfad.parent / f'.studio-cloud-weg-{aid}-1'
        bereit = ablage / pfad.name
        fremd = self.wurzel / 'Fremd.txt'
        fremd.write_bytes(b'Fremd')

        def austausch(pfade):
            self.assertEqual(pfade, [str(bereit)])
            with self.assertRaises(PermissionError):
                ablage.rename(ablage.with_name('Abgeloeste-Ablage'))
            with self.assertRaises(PermissionError):
                bereit.write_bytes(b'Fremd')
            # Der Schutz muss auch einen anderen, noch unbenutzten Namen sperren.
            with self.assertRaises(PermissionError):
                (ablage / 'anderer-name').write_bytes(b'Fremd')
            with self.assertRaises(PermissionError):
                (ablage / 'neuer-ordner').mkdir()
            bereit.unlink()
            with self.assertRaises(PermissionError):
                bereit.write_bytes(b'Fremd')
            with self.assertRaises(PermissionError):
                fremd.rename(bereit)
            return False

        update = self.c._datei_update
        fehler_commit_blockiert = False

        def einmal_busy_beim_fehler_commit(f_zeile, sql, *werte):
            nonlocal fehler_commit_blockiert
            if sql.endswith('=-1') and not fehler_commit_blockiert:
                fehler_commit_blockiert = True
                raise sqlite3.OperationalError('database is locked')
            return update(f_zeile, sql, *werte)

        with mock.patch('werkstatt.cloud.time.sleep'), \
                mock.patch.object(self.c, '_datei_update', side_effect=einmal_busy_beim_fehler_commit), \
                mock.patch.object(self.c, 'papierkorb', side_effect=austausch) as shell:
            with self.assertRaises(cloud.CloudFehler) as fehler:
                self.c.datei_aktion(pfad)
        self.assertTrue(fehler_commit_blockiert)
        shell.assert_called_once()
        self.assertEqual(fehler.exception.code, 'datei')
        f = self.journal(aid)
        self.assertEqual((f['zustand'], f['medium_erledigt'], f['json_erledigt']), ('entfernen_geplant', -1, 0))
        pruefdatei = ablage / 'nach-funktion'
        pruefdatei.write_bytes(b'DACL wiederhergestellt')
        pruefdatei.unlink()
        self.assertEqual(fremd.read_bytes(), b'Fremd')
        # Auch ein Neustart darf einen bestätigten Papierkorbfehler trotz fehlender Datei nicht als erledigt quittieren.
        self.neu_starten()
        f = self.journal(aid)
        self.assertEqual((f['zustand'], f['medium_erledigt'], f['json_erledigt']), ('entfernen_geplant', -1, 0))

    def test_papierkorb_echte_windows_shell_mit_datei_und_ordnerschutz(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        pfad = Path(self.journal(aid)['pfad'])

        def papierkorb(pfade):
            self.assertTrue(winapi.in_papierkorb(pfade))
            return True

        with mock.patch.object(self.c, 'papierkorb', side_effect=papierkorb) as shell:
            self.c.datei_aktion(pfad)
        self.assertEqual(shell.call_count, 2)
        self.assertEqual(self.journal(aid)['zustand'], 'entfernt')
        self.assertFalse(pfad.exists())
        self.assertFalse(Path(str(pfad) + '.json').exists())

    def test_papierkorb_verweigert_fremddatei_im_staging(self):
        self.einrichten()
        aid = self.order()
        self.c._schritt()
        self.laden(aid)
        pfad = Path(self.journal(aid)['pfad'])
        with mock.patch.object(self.c, 'papierkorb', side_effect=StromAus):
            with self.assertRaises(StromAus):
                self.c.datei_aktion(pfad)
        bereit = pfad.parent / f'.studio-cloud-weg-{aid}-1' / pfad.name
        bereit.write_bytes(b'Fremdes Medium')
        self.neu_starten()
        self.assertEqual(self.journal(aid)['zustand'], 'entfernen_geplant')
        self.assertEqual(bereit.read_bytes(), b'Fremdes Medium')
        self.assertEqual(self.papier, [])

    def test_junction_bietet_veroeffentlicht_verschiebt_und_repariert_nicht_nach_aussen(self):
        import _winapi

        self.einrichten()
        extern = self.root / 'Extern'
        extern.mkdir()
        projekt = self.wurzel / 'Projekt'
        projekt.mkdir()
        aid = self.order(projekt=projekt.name)
        self.c._schritt()
        with mock.patch.object(self.c, '_veroeffentlichen', side_effect=StromAus):
            with self.assertRaises(StromAus):
                self.laden(aid)
        projekt.rmdir()
        _winapi.CreateJunction(str(extern), str(projekt))
        self.addCleanup(projekt.rmdir)
        self.nein('pfad', 'angebot', modell_id=FEST, art='bild', format='quadrat', prompt='Test', projekt=projekt.name)
        self.neu_starten()
        self.c._schritt()
        self.assertEqual(self.journal(aid)['zustand'], 'geplant')
        self.assertEqual(self.zeile(aid)['zustand'], 'abholen')
        self.assertFalse(list(extern.iterdir()))
        self.assertEqual(self.netz.downloads, [URL])

        bild = self.order()
        self.c._schritt()
        self.laden(bild)
        pfad = self.journal(bild)['pfad']
        with self.assertRaisesRegex(cloud.CloudFehler, 'Studio-Ordner'):
            self.c.datei_aktion(pfad, projekt.name)
        self.assertTrue(Path(pfad).exists())
        self.assertFalse(list(extern.iterdir()))

    def test_papierkorb_wiederanlauf_verweigert_ersetzte_junction_quelle(self):
        import _winapi

        self.einrichten()
        projekt = self.wurzel / 'Projekt'
        projekt.mkdir()
        aid = self.order(projekt=projekt.name)
        self.c._schritt()
        self.laden(aid)
        pfad = Path(self.journal(aid)['pfad'])
        with mock.patch.object(self.c, '_entfernen_abschliessen', side_effect=StromAus):
            with self.assertRaises(StromAus):
                self.c.datei_aktion(pfad)
        extern = self.root / 'Extern'
        projekt.rename(extern)
        _winapi.CreateJunction(str(extern), str(projekt))
        self.addCleanup(projekt.rmdir)
        self.neu_starten()
        self.assertEqual(self.journal(aid)['zustand'], 'entfernen_geplant')
        self.assertTrue((extern / pfad.name).is_file())
        self.assertTrue((extern / (pfad.name + '.json')).is_file())
        self.assertEqual(self.papier, [])
        self.assertEqual(self.netz.downloads, [URL])

    def test_zwei_worker_koennen_unabhaengige_auftraege_nur_einmal_beanspruchen(self):
        self.einrichten()
        eins, zwei = self.order(), self.order()
        barriere = threading.Barrier(2)
        bestellen = self.netz.bestellen

        def parallel(*args):
            barriere.wait(timeout=5)
            return bestellen(*args)

        with mock.patch.object(self.netz, 'bestellen', side_effect=parallel), ThreadPoolExecutor(2) as pool:
            self.assertEqual(list(pool.map(lambda _: self.c._schritt(), range(2))), [True, True])
        self.assertEqual(len(self.netz.bestellungen), 2)
        self.assertNotEqual(self.zeile(eins)['task_id'], self.zeile(zwei)['task_id'])
        drei = self.order()
        self.assertFalse(self.c._schritt())
        self.assertEqual(self.zeile(drei)['zustand'], 'wartet')
        self.ok('warten_beenden', id=eins)
        self.assertTrue(self.c._schritt())
        self.assertEqual(self.zeile(drei)['zustand'], 'laeuft')
        self.assertEqual(len(self.netz.bestellungen), 3)

    def test_testschluessel_verlaesst_keinen_oeffentlichen_oder_persistenten_kanal(self):
        self.einrichten()
        aid = self.order()
        selbst = self.netz
        with mock.patch.object(selbst, 'guthaben', side_effect=OSError(TESTWERT)):
            self.assertNotIn(TESTWERT, json.dumps(self.c.api({'aktion': 'guthaben'})))
        self.c._schritt()
        self.laden(aid)
        self.assertNotIn(TESTWERT, json.dumps(self.c.api()))
        self.assertNotIn(TESTWERT, json.dumps(self.c.api(aid=aid)))
        self.assertNotIn(TESTWERT, '\n'.join(self.log))
        self.sperre_schliessen()
        for p in [*self.daten.iterdir(), *self.wurzel.glob('*.json')]:
            self.assertNotIn(TESTWERT.encode(), p.read_bytes(), p.name)


class VideoDateiTest(unittest.TestCase):
    def test_s4_profilgrenzen_fuer_bild_und_video(self):
        profile = json.loads(PROFIL.read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as tmp:
            pfad = Path(tmp) / 'profile.json'
            for mid, aenderung in ((FEST, {'frist_sekunden': 1199}), (KLING, {'frist_sekunden': 2399}),
                                   (SEEDANCE, {'anzahl_max': 2}), (SEEDANCE, {'anzahl_max': True})):
                with self.subTest(modell=mid, felder=aenderung):
                    pfad.write_text(json.dumps([dict(p, **aenderung) for p in profile if p['id'] == mid]), encoding='utf-8')
                    with self.assertRaises(ValueError):
                        cloud.profile_lesen(pfad)

    def test_s4_mp4_64_bit_mov_stsd_und_edit_list(self):
        elst = struct.pack('>IIQqI', 1 << 24, 1, 4850, 512, 65536)
        daten = mp4(bilder=150, fps=30, lang=True, mov=True, stsd_masse=True, elst=elst, ton_samples=False)
        erwartet = dict(breite=960, hoehe=544, laenge_bilder=146, fps=30.0, dauer_s=4.850, hat_ton=False)
        self.assertEqual(cloud.video_datei_info(BytesIO(daten)), erwartet)
        with tempfile.TemporaryDirectory() as tmp:
            pfad = Path(tmp) / 'Test.mov'
            pfad.write_bytes(daten)
            self.assertEqual(cloud.video_datei_info(pfad), erwartet)
            self.assertEqual(studio.video_masse(pfad), {'breite': 960, 'hoehe': 544, 'bilder': 146})

    def test_s4_mp4_box_und_tabellengrenzen(self):
        faelle = {
            'ftyp abgeschnitten': struct.pack('>I4s4s', 16, b'ftyp', b'isom'),
            'Box kleiner als Kopf': struct.pack('>I4s', 7, b'free') + mp4(),
            '64-Bit-Box kleiner als Kopf': struct.pack('>I4sQ', 1, b'free', 15) + mp4(),
            '64-Bit-Box läuft über Elternbox hinaus': struct.pack('>I4sQ', 1, b'free', 2**64 - 1) + mp4(),
            'zu viele Boxen': box(b'free', b'') * 4096 + mp4(),
            'Box im Film abgeschnitten': box(b'moov', struct.pack('>I4s', 24, b'trak')),
            'Zeittabelle abgeschnitten': mp4(stts=struct.pack('>IIII', 0, 2, 124, 512)),
            'riesige Zeittabelle': mp4(stts=struct.pack('>II', 0, 5_000_000)),
            'riesige Edit-List': mp4(elst=struct.pack('>II', 0, 5_000_000)),
            'kein Zeitfortschritt': mp4(stts=struct.pack('>IIII', 0, 1, 124, 0)),
            'Bildmaße fehlen': mp4(breite=0),
        }
        for fall, daten in faelle.items():
            with self.subTest(fall=fall), self.assertRaises(ValueError):
                cloud.video_datei_info(BytesIO(daten))

    def test_s4_mp4_samplegroessen_stsz_variabel_und_stz2(self):
        for groessenformat in ('variabel', 4, 8, 16):
            with self.subTest(groessenformat=groessenformat):
                daten = mp4(breite=1, hoehe=1, bilder=5, ton=False, groessenformat=groessenformat)
                self.assertEqual(cloud.video_datei_info(BytesIO(daten))['laenge_bilder'], 5)

    def test_s4_fragmentierte_mp4_mit_leerem_und_gefuelltem_moov(self):
        edit_anfang = struct.pack('>IIIiI', 0, 1, 1000, 0, 65536)
        for fragmente, elst, ton in (((60, 60), None, False), ((48, 48), edit_anfang, True)):
            with self.subTest(fragmente=fragmente):
                daten = mp4(bilder=120, fragmente=fragmente, elst=elst, ton=ton, lang=True)
                self.assertEqual(cloud.video_datei_info(BytesIO(daten)),
                                 dict(breite=960, hoehe=544, laenge_bilder=120, fps=24.0, dauer_s=5.0, hat_ton=ton))
                self.assertEqual(studio.video_masse(BytesIO(daten)), dict(breite=960, hoehe=544, bilder=120))
                with self.assertRaisesRegex(ValueError, 'fragmentierte MP4-Datei'):
                    studio.mp4_info(BytesIO(daten))

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'Benötigt ffmpeg und ffprobe im PATH.')
    def test_s4_ffprobe_dekodiert_klassische_und_fragmentierte_mp4(self):
        with tempfile.TemporaryDirectory() as tmp:
            for fragment, moov_bilder in ((None, 120), ('leer', 0), ('hybrid', 24)):
                with self.subTest(fragment=fragment):
                    pfad = Path(tmp) / 'Test.mp4'
                    pfad.write_bytes(echtes_mp4(fragment=fragment))
                    probe = subprocess.run(
                        ['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames',
                         '-show_entries', 'stream=nb_read_frames', '-of', 'json', str(pfad)],
                        capture_output=True, timeout=30)
                    self.assertEqual(probe.returncode, 0, probe.stderr)
                    gelesen = int(json.loads(probe.stdout)['streams'][0]['nb_read_frames'])
                    info = cloud.video_datei_info(pfad)
                    self.assertEqual((gelesen, info['laenge_bilder'], info['hat_ton']), (120, 120, True))
                    self.assertAlmostEqual(info['dauer_s'], 5, delta=0.05)
                    with pfad.open('rb') as datei:
                        boxen = cloud._VideoBoxen(datei)
                        stts = boxen.kind(boxen.kind(None, b'moov'), b'trak', b'mdia', b'minf', b'stbl', b'stts')
                        self.assertEqual(sum(n for n, _ in boxen.stts(stts)), moov_bilder)


class PngTest(unittest.TestCase):
    def test_neukodierung_entfernt_studio_metadaten_und_erhaelt_filternutzdaten(self):
        strom = b''.join(bytes([typ, 11, 12, 13]) for typ in range(5))
        geheim = b'Prompt\x00Workflow und C:\\Studio'
        bild = png(hoehe=5, strom=strom, vorher=[(b'tEXt', geheim), (b'iTXt', geheim), (b'zTXt', geheim), (b'eXIf', geheim)])
        ergebnis = cloud.png_bereinigen(bild)
        teile = dict(bloecke(ergebnis))
        self.assertEqual(list(teile), [b'IHDR', b'IDAT', b'IEND'])
        self.assertEqual(zlib.decompress(teile[b'IDAT']), strom)
        self.assertNotIn(geheim, ergebnis)

    def test_trns_verlustfrei_mit_filtern(self):
        strom = b'\x01\x01\x02\x03\x09\x12\x1b\x02\x09\x12\x1b\xf7\xee\xe5'
        result = dict(bloecke(cloud.png_bereinigen(png(breite=2, hoehe=2, strom=strom,
                                                       vorher=[(b'tRNS', struct.pack('>3H', 1, 2, 3))]))))
        self.assertEqual(result[b'IHDR'][9], 6)
        self.assertEqual(zlib.decompress(result[b'IDAT']),
                         b'\x00\x01\x02\x03\x00\x0a\x14\x1e\xff\x00\x0a\x14\x1e\xff\x01\x02\x03\x00')
        self.assertNotIn(b'tRNS', result)

    def test_png_ungueltige_bloecke_und_streams(self):
        gepackt = zlib.compress(b'\x00\x01\x02\x03')
        for datei in (png() + b'angehaengt', png()[:-1], png(strom=b'\0\1'), png(strom=b'\0\1\2\3\4'),
                      png(strom=b'\5\1\2\3'), png(gepackt=gepackt[:-1]), png(gepackt=gepackt + b'x'),
                      png(tiefe=16), png(farbtyp=3), png(interlace=1), png(breite=4097), png(hoehe=4097),
                      png(vorher=[(b'tRNS', b'x')]), png(vorher=[(b'tRNS', struct.pack('>3H', 256, 2, 3))]),
                      png(nachher=[(b'tRNS', b'\0' * 6)]), png(vorher=[(b'acTL', b'\0' * 8)]),
                      png(vorher=[(b'IDAT', b''), (b'tEXt', b'zwischen IDAT')])):
            with self.subTest(datei=datei[:60]), self.assertRaises(cloud.CloudFehler):
                cloud.png_bereinigen(datei)


class NetzTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = Path(tmp.name) / 'nur-test.env'
        self.env.write_text(f'EXPORT=unwichtig\nKIE_API_KEY="{TESTWERT}" # Kommentar\n', encoding='utf-8-sig')
        self.kie = cloud.Kie(dict(CFG, url='https://test-api.example',
                                  upload_url='https://test-upload.example/upload',
                                  ergebnis_hosts=['test-bilder.example'], schluessel_datei=str(self.env)))

    def test_schluesselleser_syntax_und_keine_mehrzeiligen_oder_fremden_variablen(self):
        for zeile in (TESTWERT, f"'{TESTWERT}'", f'"{TESTWERT}"'):
            self.env.write_text(f'\n# Kommentar\nexport KIE_API_KEY={zeile} # Test\n', encoding='utf-8-sig')
            self.assertEqual(self.kie.schluessel(), TESTWERT)
        for zeile in ('export OTHER=' + TESTWERT, 'KIE_API_KEY="erste\nzweite"', 'KIE_API_KEY="zwei worte"',
                      '# KIE_API_KEY=' + TESTWERT, 'KIE_API_KEY=', 'KIE_API_KEY: ' + TESTWERT):
            self.env.write_text(zeile, encoding='utf-8')
            self.assertIsNone(self.kie.schluessel())

    def test_http_nachbau_redirect_schluessel_und_bestaetigte_anbieterform(self):
        anfragen = []
        antworten = [
            (302, {'Location': 'https://weiterleitung.example/unerlaubt'}, {'code': 200}),
            (200, {}, {'code': 200, 'data': {'taskId': 'aufgabe-1'}}),
            (200, {}, {'code': 200, 'data': {'taskId': 'aufgabe-1', 'state': 'success', 'creditsConsumed': 7.74,
                                            'model': FEST, 'resultJson': json.dumps({'resultUrls': [URL]})}}),
            (200, {}, {'code': 200, 'data': {'taskId': TESTWERT}}),
            (503, {}, {'code': 429, 'data': None, 'msg': TESTWERT}),
            (429, {}, {'code': 429, 'data': None, 'msg': 'Rate limit'}),
            (422, {}, {'code': 422, 'data': None, 'msg': 'Parameter'}),
            (200, {}, {'code': 200, 'data': {'taskId': 'aufgabe-1', 'state': 'success', 'model': FEST,
                                            'resultJson': json.dumps({'resultUrls': [URL + TESTWERT]})}}),
        ]

        class Nachbau(BaseHTTPRequestHandler):
            def do_POST(self):
                anfragen.append((self.path, self.headers.get('Authorization'), self.rfile.read(
                    int(self.headers.get('Content-Length', 0)))))
                status, kopf, daten = antworten.pop(0)
                self.send_response(status)
                for k, v in kopf.items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(json.dumps(daten).encode())

            do_GET = do_POST

            def log_message(self, *_):
                pass

        with dienst.Server(('127.0.0.1', 0), Nachbau) as lokal:
            faden = threading.Thread(target=lokal.serve_forever, kwargs={'poll_interval': .02}, daemon=True)
            faden.start()

            class NachbauHttps(urllib.request.HTTPSHandler):
                def https_open(self, request):
                    # Der Test prüft die echten urllib-Handler. Jede Verbindung geht zum lokalen Nachbau.
                    return self.do_open(lambda _host, **kw: HTTPConnection(*lokal.server_address, **kw), request)

            self.kie.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), cloud.KeineWeiterleitung(), NachbauHttps())
            try:
                with self.assertRaises(cloud.CloudFehler):
                    self.kie.bestellen(FEST, {'prompt': 'Testbild'}, TESTWERT)
                self.assertEqual(len(anfragen), 1)
                self.assertEqual(anfragen[0][1], f'Bearer {TESTWERT}')
                self.assertEqual(json.loads(anfragen[0][2]), {'model': FEST, 'input': {'prompt': 'Testbild'}})
                self.assertEqual(self.kie.bestellen(FEST, {}, TESTWERT), ('aufgabe-1', None))
                self.assertEqual(self.kie.stand('aufgabe-1'), ('success', cloud._credits(7.74), FEST, URL))
                for _ in range(2):
                    with self.assertRaises(cloud.CloudFehler):
                        self.kie.bestellen(FEST, {}, TESTWERT)
                self.assertEqual(self.kie.bestellen(FEST, {}, TESTWERT), (429, None))
                self.assertEqual(self.kie.bestellen(FEST, {}, TESTWERT), (422, None))
                self.assertIsNone(self.kie.stand('aufgabe-1')[3])
                with self.assertRaises(cloud.CloudFehler):
                    self.kie._anfrage('https://fremd.example/api', schluessel=TESTWERT)
                with self.assertRaises(cloud.CloudFehler):
                    self.kie._anfrage('http://test-api.example/api', schluessel=TESTWERT)
            finally:
                lokal.shutdown()
                faden.join(timeout=3)
        self.assertEqual(len(anfragen), 8)
        self.assertEqual(anfragen[2][0], '/api/v1/jobs/recordInfo?taskId=aufgabe-1')

    def test_recordinfo_unterscheidet_schluessel_auftragsnummer_und_netz(self):
        inhalt = {'code': 200, 'data': {'taskId': 'aufgabe'}}
        prueffaelle = [
            (401, {}, 'schluessel_abgelehnt'), (200, {'code': 401}, 'schluessel_abgelehnt'),
            (400, {}, 'aufgabe'), (404, {}, 'aufgabe'), (422, {}, 'aufgabe'),
            (200, {'code': 422}, 'aufgabe'), (200, {'code': 200}, 'aufgabe'),
            (200, inhalt, 'aufgabe'), (503, {}, 'netz'),
        ]
        for status, d, erwartet in prueffaelle:
            with self.subTest(status=status, d=d), mock.patch.object(self.kie, '_api', return_value=(status, d)):
                with self.assertRaises(cloud.CloudFehler) as fehler:
                    self.kie.stand('angefragt')
                self.assertEqual(fehler.exception.code, erwartet)
        with mock.patch.object(self.kie, '_api', side_effect=TimeoutError(TESTWERT)):
            with self.assertRaises(cloud.CloudFehler) as fehler:
                self.kie.stand('angefragt')
            self.assertEqual(fehler.exception.code, 'netz')
            self.assertNotIn(TESTWERT, str(fehler.exception))

    def test_api_erhaelt_genau_einen_v1_basispfad(self):
        for suffix in ('', '/', '/api/v1', '/api/v1/'):
            with self.subTest(suffix=suffix), mock.patch.object(self.kie, '_anfrage') as anfrage:
                self.kie.cfg['url'] = 'https://test-api.example' + suffix
                self.kie._api('jobs/recordInfo')
                self.assertEqual(anfrage.call_args.args[0], 'https://test-api.example/api/v1/jobs/recordInfo')

    def test_upload_sendet_filename_und_akzeptiert_beide_url_felder(self):
        for feld in ('fileUrl', 'downloadUrl'):
            with self.subTest(feld=feld), mock.patch.object(
                    self.kie, '_anfrage', return_value=(200, {'code': 200, 'data': {feld: URL}})) as anfrage:
                self.assertEqual(self.kie.hochladen(png(), 2), URL)
                _, daten, typ = anfrage.call_args.args
                grenze = typ.split('boundary=')[1].encode()
                self.assertIn(b'--' + grenze + b'\r\nContent-Disposition: form-data; name="fileName"\r\n'
                              b'\r\nvorlage-2.png\r\n', daten)
                self.assertIn(b'name="file"; filename="vorlage-2.png"', daten)
                self.assertIn(png(), daten)

    def test_s3b_upload_429_5xx_und_ungueltige_antwort_bleiben_voruebergehend(self):
        for status, d in ((429, {'code': 413}), (503, {'code': 401}), (200, {'code': []}), (200, {'code': 200})):
            with self.subTest(status=status, d=d), mock.patch.object(self.kie, '_anfrage', return_value=(status, d)):
                with self.assertRaises(cloud.CloudFehler) as fehler:
                    self.kie.hochladen(png(), 1)
                self.assertEqual(fehler.exception.code, 'netz')
        with mock.patch.object(self.kie, '_anfrage', side_effect=TimeoutError(TESTWERT)):
            with self.assertRaises(cloud.CloudFehler) as fehler:
                self.kie.hochladen(png(), 1)
            self.assertEqual(fehler.exception.code, 'netz')
            self.assertNotIn(TESTWERT, str(fehler.exception))
        with mock.patch.object(self.kie, 'schluessel', return_value=None), mock.patch.object(self.kie, '_anfrage') as anfrage:
            with self.assertRaises(cloud.CloudFehler) as fehler:
                self.kie.hochladen(png(), 1)
            self.assertEqual(fehler.exception.code, 'schluessel_fehlt')
            anfrage.assert_not_called()

    @staticmethod
    def dns(*ips):
        return [(socket.AF_INET6 if ':' in ip else socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, '',
                 (ip, 443, 0, 0) if ':' in ip else (ip, 443)) for ip in ips]

    @staticmethod
    def ergebnis(status=200, daten=b'', *, location=None, length=None):
        r = BytesIO(daten)
        r.status = status
        r.length = length
        r.getheader = lambda name: location if name == 'Location' else None
        return r

    def test_ergebnis_prueft_alle_ips_vor_verbindung_und_jeden_sprung(self):
        for ip in ('127.0.0.1', '192.168.3.2', '169.254.169.254', '0.0.0.0', '224.0.0.1', '::1',
                   '::ffff:10.1.1.1', '100.64.10.1'):
            with self.subTest(ip=ip), mock.patch.object(cloud.socket, 'getaddrinfo', return_value=self.dns('8.8.8.8', ip)), \
                    mock.patch.object(cloud, '_ErgebnisVerbindung') as verbindung:
                with self.assertRaises(cloud.CloudFehler):
                    self.kie.laden(URL, BytesIO(), False)
                verbindung.assert_not_called()
        for ziel in ('http://test-bilder.example/weiter', 'https://fremd.example/weiter'):
            with mock.patch.object(cloud.socket, 'getaddrinfo', return_value=self.dns('8.8.8.8')) as aufloesen, \
                    mock.patch.object(cloud, '_ErgebnisVerbindung') as verbindung:
                verbindung.return_value.getresponse.return_value = self.ergebnis(302, location=ziel)
                with self.assertRaises(cloud.CloudFehler):
                    self.kie.laden(URL, BytesIO(), False)
                verbindung.assert_called_once()
                aufloesen.assert_called_once()
        with mock.patch.object(cloud.socket, 'getaddrinfo', side_effect=[self.dns('8.8.8.8'), self.dns('10.0.0.1')]), \
                mock.patch.object(cloud, '_ErgebnisVerbindung') as verbindung:
            verbindung.return_value.getresponse.return_value = self.ergebnis(307, location='/weiter')
            with self.assertRaises(cloud.CloudFehler):
                self.kie.laden(URL, BytesIO(), False)
            verbindung.assert_called_once()

    def test_ergebnis_maximal_drei_spruenge_ohne_authorisierung(self):
        with mock.patch.object(cloud.socket, 'getaddrinfo', return_value=self.dns('8.8.8.8')), \
                mock.patch.object(cloud, '_ErgebnisVerbindung') as verbindung:
            verbindung.return_value.getresponse.side_effect = [
                self.ergebnis(302, location=f'/datei/{i}') for i in range(4)]
            with self.assertRaises(cloud.CloudFehler):
                self.kie.laden(URL, BytesIO(), False)
            self.assertEqual(verbindung.call_count, 4)
            self.assertEqual(verbindung.return_value.request.call_args_list, [
                mock.call('GET', '/datei'), *(mock.call('GET', f'/datei/{i}') for i in range(3))])

    def test_ergebnis_grenzen_magic_bytes_und_ausgewaehlte_ip(self):
        with mock.patch.object(cloud.socket, 'getaddrinfo', return_value=self.dns('8.8.8.8')), \
                mock.patch.object(cloud, '_ErgebnisVerbindung') as verbindung:
            for daten, video, endung in ((png(), False, '.png'), (b'\xff\xd8\xffrest', False, '.jpg'),
                                       (b'RIFF1234WEBPdata', False, '.webp'), (b'1234ftypmp42', True, '.mp4'),
                                       (b'1234ftypqt  ', True, '.mov')):
                out = BytesIO()
                verbindung.return_value.getresponse.return_value = self.ergebnis(daten=daten, length=len(daten))
                self.assertEqual(self.kie.laden(URL, out, video), (endung, hashlib.sha256(daten).hexdigest()))
                self.assertEqual(out.getvalue(), daten)
            for r, video in ((self.ergebnis(daten=b'<html>'), False), (self.ergebnis(daten=png()), True),
                             (self.ergebnis(length=80 * cloud.MB + 1), False),
                             (self.ergebnis(length=600 * cloud.MB + 1), True),
                             (self.ergebnis(daten=png(), length=len(png()) + 1), False)):
                verbindung.return_value.getresponse.return_value = r
                with self.assertRaises(cloud.CloudFehler):
                    self.kie.laden(URL, BytesIO(), video)
            daten = png() + b'x' * cloud.MB
            self.kie.cfg['ergebnis_max_mb'] = {'bild': 1, 'video': 600}
            verbindung.return_value.getresponse.return_value = self.ergebnis(daten=daten)
            with self.assertRaises(cloud.CloudFehler):
                self.kie.laden(URL, BytesIO(), False)
        verbindung = cloud._ErgebnisVerbindung('test-bilder.example', self.dns('8.8.8.8'))
        with mock.patch.object(cloud.socket, 'socket') as sock, mock.patch.object(cloud.socket, 'getaddrinfo') as dns:
            self.assertIs(verbindung._create_connection(('test-bilder.example', 443)), sock.return_value)
            sock.return_value.connect.assert_called_once_with(('8.8.8.8', 443))
            dns.assert_not_called()


class WindowsDatei(unittest.TestCase):
    def test_file_rename_info_layout_auf_64_bit_windows(self):
        self.assertEqual(ctypes.sizeof(ctypes.c_void_p), 8)
        struktur = cloud._DateiRenameInfo
        self.assertEqual([struktur.ReplaceIfExists.offset, struktur.RootDirectory.offset,
                          struktur.FileNameLength.offset, struktur.FileName.offset], [0, 8, 16, 20])
        ziel = 'Neuer Stamm 🎥.json'
        utf16 = ziel.encode('utf-16-le')
        puffer = cloud._rename_puffer(ziel, root_handle=0x1234)
        self.assertEqual(bytes(puffer)[:8], b'\0' * 8)
        self.assertEqual(struct.unpack_from('<Q', puffer, 8)[0], 0x1234)
        self.assertEqual(struct.unpack_from('<I', puffer, 16)[0], len(utf16))
        self.assertEqual(bytes(puffer)[20:20 + len(utf16)], utf16)
        self.assertEqual(bytes(puffer)[20 + len(utf16):], b'\0\0')
        with self.assertRaises(cloud.CloudFehler):
            cloud._rename_puffer('C:\\Studio\\' + ziel, root_handle=0x1234)


class WerkstattRoute(unittest.TestCase):
    def test_zweitstart_belegt_port_vor_werkstatt_und_fehler_gibt_port_frei(self):
        with tempfile.TemporaryDirectory() as tmp:
            datei = Path(tmp, 'config.json')
            with dienst.Server(('127.0.0.1', 0), server.Anfrage) as bereits:
                port = bereits.server_address[1]
                datei.write_text(json.dumps({'port': port}), encoding='utf-8')
                with mock.patch.object(server, 'APP_ORDNER', tmp), mock.patch.object(server, 'Werkstatt') as aufbau:
                    with self.assertRaises(OSError):
                        server.main()
                    aufbau.assert_not_called()
            with mock.patch.object(server, 'APP_ORDNER', tmp), \
                    mock.patch.object(server, 'Werkstatt', side_effect=ValueError('Aufbaufehler')):
                with self.assertRaisesRegex(ValueError, 'Aufbaufehler'):
                    server.main()
            with dienst.Server(('127.0.0.1', port), server.Anfrage):
                pass

    def test_route_schutz_und_koerpergrenze_vor_lesen(self):
        anfrage = server.Anfrage.__new__(server.Anfrage)
        anfrage.path = '/api/studio/cloud'
        anfrage.server = mock.Mock(server_address=('127.0.0.1', 12345))
        anfrage._senden = mock.Mock()
        anfrage._json_lesen = mock.Mock(return_value={'aktion': 'einrichten'})
        anfrage.werkstatt = mock.Mock()
        anfrage.werkstatt.studio.cloud_aktion.return_value = (200, {'ok': True})
        richtig = {'Host': '127.0.0.1:12345', 'Origin': 'http://127.0.0.1:12345',
                   'X-Werkstatt': '1', 'Content-Length': '20'}
        for kopf, code in ((dict(richtig, Origin='https://fremd.example'), 403),
                           ({k: v for k, v in richtig.items() if k != 'X-Werkstatt'}, 403),
                           (dict(richtig, **{'Content-Length': '65537'}), 413)):
            anfrage.headers = kopf
            anfrage.do_POST()
            self.assertEqual(anfrage._senden.call_args.args[0], code)
            anfrage._json_lesen.assert_not_called()
        anfrage.headers = richtig
        anfrage.do_POST()
        anfrage._json_lesen.assert_called_once_with(65536)
        anfrage.werkstatt.studio.cloud_aktion.assert_called_once_with({'aktion': 'einrichten'})
        anfrage.path = '/api/studio/cloud?id=test'
        anfrage.do_GET()
        anfrage.werkstatt.studio.cloud_aktion.assert_called_with(aid='test')

    def test_browser_cloud_bearbeiten_formular_und_grossansicht(self):
        self._browser_cloud_szenario('formular')

    def test_browser_ersatz_angebot_verfaellt_bei_geaenderten_vorlagen(self):
        self._browser_cloud_szenario('ersatz')

    def test_browser_ersatz_angebot_verfaellt_beim_entfernen_des_originals(self):
        self._browser_cloud_szenario('original')

    def test_browser_exakter_bibliothekspfad_hat_vorrang_mehrdeutiger_pfad_wird_abgelehnt(self):
        self._browser_cloud_szenario('mehrdeutig')

    def test_browser_wiederholung_prueft_kanonische_datei_im_frischen_bibliotheksstand(self):
        self._browser_cloud_szenario('wiederholen')

    def test_browser_spaeteres_angebot_prueft_bibliothek_erneut_und_wartet_nur_einmal(self):
        self._browser_cloud_szenario('spaeter')

    def test_s4_browser_cloud_video_formular_angebot_und_wiederholung(self):
        self._browser_cloud_szenario('video')

    def test_s4_browser_cloud_video_detail_und_folgeaktionen(self):
        self._browser_cloud_szenario('videoDetail')

    def _browser_cloud_szenario(self, szenario):
        node = shutil.which('node')
        if not node:
            self.skipTest('Node fehlt')
        datei = Path(studio.__file__).with_name('web') / 'studio.js'
        code = r'''
const assert = require('node:assert/strict');
const src = require('node:fs').readFileSync(process.argv[2], 'utf8');
const vm = require('node:vm');
const felder = new Map();
let letzterKlick;
const knoten = (tag, attrs = {}, ...kinder) => {
  const listener = new Map();
  const e = {
    tag, attrs, value: '', dataset: {}, style: {}, className: attrs.class || '',
    replaceChildren(...ks) { this.children = ks; }, append(...ks) { this.children.push(...ks); },
    get options() { return this.children; },
    get selectedOptions() { return this.options.filter((o) => o.value === this.value); },
    querySelectorAll: () => [], focus() {}, setSelectionRange() {}, scrollIntoView() {},
    getBoundingClientRect: () => ({ width: 100, height: 100 }),
    closest: (sel) => sel === 'label' ? e.label : null,
    setAttribute: (name, value) => { attrs[name] = value; }, getAttribute: (name) => attrs[name],
    classList: { toggle() {}, contains: (klasse) => e.className.split(' ').includes(klasse) },
    showModal() { this.open = true; }, close() { this.open = false; this.fire('close'); },
    addEventListener(art, fn) { listener.set(art, [...(listener.get(art) || []), fn]); },
    fire(art, daten) {
      const ev = { target: this, currentTarget: this, preventDefault() {}, stopPropagation() {}, ...daten };
      return Promise.all([this['on' + art], ...(listener.get(art) || [])].filter(Boolean).map((fn) => fn(ev)));
    },
    click() { if (!this.disabled) return letzterKlick = this.fire('click'); },
    children: kinder, textContent: attrs.text ?? kinder.filter((k) => typeof k === 'string').join(''),
    ...attrs,
  };
  if (attrs.id) felder.set('#' + attrs.id, e);
  return e;
};
const elem = (name) => {
  if (name === '#dialog video') return null;
  if (!felder.has(name)) felder.set(name, Object.assign(knoten('element'), { label: {} }));
  return felder.get(name);
};
const radios = ['bild', 'bearbeiten', 'freistellen', 'video_szenen', 'video_text', 'video_bild', 'video_referenz']
  .map((value) => knoten('input', { value }));
for (const r of radios) Object.defineProperty(r, 'checked', {
  get: () => aktuellerModus === r.value, set: (an) => { if (an) aktuellerModus = r.value; },
});
let aktuellerModus = 'bild';
const document = knoten('document');
document.querySelector = (sel) => {
  if (sel === 'input[name="st-art"]:checked') return radios.find((r) => r.checked);
  const art = sel.match(/^input\[name="st-art"\]\[value="([^"]+)"\]$/)?.[1];
  return art ? radios.find((r) => r.value === art) : elem(sel);
};
document.querySelectorAll = (sel) => sel === 'input[name="st-art"]' ? radios : [];
const kontext = { document, window: {}, $: elem, h: knoten, clearTimeout() {}, setTimeout() {},
  console, assert, szenario: process.argv[3], klickFertig: () => letzterKlick,
  naechsteRunde: () => new Promise(setImmediate), failed: () => { process.exitCode = 1; } };
vm.runInNewContext(src + `
const eingaben = [];
const studioEingaben = [];
const pruefAufrufe = [];
const bibAufrufe = [];
let bibServer;
let bibOffline = false;
let bibWarte;
let warte;
let ersatzArt;
const normWin = (s) => s.replace(/\\\\/g, '/').replace(/[A-ZÄÖÜ]/g, (c) => c.toLowerCase());
function api(pfad, daten) {
  if (pfad === '/api/studio') {
    studioEingaben.push(daten);
    return Promise.resolve({});
  }
  if (pfad.startsWith('/api/studio/bibliothek')) {
    assert.equal(pfad, '/api/studio/bibliothek?neu=1');
    assert.equal(daten, undefined);
    bibAufrufe.push(pfad);
    if (bibOffline) return Promise.reject(new Error('offline'));
    const antwort = { eintraege: [...bibServer], stand: bibAufrufe.length };
    return bibWarte ? new Promise((resolve) => { bibWarte = () => resolve(antwort); }) : Promise.resolve(antwort);
  }
  assert.equal(pfad, '/api/studio/cloud');
  if (daten.aktion === 'vorlagen_pruefen') {
    pruefAufrufe.push(daten.pfade);
    const pfade = Object.fromEntries(daten.pfade.map((p) => [
      p, bibServer.find((e) => normWin(e.pfad) === normWin(p))?.pfad ?? null,
    ]));
    return Promise.resolve({ pfade });
  }
  assert.ok(['angebot', 'ersatz_angebot'].includes(daten.aktion));
  eingaben.push(daten);
  const anzahl = daten.anzahl ?? 1;
  const art = daten.art ?? ersatzArt;
  const modell = daten.modell_id === kling.id || ersatzArt ? kling : daten.modell_id === seedance.id ? seedance : nano;
  const antwort = {
    id: 'a' + eingaben.length, modell: modell.name, art, anzahl, preis_art: 'fest', hinweis_annahme: modell === kling,
    reservier_betrag: modell === kling ? 212.5 : modell === seedance ? 315 : 18 * anzahl,
    ablauf: Date.now() / 1000 + 300, vorlagen: [], usd_je_credit: .005,
  };
  return warte ? new Promise((resolve) => { warte = () => resolve(antwort); }) : Promise.resolve(antwort);
}
stAktualisieren = async () => {};
const nano = { id: 'nano-banana-pro', name: 'Nano Banana Pro', sichtbar: true, arten: ['bild', 'bearbeiten'],
  formate: ['quadrat', 'hoch45'], max_vorlagen: 2, anzahl_max: 3, standard: '2k',
  stufen: [{ id: '2k', name: '2K' }, { id: 'andere', name: 'Andere Stufe' }] };
const seedream = { ...nano, id: 'seedream-5-5', name: 'Seedream 5.5', arten: ['bild'], max_vorlagen: 0 };
const kling = { ...nano, id: 'kling-4-0', name: 'Kling 4.0', arten: ['video_bild'], anzahl_max: 1,
  formate: ['breit', 'hoch', 'quadrat'], standard: '1080p_5s', stufen: [{ id: '1080p_5s', name: '1080p · 5 s' }] };
const seedance = { ...kling, id: 'seedance-2-5', name: 'Seedance 2.5', arten: ['video_text', 'video_bild'],
  format_mit_startbild: 'adaptive', standard: '720p_5s_ton', stufen: [{ id: '720p_5s_ton', name: '720p · 5 s · mit Ton' }] };
const formate = [{ id: 'quadrat', breite: 1024, hoehe: 1024, standard: true }];
const videoCfg = { fps: 24, max_referenzbilder: 3, max_clips: 3, qualitaet: [{ schritte: 20, name: 'Beste', standard: true }],
  formate: [{ id: 'quadrat', name: 'Quadrat', breite: 1024, hoehe: 1024, standard: true },
    { id: 'breit', name: 'Breit', breite: 960, hoehe: 544 },
    { id: 'hoch', name: 'Hoch', breite: 544, hoehe: 960 },
    { id: 'hoch_nativ', name: 'Hoch (nativ)', breite: 768, hoehe: 1344 }],
  laengen: [{ bilder: 124, name: '5 s', standard: true }] };
ST.stand = {
  comfy: { laeuft: false }, projekte: [],
  einstellungen: { cloud_zustand: 'bereit', cloud_verfuegbar: true, cloud_modelle: [nano, seedream],
    max_vorlagen: 1, formate, video: videoCfg, qualitaet: [], details_verfuegbar: true, sekunden_je_schritt: 1 },
};
ST.modus = 'bild';
const a = { pfad: 'Praxis/Team.png', zeit: 10, medium: 'bild' };
const b = { pfad: 'Projekt/b.png', zeit: 20, medium: 'bild' };
bibServer = [a, b];
ST.bib = { eintraege: [...bibServer] };
const vorlage = (e) => ({ art: 'bibliothek', pfad: e.pfad, rolle: 'vorlage' });
const bearbeitung = (v) => ({ pfad: 'Praxis/Bearbeitet-c_test_1.png', projekt: 'Praxis',
  info: { art: 'bearbeiten', anbieter: 'kie.ai', prompt: 'Heller', bildformat: 'quadrat',
    vorlagen: [v], cloud: { modell_id: nano.id, stufe: '2k', hochgeladen: [{ pfad: v.pfad }] } } });
function optionen(sel, werte, wert) {
  $(sel).replaceChildren(...werte.map((v) => option(v, v)));
  $(sel).value = wert;
}
const modus = async (art) => {
  const damit = document.querySelectorAll('input[name="st-art"]').find((r) => r.value === art);
  damit.checked = true;
  await damit.fire('change');
};
const knotenUnter = (e) => (e.children || []).filter(Boolean).flatMap((k) => [k, ...knotenUnter(k)]);
const textUnter = (e) => [e, ...knotenUnter(e)].map((k) => typeof k === 'string' ? k : k.textContent).join(' ');
const meldung = () => textUnter($('#st-rueck'));
const auswahl = async (modell) => {
  $('#st-rechnen-mit').value = modell;
  await $('#st-rechnen-mit').fire('change');
};
const taste = async (key) => { $('#dialog').open = true; await document.fire('keydown', { key }); await klickFertig(); };
const chipKnopf = (zeichen) => knotenUnter($('#st-vorlagen-feld')).find((k) => k.textContent === zeichen);
optionen('#st-format', ['quadrat', 'hoch45', 'banner31', 'panorama41', 'eigen'], 'banner31');
optionen('#st-anzahl', ['1', '2', '3', '4'], '4');
$('#st-groesse').value = 'vorlage';
$('#st-prompt').value = 'Blatt';

async function formularUndGrossansicht() {
  await auswahl(nano.id);
  assert.equal($('#st-format').value, 'quadrat');
  assert.equal($('#st-anzahl').value, '3');
  assert.equal($('#st-anzahl').options.at(-1).disabled, true);
  await cloudAngebotHolen();
  assert.equal(eingaben.at(-1).art, 'bild');
  assert.equal(eingaben.at(-1).anzahl, 3);
  await modus('bearbeiten');
  assert.equal(ST.cloudAngebot, null);
  assert.equal(ST.cloudModell, nano.id);
  for (const id of ['#st-rechnen-mit-feld', '#st-format-feld', '.st-variation', '#st-anzahl-feld']) {
    assert.equal($(id).hidden, false, id);
  }
  for (const id of ['#st-details-feld', '#st-genau-feld', '#st-groesse-feld', '#st-eigen',
      '#st-durchsichtig-feld', '#st-unzensiert-feld', '#st-ausformulieren-feld', '#st-variation-tipp', '#st-variation']) {
    assert.equal($(id).hidden, true, id);
  }
  assert.equal($('#st-zufall').closest('label').hidden, true);
  assert.equal($('#st-qualitaet').closest('label').hidden, true);
  assert.equal($('#st-format').options.slice(2).every((o) => o.disabled), true);
  const bereich = () => textUnter($('#st-vorlagen-feld'));
  assert.match(bereich(), /Vorlagen werden zu kie.ai hochgeladen und dort einige Tage gespeichert. Keine Patientenbilder. Fotos vorher im Studio als PNG ablegen./);
  assert.doesNotMatch(bereich(), /Aus Datei/);
  await cloudAngebotHolen();
  assert.match(meldung(), /mindestens eine PNG-Vorlage/);
  ST.vorlagen = [{ ...vorlage(a), art: 'datei' }];
  await cloudAngebotHolen();
  assert.match(meldung(), /nur PNG-Vorlagen aus der Studio-Bibliothek/);
  ST.vorlagen = [{ ...vorlage(a), pfad: 'a.jpg' }];
  await cloudAngebotHolen();
  assert.match(meldung(), /nur PNG-Vorlagen aus der Studio-Bibliothek/);
  assert.equal(eingaben.length, 1);
  ST.vorlagen = [];
  assert.equal(vorlageDazu(vorlage(a)), true);
  await cloudAngebotHolen();
  assert.equal(eingaben.at(-1).art, 'bearbeiten');
  assert.equal(eingaben.at(-1).vorlagen[0].pfad, a.pfad);
  assert.equal(vorlageDazu(vorlage(b)), true);
  assert.equal(ST.cloudAngebot, null);
  assert.equal(vorlageDazu(vorlage({ pfad: 'dritte.png' })), false);
  ST.vorlagen.push(vorlage({ pfad: 'dritte.png' }));
  formAnpassen();
  assert.match(bereich(), /Vorlagen entfernen/);
  await cloudAngebotHolen();
  assert.match(meldung(), /erlaubt bis zu 2/);
  assert.equal(ST.vorlagen.length, 3);
  ST.vorlagen.pop();
  formAnpassen();
  await cloudAngebotHolen();
  $('#st-anzahl').value = '2';
  await $('#st-anzahl').fire('change');
  assert.equal(ST.cloudAngebot, null);
  await cloudAngebotHolen();
  assert.equal(eingaben.at(-1).anzahl, 2);
  await knotenUnter($('#st-vorlagen-feld')).find((k) => k.textContent === '↑').click();
  assert.equal(ST.cloudAngebot, null);
  assert.equal(ST.vorlagen[0].pfad, b.pfad);
  warte = true;
  const holt = cloudAngebotHolen();
  await naechsteRunde();
  assert.equal(typeof warte, 'function');
  await knotenUnter($('#st-vorlagen-feld')).find((k) => k.textContent === '×').click();
  warte();
  await holt;
  warte = false;
  assert.equal(ST.cloudAngebot, null);
  for (const [id, wert, event] of [['#st-format', 'hoch45', 'change'], ['#st-projekt', 'Neu', 'change'],
      ['#st-prompt', 'Wind', 'input'], ['#st-cloud-stufe', 'andere', 'change']]) {
    await cloudAngebotHolen();
    assert.ok(ST.cloudAngebot);
    $(id).value = wert;
    await $(id).fire(event);
    await $('.st-form').fire(event, { target: $(id) });
    assert.equal(ST.cloudAngebot, null, id);
  }
  await modus('bild');
  assert.equal(ST.cloudModell, nano.id);
  await auswahl(seedream.id);
  await cloudAngebotHolen();
  await modus('bearbeiten');
  assert.equal(ST.cloudAngebot, null);
  assert.equal(ST.cloudModell, '');
  ST.vorlagen = [];
  formAnpassen();
  assert.match(bereich(), /Aus Datei/);
  await auswahl(nano.id);
  await modus('freistellen');
  assert.equal(ST.cloudModell, '');
  assert.equal($('#st-rechnen-mit-feld').hidden, true);

  const e = { pfad: 'Projekt/Bearbeitet-c_test_1.png', name: 'Bearbeitet', projekt: 'Projekt', zeit: 30, medium: 'bild',
    info: { art: 'bearbeiten', anbieter: 'kie.ai', herkunft: 'studio', prompt: 'Blatt heller', zusatz: 'Look',
      bildformat: 'hoch45', vorlagen: [vorlage(a), vorlage(b)],
      cloud: { modell_id: nano.id, stufe: 'andere', hochgeladen: [{ pfad: a.pfad }, { pfad: b.pfad }] } } };
  ST.liste = [e];
  detailOeffnen(e.pfad);
  const bild = knotenUnter($('#dialog')).find((k) => k.tag === 'img');
  await taste('v');
  assert.equal(bild.src, dateiUrl(a));
  await taste('v');
  assert.equal(bild.src, dateiUrl(e));
  ST.vorlagen = [vorlage({ pfad: 'Alt.png' })];
  const vorher = eingaben.length;
  await taste('m');
  assert.equal(eingaben.length, vorher);
  assert.equal(stArt(), 'bearbeiten');
  assert.equal($('#st-anzahl').value, '1');
  assert.equal($('#st-cloud-stufe').value, 'andere');
  assert.equal(ST.vorlagen.map((v) => v.pfad).join(','), [a.pfad, b.pfad].join(','));
  detailOeffnen(e.pfad);
  await taste('n');
  assert.equal(eingaben.length, vorher + 1);
  assert.equal(eingaben.at(-1).vorlagen.map((v) => v.pfad).join(','), [a.pfad, b.pfad].join(','));
  assert.equal(eingaben.at(-1).anzahl, 1);
  assert.equal(eingaben.at(-1).prompt, 'Blatt heller');
  assert.equal(eingaben.at(-1).zusatz, 'Look');
  assert.equal(eingaben.at(-1).format, 'hoch45');
  e.info.vorlagen = [];
  detailOeffnen(e.pfad);
  await $('#st-detail-wiederholen').click();
  assert.equal(eingaben.length, vorher + 2);
  assert.equal(eingaben.at(-1).vorlagen[0].pfad, a.pfad);
  bibServer = [a];
  detailOeffnen(e.pfad);
  await taste('n');
  assert.ok(meldung().includes('Vorlage fehlt in der Bibliothek: Projekt/b.png'));
  e.info.cloud.hochgeladen = [{ name: 'Alt.png' }];
  await cloudWiederFormular(e, true);
  assert.match(meldung(), /Bibliothekspfade fehlen/);
  assert.equal(eingaben.length, vorher + 2);
}

async function ersatzAngebot() {
  await auswahl(nano.id);
  await modus('bearbeiten');
  const aenderungen = [
    { vorlagen: [a, b], aendern: () => chipKnopf('×').click() },
    { vorlagen: [a], aendern: () => chipKnopf('×').click() },
    { vorlagen: [a], aendern: () => vorlageDazu(vorlage(b)) },
    { vorlagen: [a, b], aendern: () => chipKnopf('↑').click() },
    { vorlagen: [a], aendern: () => {
      $('#st-anzahl').value = '2';
      return $('#st-anzahl').fire('change');
    } },
  ];
  await pruefeErsatzAenderungen(aenderungen);
}

async function ersatzOriginal() {
  await modus('freistellen');
  await pruefeErsatzAenderungen([
    { vorlagen: [a], aendern: () => chipKnopf('×').click() },
    { vorlagen: [a], aendern: () => { $('#st-motiv').value += 'a'; formAnpassen(); } },
    { vorlagen: [a], aendern: () => { $('#st-stelle').value += 'b'; $('#st-stelle').fire('input'); } },
  ], 'original');
  await modus('video_szenen');
  await pruefeErsatzAenderungen([
    { vorlagen: [a], aendern: () => $('#st-szene-dazu').click() },
    { vorlagen: [a], aendern: () => knotenUnter($('#st-szenen-liste')).find((k) => k.textContent === '×').click() },
    { vorlagen: [a], aendern: () => {
      const feld = knotenUnter($('#st-szenen-liste')).find((k) => k.tag === 'textarea');
      feld.value = 'Szene geändert';
      return feld.fire('input');
    } },
  ], 'start');
}

async function pruefeErsatzAenderungen(aenderungen, rolle = 'vorlage') {
  for (const laeuft of [false, true]) {
    for (const { vorlagen, aendern } of aenderungen) {
      ST.vorlagen = vorlagen.map((e) => ({ ...vorlage(e), rolle }));
      $('#st-anzahl').value = '1';
      formAnpassen();
      warte = laeuft;
      const holt = cloudAngebotHolen('alter-auftrag');
      assert.equal(eingaben.at(-1).aktion, 'ersatz_angebot');
      assert.equal(eingaben.at(-1).id, 'alter-auftrag');
      if (laeuft) {
        assert.equal(ST.cloudAnfrageForm, cloudFormSnapshot());
      } else {
        await holt;
        assert.equal(ST.cloudAngebot.ersatz, 'alter-auftrag');
        assert.equal($('#st-cloud-bestellen').hidden, false);
      }
      await aendern();
      assert.equal($('#st-cloud-bestellen').hidden, true);
      assert.equal(ST.cloudAngebot, null);
      assert.match($('#st-cloud-angebot-text').textContent, /verfallen/);
      if (laeuft) {
        warte();
        await holt;
        assert.equal(ST.cloudAngebot, null);
        assert.equal($('#st-cloud-bestellen').hidden, true);
      }
    }
  }
}

async function mehrdeutigeBibliothekspfade() {
  const gross = { ...a, pfad: 'Praxis/MASSE.png' };
  const exakt = { ...a, pfad: 'Praxis/Maße.png' };
  bibServer = [gross, exakt];
  await auswahl(nano.id);
  await modus('bearbeiten');
  vorlageDazu(vorlage(exakt));
  await cloudAngebotHolen();
  assert.equal(eingaben[0].vorlagen[0].pfad, exakt.pfad);
  assert.equal(pruefAufrufe.length, 0);
  const kleinMasse = { ...exakt, pfad: 'Praxis/masse.png' };
  ST.vorlagen = [vorlage(kleinMasse)];
  formAnpassen();
  await cloudAngebotHolen();
  assert.equal(pruefAufrufe.length, 1);
  assert.equal(eingaben[1].vorlagen[0].pfad, gross.pfad);

  // Gelöschte Datei „Maße.png“ darf niemals auf eine verbleibende „Masse.png“ umgebogen werden.
  bibServer = [{ ...a, pfad: 'Praxis/Masse.png' }];
  ST.vorlagen = [vorlage(exakt)];
  formAnpassen();
  await cloudAngebotHolen();
  assert.ok(meldung().includes('Vorlage fehlt in der Bibliothek: Praxis/Maße.png'));
  assert.equal(eingaben.length, 2);
  assert.equal($('#st-cloud-bestellen').hidden, true);
  await cloudWiederFormular(bearbeitung(vorlage(exakt)), true);
  assert.ok(meldung().includes('Vorlage fehlt in der Bibliothek: Praxis/Maße.png'));
  assert.equal(eingaben.length, 2);
  assert.equal($('#st-cloud-bestellen').hidden, true);
}

async function frischeBibliothek() {
  await auswahl(nano.id);
  await modus('bearbeiten');
  const alt = { ...vorlage(a), pfad: 'praxis/team.PNG' };
  const e = bearbeitung(alt);
  ST.vorlagen = [{ ...alt }];
  await cloudAngebotHolen();
  assert.equal(eingaben[0].vorlagen[0].pfad, a.pfad);
  assert.equal(bibAufrufe.length, 1);
  const laden = stBibLaden;
  const alterBestand = { eintraege: [b] };
  ST.bib = alterBestand;
  stBibLaden = async (neu) => {
    const frisch = await laden(neu);
    assert.equal(ST.bib, frisch);
    ST.bib = alterBestand; // Ältere Abfrage trifft nach dem frischen Bibliotheksabruf ein.
    return frisch;
  };
  await cloudWiederFormular(e, true);
  stBibLaden = laden;
  assert.equal(bibAufrufe.length, 2);
  assert.equal(ST.vorlagen[0].pfad, a.pfad);
  assert.equal(eingaben[1].vorlagen[0].pfad, a.pfad);
  bibServer = [b];
  const altStand = { eintraege: [a] };
  stBibLaden = async (neu) => {
    const frisch = await laden(neu);
    ST.bib = altStand; // Gleichzeitig eingetroffene Antwort einer älteren Abfrage.
    return frisch;
  };
  await cloudWiederFormular(e, true);
  stBibLaden = laden;
  assert.equal(bibAufrufe.length, 3);
  assert.ok(meldung().includes('Vorlage fehlt in der Bibliothek: praxis/team.PNG'));
  assert.equal(eingaben.length, 2);
  assert.equal($('#st-cloud-bestellen').hidden, true);
  ST.bib = { eintraege: [a] };
  bibOffline = true;
  await cloudWiederFormular(e, true);
  assert.equal(bibAufrufe.length, 4);
  assert.match(meldung(), /Bibliothek konnte nicht aktualisiert werden/);
  assert.equal(eingaben.length, 2);
}

async function spaeteresAngebot() {
  await mitAenderungen(bearbeitung(vorlage(a)));
  assert.equal(bibAufrufe.length, 1);
  assert.equal(ST.vorlagen[0].pfad, a.pfad);
  assert.equal(eingaben.length, 0);
  bibServer = [b];
  await $('#st-erstellen').click();
  assert.equal(bibAufrufe.length, 2);
  assert.ok(meldung().includes('Vorlage fehlt in der Bibliothek: Praxis/Team.png'));
  assert.equal(eingaben.length, 0);
  assert.equal(ST.cloudHolt, false);

  bibServer = [a];
  bibWarte = true;
  const holt = $('#st-erstellen').click();
  assert.equal(ST.cloudHolt, true);
  assert.equal($('#st-erstellen').disabled, true);
  await cloudAngebotHolen();
  assert.equal(bibAufrufe.length, 3);
  await chipKnopf('×').click();
  bibWarte();
  await holt;
  assert.equal(ST.cloudHolt, false);
  assert.equal(ST.cloudAngebot, null);
  assert.equal($('#st-cloud-bestellen').hidden, true);
  assert.equal(eingaben.length, 0);
}

function cloudVideo(modell, art, vorlagen = []) {
  return { pfad: 'Projekt/Video-c_test_1.mp4', name: 'Ein Clip', zeit: 10, medium: 'video', projekt: 'Projekt',
    info: { art, anbieter: 'kie.ai', herkunft: 'studio', prompt: '"Guten Tag"', bildformat: 'breit', vorlagen,
      cloud: { modell_id: modell.id, stufe: modell.standard } } };
}

async function videoFormular() {
  EIN().cloud_modelle.push(kling, seedance);
  EIN().qualitaet = videoCfg.qualitaet; // Für die Rückkehr zum lokalen Bildformular.
  EIN().realismus_verfuegbar = EIN().gesicht_verfuegbar = true;
  const wahl = () => Array.from($('#st-rechnen-mit').options, (o) => o.textContent);
  const format = $('#st-format');
  const unsichtbar = () => {
    for (const id of ['#st-laenge-feld', '#st-realismus-feld', '#st-gesicht-feld', '#st-sprech-zeile',
      '#st-video-tipp', '#st-anzahl-feld', '#st-sprech-hinweis', '.st-variation']) {
      assert.equal($(id).hidden, true, id);
    }
    assert.equal($('#st-anzahl').value, '1');
    assert.equal($('#st-sprech-hinweis').children.length, 0);
  };
  await modus('video_text');
  assert.deepEqual(wahl(), ['Lokal (MiniMax-H3)', 'Seedance 2.5']);
  $('#st-anzahl').value = '4';
  $('#st-sprech-hinweis').append(h('p', { text: 'Alter Hinweis' }));
  await auswahl(seedance.id);
  unsichtbar();
  assert.equal($('#st-format-feld').hidden, false);
  assert.doesNotMatch($('#st-schaetzung').textContent, /adaptive/);

  await cloudWiederFormular(cloudVideo(seedance, 'video_text'), true);
  assert.equal(eingaben.at(-1).art, 'video_text');
  assert.equal(eingaben.at(-1).format, 'breit');
  assert.equal(eingaben.at(-1).vorlagen, undefined);
  assert.equal(bibAufrufe.length, 0);
  assert.match(meldung(), /anderes Video/);

  await modus('video_bild');
  assert.deepEqual(wahl(), ['Lokal (MiniMax-H3)', 'Kling 4.0', 'Seedance 2.5']);
  assert.equal($('#st-format-feld').hidden, true);
  assert.equal($('#st-schaetzung').textContent, 'Seitenverhältnis folgt automatisch dem Startbild (adaptive).');
  await auswahl('');
  assert.equal($('#st-laenge-feld').hidden, false);
  assert.equal($('#st-realismus-feld').hidden, false);
  assert.equal($('#st-gesicht-feld').hidden, false);
  assert.equal($('#st-sprech-zeile').hidden, false);
  assert.equal($('#st-video-tipp').hidden, false);
  format.value = 'hoch_nativ';
  await auswahl(kling.id);
  assert.equal(format.value, 'hoch');
  assert.equal(format.selectedOptions[0].textContent, 'Hoch 9:16');
  unsichtbar();
  const bereich = () => textUnter($('#st-vorlagen-feld'));
  assert.match(bereich(), /Startbild/);
  assert.match(bereich(), /Als Endbild/);
  assert.match(bereich(), /Keine Patientenbilder/);
  assert.doesNotMatch(bereich(), /Aus Datei/);
  const start = { ...vorlage(a), rolle: 'start' };
  const ende = { ...vorlage(b), rolle: 'ende' };
  ST.vorlagen = [ende];
  await cloudAngebotHolen();
  assert.match(meldung(), /Bitte zuerst ein PNG-Startbild/);
  ST.vorlagen = [{ ...start, pfad: 'Start.jpg' }, ende];
  await cloudAngebotHolen();
  assert.match(meldung(), /nur PNG-Bilder aus der Studio-Bibliothek/);
  assert.equal(bibAufrufe.length, 0);
  assert.equal(eingaben.length, 1);
  ST.vorlagen = [ende, start];
  bibWarte = true;
  const wartet = cloudAngebotHolen();
  cloudAngebotVerwerfen();
  bibWarte();
  await wartet;
  bibWarte = false;
  assert.equal(eingaben.length, 1);
  await cloudAngebotHolen();
  assert.equal(eingaben.at(-1).format, 'hoch');
  assert.equal(JSON.stringify(eingaben.at(-1).vorlagen), JSON.stringify([start, ende]));
  assert.match(textUnter($('#st-cloud-angebot-text')), /Kling 4.0 · 1 Video · 212,5 Credits/);
  assert.ok(textUnter($('#st-cloud-angebot-text')).includes('Wird bei Annahme sofort berechnet (Abbrechen erstattet nichts)'));
  const e = cloudVideo(kling, 'video_bild', [ende, start]);
  assert.equal(vorlagenText(e.info), 'Endbild: b.png, Startbild: Team.png');
  await cloudWiederFormular(e, true);
  assert.equal(eingaben.length, 3);
  assert.equal(JSON.stringify(eingaben.at(-1).vorlagen), JSON.stringify([start, ende]));
  assert.match(meldung(), /anderes Video/);
  await cloudWiederFormular(cloudVideo(kling, 'video_bild', [ende]), true);
  assert.match(meldung(), /Bitte zuerst ein PNG-Startbild/);
  bibServer = [b];
  await cloudWiederFormular(e, true);
  assert.ok(meldung().includes('Vorlage fehlt in der Bibliothek: Praxis/Team.png'));
  assert.equal(eingaben.length, 3);

  await modus('bild');
  assert.equal(wahl()[0], 'Lokal (Qwen-Image 2.1)');
  ersatzArt = 'video_bild';
  await cloudAngebotHolen('alter-clip');
  assert.match(textUnter($('#st-cloud-angebot-text')), /1 Video/);
}

async function videoGrossansicht() {
  Object.assign(EIN(), { hochrechnen_verfuegbar: true, zeitlupe_verfuegbar: true,
    video_freistellen_verfuegbar: true, gesicht_verfuegbar: true });
  const e = cloudVideo(kling, 'video_bild');
  const alle = ['Gesicht verbessern', 'Hochrechnen 1080p', 'Zeitlupe 1,5×', 'Zeitlupe 2×',
    'Person freistellen', 'Als Referenz-Clip', 'Verlängern …', 'Schleife schließen …', 'Verbinden …',
    'Davor setzen …', 'Als Clip danach'];
  const hilfe = ['Zeitlupe 1,5×', 'Zeitlupe 2×', 'Person freistellen'];
  const davon = ['Davor setzen …', 'Als Clip danach'];
  const ausgang = ['Verlängern …', 'Schleife schließen …', 'Verbinden …'];
  Object.assign(e.info, { breite: 1912, hoehe: 1084, laenge_bilder: 150, fps: 30, dauer_s: 5, hat_ton: false });
  ST.liste = [e];
  const text = () => textUnter($('#dialog'));
  const enthalten = (erwartet) => {
    detailOeffnen(e.pfad);
    const buttons = knotenUnter($('#dialog')).filter((k) => k.tag === 'button').map((k) => k.textContent);
    for (const knopf of alle) assert.equal(buttons.includes(knopf), erwartet.includes(knopf), knopf);
  };
  ST.liste = [{ ...e, name: 'Video-c_test_1.mp4', info: null }];
  enthalten([]);
  assert.equal(studioEingaben.length, 0);
  assert.equal(wiederholbar(ST.liste[0]), 'Die Cloud-Einstellungen fehlen.');
  ST.liste = [e];
  enthalten([]);
  for (const gruppe of ['Bearbeiten:', 'Verwenden:', 'Weiterführen:']) assert.ok(!text().includes(gruppe));
  assert.ok(text().includes('5 s (150 Bilder · 30 Bilder/s · ohne Ton)'));
  assert.match(textUnter(eintragKachel(e)), /Video · 5 s/);
  ST.bib = { eintraege: [e] };
  ST.referenz.ton = true;
  e.info.lokal_folge = { referenz_clip: true };
  enthalten(['Als Referenz-Clip']);
  await knotenUnter($('#dialog')).find((k) => k.textContent === 'Als Referenz-Clip').click();
  assert.equal(ST.referenz.ton, false);
  assert.match(textUnter($('#st-vorlagen-feld')), /Clip ohne Ton/);
  Object.assign(e.info, { laenge_bilder: 121, fps: 24, dauer_s: 5.042, hat_ton: true,
    lokal_folge: { zeitlupe_15: true, zeitlupe_2: true, freistellen: true, referenz_clip: true } });
  enthalten([...hilfe, 'Als Referenz-Clip']);
  assert.ok(text().includes('5 s (121 Bilder · 24 Bilder/s · mit Ton)'));
  assert.doesNotMatch(text(), /Weiterführen:/);
  e.info.lokal_folge = { weiter: true, zeitlupe_15: true };
  enthalten([...davon, 'Zeitlupe 1,5×']);
  assert.doesNotMatch(text(), /Verwenden:/);
  Object.assign(e.info.lokal_folge, { weiter_ausgang: true, hochrechnen: true, zeitlupe_2: true,
    freistellen: true, referenz_clip: true });
  enthalten([...hilfe, ...davon, ...ausgang, 'Als Referenz-Clip', 'Hochrechnen 1080p']);
}

({ formular: formularUndGrossansicht, ersatz: ersatzAngebot, original: ersatzOriginal,
  mehrdeutig: mehrdeutigeBibliothekspfade, wiederholen: frischeBibliothek, spaeter: spaeteresAngebot,
  video: videoFormular, videoDetail: videoGrossansicht })[szenario]()
  .catch((err) => { console.error(err); failed(); });
`, kontext);
'''
        r = subprocess.run([node, '-', str(datei), szenario], input=code, capture_output=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_browser_strg_enter_und_angebot_verfall_ohne_bezahlte_nebenwirkung(self):
        node = shutil.which('node')
        if not node:
            self.skipTest('Node fehlt')
        datei = Path(studio.__file__).with_name('web') / 'studio.js'
        code = r'''
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const src = fs.readFileSync(process.argv[1], 'utf8');
const grenze = src.indexOf("document.addEventListener('keydown'");
assert.equal(grenze + 'document.'.length, src.indexOf("addEventListener('keydown'"));
const felder = new Map();
const elem = (name) => {
  if (!felder.has(name)) felder.set(name, { value: '', hidden: false, disabled: false, replaceChildren() {} });
  return felder.get(name);
};
const document = { querySelector: () => ({ value: 'bild' }) };
const kontext = { document, $: elem, h: () => ({}), clearTimeout() {}, setTimeout() {}, console, assert };
vm.createContext(kontext);
vm.runInContext(src.slice(0, grenze) + `
const calls = [];
const antwort = {
  id: 'eins', modell: 'Nano Banana Pro', anzahl: 1, preis_art: 'fest', reservier_betrag: 18,
  schaetzung_betrag: 18, vorlagen: [], usd_je_credit: .005, ablauf: Date.now() / 1000 + 300,
};
let warte;
function api(pfad, daten) {
  calls.push([pfad, daten]);
  return daten.aktion === 'angebot'
    ? new Promise((resolve) => { warte = resolve; })
    : Promise.resolve({ auftraege: ['a'] });
}
async function stAktualisieren() {}
stMelden = () => {};
const ctrlEnter = () => studioTastenkurz({
  key: 'Enter', ctrlKey: true,
  target: { closest: (sel) => sel === '#st-cloud-angebot' ? {} : null },
  preventDefault: () => calls.push(['preventDefault']),
});
(async () => {
  assert.equal(ST.cloudModell, '');
  ST.cloudModell = 'nano';
  ST.stand = { einstellungen: { cloud_verfuegbar: true,
    cloud_modelle: [{ id: 'nano', sichtbar: true, arten: ['bild'] }] } };
  $('#st-prompt').value = 'Testbild';
  erstellenKnopf();
  assert.equal($('#st-erstellen').disabled, false);
  const erster = ctrlEnter();
  warte(antwort);
  await erster;
  assert.equal(calls[0][0], 'preventDefault');
  assert.equal(calls[1][1].aktion, 'angebot');
  assert.equal($('#st-cloud-bestellen').textContent, 'Für 18 Credits bestellen (Schätzpreis)');
  cloudAngebotVerwerfen();
  assert.equal($('#st-cloud-bestellen').hidden, true);
  assert.match($('#st-cloud-angebot-text').textContent, /verfallen/);
  const zweiter = erstellen();
  cloudAngebotVerwerfen();
  warte(antwort);
  await zweiter;
  assert.equal(ST.cloudAngebot, null);
  const dritter = erstellen();
  warte({ ...antwort, preis_art: 'bis_zu', reservier_betrag: 20 });
  await dritter;
  assert.equal($('#st-cloud-bestellen').textContent,
    'Bestellen · 20 Credits reserviert (tatsächliche Kosten können höher liegen)');
  assert.equal(calls.filter(([, d]) => d?.aktion === 'bestellen').length, 0);
  await cloudBestellen();
  assert.equal(calls.filter(([, d]) => d?.aktion === 'bestellen').length, 1);
})().catch((err) => { console.error(err); failed(); });
`, Object.assign(kontext, { failed: () => { process.exitCode = 1; } }));
'''
        r = subprocess.run([node, '-e', code, str(datei)], capture_output=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_browser_bestellung_erneut_pruefen_sendet_nur_angebot_stand(self):
        node = shutil.which('node')
        if not node:
            self.skipTest('Node fehlt')
        datei = Path(studio.__file__).with_name('web') / 'studio.js'
        code = r'''
const assert = require('node:assert/strict');
const src = require('node:fs').readFileSync(process.argv[1], 'utf8');
const vm = require('node:vm');
const felder = new Map();
const elem = (name) => {
  if (!felder.has(name)) felder.set(name, { value: '', replaceChildren() {} });
  return felder.get(name);
};
const document = { querySelector: () => ({ value: 'bild' }) };
const kontext = { document, $: elem, h: () => ({}), clearTimeout() {}, assert, console, failed: () => { process.exitCode = 1; } };
vm.runInNewContext(src.slice(0, src.indexOf("document.addEventListener('keydown'")) + `
const calls = [];
const meldungen = [];
let res;
let aktualisiert = 0;
const offline = Object.assign(new Error('offline'), { netzfehler: true });
const belegt = Object.assign(new Error('belegt'), { status: 503 });
const keinKauf = { bestellt: false, gueltig: true };
function api(pfad, daten) {
  calls.push([pfad, daten.aktion, daten.angebot_id]);
  return res instanceof Error ? Promise.reject(res) : Promise.resolve(res);
}
async function stAktualisieren() { aktualisiert++; }
stMelden = (text) => meldungen.push(text);
ST.cloudModell = 'nano';
ST.stand = { einstellungen: { cloud_verfuegbar: true,
  cloud_modelle: [{ id: 'nano', sichtbar: true, arten: ['bild'] }] } };
function angebot(id) {
  $('#st-prompt').value = 'Testbild';
  return { id, ablauf: Date.now() / 1000 + 300, form: cloudFormSnapshot(), vorlagen: [],
    preis_art: 'fest', reservier_betrag: 18, usd_je_credit: .005 };
}
(async () => {
  ST.cloudAngebot = angebot('eins');
  res = offline;
  await cloudBestellen();
  assert.equal(ST.cloudBestellungOffen, 'eins');
  assert.equal($('#st-cloud-bestellen').textContent, 'Bestellung erneut prüfen');
  $('#st-prompt').value = 'Geändert nach Netzfehler';
  res = belegt;
  await cloudBestellen();
  assert.equal(ST.cloudBestellungOffen, 'eins');
  res = keinKauf;
  await cloudBestellen();
  assert.equal(ST.cloudBestellungOffen, null);
  assert.equal(ST.cloudAngebot, null);
  assert.equal($('#st-cloud-bestellen').hidden, true);
  assert.equal(meldungen.at(-1), 'Es wurde kein Auftrag angelegt. Bitte ein neues Angebot holen.');
  assert.equal(calls.map(([, aktion]) => aktion).join(','), 'bestellen,angebot_stand,angebot_stand');

  ST.cloudAngebot = angebot('zwei');
  res = offline;
  await cloudBestellen();
  const vorDoppelklick = calls.length;
  res = { bestellt: false, auftraege: [], gueltig: true };
  await cloudBestellen();  // Die Antwort kommt vor dem zweiten Klick.
  await cloudBestellen();
  assert.equal(ST.cloudBestellungOffen, null);
  assert.equal(ST.cloudAngebot, null);
  assert.equal($('#st-cloud-bestellen').hidden, true);
  assert.equal(meldungen.at(-1), 'Es wurde kein Auftrag angelegt. Bitte ein neues Angebot holen.');
  assert.equal(calls.slice(vorDoppelklick).map(([, aktion]) => aktion).join(','), 'angebot_stand');
  assert.equal(aktualisiert, 0);

  ST.cloudAngebot = angebot('drei');
  res = offline;
  await cloudBestellen();
  res = { bestellt: true, auftraege: ['a'], gueltig: false };
  await cloudBestellen();
  assert.equal(calls.at(-1)[1], 'angebot_stand');
  assert.equal(ST.cloudBestellungOffen, null);
  assert.equal(ST.cloudAngebot, null);
  assert.equal(aktualisiert, 1);

  ST.cloudAngebot = { ...angebot('vier'), ablauf: Date.now() / 1000 - 1 };
  ST.cloudBestellungOffen = 'vier';
  res = keinKauf;
  await cloudBestellen();
  assert.equal(calls.at(-1)[1], 'angebot_stand');
  assert.equal(ST.cloudAngebot, null);
})().catch((err) => { console.error(err); failed(); });
`, kontext);
'''
        r = subprocess.run([node, '-e', code, str(datei)], capture_output=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stderr)
