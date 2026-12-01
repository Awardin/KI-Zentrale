# Spec: Studio – Durchsatz, Sprechtext-Hilfe, P3-Rezepte, Look-Bausteine & Ausschussgrund

_Stand 01.12.2026, eingefrorene Spezifikation (Head-KI Gemini nach Rücksprache mit Fable `high` und Astra `xhigh`, aufbauend auf `SPEC-studio-sprechtext.md` sowie den lokalen Proben P1 und P3 vom 29.11.2026)._

## Ziel

Fünf eng abgegrenzte Verbesserungen im Reiter **Bild & Video** (`werkstatt\web\studio.js`, `werkstatt\web\index.html`, `werkstatt\web\style.css` sowie minimaler Papierkorb-Zusatz in `werkstatt\studio.py` & `werkstatt\server.py`), ohne Änderung an ComfyUI-Graphen, bestehenden Begleitdateien oder „Identisch wiederholen“ alter Dateien:

1. **A — Sprechtext-Hilfe für Videos (`<d>[Deutsch|English] …</d>`):** Reine Funktionen, Knopf „Als Sprechtext“ + Sprachauswahl unter dem Prompt (bzw. je Szene) und Hinweiszeilen gegen bekannte Fehlformen (`<d>[Wortlaut</d>`, offene `<d>`, Sprechverb mit Anführungszeichen, Wortmenge, „Schnell“/DMAD bei Sprache).
2. **B — Großansicht & Schnelldurchsatz-Tasten:** „Neue Variation“ als Hauptknopf (`N`), „Identisch wiederholen“ (bisher „Nochmal“), „Mit Änderungen …“ (`M`), „In den Papierkorb …“ (`Entf`) – sauber abgestimmt auf den aktuellen Bestand inklusive `video_gesicht`.
3. **C — Weiterblättern nach Papierkorb & optionaler 1-Tasten-Ausschussgrund:** Nach dem Löschen aus der Großansicht öffnet automatisch die nächste Datei; im Bestätigungsdialog lässt sich optional per Klick oder Taste `1`–`5` ein Ausschussgrund (`Hände`, `Gesicht`, `Schrift`, `Aufbau`, `Sonstiges`) mitgeben, den `studio.py` in `werkstatt\daten\studio_ausschuss.jsonl` protokolliert („Behalten“ behält den Standardfokus, `Entf` + `Enter` löscht nichts).
4. **D — Zwei P3-geprüfte Bearbeiten-Vorschläge:** `Studio-Porträt aus Selfie` (`hoch45`) und `Farbstimmung ändern` (`vorlage`) in `VORSCHLAEGE`.
5. **E — Geprüfte P1-Look-Bausteine für „Neues Bild“ (`art === 'bild'`):** 10 geprüfte englische Zusätze (3 Licht, 6 Farbe inkl. Schwarzweiß, 1 Schärfe) als klickbare Chips direkt unter `#st-prompt`, die einen sauberen ` Look: …`-Anhang im sichtbaren Prompt umschalten (mit `Strg+Z`-Unterstützung, ohne verstecktes Server-Feld).

---

## Wichtige Invariante für `studio.js` (bestehender Node-Test!)

`werkstatt\tests\test_hochrechnen.py` lädt `studio.js` in Node per:
`src.slice(0, src.indexOf("document.addEventListener('keydown'"))`
in einen Kontext ohne DOM/`$`. Deshalb gelten zwingend:
1. Die Zeichenkette `"document.addEventListener('keydown'"` bleibt das **allererste** Vorkommen ihrer Art in `studio.js`.
2. **Alle reinen Konstanten und Funktionen** aus Teil A (`SPRECH_SPRACHEN`, `sprechtextEinsetzen`, `sprechBefund`, `sprechKlammerRichten`, `sprechRichtwert`) und Teil E (`LOOK_GRUPPEN`, `lookLesen`, `lookSchreiben`, `lookHinweis`) stehen **vor** dieser Zeile und rufen auf oberster Ebene kein `$` oder `document.querySelector` auf.
3. Alle DOM-Ereignisbindungen (`$(…).addEventListener`) stehen wie bisher **hinter** dieser Zeile im Abschnitt `// -- Ablauf`.

---

## Teil A — Sprechtext-Hilfe (`studio.js`, `index.html`)

### A1 Reine Funktionen in `studio.js` (vor `document.addEventListener('keydown'`)

```js
const SPRECH_SPRACHEN = [
  { id: 'de', name: 'Deutsch', kennung: 'Deutsch' },
  { id: 'en', name: 'Englisch', kennung: 'English' },
];
```

