# Spec: Studio – Sprechtext-Hilfe, „Neue Variation“ als Hauptknopf, Tasten in der Großansicht

_Stand 10.11.2026, Claude. Entwurf, noch nicht gebaut. Anlass: Sascha, 10.11.2026 – ein Video sprach mehr als den
gewünschten Satz; danach Verbesserungsliste mit Astra (xhigh) abgeglichen, Sascha: „Ja, Spec schreiben“ für die kleinen
Punkte._

## Ziel

Drei kleine Änderungen im Reiter Bild & Video, alle nur in der Oberfläche (`werkstatt\web`), ohne neue Auftragsfelder
und ohne Änderung an `werkstatt\studio.py`:

- **A Sprechtext-Hilfe:** Ein Knopf setzt den markierten Wortlaut in die Form, die MiniMax-H3 für Gesprochenes
  erwartet (`<d>[Sprache] Wortlaut</d>`), und das Formular weist auf die bekannten Fehlformen hin.
- **B Großansicht:** „Neue Variation“ wird der Hauptknopf; „Nochmal“ heißt „Identisch wiederholen“.
- **C Tasten in der Großansicht:** Entf, N und M; nach dem Papierkorb öffnet die nächste Datei.

Keiner der Teile garantiert, dass das Modell wortgetreu spricht. A verhindert nur falsche Eingaben vor einem
minutenlangen Rechenlauf.

## Befund am Bestand (10.11.2026)

- Zum Gesprochenen gibt es nur einen Hinweistext (`index.html:177`) und einen Platzhalter in Szene 1
  (`studio.js:1063`). Geprüft oder umgewandelt wird nichts.
- In `Arbeitsmaterial\Studio` stehen 13 Begleitdateien mit `<d>[Deutsch] …</d>` und **14 mit `<d>[Wortlaut</d>`**:
  der Wortlaut steht dort in der eckigen Klammer, die Klammer ist nicht geschlossen. Die laufenden Aufträge vom
  10.11.2026 hatten zusätzlich die Form `say: "Wortlaut"` ganz ohne `<d>`.
- Belegt ist `[Deutsch]` (STUDIO.md, Abnahme 01.10.2026: 20 Wörter laut Whisper wörtlich). Für Englisch gibt es nur das
  Beispiel der 2Wild-Oberfläche (`<d>[English] …</d>`, `index.html:277` dort); im Studio ist `[English]` nicht gemessen.
- Videos haben „Beste“ als Standard (`config.json:519`), eine gemerkte andere Wahl bleibt aber bestehen
  (`studio.js:278`). Belegt ungeeignet für Sprache ist nur „Schnell“ mit DMAD (Hörprobe 29.10.2026).
- In der Großansicht ist „Nochmal“ der hervorgehobene Knopf (`studio.js:1904`); er rechnet mit gleicher Nummer dasselbe
  Ergebnis. Tasten gibt es nur ← → und V (`studio.js:1926`).
- **Gestrichen: „richtiger Wartegrund“.** Die Annahme, jede wartende Kachel nenne pauschal den vorherigen Auftrag,
  stimmt so nicht. Fehlt Grafikspeicher, hat ein Prozess den Auftrag schon genommen (`zustand` „laeuft“, `schritt`
  „platz“), und die Kachel zeigt den echten Grund aus `platz_text` (`studio.py:2085`, `:4065`). „Wartet auf den
  vorherigen Auftrag“ steht nur bei Aufträgen, die noch kein Prozess genommen hat – dort trifft es zu.

## A Sprechtext-Hilfe

### A1 Reine Funktionen (`studio.js`)

Ohne DOM, damit sie sich mit Node prüfen lassen. Sie stehen **vor** der Zeile `document.addEventListener('keydown'`
(der Node-Test in `test_hochrechnen.py:290` schneidet die Datei dort ab; diese Zeichenfolge bleibt die erste ihrer Art).

```js
const SPRECH_SPRACHEN = [{ id: 'de', name: 'Deutsch', kennung: 'Deutsch' }, { id: 'en', name: 'Englisch', kennung: 'English' }];
```

**`sprechtextEinsetzen(text, von, bis, kennung)`** → `{ text, marke }` oder `null`.

- Auswahl leer (nur Leerraum oder `von === bis`): an `von` wird `<d>[kennung] </d>` eingesetzt; `marke` steht direkt
  vor `</d>`.
- Auswahl mit Inhalt: Leerraum am Rand der Auswahl bleibt außerhalb. Vom Rest wird vorn und hinten je höchstens ein
  Anführungszeichen entfernt (`"` `„` `“` `”` `'` `‚` `‘` `’` `«` `»`). Eingesetzt wird `<d>[kennung] Wortlaut</d>`;
  `marke` steht hinter `</d>`.
