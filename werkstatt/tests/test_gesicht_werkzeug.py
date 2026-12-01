"""CPU-Prüfung mit künstlichem Video, künstlichen Masken und simulierten H3-Bildern."""

import importlib.util
import json
from pathlib import Path
import os
import shutil
import subprocess
import sys
import unittest
from fractions import Fraction
from unittest import mock
import uuid
import wave

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
MEDIEN = all(importlib.util.find_spec(name) is not None for name in ('numpy', 'PIL', 'av'))
if MEDIEN:
    import numpy as np
    from PIL import Image
    import gesicht_werkzeug as w

V = json.loads((TESTS.parent / 'config.json').read_text(encoding='utf-8'))['studio']['video']
FORMATE = [(f['breite'], f['hoehe']) for f in V['formate']]
E = dict(V['gesicht'], formate=[list(m) for m in FORMATE])
MASSE, SEITE, BILDER = (960, 544), E['ausschnitt'], E['bilder']


def testordner(test):
    pfad = TESTS / ('_gesicht-werkzeug-test-' + uuid.uuid4().hex)
    pfad.mkdir()
    test.addCleanup(shutil.rmtree, pfad)
    return pfad


@unittest.skipUnless(MEDIEN, 'Benötigt numpy, Pillow und PyAV aus dem ComfyUI-venv.')
class GeometrieTests(unittest.TestCase):
    def test_marken_rundlauf_und_unveraenderte_aussenpixel_in_sechs_formaten(self):
        self.assertEqual(len(FORMATE), 6)
        for b, h in FORMATE:
            y, x = np.ogrid[0.5:h:1, 0.5:b:1]
            for rand in ('links', 'rechts', 'oben', 'unten'):
                horizontal = rand in ('links', 'rechts')
                spiegeln = rand in ('rechts', 'unten')
                laenge = b if horizontal else h
                for i in range(4):
                    innen = 3.0 + i * 0.25
                    a, c = (laenge - innen if spiegeln else innen), 100.0 + i * 0.25
                    cx, cy = (a, c) if horizontal else (c, a)
                    quer, hoch = (x - cx, y - cy) if horizontal else (y - cy, x - cx)
                    if spiegeln:
                        quer = -quer
                    marke = (180 * np.exp(-(quer ** 2 / 16 + hoch ** 2 / 9)) +
                             70 * np.exp(-((quer - 8) ** 2 / 9 + (hoch - 5) ** 2 / 16)))
                    original = w.bytebild(np.repeat(marke[..., None], 3, axis=2))
                    t = dict(index=i, mitte=[cx, cy], seite=65.75, gewicht=1,
                             maskenrahmen=[cx - 16, cy - 16, 32, 32])
                    with self.subTest(format=(b, h), rand=rand, bild=i):
                        crop = w.bytebild(w.ausschneiden(original, t, SEITE))
                        neu, roi, a_projekt = w.einsetzen(original, crop, t)
                        g = w.gueltigkeit(t, (b, h), SEITE)
                        _, proj = w.rueckprojektion(np.stack((g, g * crop[..., 0]), axis=-1), t, (b, h))
                        rueck = np.divide(proj[..., 1], proj[..., 0], out=np.zeros_like(proj[..., 0]),
                                          where=proj[..., 0] > 0)
                        xs, ys = x[:, roi[1]], y[roi[0], :]
                        punkte = []
                        for flaeche in (original[roi][..., 0], neu[roi][..., 0], rueck):
                            punkte.append(np.array([(flaeche * xs).sum(), (flaeche * ys).sum()]) / flaeche.sum())
                        self.assertLessEqual(max(np.linalg.norm(p - punkte[0]) for p in punkte[1:]), 0.25)
                        crop[g == 0] = (255, 7, 243)
                        np.testing.assert_array_equal(w.einsetzen(original, crop, t)[0], neu)
                        ausserhalb = np.ones((h, b), dtype=bool)
                        ausserhalb[roi] = a_projekt == 0
                        np.testing.assert_array_equal(neu[ausserhalb], original[ausserhalb])

    def test_gueltigkeit_nur_einmal(self):
        t = dict(mitte=[30, 30], seite=64, maskenrahmen=[0, 0, 40, 40])
        g = w.gueltigkeit(t, MASSE, SEITE)
        partiell = (g > 0) & (g < 1)
        self.assertTrue(partiell.any())
        np.testing.assert_allclose(w.alpha_crop(t, 0.6, MASSE, SEITE)[partiell],
                                   (w.gauss_rahmen(t, SEITE) * 0.6 * g)[partiell])

    def test_luecke_sprung_und_hoehenwechsel(self):
        roh = [[100 + i, 100, 30, 40] for i in range(BILDER)]
        roh[20] = [150, 100, 30, 40]
        roh[30] = [130, 100, 30, 54]
        roh[62:65] = [None] * 3
        t = w.spur(roh, 0, MASSE, E)
        self.assertTrue(all(t[i]['unklar'] and t[i]['gewicht'] == 0 for i in (20, 30, 62, 63, 64)))
        for i in (61, 65):
            self.assertAlmostEqual(t[i]['gewicht'], 1 / 6)
        for i in (62, 63, 64):
            self.assertAlmostEqual(t[i]['mitte'][0], (t[61]['mitte'][0] * (65 - i) +
                                                       t[65]['mitte'][0] * (i - 61)) / 4)

    def test_spurgrenzen_und_fingerabdruck(self):
        box = [100, 100, 30, 40]
        for reihe, text in (([None] * BILDER, 'Wahlbild'),
                            ([box] * (BILDER - 13) + [None] * 13, 'längste Lücke 13'),
                            ([None if 0 < i <= 96 and i % 3 == 0 else box for i in range(BILDER)], '32 unklare')):
            with self.assertRaisesRegex(w.Fehler, text):
                w.spur(reihe, 0, MASSE, E)
        a = w.spur([box] * BILDER, 0, MASSE, E)
        b = w.spur([[101, 100, 30, 40], *([box] * (BILDER - 1))], 0, MASSE, E)
        self.assertEqual(w.spur_fingerabdruck(0, a), w.spur_fingerabdruck(0, json.loads(json.dumps(a))))
        self.assertNotEqual(w.spur_fingerabdruck(0, a), w.spur_fingerabdruck(0, b))
        self.assertNotEqual(w.spur_fingerabdruck(0, a), w.spur_fingerabdruck(1, a))

    def test_gewicht_nach_kuerzerer_seite(self):
        for b, h in FORMATE:
            mitthoehe = round(145 * min(b, h) / 1080)
            t = w.spur([[100, 100, 30, mitthoehe]] * BILDER, 0, (b, h), E)
            self.assertAlmostEqual(t[0]['gewicht'], 0.5, delta=0.03)

    def test_auswahl_der_spur(self):
        def matte(h, x=100):
            pic = np.zeros(MASSE[::-1], dtype=np.float32)
            if h:
                pic[100:100 + h, x:x + 30] = 1
            return pic
        masken = {'leer': matte(0), 'klein': matte(40), 'gross': matte(100), 'mittel': matte(80),
                  'nah': matte(40, 110), 'fern': matte(40, 400)}
        for reihen, text in (
                ([['leer'] * BILDER] * 4, 'kein Gesicht'),
                ([['klein'] * BILDER] * 2 + [['leer'] * BILDER] * 2, 'mehr als ein Gesicht'),
                ([['klein'] * BILDER] * 4, 'mehr als ein Gesicht'),
                ([['gross'] * BILDER], 'groß genug'),
                ([['mittel'] * BILDER], 'nur teilweise klein'),
                ([['klein'] * (BILDER - 13) + ['leer'] * 13], 'nicht sicher verfolgen'),
                ([['klein'] * BILDER, ['nah'] * 5 + ['leer'] * (BILDER - 5)], 'zweites Gesicht')):
            with self.subTest(grund=text), mock.patch.object(w, 'maskenbild', side_effect=lambda p, m: masken[p]):
                out, bahn = w.spur_waehlen(reihen, MASSE, E)
                self.assertIsNone(bahn)
                self.assertIn(text, out['grund'])
        with mock.patch.object(w, 'maskenbild', side_effect=lambda p, m: masken[p]):
            aus, bahn = w.spur_waehlen([['klein'] * BILDER, ['fern'] * 5 + ['leer'] * (BILDER - 5)], MASSE, E)
        self.assertEqual((aus['ergebnis'], aus['objekt'], aus['wahlbild']), ('rechnen', 0, 0))
        self.assertEqual(aus['wirksamkeit']['rahmen_95_prozent'], BILDER)
        self.assertEqual(len(bahn), BILDER)