1. **`sprechtextEinsetzen(text, von, bis, kennung)`** → `{ text, marke }` oder `null`:
   - Enthält der ausgewählte Teil `text.slice(von, bis)` bereits `<d>` oder `</d>` (Groß-/Kleinschreibung egal): Rückgabe `null`.
   - Auswahl leer (`von === bis` oder `text.slice(von, bis)` besteht nur aus Leerraum): an `von` wird `<d>[${kennung}] </d>` eingesetzt; `marke` zeigt direkt vor `</d>` (`von + `<d>[${kennung}] `.length`).
   - Auswahl mit Inhalt: Führender und nachfolgender Leerraum am Rand der Auswahl bleibt außerhalb der Markierung erhalten (d. h. `von` rückt hinter führenden Leerraum der Auswahl, `bis` vor nachfolgenden Leerraum – grenzt das Ergebnis links oder rechts direkt an ein Wortzeichen ohne Leerzeichen, bleiben die Originalzeichen außerhalb exakt erhalten; Beispiel `Sie sagt⟦ „Guten Morgen“ ⟧und lächelt` → `Sie sagt <d>[Deutsch] Guten Morgen</d> und lächelt`). Vom getrimmten Kern wird vorn und hinten je **höchstens ein** Anführungszeichen entfernt (`"` `„` `“` `”` `'` `‚` `‘` `’` `«` `»`). Eingesetzt wird `<d>[${kennung}] ${wortlaut}</d>`; `marke` steht direkt hinter `</d>`.

2. **`sprechBefund(text)`** → `{ stellen, woerter, befunde }`:
   - `stellen`: Anzahl vollständiger `<d>…</d>`-Paare (`/<d>([\s\S]*?)<\/d>/gi`).
   - Je Paar: Beginnt der getrimmte Inhalt mit `[` und gibt es ein schließendes `]`, in dem höchstens zwei Wörter stehen (`innerhalbKlammer.trim().split(/\s+/).filter(Boolean).length <= 2` und mindestens 1 Zeichen), **und** folgt hinter `]` noch nicht-leerer Text, gilt `[…]` als Sprachangabe und der Text dahinter als Wortlaut. Andernfalls zählt der gesamte Inhalt als Wortlaut, und falls der getrimmte Inhalt mit `[` beginnt, wird der Befund `'klammer'` ausgelöst.
   - `woerter`: Summe der Wörter aller Wortlaute (durch `\s+` getrennte Stücke mit mindestens einem Buchstaben oder einer Ziffer `/[\p{L}\p{N}]/u`).
   - `befunde`: Array ohne Duplikate in fester Reihenfolge aus:
     - `'klammer'`: mindestens ein Paar beginnt nach Leerraum mit `[`, ohne gültige `[1–2 Wörter] Wortlaut`-Form.
     - `'ohne_ende'`: Anzahl `<d>` (`/<d>/gi`) ist größer als Anzahl `</d>` (`/<\/d>/gi`).
     - `'anfuehrung'`: `stellen === 0` und kein `<d>` im Text, aber Treffer auf:
       `/\b(says?|said|saying|sagt|sagen|sagte|spricht|ruft|flüstert|whispers?|shouts?)\b[^\n"„“”«»]{0,12}["„“”«]/i`.

3. **`sprechKlammerRichten(text, kennung)`** → String:
   - Ersetzt in jedem `<d>…</d>`-Paar, das den Befund `'klammer'` auslöst, die fehlerhafte Klammerung so, dass die öffnende `[` und (falls vorhanden) die erste `]` entfallen und `[${kennung}] ` vor den getrimmten Wortlaut gesetzt wird:
     - `<d>[Come over here</d>` + `English` → `<d>[English] Come over here</d>`
     - `<d>[Come over here right now]</d>` + `English` → `<d>[English] Come over here right now</d>`
     - `<d>[Hello]</d>` + `English` → `<d>[English] Hello</d>`
     - `<d>[Deutsch] Guten Morgen</d>` + `English` → unverändert
     - `<d>[Schweizer Deutsch] Grüezi</d>` + `Deutsch` → unverändert

4. **`sprechRichtwert(sekunden)`** → `Math.round(sekunden * 3)`.

### A2 Bedienung & DOM (`index.html`, `studio.js`)

- Direkt unter `#st-prompt-feld` in `index.html`: Zeile `<div class="st-zeile" id="st-sprech-zeile" hidden>` mit:
  - `<button class="knopf knopf-klein" id="st-sprech" type="button" title="Markierten Wortlaut als Gesprochenes kennzeichnen. Ohne Markierung kommt eine leere Markierung an die Schreibmarke.">Als Sprechtext</button>`
  - `<select id="st-sprech-sprache" aria-label="Sprache des Sprechtexts" title="Englisch: nach dem Beispiel von 2Wild, im Studio noch nicht gemessen"><option value="de">Deutsch</option><option value="en">Englisch</option></select>`