- Enthält die Auswahl `<d>` oder `</d>` (Groß-/Kleinschreibung egal): `null`, nichts ändert sich.

| Text (Auswahl in ⟦ ⟧) | Kennung | Ergebnis |
|---|---|---|
| `She says: ⟦"Hello there"⟧` | English | `She says: <d>[English] Hello there</d>` |
| `Sie sagt⟦ „Guten Morgen“ ⟧und lächelt` | Deutsch | `Sie sagt <d>[Deutsch] Guten Morgen</d> und lächelt` |
| `Sie winkt.⟦⟧` | Deutsch | `Sie winkt.<d>[Deutsch] </d>` |
| `⟦<d>[Deutsch] Hallo</d>⟧` | Deutsch | `null` |

**`sprechBefund(text)`** → `{ stellen, woerter, befunde }`.

- `stellen`: Zahl der `<d>…</d>`-Paare (ohne Rücksicht auf Groß-/Kleinschreibung, über Zeilen hinweg).
- Je Paar: Beginnt der Inhalt mit `[…]` und hat die Klammer höchstens zwei Wörter und folgt danach Text, ist die
  Klammer die Sprache und der Rest der Wortlaut. Sonst ist der ganze Inhalt Wortlaut.
- `woerter`: Summe der Wörter aller Wortlaute (durch Leerraum getrennte Stücke mit mindestens einem Buchstaben oder
  einer Ziffer).
- `befunde`: Liste aus diesen Kennungen, jede höchstens einmal, in dieser Reihenfolge:
  - `klammer`: Ein Inhalt beginnt mit `[`, und die Klammer ist nicht geschlossen, hat mehr als zwei Wörter oder es
    folgt kein Text nach ihr.
  - `ohne_ende`: Es gibt mehr `<d>` als `</d>`.
  - `anfuehrung`: Der Text enthält kein `<d>`, aber ein Sprechverb mit folgendem Anführungszeichen:
    `/\b(says?|said|saying|sagt|sagen|sagte|spricht|ruft|flüstert|whispers?|shouts?)\b[^\n"„“”«»]{0,12}["„“”«]/i`.

**`sprechKlammerRichten(text, kennung)`** → Text. Für jedes Paar mit Befund `klammer`: die öffnende `[` und, falls
vorhanden, die zugehörige `]` entfallen; davor kommt `[kennung] `. Alle anderen Paare bleiben Zeichen für Zeichen gleich.

| Vorher | Kennung | Nachher |
|---|---|---|
| `<d>[Come over here</d>` | English | `<d>[English] Come over here</d>` |
| `<d>[Come over here right now]</d>` | English | `<d>[English] Come over here right now</d>` |
| `<d>[Hello]</d>` | English | `<d>[English] Hello</d>` |
| `<d>[Deutsch] Guten Morgen</d>` | English | unverändert |
| `<d>[Schweizer Deutsch] Grüezi</d>` | Deutsch | unverändert |

**`sprechRichtwert(sekunden)`** → `Math.round(sekunden * 3)` (24 Wörter je 8 s). Die Oberfläche übergibt
Bilder ÷ Bilder je Sekunde, also bei „5 s“ (124 Bilder) 5,17 s und damit 16.

### A2 Bedienung

- Unter dem Feld „Beschreibung“, nur bei Videoarten: eine Zeile `#st-sprech-zeile` mit dem Knopf `#st-sprech`
  „Als Sprechtext“ (`knopf knopf-klein`) und der Auswahl `#st-sprech-sprache` (Deutsch, Englisch; `aria-label`
  „Sprache des Sprechtexts“). Tipp am Knopf: „Markierten Wortlaut als Gesprochenes kennzeichnen. Ohne Markierung kommt
  eine leere Markierung an die Schreibmarke.“
- Der Knopf arbeitet auf `#st-prompt` mit dessen `selectionStart`/`selectionEnd` (die bleiben nach dem Klick erhalten).
  Ersetzt wird so, dass Strg+Z den Schritt zurücknimmt (Feld fokussieren, Bereich wählen,
  `document.execCommand('insertText', false, neu)`; scheitert das, `setRangeText`). Danach steht die Schreibmarke auf
  `marke`, das Feld hat den Fokus, und es läuft dasselbe wie nach einer Eingabe (`rezeptHinweis`, `formMerken`, A3).
  Bei `null`: Meldung über `stMelden` „Die Auswahl enthält schon eine Sprech-Markierung.“
