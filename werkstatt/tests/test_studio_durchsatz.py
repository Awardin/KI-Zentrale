"""Sprechtext, Look-Bausteine und Papierkorb mit lokalen Testdaten prüfen."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import unittest
from unittest import mock

from test_studio import S, png_bauen
from werkstatt import studio
from werkstatt.server import Werkstatt


class Papierkorb(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.wurzel = root / 'Studio'
        daten = root / 'daten'
        daten.mkdir()
        cfg = {'studio': dict(S, ordner=str(self.wurzel))}
        zc = {'eintraege': [{'art': 'comfy', 'comfy_port': 1, 'name': 'ComfyUI',
                             'studio_ordner': str(root / '2wild')}]}
        with mock.patch.object(studio.threading, 'Thread'):
            self.s = studio.Studio(cfg, zc, str(daten), mock.Mock(), mock.Mock())
        self.protokoll = Path(self.s.ausschuss_datei)
        self.rel = 'Praxis/Hände.png'
        self.bild = self.wurzel / self.rel
        self.bild.parent.mkdir()
        self.bild.write_bytes(b'Testbild')
        self.begleit = self.bild.with_suffix('.png.json')
        self.info = {'art': 'bild', 'modell': 'Qwen-Image 2.1', 'prompt': 'Geheimer Beispieltext',
                     'vorlagen': [{'pfad': str(root / 'Vorlage.png')}], 'turbo': True}
        self.begleit.write_text(json.dumps(self.info), encoding='utf-8')

    def test_ohne_grund(self):
        with mock.patch.object(studio.winapi, 'in_papierkorb', return_value=True) as korb:
            self.assertEqual(self.s.papierkorb([self.rel]), (200, {'anzahl': 1, 'fehler': []}))
        korb.assert_called_once_with([str(self.bild), str(self.begleit)])
        self.assertFalse(self.protokoll.exists())

    def test_grund_schreibt_nur_kompakte_metadaten_nach_erfolg(self):
        def entfernen(pfade):
            self.assertFalse(self.protokoll.exists())
            for pfad in pfade:
                Path(pfad).unlink()
            return True

        with mock.patch.object(studio.winapi, 'in_papierkorb', side_effect=entfernen):
            dienst = mock.Mock(studio=self.s)
            self.assertEqual(Werkstatt.studio_aktion(dienst, {'aktion': 'papierkorb', 'pfade': [self.rel], 'grund': 'haende'}),
                             (200, {'anzahl': 1, 'fehler': []}))
        zeile, = self.protokoll.read_text(encoding='utf-8').splitlines()
        self.assertIn('Hände.png', zeile)
        eintrag = json.loads(zeile)
        self.assertEqual(datetime.fromisoformat(eintrag.pop('zeit')).tzinfo, timezone.utc)
        self.assertEqual(eintrag, {'grund': 'haende', 'datei': self.rel, 'art': 'bild',
                                   'modell': 'Qwen-Image 2.1', 'anbieter': 'lokal', 'turbo': True})

    def test_unbekannter_grund_wird_ignoriert(self):
        with mock.patch.object(studio.winapi, 'in_papierkorb', return_value=True):
            for grund in ('quatsch', {'id': 'haende'}, ['haende']):
                with self.subTest(grund=grund):
                    self.assertEqual(self.s.papierkorb([self.rel], grund), (200, {'anzahl': 1, 'fehler': []}))
                    self.assertFalse(self.protokoll.exists())

    def test_windows_fehler_ohne_protokoll(self):
        with mock.patch.object(studio.winapi, 'in_papierkorb', return_value=False):
            self.assertEqual(self.s.papierkorb([self.rel], 'haende')[0], 500)
        self.assertFalse(self.protokoll.exists())
        self.assertEqual(json.loads(self.begleit.read_text(encoding='utf-8')), self.info)

    def test_metadaten_aus_datei_ohne_neue_begleitdatei(self):
        self.begleit.unlink()
        png_bauen(str(self.bild), {'werkstatt': json.dumps(self.info)})
        alt = time.time() - 60
        os.utime(self.bild, (alt, alt))
        with mock.patch.object(studio.winapi, 'in_papierkorb', return_value=True) as korb:
            self.assertEqual(self.s.papierkorb([self.rel], 'aufbau'), (200, {'anzahl': 1, 'fehler': []}))
        korb.assert_called_once_with([str(self.bild)])
        self.assertFalse(self.begleit.exists())
        self.assertEqual(json.loads(self.protokoll.read_text(encoding='utf-8'))['modell'], self.info['modell'])


class StudioJavaScript(unittest.TestCase):
    def node(self, pruefung, *, praeludium=''):
        node = shutil.which('node')
        if not node:
            self.skipTest('Node fehlt')
        datei = Path(studio.__file__).with_name('web') / 'studio.js'
        code = r'''
const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
const src = fs.readFileSync(process.argv[1], 'utf8');
const grenze = src.indexOf("document.addEventListener('keydown'");
assert.ok(grenze > 0);
const ctx = vm.createContext({ assert });
''' + praeludium + f'\nvm.runInContext(src.slice(0, grenze) + {json.dumps(pruefung, ensure_ascii=False)}, ctx);'
        r = subprocess.run([node, '-e', code, str(datei)], capture_output=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_sprechtext_einsetzen(self):
        self.node(r'''
assert.deepEqual(SPRECH_SPRACHEN, [
  { id: 'de', name: 'Deutsch', kennung: 'Deutsch' },
  { id: 'en', name: 'Englisch', kennung: 'English' },
]);
for (const [auswahl, erwartet, kennung = 'Deutsch', leer = false] of [
  ['Sie sagt⟦ „Guten Morgen“ ⟧und lächelt', 'Sie sagt <d>[Deutsch] Guten Morgen</d>| und lächelt'],
  ['x⟦«„Hallo“»⟧y', 'x<d>[Deutsch] „Hallo“</d>|y'],
  ['A⟦\t"Hello"\n⟧B', 'A\t<d>[English] Hello</d>|\nB', 'English'],
  ['A⟦⟧B', 'A<d>[English] |</d>B', 'English', true],
  ['A⟦ \t⟧B', 'A<d>[Deutsch] |</d> \tB', 'Deutsch', true],
  ['⟦<D>Hi⟧', null],
  ['⟦Hi</D>⟧', null],
]) {
  const von = auswahl.indexOf('⟦'), bis = auswahl.indexOf('⟧') - 1;
  const text = auswahl.replace('⟦', '').replace('⟧', '');
  const r = sprechtextEinsetzen(text, von, bis, kennung);
  if (erwartet === null) { assert.equal(r, null); continue; }
  assert.deepEqual(r, { text: erwartet.replace('|', ''), marke: erwartet.indexOf('|') }, auswahl);
  assert.equal(r.text.slice(r.marke - (leer ? 0 : 4), r.marke + (leer ? 4 : 0)), '</d>');
}
''')

    def test_sprechtext_befund(self):
        self.node(r'''
for (const [text, stellen, woerter, befunde] of [
  ['<d>[Come over here</d>', 1, 3, ['klammer']],
  ['<d>[Come over here right now]</d>', 1, 5, ['klammer']],
  ['<d>[Hello]</d>', 1, 1, ['klammer']],
  ['<d>[] Hello</d>', 1, 1, ['klammer']],
  ['<d>[   ] Hello</d>', 1, 1, ['klammer']],
  ['<d>[Deutsch] Guten Morgen</d>', 1, 2, []],
  ['<D>\n[Schweizer Deutsch] Grüezi – 7 !</D> <d>plain speech</d>', 2, 4, []],
  ['<d>[  Hallo</d> <d>[Hi]</d> <D>offen', 2, 2, ['klammer', 'ohne_ende']],
  ['<d>offen', 0, 0, ['ohne_ende']],
  ['She says: "Hi"', 0, 0, ['anfuehrung']],
  ['Sie flüstert „Hi“', 0, 0, ['anfuehrung']],
  ['She says: "Hi" <d>closed</d>', 1, 1, []],
  ['Ein Schild mit "Praxis"', 0, 0, []],
]) assert.deepEqual(sprechBefund(text), { stellen, woerter, befunde }, text);
''')

    def test_sprechtext_klammer_richten_und_richtwert(self):
        self.node(r'''
for (const [text, kennung, erwartet] of [
  ['<d>[Come over here</d>', 'English', '<d>[English] Come over here</d>'],
  ['<d>[Come over here right now]</d>', 'English', '<d>[English] Come over here right now</d>'],
  ['<d>[Hello]</d>', 'English', '<d>[English] Hello</d>'],
  ['<d>[Deutsch] Guten Morgen</d>', 'English', '<d>[Deutsch] Guten Morgen</d>'],
  ['<d>[Schweizer Deutsch] Grüezi</d>', 'Deutsch', '<d>[Schweizer Deutsch] Grüezi</d>'],
  ['A <D> [Hi] </D> <d>[Noch einmal</d> <d>offen', 'Deutsch',
    'A <D>[Deutsch] Hi</D> <d>[Deutsch] Noch einmal</d> <d>offen'],
]) assert.equal(sprechKlammerRichten(text, kennung), erwartet);
for (const [sekunden, woerter] of [[0, 0], [5, 15], [8, 24], [5.5, 17], [124 / 24, 16]]) {
  assert.equal(sprechRichtwert(sekunden), woerter);
}
''')

    def test_p3_vorschlaege(self):
        self.node(r'''
for (const [id, groesse] of [['portraet_selfie', 'hoch45'], ['farbstimmung_warm', 'vorlage']]) {
  const v = VORSCHLAEGE[id];
  assert.equal(v.art, 'bearbeiten');
  assert.equal(v.groesse, groesse);
  assert.ok(v.text.includes(v.wahl));
}
''')

    def test_look_umschalten_und_lesen(self):
        self.node(r'''
const gold = 'warm low sunlight of the golden hour, long soft shadows';
const teal = 'teal shadows and warm orange skin tones';
const mono = 'a black-and-white photograph, monochrome';
const offen = 'aperture f/1.4, shallow depth of field, creamy bokeh';
const basis = 'Ein Foto vom Hafen.';
assert.equal(lookSchreiben('', 'licht', 'goldene_stunde'), 'Look: ' + gold + '.');
let prompt = lookSchreiben(basis + '\n ', 'licht', 'goldene_stunde');
prompt = lookSchreiben(prompt, 'farbe', 'teal_orange');
assert.equal(prompt, basis + ' Look: ' + gold + '; ' + teal + '.');
prompt = lookSchreiben(prompt, 'farbe', 'schwarzweiss');
assert.equal(prompt, basis + ' Look: ' + gold + '; ' + mono + '.');
prompt = lookSchreiben(prompt, 'schaerfe', 'offene_blende');
assert.equal(prompt, basis + ' Look: ' + gold + '; ' + mono + '; ' + offen + '.');
assert.deepEqual(lookLesen(prompt), {
  basis, licht: 'goldene_stunde', farbe: 'schwarzweiss', schaerfe: 'offene_blende', erkannt: true,
});
prompt = lookSchreiben(prompt, 'licht', 'goldene_stunde');
prompt = lookSchreiben(prompt, 'farbe', 'schwarzweiss');
assert.equal(prompt, basis + ' Look: ' + offen + '.');
assert.equal(lookSchreiben(prompt, 'schaerfe', 'offene_blende'), basis);
for (const { gruppe, eintraege } of LOOK_GRUPPEN) {
  for (const { id } of eintraege) {
    const text = lookSchreiben(basis, gruppe, id);
    assert.equal(lookLesen(text)[gruppe], id);
    assert.equal(lookSchreiben(text, gruppe, id), basis);
  }
}
assert.deepEqual(LOOK_GRUPPEN.map(g => g.eintraege.length), [3, 6, 1]);
for (const text of ['Look: something custom.', 'Look: something custom', 'Look: ' + gold + '; ' + gold + '.']) {
  assert.deepEqual(lookLesen(text), { basis: text, licht: null, farbe: null, schaerfe: null, erkannt: false });
  const neu = lookSchreiben(text, 'licht', 'goldene_stunde');
  assert.equal(neu, text + ' Look: ' + gold + '.');
  assert.equal(lookSchreiben(neu, 'licht', 'goldene_stunde'), text);
}
assert.equal(lookSchreiben(basis, 'licht', 'unbekannt'), basis);
''')

    def test_look_hinweise(self):
        self.node(r'''
assert.match(lookHinweis({ schaerfe: 'offene_blende', licht: 'low_key' }), /am stärksten wirkt sie allein/);
assert.match(lookHinweis({ schaerfe: 'offene_blende', farbe: 'teal_orange' }), /Offene Blende/);
assert.match(lookHinweis({ licht: 'goldene_stunde', farbe: 'kuehl_blau' }), /widersprechen sich/);
assert.match(lookHinweis({ farbe: 'pastell' }), /Wände und Möbel/);
assert.equal(lookHinweis({ farbe: 'schwarzweiss' }), '');
assert.equal(lookHinweis({ schaerfe: 'offene_blende' }), '');
''')

    def test_papierkorb_tasten_fokus_und_naechste_datei(self):
        self.node(r'''
(async () => {
  const elemente = new Map(), anfragen = [];
  let antwort;
  const d = {
    open: true, className: 'gross st-detail',
    classList: { contains: (name) => d.className.split(' ').includes(name) },
    replaceChildren() {},
    querySelector: (sel) => elemente.get(sel),
    close() { d.open = false; },
  };
  globalThis.$ = (sel) => sel === '#dialog' ? d : elemente.get(sel);
  globalThis.h = (tagName, attrs) => {
    const el = { tagName: tagName.toUpperCase(),
      click: () => { antwort = attrs.onclick?.(); },
      focus: () => { document.activeElement = el; } };
    if (attrs.id) elemente.set('#' + attrs.id, el);
    if (attrs['data-ausschuss-taste']) {
      elemente.set('[data-ausschuss-taste="' + attrs['data-ausschuss-taste'] + '"]', el);
    }
    return el;
  };
  globalThis.api = async (_url, daten) => { anfragen.push(daten); return { anzahl: 1, fehler: [] }; };
  globalThis.stBibLaden = async (neu) => { assert.equal(neu, true); };
  stMelden = () => {};
  rasterZeichnen = () => { ST.liste = ST.bib.eintraege; };
  detailOeffnen = (pfad) => { ST.detail = pfad; d.open = true; d.className = 'gross st-detail'; };
  ST.bib = { eintraege: ['a.png', 'b.png', 'c.png'].map(pfad => ({ pfad })) };
  ST.liste = ST.bib.eintraege;
  detailOeffnen('a.png');
  elemente.set('#st-detail-papierkorb', { click: () => papierkorbFragen(['a.png'], null,
    { pfad: 'a.png', nachbar: 'b.png', index: 0 }) });
  const druecken = (key, extra = {}) => {
    let verhindert = false;
    taste({ key, preventDefault: () => { verhindert = true; }, ...extra });
    return verhindert;
  };
  assert.equal(druecken('Delete', { repeat: true }), false);
  assert.equal(druecken('Delete'), true);
  assert.equal(d.className, 'st-papierkorb-dialog');
  assert.equal(document.activeElement, $('#st-papierkorb-behalten'));
  document.activeElement.click(); // Enter auf „Behalten“
  assert.equal(ST.detail, 'a.png');
  assert.equal(d.className, 'gross st-detail');
  assert.deepEqual(anfragen, []);

  druecken('Delete');
  assert.equal(druecken('1', { ctrlKey: true }), false);
  assert.equal(druecken('1', { repeat: true }), false);
  assert.equal(druecken('1'), true);
  await antwort;
  assert.deepEqual(anfragen, [{ aktion: 'papierkorb', pfade: ['a.png'], grund: 'haende' }]);
  assert.equal(ST.detail, 'b.png');

  papierkorbFragen(['b.png'], null, { pfad: 'b.png', nachbar: 'fehlend.png', index: 0 });
  druecken('2');
  await antwort;
  assert.equal(ST.detail, 'c.png');
  papierkorbFragen(['c.png'], null, { pfad: 'c.png', nachbar: null, index: 0 });
  druecken('3');
  await antwort;
  assert.equal(d.open, false);
})().catch((err) => { throw err; });
''', praeludium=r'''
ctx.document = { addEventListener(typ, fn) { assert.equal(typ, 'keydown'); ctx.taste = fn; } };
const ablauf = src.indexOf('// ------------------------------------------------------------------ Ablauf', grenze);
vm.runInContext(src.slice(grenze, ablauf), ctx);
''')


if __name__ == '__main__':
    unittest.main()