- Sichtbarkeit in `formAnpassen()`:
  - `#st-sprech-zeile.hidden = !video;`
  - `#st-sprech.hidden = szenen;` (in der Szenenfolge bleibt `#st-sprech-sprache` sichtbar, der Knopf sitzt stattdessen in jeder Szenen-Kopfzeile vor `laenge`/`weg`).
- Textänderung über Hilfsfunktion `feldErsetzen(feld, neuText, marke = null)`:
  - `feld.focus(); feld.setSelectionRange(0, feld.value.length);`
  - Versuche `document.execCommand('insertText', false, neuText)`; falls `feld.value !== neuText`, setze `feld.setRangeText(neuText, 0, feld.value.length, 'end')` und löse ein `input`-Event aus (damit `Strg+Z` nach Möglichkeit erhalten bleibt und alle `input`-Hörer laufen).
  - Falls `marke != null`, `feld.setSelectionRange(marke, marke)`.
- Bei `sprechtextEinsetzen(...) === null`: `stMelden('Die Auswahl enthält schon eine Sprech-Markierung.')`.
- Gewählte Sprache (`#st-sprech-sprache.value`, `'de'` oder `'en'`) wird in `formMerken()`/`formEinrichten()` unter `sprechsprache` gespeichert (Standard `'de'`).

### A3 Hinweise (`#st-sprech-hinweis`) & A4 Texte

- In `index.html`:
  - `#st-video-tipp` ändern auf:
    `Gesprochenes: den Wortlaut markieren und „Als Sprechtext“ drücken – daraus wird <code>&lt;d&gt;[Deutsch] Wortlaut&lt;/d&gt;</code>. In der eckigen Klammer steht nur die Sprache. Richtwert 20–24 Wörter je 8 s. Verlange ein scharfes Bild; Wörter wie Körnung, Dunst oder weich machen das Video weich.`
  - Direkt unter `#st-video-tipp`: `<div class="st-hinweis" id="st-sprech-hinweis" role="status" hidden></div>`.
- Platzhalter Szene 1 in `szenenZeichnen()`: `'Was geschieht, was macht die Kamera, was wird gesagt? Gesprochenes markieren und „Als Sprechtext“ drücken.'`
- `sprechHinweisAktualisieren()` (aufgerufen in `formAnpassen()`, bei `input` auf `#st-prompt` und Szenen-Textfeldern sowie Sprachwechsel):
  - Bei `!istVideo(stArt())`: `#st-sprech-hinweis.hidden = true`, leer.
  - Sonst Zeilen in dieser Reihenfolge aufbauen:
    1. `klammer`: `„In der eckigen Klammer steht nur die Sprache, der Wortlaut folgt dahinter – etwa <d>[English] Wortlaut</d>.“` + kleiner Knopf `Richten` (`sprechKlammerRichten` mit gewählter Sprachkennung über `feldErsetzen`).
    2. `ohne_ende`: `„Zu <d> fehlt das schließende </d>.“`
    3. `anfuehrung`: `„Soll etwas gesprochen werden? Den Wortlaut markieren und „Als Sprechtext“ drücken – das Videomodell erwartet Gesprochenes in dieser Markierung.“`
    4. Szenenfolge und `#st-prompt.value` enthält `/<d>/i`: `„Gesprochenes gehört in die einzelne Szene, nicht in den gemeinsamen Teil – sonst wird es in jeder Szene gesagt.“`
    5. Wortmenge bei `stellen > 0`:
       - Einzelvideo (`video_text`, `video_bild`, `video_referenz`): `sek = (+$('#st-laenge').value) / (VID()?.fps || 24)`; bei `video_weiter`: `sek = weiterWerte().neu / (VID()?.fps || 24)`. Richtwert `m = sprechRichtwert(sek)`, Anzeige `s = sekundenVon(...)`:
         `„Sprechtext: ${woerter} ${woerter === 1 ? 'Wort' : 'Wörter'} · Richtwert bis etwa ${m} bei ${s} s${woerter > m ? ' – mehr als der Richtwert: kürzer fassen oder einen längeren Clip wählen' : ''}“`.
       - Szenenfolge: je Szene `n` prüfen (`sek = szeneLaenge(s, i).neu / (VID()?.fps || 24)`); Befunde `klammer`/`ohne_ende`/`anfuehrung` mit Präfix `„Szene ${i + 1}: …“`, Wörterzeile in der Szenenfolge nur zeigen, wenn `woerter > m` (`„Szene ${i + 1}: Sprechtext ${woerter} Wörter · Richtwert bis etwa ${m} bei ${s} s – mehr als der Richtwert: kürzer fassen oder einen längeren Clip wählen“`).
    6. `stellen > 0` (oder in Szenenfolge mindestens eine Szene mit `stellen > 0`? Nein: nur für `art === 'video_text' || art === 'video_bild'`, da DMAD nur dort aktiv ist!), `EIN()?.dmad_verfuegbar` und `+$('#st-qualitaet').value === EIN().dmad_schritte`:
       `„„Schnell“ ist für Sprache ungeeignet: Die Stimme hallt, das Mundinnere ist oft falsch.“` + kleiner Knopf `Beste nehmen` (setzt `#st-qualitaet` auf `(VID().qualitaet.find((q) => q.standard) || VID().qualitaet[0]).schritte` und ruft `formAnpassen()` + `formMerken()`).