- **Szenenfolge:** Unter dem gemeinsamen Teil ist der Knopf ausgeblendet, die Sprachauswahl bleibt sichtbar. Jede Szene
  bekommt in ihrer Kopfzeile einen eigenen Knopf „Als Sprechtext“ (gleiches Verhalten auf dem Textfeld der Szene,
  danach `s.text` nachführen und `formMerken`).
- Die gewählte Sprache wird wie die übrigen Formularwerte in `werkstatt.studio` gemerkt (`sprechsprache`), Standard
  Deutsch.

### A3 Hinweise

Neuer Bereich `#st-sprech-hinweis` (`class="st-hinweis"`, `role="status"`) direkt unter `#st-video-tipp`, nur bei
Videoarten, ausgeblendet, wenn er nichts zu sagen hat. Er wird bei jeder Eingabe in `#st-prompt` und in den
Szenenfeldern sowie in `formAnpassen()` neu gebaut. Reihenfolge der Zeilen:

| Auslöser | Text | Knopf |
|---|---|---|
| Befund `klammer` | „In der eckigen Klammer steht nur die Sprache, der Wortlaut folgt dahinter – etwa <d>[English] Wortlaut</d>.“ | „Richten“: `sprechKlammerRichten` mit der gewählten Sprache |
| Befund `ohne_ende` | „Zu <d> fehlt das schließende </d>.“ | – |
| Befund `anfuehrung` | „Soll etwas gesprochen werden? Den Wortlaut markieren und „Als Sprechtext“ drücken – das Videomodell erwartet Gesprochenes in dieser Markierung.“ | – |
| Szenenfolge, gemeinsamer Teil enthält `<d>` | „Gesprochenes gehört in die einzelne Szene, nicht in den gemeinsamen Teil – sonst wird es in jeder Szene gesagt.“ | – |
| `stellen` > 0 | „Sprechtext: n Wörter · Richtwert bis etwa m bei s Sekunden“; liegt n über m, zusätzlich „ – mehr als der Richtwert: kürzer fassen oder einen längeren Clip wählen“ | – |
| `stellen` > 0, Art „Aus Text“ oder „Aus Bild“, `dmad_verfuegbar`, gewählte Qualität = `dmad_schritte` | „„Schnell“ ist für Sprache ungeeignet: Die Stimme hallt, das Mundinnere ist oft falsch.“ | „Beste nehmen“: setzt die Qualitätsstufe mit `standard: true` und ruft `formAnpassen()` |

- Länge für den Richtwert: bei „Aus Text“, „Aus Bild“, „Mit Referenz“ die gewählte Länge; bei „Weiterführen“ das neue
  Stück (`weiterWerte().neu`); in der Szenenfolge je Szene ihr neues Stück. In der Szenenfolge beginnen die Zeilen der
  Szenen mit „Szene n: “, und die Wörterzeile erscheint je Szene nur, wenn sie über dem Richtwert liegt.
- Kein Hinweis „zu wenig Wörter“: Ein kurzer Satz mit Pause ist erlaubt.
- Kein Hinweis sperrt „Erstellen“.

### A4 Texte

- `#st-video-tipp` (`index.html:177`): „Gesprochenes: den Wortlaut markieren und „Als Sprechtext“ drücken – daraus
  wird `<d>[Deutsch] Wortlaut</d>`. In der eckigen Klammer steht nur die Sprache. Richtwert 20–24 Wörter je 8 s.
  Verlange ein scharfes Bild; Wörter wie Körnung, Dunst oder weich machen das Video weich.“
- Platzhalter Szene 1 (`studio.js:1063`): „Was geschieht, was macht die Kamera, was wird gesagt? Gesprochenes
  markieren und „Als Sprechtext“ drücken.“

## B Großansicht: „Neue Variation“ als Hauptknopf

In `detailOeffnen` (`studio.js:1903–1911`):

- „Variation“ heißt **„Neue Variation“**, Tipp „Gleiche Einstellungen, neue Variationsnummer – ergibt ein anderes
  Ergebnis (N)“. „Nochmal“ heißt **„Identisch wiederholen“**, Tipp „Gleiche Einstellungen und gleiche
  Variationsnummer – ergibt dasselbe Ergebnis noch einmal“.
- Hauptknopf (`knopf-haupt`) und erster in der Zeile ist „Neue Variation“, wenn eine neue Nummer etwas ändert:
  `!grund && !ohneStufe && (!VIDEO_HILFEN.includes(i.art) || i.art === 'video_hochrechnen')`. Sonst bleibt „Identisch
  wiederholen“ Hauptknopf und erster, wie heute.