@unittest.skipUnless(MEDIEN, 'Benötigt numpy, Pillow und PyAV aus dem ComfyUI-venv.')
class MedienTests(unittest.TestCase):
    def setUp(self):
        self.arbeit = testordner(self)

    def test_portraet_exif_und_startbeschnitt(self):
        p = self.arbeit / 'Bild.jpg'
        exif = Image.Exif()
        exif[274] = 6  # 90 Grad im Uhrzeigersinn.
        Image.new('RGB', (340, 220), (2, 80, 117)).save(p, exif=exif)
        for r, text in (([], 'kein ausreichend großes'), ([[0, 0, 85, 95.5]], 'kein ausreichend großes'),
                        ([[0, 0, 96, 96]] * 2, 'mehr als ein Gesicht')):
            ergebnis, crop = w.portraet_ausschneiden(p, dict(masse=[220, 340], rahmen=r), None, E)
            self.assertIsNone(crop)
            self.assertIn(text, ergebnis['grund'])
        daten = dict(masse=[220, 340], rahmen=[[20, 0, 98, 100]])
        self.assertEqual(w.startbild_beschnitt((220, 340), MASSE), (0, 108, 220, 232))
        self.assertIn('außerhalb', w.portraet_ausschneiden(p, daten, MASSE, E)[0]['grund'])
        _, crop = w.portraet_ausschneiden(p, daten, None, E)
        self.assertEqual(crop.size, (220, 220))
        daten['rahmen'] = [[20, 110, 98, 100]]
        self.assertEqual(w.portraet_ausschneiden(p, daten, MASSE, E)[1].size, (220, 220))

    def test_fehlende_vertauschte_und_falsch_grosse_pngs(self):
        reihe = [f'h3_{n:05d}_.png' for n in range(1, 125)]
        for name in reihe:
            (self.arbeit / name).touch()
        self.assertEqual(len(w.png_reihe(reihe, self.arbeit, 'h3')), BILDER)
        for falsch in (reihe[:-1], reihe[::-1], [*reihe[1:], 'h3_00125_.png']):
            with self.assertRaises(w.Fehler):
                w.png_reihe(falsch, self.arbeit, 'h3')
        p = self.arbeit / 'Maske.png'
        Image.new('L', (960, 542)).save(p)
        with self.assertRaisesRegex(w.Fehler, 'andere Maße'):
            w.maskenbild(p, MASSE)

    def test_tonpositionen(self):
        self.assertEqual(w.ton_positionen(), 207)
        p = self.arbeit / 'Führung.wav'
        ton = w.fuehrungston(None, p, 0, 0, 'stille')
        self.assertEqual((ton['samples'], ton['positionen']), (165600, 207))
        with wave.open(str(p), 'rb') as f:
            self.assertFalse(any(f.readframes(ton['samples'])))

    def test_mux_tondauer_aus_paketen_mit_aac_vorlauf(self):
        video = dict(codec_type='video', start_pts=0, duration_ts=124000, time_base='1/24000', nb_read_frames=124)
        audio = dict(codec_type='audio', start_pts=0, duration_ts=248016, time_base='1/48000')
        def antwort(args, **kwargs):
            daten = (json.dumps(dict(streams=[video, audio])).encode() if '-count_frames' in args
                     else b'-1024,1024,Skip Samples,1024,0,0,0\n\n247808,192\n')
            return subprocess.CompletedProcess(args, 0, stdout=daten)
        with (mock.patch.object(w, 'programm', return_value='ffprobe'),
              mock.patch.object(w.subprocess, 'run', side_effect=antwort),
              mock.patch.object(w, 'ff', return_value=b'MD5=ABC\n')):
            orig = w.mux_daten(Path('Original.mp4'))
            self.assertEqual(orig[1]['erstes_tonpaket'], Fraction(-1024, 48000))
            self.assertEqual(orig[1]['audio'][1], Fraction(248000, 48000))
            audio['duration_ts'] = 248000
            self.assertEqual(w.mux_pruefen(Path('Gesicht.mp4'), orig)['ton_md5'], 'MD5=ABC')
            audio['start_pts'] = 1
            with self.assertRaisesRegex(w.Fehler, 'Tonstart'):
                w.mux_pruefen(Path('Gesicht.mp4'), orig)

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'Benötigt ffmpeg und ffprobe im PATH.')
    def test_kuenstlicher_clip_ffv1_stille_und_unveraenderter_aac_ton(self):
        quelle = self.arbeit / 'Original.mp4'
        w.ff(['-n', '-f', 'lavfi', '-i', 'testsrc2=size=960x544:rate=24:duration=5.166666667',
              '-f', 'lavfi', '-i', 'sine=frequency=440:sample_rate=48000:duration=5.166666667',
              '-c:v', 'libx264', '-threads:v', '4', '-crf', '12', '-pix_fmt', 'yuv420p', '-c:a', 'aac', quelle])
        vorher = w.sha(quelle)
        portraet = self.arbeit / 'Vorlage.png'
        Image.new('RGB', (256, 320), '#44435a').save(portraet)
        maske = Image.new('L', MASSE)
        reihen = []
        for n in range(4):
            reihe = [f'objekt-{n}_{i + 1:05d}_.png' for i in range(BILDER)]
            if n == 0:
                maske.paste(255, (333, 223, 367, 263))
            elif n == 1:
                maske.paste(0, (0, 0, *MASSE))
            maske.save(self.arbeit / reihe[0])
            for name in reihe[1:]:
                os.link(self.arbeit / reihe[0], self.arbeit / name)
            reihen.append(reihe)
        dateien = {'masken': reihen, 'portraet-rahmen': dict(masse=[256, 320], rahmen=[[50, 50, 100, 100]]),
                   'einstellungen': E}
        for name, daten in dateien.items():
            w.schreiben(self.arbeit / f'{name}.json', daten)

        def werkzeug(befehl, *args):
            prozess = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8',
                                      str(TESTS.parent / 'gesicht_werkzeug.py'), befehl,
                                      '--arbeit', str(self.arbeit), '--quelle', str(quelle), *map(str, args)],
                                     capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(prozess.returncode, 0, prozess.stderr)
            self.assertEqual(len(prozess.stdout.splitlines()), 1)
            return json.loads(prozess.stdout)

        a = werkzeug('ausschnitt', '--masken', self.arbeit / 'masken.json', '--portraet', portraet,
                     '--portraet-rahmen', self.arbeit / 'portraet-rahmen.json', '--startbeschnitt', '-',
                     '--fuehrung', 'stille', '--einstellungen', self.arbeit / 'einstellungen.json')
        self.assertEqual(a['ergebnis'], 'rechnen')
        self.assertEqual(a['ton']['samples'], 165600)
        with wave.open(str(self.arbeit / 'fuehrung.wav'), 'rb') as f:
            self.assertFalse(any(f.readframes(165600)))
        start, tonstart = w.decode_pruefen(quelle, MASSE)
        tonspur = self.arbeit / 'Ton.wav'
        self.assertEqual(w.fuehrungston(quelle, tonspur, start, tonstart, 'ton')['samples'], 165600)
        with wave.open(str(tonspur), 'rb') as f:
            self.assertTrue(any(f.readframes(165600)))
        crop = self.arbeit / 'ausschnitt.mkv'
        bilder = []
        for i, (bild, _) in enumerate(w.videobilder(crop, (SEITE, SEITE))):
            name = f'h3_{i + 1:05d}_.png'
            Image.fromarray(w.bytebild(bild.astype(np.float32) * 1.02 + 3)).save(
                self.arbeit / name, compress_level=1)
            bilder.append(name)
        w.schreiben(self.arbeit / 'bilder.json', bilder)
        ziel = self.arbeit / 'Ergebnis.mp4'
        b = werkzeug('einsetzen', '--bilder', self.arbeit / 'bilder.json', '--ziel', ziel)
        self.assertEqual(b['ergebnis'], 'fertig')
        self.assertEqual(b['mux']['ton_md5'], w.mux_daten(quelle)[2])
        self.assertEqual(w.sha(quelle), vorher)


if __name__ == '__main__':
    unittest.main()