---

## Teil B — Großansicht: „Neue Variation“ als Hauptknopf & Tasten (`studio.js`)

1. `stKnopf(text, fn, { id, titel, haupt, aus } = {})`: setzt `id` auf dem erzeugten `<button>`, falls angegeben.
2. In `detailOeffnen(pfad)`:
   - `const variationHaupt = !grund && !ohneStufe && (!VIDEO_HILFEN.includes(i.art) || i.art === 'video_hochrechnen');`
   - Knopf `knopfVariation`:
     - `id: 'st-detail-variation'`, Text `'Neue Variation'`, `haupt: variationHaupt`,
     - `aus: !!grund || ohneStufe || i.art === 'video_gesicht'`,
     - `titel: grund || (i.art === 'video_gesicht' ? '„Identisch wiederholen“ übernimmt die gespeicherte Variationsnummer.' : ohneStufe ? 'Ohne Qwen gerechnet: jede Nummer ergibt dasselbe Ergebnis' : 'Gleiche Einstellungen, neue Variationsnummer – ergibt ein anderes Ergebnis (N)')`.
   - Knopf `knopfWiederholen`:
     - `id: 'st-detail-wiederholen'`, Text `'Identisch wiederholen'`, `haupt: !variationHaupt`,
     - `aus: !!grund`,
     - `titel: grund || 'Gleiche Einstellungen und gleiche Variationsnummer – ergibt dasselbe Ergebnis noch einmal'`.
   - Reihenfolge in der Knopfleiste: Ist `variationHaupt` wahr, steht `[knopfVariation, knopfWiederholen, ...]`, sonst `[knopfWiederholen, knopfVariation, ...]`.
   - Knopf `st-detail-aendern` (`'Mit Änderungen …'`):
     - `id: 'st-detail-aendern'`, `aus: !i.prompt || VIDEO_WIEDERHOLBAR.includes(i.art)`,
     - `titel: i.art === 'video_gesicht' ? 'Für „Gesicht verbessert“ bitte „Identisch wiederholen“ wählen oder vom Original aus starten.' : i.art === 'video_hochrechnen' ? 'Für Hochgerechnet nicht verfügbar – Identisch wiederholen oder neu hochrechnen' : 'Alle Einstellungen ins Formular übernehmen (M)'`.
   - Knopf `st-detail-papierkorb` (`'In den Papierkorb …'`):
     - `id: 'st-detail-papierkorb'`, `titel: 'In den Papierkorb … (Entf)'`,
     - ruft `papierkorbFragen([e.pfad], null, { pfad: e.pfad, nachbar: (liste[index + 1] || liste[index - 1] || null)?.pfad || null, index })`.
3. Im bestehenden `document.addEventListener('keydown', (ev) => { ... })`:
   - Für Großansicht (`d.open && d.classList.contains('st-detail')` und Fokus nicht in `INPUT|SELECT|TEXTAREA|VIDEO`):
     - Zusätzlich ohne Modifikatoren und ohne Tastenwiederholung (`!ev.ctrlKey && !ev.metaKey && !ev.altKey && !ev.shiftKey && !ev.repeat`):
       - `ev.key === 'Delete'` → falls `$('#st-detail-papierkorb') && !$('#st-detail-papierkorb').disabled`, `ev.preventDefault(); $('#st-detail-papierkorb').click(); return;`
       - `ev.key.toLowerCase() === 'n'` → falls `$('#st-detail-variation') && !$('#st-detail-variation').disabled`, `ev.preventDefault(); $('#st-detail-variation').click(); return;`
       - `ev.key.toLowerCase() === 'm'` → falls `$('#st-detail-aendern') && !$('#st-detail-aendern').disabled`, `ev.preventDefault(); $('#st-detail-aendern').click(); return;`
     - Vorhandene Tasten `v`, `ArrowLeft`, `ArrowRight` bleiben unverändert erhalten.