- Wann die Knöpfe gesperrt sind und was sie senden, bleibt unverändert (`wiederAnfrage`). Die Meldungen danach bleiben.
- Der Tipp bei „Mit Änderungen …“ für Hochgerechnetes lautet „… – Identisch wiederholen oder neu hochrechnen“ und
  bekommt sonst „(M)“ angehängt.
- Die Knöpfe bekommen Kennungen: `st-detail-variation`, `st-detail-wiederholen`, `st-detail-aendern`,
  `st-detail-papierkorb` (`stKnopf` erhält dafür die Option `id`).
- „Passt“/„Nochmal“ der Szenenfolge bleibt, wie es ist (dort rechnet „Nochmal“ mit neuer Nummer).

## C Tasten in der Großansicht

Im vorhandenen Tastenhörer (`studio.js:1926`), unter denselben Bedingungen wie bisher (Großansicht offen, Fokus nicht
in Eingabefeld, Auswahl, Textfeld oder Video), zusätzlich nur ohne Strg, Alt, Meta und Umschalt und nicht bei
gehaltener Taste (`ev.repeat`):

| Taste | Wirkung |
|---|---|
| Entf | wie „In den Papierkorb …“: öffnet die vorhandene Abfrage |
| N | wie „Neue Variation“, wenn der Knopf nicht gesperrt ist |
| M | wie „Mit Änderungen …“, wenn der Knopf nicht gesperrt ist |

- Die Tasten lösen den jeweiligen Knopf über seine Kennung aus; es gibt keinen zweiten Weg am Knopf vorbei.
- Tipps nennen die Taste: „In den Papierkorb … (Entf)“.
- **Nach dem Papierkorb aus der Großansicht** (Taste oder Knopf): Nach dem Neuladen der Bibliothek öffnet die
  Großansicht der Datei, die in der Liste folgte; gab es keine, die davor; sonst bleibt sie zu. ‹ › und die Pfeiltasten
  arbeiten danach auf der neuen Liste. „Behalten“ öffnet die Großansicht derselben Datei wieder.
- In der Abfrage hat weiter „Behalten“ den Fokus: Entf und gleich Enter löscht nichts.
- Das Löschen aus der Mehrfachauswahl bleibt unverändert.

## Nicht-Ziele

- Kein eigenes Sprechtext-Feld, keine neuen Auftragsfelder, keine Änderung an gespeicherten Prompts, Begleitdateien
  oder an „Identisch wiederholen“ alter Dateien.
- Keine Sprachprüfung mit Whisper, kein automatisches Neurechnen, kein Häkchen „sonst keine Sprache“.
- Keine automatische Umwandlung von Anführungszeichen (sie können sichtbare Schrift meinen).
- Keine Änderung an Warteschlange, Wartetexten, Bibliothek oder Formularbreite.
- Keine neuen Farben oder Klassen über das Nötige hinaus; vorhandene `knopf`-, `st-zeile`- und `st-hinweis`-Stile.

## Grenzen für den Bau

- Nur `werkstatt\web\studio.js`, `werkstatt\web\index.html`, bei Bedarf wenige Zeilen in `werkstatt\web\style.css`,
  dazu der neue Test. `werkstatt\studio.py`, `server.py`, `config.json` bleiben unberührt.
- Kein zusätzlicher `document`-weiter Tastenhörer vor dem vorhandenen; keine Zeitgeber, kein periodisches Neuladen.
- Vor dem Tastenhörer stehen nur Konstanten und Funktionen. Ereignisse an Formularelementen (`$(…).addEventListener`)
  werden wie bisher dahinter im Abschnitt „Ablauf“ angebunden, sonst bricht der vorhandene Node-Test (dort gibt es
  kein `$`).
- Oberflächentexte deutsch, genau wie oben.
- Keine echten Aufträge an ComfyUI aus Tests oder Abnahme.

## Verifikationsplan

1. **Tests:** neue Datei `werkstatt\tests\test_studio_sprechtext.py`, Node-Prüfung nach dem Muster von
   `test_js_nochmal_ohne_prompt` (ohne Node: überspringen). Sie prüft alle Zeilen der drei Tabellen in A1, dazu:
   `sprechBefund` für `<d>[Deutsch] eins zwei drei</d>` (1 Stelle, 3 Wörter, keine Befunde), für `<d>[eins zwei drei</d>`
   (`klammer`), für `<d>[Deutsch] offen` (`ohne_ende`), für `She says: "Hi"` (`anfuehrung`), für `Ein Schild mit
   "Praxis"` (keine Befunde); `sprechRichtwert(5)` = 15, `sprechRichtwert(8)` = 24.