---

## Teil C — Weiterblättern nach Papierkorb & 1-Klick/1-Tasten-Ausschussgrund (`studio.js`, `studio.py`, `server.py`)

### C1 Oberfläche (`papierkorbFragen(pfade, danach, ausDetail = null)` in `studio.js`)

```js
const AUSSCHUSS_GRUENDE = [
  { id: 'haende', taste: '1', name: 'Hände' },
  { id: 'gesicht', taste: '2', name: 'Gesicht' },
  { id: 'schrift', taste: '3', name: 'Schrift' },
  { id: 'aufbau', taste: '4', name: 'Aufbau' },
  { id: 'sonstiges', taste: '5', name: 'Sonstiges' },
];
```

- Wird `papierkorbFragen` aus der Mehrfachauswahl (`ausDetail == null`) aufgerufen, bleibt der Dialog wie bisher (ohne Ausschussgrund-Zeile).
- Wird `papierkorbFragen` aus der Großansicht (`ausDetail = { pfad, nachbar, index }`) aufgerufen:
  - Setze `d.className = 'st-papierkorb-dialog'` (damit `d.classList.contains('st-detail')` während der Rückfrage `false` ist!).
  - „Behalten“-Knopf (`id: 'st-papierkorb-behalten'`): schließt nicht ins Leere, sondern ruft `detailOeffnen(ausDetail.pfad)` auf, sodass dieselbe Datei wieder in der Großansicht steht. Direkt nach `showModal()` (bzw. Umbau des offenen Dialogs) bekommt `#st-papierkorb-behalten` explizit `.focus()`, damit `Entf` gefolgt von `Enter` **nichts löscht**, sondern die Datei behält!
  - Optionaler Ausschussgrund-Block im Dialog (nur bei `ausDetail`):
    - Dezente Zeile `<p class="st-zeile st-ausschuss-zeile"><span class="leise">Grund (optional, löscht direkt):</span> …</p>` mit fünf kleinen Knöpfen `1 Hände`, `2 Gesicht`, `3 Schrift`, `4 Aufbau`, `5 Sonstiges` (`data-ausschuss-grund`, `data-ausschuss-taste`).
    - Klick auf einen der fünf Grund-Knöpfe sendet `{ aktion: 'papierkorb', pfade, grund: g.id }`; Klick auf den Hauptknopf „In den Papierkorb“ sendet `{ aktion: 'papierkorb', pfade }` ohne `grund`.
    - Während `d.open && d.classList.contains('st-papierkorb-dialog')` und ohne Modifikatoren (`!ev.ctrlKey && !ev.metaKey && !ev.altKey && !ev.shiftKey && !ev.repeat`): Taste `'1'`..`'5'` löst den zugehörigen Grund-Knopf aus!
  - **Automatisches Weiterblättern nach erfolgreichem Löschen aus der Großansicht:**
    Nach `await stBibLaden(true); rasterZeichnen();`:
    - Wenn `r.anzahl > 0`: Suche in der neuen `ST.liste` zuerst `ausDetail.nachbar`; existiert er, rufe `detailOeffnen(ausDetail.nachbar)` auf. Sonst, falls `ST.liste.length > 0`, öffne `ST.liste[Math.min(Math.max(0, ausDetail.index), ST.liste.length - 1)].pfad`. Ist `ST.liste` leer, bleibt `#dialog` geschlossen (`d.close()`).

### C2 Dienst (`server.py` & `studio.py`)

- In `werkstatt\server.py` (`studio_aktion`):
  `if was == 'papierkorb': return s.papierkorb(pfade, d.get('grund'))`
- In `werkstatt\studio.py`:
  - Konstante `AUSSCHUSS_GRUENDE = {'haende', 'gesicht', 'schrift', 'aufbau', 'sonstiges'}`.
  - In `Studio.__init__`: `self.ausschuss_datei = os.path.join(daten_ordner, 'studio_ausschuss.jsonl')`.
  - `papierkorb(self, pfade, grund=None)`:
    - Funktioniert ohne `grund` (oder mit unbekanntem `grund`) exakt wie bisher (100 % abwärtskompatibel für alle bestehenden Tests und Aufrufer!).
    - Ist `isinstance(grund, str) and grund in AUSSCHUSS_GRUENDE`, lese **vor** `winapi.in_papierkorb(ziele)` für jede gültige Mediendatei in `pfade` über `self._info(pfad)` (falls vorhanden) nur die kompakten Metadaten `{ 'zeit': iso_utc, 'grund': grund, 'datei': rel, 'art': info.get('art'), 'modell': info.get('modell'), 'anbieter': info.get('anbieter') or 'lokal', 'turbo': bool(info.get('turbo')) }` (keine Prompts, keine absoluten Systempfade).
    - **Erst nachdem** `winapi.in_papierkorb(ziele)` erfolgreich war, hänge unter `self._lock` je entfernter Mediendatei eine JSON-Zeile (`ensure_ascii=False`) an `self.ausschuss_datei` an (`os.makedirs(os.path.dirname(self.ausschuss_datei), exist_ok=True)`).

---

## Teil D — Zwei P3-geprüfte Bearbeiten-Vorschläge (`studio.js`)

In `VORSCHLAEGE` in `studio.js` ergänzen (direkt bei den `bearbeiten`-Einträgen, exakter geprüfter Wortlaut aus `STUDIO.md` Abschnitt 6):

```js
  portraet_selfie: { art: 'bearbeiten', name: 'Studio-Porträt aus Selfie', groesse: 'hoch45',
    text: 'Mache aus der Person in Bild 1 ein professionelles Studio-Porträt: Brustbild vor einem schlichten hellgrauen Studiohintergrund, die Person trägt ein dunkelblaues Poloshirt, weiches Studiolicht von vorn links, Schärfe auf den Augen, freundlicher, ruhiger Ausdruck. Gesicht, Frisur, Haarfarbe, Alter und Statur bleiben genau wie in Bild 1.',
    wahl: 'ein dunkelblaues Poloshirt',
    hinweis: 'Vorlage 1: ein Selfie oder Alltagsfoto der Person. Größe Hochformat 4:5 ist gesetzt.' },
  farbstimmung_warm: { art: 'bearbeiten', name: 'Farbstimmung ändern', groesse: 'vorlage',
    text: 'Gib dem Foto eine warme Farbstimmung in Bernstein- und Brauntönen: warme Mitteltöne, leicht angehobene Schatten, sanfter Kontrast. Jedes Detail, alle Personen und Gegenstände und der Bildaufbau bleiben genau gleich.',
    wahl: 'eine warme Farbstimmung in Bernstein- und Brauntönen: warme Mitteltöne, leicht angehobene Schatten, sanfter Kontrast',
    hinweis: 'Vorlage 1: das Foto, dessen Stimmung sich ändern soll; Aufbau, Hände und Gesichter bleiben gleich.' },
```

---

## Teil E — P1-geprüfte Look-Bausteine für „Neues Bild“ (`studio.js`, `index.html`, `style.css`)

### E1 Reine Daten & Funktionen in `studio.js` (vor `document.addEventListener('keydown'`)

Exakt die in Probe P1 (29.11.2026, `STUDIO.md` Zeilen 835–846) verblindet bestätigten englischen Formulierungen:

```js
const LOOK_GRUPPEN = [
  { gruppe: 'licht', titel: 'Licht', eintraege: [
    { id: 'goldene_stunde', name: 'Goldene Stunde', englisch: 'warm low sunlight of the golden hour, long soft shadows' },
    { id: 'low_key', name: 'Low key', englisch: 'low-key lighting, mostly shadow, one small key light' },
    { id: 'gegenlicht', name: 'Gegenlicht', englisch: 'a strong light behind the subject, a glowing rim and flare' },
  ]},
  { gruppe: 'farbe', titel: 'Farbe', eintraege: [
    { id: 'teal_orange', name: 'Teal & Orange', englisch: 'teal shadows and warm orange skin tones' },
    { id: 'warm_bernstein', name: 'Warm bernstein', englisch: 'warm amber and brown tones' },
    { id: 'kuehl_blau', name: 'Kühl blau', englisch: 'cold blue and steel-gray tones' },
    { id: 'erdtoene', name: 'Erdtöne', englisch: 'earthy ochre, olive and rust tones' },
    { id: 'pastell', name: 'Pastell', englisch: 'soft pastel colors, low contrast' },
    { id: 'schwarzweiss', name: 'Schwarzweiß', englisch: 'a black-and-white photograph, monochrome' },
  ]},
  { gruppe: 'schaerfe', titel: 'Schärfe', eintraege: [
    { id: 'offene_blende', name: 'Offene Blende (f/1.4)', englisch: 'aperture f/1.4, shallow depth of field, creamy bokeh' },
  ]},
];
```