2. **Ganzer Lauf:** `"%APPDATA%\uv\python\cpython-3.12.14-windows-x86_64-none\python.exe" -m unittest discover -s
   werkstatt\tests` ohne Fehler; der vorhandene Node-Test in `test_hochrechnen.py` läuft weiter.
3. **Abnahme im Browser** (Claude, eigene Werkstatt-Instanz aus dem Bau-Worktree auf freiem Port mit eigenem, leerem
   `werkstatt\daten`; die Bibliothek wird nur gelesen. Schreibende Aufrufe – `Erstellen`, „Neue Variation“,
   Papierkorb – laufen gegen ein abgefangenes `fetch`: Es entsteht kein Auftrag, und keine Datei wird bewegt. Für
   die Papierkorb-Prüfung meldet die Attrappe Erfolg und lässt die Datei beim folgenden Lesen der Bibliothek weg):
   - „Aus Text“: `She says: "Hello there"` eingeben → Hinweis `anfuehrung`. Wortlaut samt Anführungszeichen markieren,
     Sprache Englisch, „Als Sprechtext“ → Feld zeigt `She says: <d>[English] Hello there</d>`, Hinweis weicht der
     Wörterzeile, Strg+Z stellt den alten Text her.
   - `<d>[Come over here</d>` eingeben → Hinweis `klammer`, „Richten“ → `<d>[English] Come over here</d>`.
   - Qualität „Schnell“ mit Sprechtext → Hinweis und „Beste nehmen“ stellt um; bei „Mit Referenz“ kein solcher Hinweis.
   - 5 s und 20 Wörter → Zusatz „mehr als der Richtwert“; 5 s und 4 Wörter → kein Zusatz.
   - Szenenfolge: `<d>` im gemeinsamen Teil → Hinweis; Knopf in Szene 2 wirkt nur auf Szene 2; nach Neuladen der Seite
     stehen Texte und Sprache wieder da.
   - Großansicht eines Bildes: „Neue Variation“ hervorgehoben und vorn; bei einem Pose-Skelett „Identisch wiederholen“.
   - Tasten: N sendet genau eine Anfrage mit neuer Nummer; M füllt das Formular; Entf öffnet die Abfrage, Enter behält
     und zeigt dieselbe Datei wieder; Bestätigen zeigt die folgende Datei, ← führt nicht zur gelöschten. Im
     Suchfeld und im Beschreibungsfeld lösen N, M und Entf nichts aus.
   - Bild- und andere Arten: Zeile und Hinweisbereich sind ausgeblendet.
4. **Unterlagen** (fester letzter Schritt jeder Studio-Änderung): README „Bild & Video“ (Sprechtext, Knopfnamen,
   Tasten), STUDIO.md („Videos im Detail“ und Abschnitt 7: `[English]`, die beiden Fehlformen, neue Knopfnamen), Skill
   `bild-video-studio` (SKILL.md: Sprachkennung und Fehlform `<d>[Wortlaut</d>`), PLAN.md mit Datum und Abnahme.

## Offen

- **`[English]` im Studio messen** (nur auf Saschas Ja, etwa 4 min Rechenzeit): ein 5-s-Clip „Aus Text“ in „Beste“ mit
  einem englischen Satz in `<d>[English] …</d>`, danach Whisper-Abgleich. Bis dahin steht im Tipp der Sprachauswahl
  „Englisch: nach dem Beispiel von 2Wild, im Studio noch nicht gemessen“.
- **Hinweis „Wer spricht?“ (geprüft 26.11.2026, vorerst nicht aufnehmen):** Gedacht war ein Befund `ohne_sprecher`
  (vor `<d>` kein Sprechverb wie says/asks/sagt/fragt, kein „voiceover“/„aus dem Off“) mit dem Text „Wer spricht?
  Schreib die Person davor, etwa „Die Frau sagt: <d>[Deutsch] …</d>“.“ Der Lippen-Test (PLAN.md, „Lippen-Test“) zeigt
  bei einer Person in Nahaufnahme 6 von 6 Mundbewegung, auch mit bloßem `<d>…</d>`. Der Hinweis würde bei der
  häufigsten Form jedes Mal anschlagen, ohne belegten Nutzen. Aufnehmen erst, wenn ein Fall zeigt, dass die
  Sprecherangabe hilft (etwa mehrere Personen im Bild); dann nur bei mehr als einer Person auslösen, falls sich das
  erkennen lässt, sonst als ruhiger Tipp in `#st-video-tipp` statt als Befund.