1. **`lookLesen(text)`** → `{ basis, licht, farbe, schaerfe, erkannt }`:
   - Prüft, ob `text` am Ende auf `/(?:\s+|^)Look:\s*([^.\n]+)\.\s*$/` endet.
   - Zerlegt den Teil nach `Look:` an `;` (`teile = m[1].split(';').map(s => s.trim()).filter(Boolean)`).
   - Nur wenn `teile.length >= 1` ist, **jedes** Stück exakt einem `englisch`-Text aus `LOOK_GRUPPEN` entspricht und jede Gruppe (`licht`, `farbe`, `schaerfe`) höchstens einmal vorkommt:
     - `erkannt = true`, `basis = text.slice(0, m.index).replace(/\s+$/, '')`, und `licht`/`farbe`/`schaerfe` tragen jeweils die erkannte `id` oder `null`.
   - Andernfalls (kein `Look:` am Ende oder vom Nutzer frei geänderter Wortlaut innerhalb von `Look:`):
     - `{ basis: text, licht: null, farbe: null, schaerfe: null, erkannt: false }` – fremder oder händisch angepasster Text wird niemals überschrieben!

2. **`lookSchreiben(text, gruppe, id)`** → neuer Prompt-String:
   - Liest `akt = lookLesen(text)`.
   - Ist `akt.erkannt`:
     - Schaltet in `gruppe` um: `akt[gruppe] = akt[gruppe] === id ? null : id` (innerhalb jeder Gruppe höchstens 1 aktiver Baustein).
     - Sammelt die gewählten `englisch`-Texte in der festen Reihenfolge `licht`, `farbe`, `schaerfe`.
     - Ist die Liste leer: gibt `akt.basis` zurück.
     - Sonst: gibt `akt.basis ? `${akt.basis} Look: ${teile.join('; ')}.` : `Look: ${teile.join('; ')}.`` zurück.
   - Ist `!akt.erkannt`:
     - Findet den Eintrag `(gruppe, id)`; falls unbekannt, gibt `text` unverändert zurück.
     - Hängt `Look: ${eintrag.englisch}.` sauber hinten an (`const Vorne = text.replace(/\s+$/, ''); return Vorne ? `${Vorne} Look: ${eintrag.englisch}.` : `Look: ${eintrag.englisch}.`;`), sodass danach `lookLesen` diesen neuen Block erkennt und weitere Klicks ihn erweitern oder wieder abwählen können!

3. **`lookHinweis(auswahl)`** → String (leer `''`, wenn kein Hinweis nötig):
   - Wenn `auswahl.schaerfe === 'offene_blende' && (auswahl.licht || auswahl.farbe)`:
     `'„Offene Blende“ ging in Kombination mit Licht oder Farbe im Test oft unter – am stärksten wirkt sie allein.'`
   - Sonst wenn `auswahl.licht === 'goldene_stunde' && auswahl.farbe === 'kuehl_blau'`:
     `'„Goldene Stunde“ und „Kühl blau“ widersprechen sich – meist setzt sich nur einer der beiden Teile durch.'`
   - Sonst wenn `auswahl.farbe && auswahl.farbe !== 'schwarzweiss'`:
     `'Farb-Bausteine färben bei Qwen auch Wände und Möbel in dieser Farbwelt.'`
   - Sonst `''`.

### E2 Oberfläche (`index.html`, `studio.js`, `style.css`)

- In `index.html` direkt unter `#st-sprech-zeile` (vor `#st-motiv-feld`):
  ```html
  <details class="st-looks" id="st-looks" open hidden>
    <summary>Look-Bausteine <span class="leise" id="st-looks-zusammenfassung"></span></summary>
    <div class="st-looks-gruppen" id="st-looks-gruppen"></div>
    <p class="leise st-looks-hinweis" id="st-looks-hinweis" hidden></p>
  </details>
  ```
- Sichtbarkeit in `formAnpassen()`:
  - `#st-looks.hidden = art !== 'bild' || freigestellt;` (bei „Neues Bild“ ohne „Durchsichtiger Hintergrund“ sichtbar, bei allen anderen Arten ausgeblendet).
- In `looksZeichnen()` / `looksAktualisieren()`:
  - Erzeugt einmalig je Gruppe (`Licht`, `Farbe`, `Schärfe`) eine kompakte Zeile mit Gruppenlabel und kleinen Chip-Buttons (`type="button"`, `class="knopf knopf-klein st-look-chip"`, `data-look-gruppe`, `data-look-id`, `aria-pressed="true|false"`).
  - Klick auf einen Chip berechnet `neu = lookSchreiben($('#st-prompt').value, gruppe, id)` und trägt `neu` über `feldErsetzen($('#st-prompt'), neu, neu.length)` ein (`Strg+Z`-fähig!).
  - Bei jeder Änderung von `#st-prompt` (`input`, `vorschlagEinsetzen`, `mitAenderungen`, `formAnpassen`) liest `looksAktualisieren()` per `lookLesen($('#st-prompt').value)` den aktiven Zustand, markiert aktive Chips (`classList.toggle('aktiv', aktiv)` + `aria-pressed`), zeigt in `#st-looks-zusammenfassung` die aktiven deutschen Namen (z. B. `· Goldene Stunde · Teal & Orange` oder `'optional – hängt englischen Zusatz an'`) und aktualisiert `#st-looks-hinweis` mit `lookHinweis(stand)`.
- In `werkstatt\web\style.css`: wenige dezente Zeilen im bestehenden Werkstatt-Stil für `.st-looks`, `.st-looks-gruppen` und `.st-look-chip.aktiv` (hervorgehobener Rahmen/Hintergrund wie aktive Umschalter in der Werkstatt, kein visueller Bruch).

---

## Unterlagen (im selben Worktree aktualisieren)

- `STUDIO.md`:
  - Abschnitt 6 (`Rezepte`): Die beiden P3-Rezepte (`Studio-Porträt aus Selfie`, `Farbstimmung ändern`) aus dem Vorab-Hinweis in die reguläre Rezept-Tabelle übernehmen.
  - Abschnitt 3 / 7: Neue Knopfnamen (`Neue Variation`, `Identisch wiederholen`), Tasten (`N`, `M`, `Entf`, `1`–`5` Ausschussgrund), Sprechtext-Knopf (`<d>[Deutsch|English] …</d>`) und Look-Bausteine knapp ergänzen.

---

## Verifikationsplan & Pflicht-Tests

1. **Neue Testdatei `werkstatt\tests\test_studio_durchsatz.py`:**
   - **Python-Tests (`Studio.papierkorb` mit `grund`):**
     - `papierkorb([rel])` ohne `grund` legt wie bisher keine `studio_ausschuss.jsonl` an.
     - `papierkorb([rel], grund='haende')` schreibt nach erfolgreichem `in_papierkorb` genau eine JSONL-Zeile mit `grund == 'haende'`, `datei == rel`, `art`, `modell`, **ohne** Prompttext.
     - Unbekannter `grund='quatsch'` wird ignoriert (kein Fehler, kein JSONL-Eintrag).
     - Schlägt `winapi.in_papierkorb` fehl (`False`), entsteht kein JSONL-Eintrag.
   - **Node-Tests auf `studio.js` (Slicing vor `document.addEventListener('keydown'`)**:
     - Alle Tabellenfälle für `sprechtextEinsetzen`, `sprechBefund`, `sprechKlammerRichten`, `sprechRichtwert` (inkl. `<d>[Come over here</d>`, `<d>[Schweizer Deutsch] Grüezi</d>`, `Ein Schild mit "Praxis"` → keine Befunde, `She says: "Hi"` → `anfuehrung`).
     - `VORSCHLAEGE.portraet_selfie` (`art === 'bearbeiten'`, `groesse === 'hoch45'`) und `VORSCHLAEGE.farbstimmung_warm` (`art === 'bearbeiten'`, `groesse === 'vorlage'`) vorhanden.
     - `lookLesen`, `lookSchreiben`, `lookHinweis`:
       - Leerer Prompt + Klick `goldene_stunde` → `'Look: warm low sunlight of the golden hour, long soft shadows.'`
       - Bestehender Prompt + `goldene_stunde` + `teal_orange` → `'… Look: warm low sunlight of the golden hour, long soft shadows; teal shadows and warm orange skin tones.'`
       - Wechsel innerhalb derselben Gruppe (`teal_orange` → `schwarzweiss`) ersetzt nur die Farbe.
       - Erneuter Klick auf denselben Chip entfernt ihn; sind alle abgewählt, steht wieder exakt der ursprüngliche Prompt ohne Endleerzeichen.
       - Händisch veränderter `Look: something custom.` wird von `lookLesen` als `erkannt === false` gemeldet und nicht überschrieben.
       - `lookHinweis` für `offene_blende` + Licht, `goldene_stunde` + `kuehl_blau` sowie Farb-Look vs. `schwarzweiss`.
     - Syntaxprüfung `node --check werkstatt/web/studio.js`.
2. **Gesamte Testsuiten grün:**
   - `python -m unittest discover -s werkstatt\tests`
   - `python -m unittest discover -s zentrale\tests`
   - Vorhandener Test `test_hochrechnen.py` (`test_js_nochmal_ohne_prompt`) bleibt unverändert grün!

## Grenzen für den Bau

- Keine Git-Commits, keine Pushes, keine Änderungen außerhalb des Worktrees.
- Keine GPU-/ComfyUI-Läufe, keine Anfragen an laufende Dienste (Ports 3894, 3895, 8188).
- Bestehende ungecommittete Features im Basis-Commit (`Gesicht verbessern`, `Modelle ausblenden`, `CFG/Negativ`) vollständig erhalten – nichts zurückdrehen!
