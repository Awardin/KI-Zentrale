# Spec: Studio – Look-Bausteine, Kamerafahrten, neue Vorlagen und ihre Verwaltung in der Oberfläche

_Stand 28.11.2026, Claude. **Entwurf nach Astra-Runde 3 (max, letzte Runde): kein APPROVED. Die Befunde der Runde 3 sind eingearbeitet, aber
nicht erneut gegengelesen. Die Proben P1–P3 sind laut Astra startklar. Noch nicht gebaut.** Protokoll:
`SPEC-studio-look-cloud-REVIEW-LOG.md` (gemeinsam mit [SPEC-studio-cloud.md](SPEC-studio-cloud.md); beide Teile haben
getrennte Baufreigaben)._

## Anlass und Auftrag

Sascha prüfte am 28.11.2026 das Higgsfield-Angebot und fragte, ob ein Umstieg auf den offenen Nachbau Freefield
(`neuregex/freefield`, MIT) lohnt und wie mehr Qualität entsteht. Befund: kein Umstieg (andere Modellbasis, Docker,
ein ComfyUI 0.42, kennt die Zentrale nicht; Bildmodell laut Freefields eigener Quelle gleichauf mit Qwen-Image 2.1).
Wertvoll ist, woraus Higgsfields „Cinema Studio“ im Kern besteht: **Auswahlfelder, die geprüfte Prompt-Bausteine
schreiben** (Licht, Farbe, Objektiv, Kamerafahrt), und **feste Vorlagen** über wenigen Abläufen.

Auftrag Sascha, 28.11.2026: „Spec schreiben“, dazu: „Wichtig wäre, dass man alles über die Oberfläche entsprechend
einstellen und anpassen kann.“ (Der zweite Wunsch, kie.ai, steht in SPEC-studio-cloud.md.)

## Ziel und „fertig“

1. **Look-Bausteine beim neuen Bild:** Licht, Farbstimmung, Bildwinkel, Schärfentiefe, Kamera-Look, Objektiv aus Listen.
2. **Kamera-Bausteine bei Videos** („Aus Bild“, „Aus Text“): Kamerafahrt und Tempo aus Listen.
3. Die Auswahl hängt einen sichtbaren, eingefrorenen **Zusatz** an den Prompt. In den Standardsatz kommt nur, was in
   einer verblindeten Probe mit unseren Modellen erkennbar wirkt und nichts beschädigt – und nur für die Art, für die es
   geprüft wurde. Ein kleiner Standardsatz ist ein gültiges Ergebnis.
4. **Vorlagen:** neue geprüfte Vorschläge beim Bearbeiten (Produkt, Porträt, Behandlung).
5. **Verwaltung in der Oberfläche:** Bausteine und eigene Vorlagen lassen sich im Studio anlegen, ändern, ausblenden,
   löschen und auf den Standard zurücksetzen – ohne Datei von Hand zu ändern.

Ohne neue Angabe bleibt jeder bestehende Auftrag unverändert: Für einen Auftrag ohne Zusatz gibt die Werkstatt
denselben Graphen an ComfyUI wie vorher, und die Bilddaten sind gleich (Abnahme).

## Was übernommen wird und was nicht

| Quelle | Übernommen | Nicht übernommen |
|---|---|---|
| Freefield `apps/cinema-studio/app.json`, `apps/cinema-video/app.json` (MIT; Kameravokabular dort aus `open-higgsfield-ai`, MIT) | Wortlaut der Look- und Kamerafahrt-Bausteine als **Kandidaten**; Lehre „den Look ausschreiben, nicht das Gerät nennen“; Lehre „eine Kamerafahrt hält, bei zweien stimmt die Reihenfolge nicht“ | App, Server, Docker, Modelle (FLUX 3 Klein, LTX-2.5, Wan), Genre/Ära-Listen, Tempo „Dynamic/Chaotic“ (verlangen Schnitte) |
| Freefield `tools/template_apps.py` (MIT) | Idee und Inhalt einiger Vorlagen (Packshot, Makro, Produkt in der Hand, Studio-Porträt, Hautretusche, Farbstimmung) – neu formuliert nach STUDIO.md Abschnitt 7 | die übrigen Vorlagen (Spaß-Effekte, LoRA-Effekte, Outpainting) |
| Kurs „Zero Shoots“ (`Skills\aktiv\ki-werbevideo\references\kurs\…`) | bleibt Planungswissen der Agenten; die Lehre „Korn, Halation, Weichheit lokal weglassen“ wird in der Probe gegengeprüft | kein Kurstext in der Oberfläche (nur interne Nutzung) |
| Astra, Runden 1–2 (Ideen) | Vorlage „Behandlung nach Foto mit Teamporträt“; Gegenprobe „Überschrift nachträglich setzen“; „Startbild erst freigeben, dann animieren“; Kontaktbogen mit gleichen Detailausschnitten | – |

## Begriffe

- **Baustein:** kurzer Prompt-Teil mit deutschem Namen, gehört zu einer von acht festen **Gruppen** (Licht, Farbe,
  Bildwinkel, Schärfe, Kamera-Look, Objektiv, Kamerafahrt, Tempo). Je Gruppe höchstens einer. Jeder Baustein nennt die
  Arten, für die er bestanden hat; je Art darf er einen eigenen Wortlaut haben.
- **Zusatz:** das, was an den Prompt gehängt wird: die gewählten Bausteine (Teile) plus optional „Eigener Zusatz“
  (Freitext). Er wird beim Anlegen eines Auftrags **im Server zusammengesetzt und als fertiger Text eingefroren**.
- **Vorschlag / Vorlage:** fertiger Prompt für eine Art (heute `VORSCHLAEGE` in `werkstatt\web\studio.js`).
  „Standard-Vorschläge“ sind geprüft und bleiben im Code; „eigene Vorlagen“ legt Sascha in der Oberfläche an.
- **Standardsatz / Nutzerstand:** Standardsatz = geprüfte Bausteine im Repository
  (`werkstatt\studio_bausteine.json`). Nutzerstand = Saschas Änderungen in `werkstatt\daten\studio_bausteine.json`
  (nicht im Repository). Angezeigt wird die Zusammenführung.

## Teil P: Proben vor dem Bau (Claude, ohne Codeänderung)

Die Proben entscheiden, **was** in den Standardsatz kommt. Sie brauchen keinen neuen Code: Der Zusatz wird von Hand
genau in dem Satzbau an den Prompt gehängt, den später der Server benutzt (Teil A1). Rechnen über den Skill
`bild-video-studio` (Werkstatt, Platz-Anmeldung wie immer), Projekt „Look-Probe“. Jede Probe beginnt mit einem kleinen
Teil (unter 10 min); der Rest läuft erst nach Saschas Ja zur genannten Dauer (Regel: lange GPU-Läufe vorher fragen).

### Verblindung (gilt für P1 bis P3)

- Ein kleines Skript baut je Satz ein **neues Rasterbild** aus den Ergebnissen (damit keine Prompts aus den Dateiköpfen
  mitwandern), vergibt Zufallskennungen und mischt die Reihenfolge. Die Zuordnung liegt in einer Datei, die der
  Bewerter nicht sieht.
- **Bewerter 1** ist eine frische Instanz ohne Kenntnis der Zuordnung (Codex mit Bildeingabe oder ein Claude-Subagent).
  Sie sieht die Basis offen als „Referenz“, daneben die Kandidaten einer Gruppe und eine neutrale Kontrolle
  (`Look: a photograph.`) nur mit Kennung, und die Liste der möglichen Eigenschaften dieser Gruppe plus „keine
  Änderung“. Sie ordnet jedem Bild genau eine Angabe zu.
- **Kontrollfehler** (die neutrale Kontrolle bekommt eine Eigenschaft zugeordnet) werden gezählt und mit dem Ergebnis
  berichtet; es wird **nicht** so lange neu gemischt, bis es passt. Liegt die Fehlerquote einer Gruppe über einem
  Viertel, gilt die Gruppe als nicht auswertbar; eine Wiederholung nimmt das vorher festgelegte Ersatzmaterial (Motiv
  (d) und Ersatzmotiv (e) „Kursraum mit zwei Personen bei einer Übung“, je Nummer 44 und 55 – vier Fälle) und zählt
  eigenständig; fällt die Gruppe wieder durch, wird sie verworfen.
- **Schadensprüfung** macht Claude danach offen gegen die Basis, an gleichen Detailausschnitten in Originalgröße
  (Gesicht, Hände, Etikett) nebeneinander.
- **Sascha** bewertet die Finalisten am Kontaktbogen, bevor die Namen aufgedeckt werden (wirkt wie benannt? besser,
  gleich, schlechter als die Referenz?). Sein Urteil geht vor.

### P1 Look-Bausteine am Bild (Qwen-Image 2.1, Turbo, quer 16:9, etwa 1 MP)

- **Motive:** (a) Brustbild einer Therapeutin im Behandlungsraum, (b) Produkt auf einem Tisch (Flasche mit lesbarem
  Etikett), (c) Empfang einer Praxis ohne Personen; für die Bestätigung (d) Therapeut und Patientin an der Liege
  (Halbnahe). Deutsch, ausführlich, Personen mit Aussehen.
- **Kandidaten (33):**

  | Gruppe | Kandidaten (Name → Text) | Motive der Sichtung |
  |---|---|---|
  | Licht (8) | Fensterlicht → `soft daylight from a single window at the side` · Gegenlicht → `a strong light behind the subject, a glowing rim and flare` · Weiches Kreuzlicht → `two soft lights crossing from opposite sides` · Low key → `low-key lighting, mostly shadow, one small key light` · Lampen im Bild → `lit only by practical lamps visible in the scene` · Silhouette → `the subject in silhouette against a bright background` · Goldene Stunde → `warm low sunlight of the golden hour, long soft shadows` (eigen) · Helles Studio → `bright, even, soft studio light, clean and friendly` (eigen) | a, c |
  | Farbe (8) | Teal und Orange → `teal shadows and warm orange skin tones` · Warm bernstein → `warm amber and brown tones` · Kühl blau → `cold blue and steel-gray tones` · Pastell → `soft pastel colors, low contrast` · Verblasster Film → `faded film colors with lifted blacks` · Schwarzweiß → `black and white` · Erdtöne → `earthy ochre, olive and rust tones` · Bleach Bypass → `desaturated, high-contrast bleach-bypass color` | a, c |
  | Bildwinkel (5) | 24 mm weit → `a dynamic wide 24mm perspective` · 35 mm natürlich → `a natural 35mm perspective` · 50 mm → `a standard 50mm perspective` · 85 mm Porträt → `a classic 85mm portrait perspective` · Makro → `extreme macro detail` | a, b |
  | Schärfe (3) | Offen → `aperture f/1.4, shallow depth of field, creamy bokeh` · Mittel → `aperture f/4, balanced depth of field` · Durchgehend scharf → `aperture f/11, deep focus clarity, sharp foreground to background` | a, b |
  | Kamera-Look (4) | Digital klar → `the crisp, clean detail of 8K digital cinema` · Vollformat natürlich → `the full-frame digital cinema look, natural and smooth` · 70 mm Film → `the rich detail and fine grain of large-format 70mm film` · 16 mm Film → `the soft, grainy texture of 16mm film` (Erwartung: macht weich) | a, c |
  | Objektiv (5) | Anamorph → `a classic anamorphic widescreen look with oval bokeh and blue streak flares` · Vintage → `soft vintage rendering with gentle flare` · Klinisch scharf → `ultra-sharp clinical detail` · Tilt-Shift → `tilt-shift selective focus` · Halation → `a halation glow around the highlights` | a, b |

- **Stufe 1, Sichtung:** je Kandidat 2 Motive × 2 Nummern (11, 22) = 132 Bilder, dazu je Motiv und Nummer eine Basis und
  eine neutrale Kontrolle (12 Bilder). Je 5–8 s, zusammen etwa 20 min. Kleiner Teil zuerst: Gruppe Licht, Motiv (a),
  Nummer 11 (10 Bilder, ≈ 2 min).
- **Stufe 2, Bestätigung:** jeder Kandidat, der Stufe 1 besteht, einmal mit Motiv (d) und Nummer 33, wieder verblindet.
- **Aufnahmeregel:**
  1. *Erkennbar:* Bewerter 1 ordnet den Kandidaten in mindestens 3 von 4 Sichtungsbildern und im Bestätigungsbild
     richtig zu, in einer auswertbaren Gruppe (siehe Kontrollfehler).
  2. *Erhalt, je Gruppe:* Licht, Farbe, Kamera-Look, Objektiv: Motiv, Zahl der Personen, Bildaufbau und Etikett bleiben.
     Bildwinkel, Schärfe: Motiv, Personen und Etikett bleiben; der Ausschnitt darf sich so ändern, wie der Name sagt.
  3. *Kein Schaden* (offene Prüfung an Detailausschnitten): kein Gerät im Bild (außer „Lampen im Bild“), keine neue
     Schrift, Haut nicht weicher oder künstlicher als in der Basis, nicht mehr Anatomiefehler als in der Basis.
  4. *Sascha* stuft den Finalisten nicht als „schlechter als die Referenz“ ein.
  Was durchfällt, kommt nicht in den Standardsatz und wird in STUDIO.md Abschnitt 8 mit Zahlen vermerkt.
- **Zusatzfragen (je klein, verblindet):** (1) *Kombination:* 6 sinnvolle Sätze aus 3–4 Gruppen × 2 Motive × 2 Nummern:
  bleiben alle Teile erkennbar? (2) *Sprache:* 6 bestandene Bausteine zusätzlich deutsch; der Wortlaut mit der besseren
  Erkennungsrate gewinnt, bei Gleichstand englisch. Die Namen in der Oberfläche sind in jedem Fall deutsch.
  (3) *Ausformulieren:* 4 Fälle mit „Wunsch ausformulieren“: bleibt der Zusatz erkennbar, wenn er im Wunsch steht?
  (4) *Stelle:* 4 Bausteine vorn statt hinten. Die Probe legt die Stelle fest; danach steht sie als feste Regel in A1.

### P2 Kamerafahrten und Tempo am Video (MiniMax-H3, 960 × 544, 5 s)

- **Startbilder:** drei Motive, je drei Standbilder aus dem Studio, **Sascha wählt je eines**, bevor ein Video gerechnet
  wird: (a) Therapeutin behandelt eine Schulter (Halbnahe), (b) Empfang ohne Personen, (c) Therapeutin geht durch den
  Praxisflur, von hinten gesehen.
- **Kandidaten (12)**, Satz `The camera <Text>.`, jeder mit dem Motiv, an dem er sich beurteilen lässt:

  | Fahrt → Text | Motiv |
  |---|---|
  | Statisch → `stays locked off on a tripod, perfectly still` | a, b |
  | Heranfahren → `slowly dollies in toward the subject` · Wegfahren → `slowly dollies back away from the subject` · Langsamer Zoom → `zooms in slowly` · Bogen rechts → `arcs right around the subject` · Schärfe verlagern → `racks focus from the foreground to the background` · Handkamera → `is handheld, with a slight natural shake` | a |
  | Schwenk rechts → `pans right` · Neigen nach oben → `tilts up` · Seitfahrt rechts → `trucks right, sliding sideways` · Kran hoch → `cranes up and back, rising over the scene` | b |
  | Mitfahrt → `tracks behind the subject as they move` | c |

- **Immer nur ein Faktor je Stufe; jede Stufe hat je Motiv einen Kontrollclip ohne Kamerasatz mit gleicher Nummer und
  gleicher Stufe:**
  1. *Sichtung:* Art „Aus Bild“, Nummer 11, Stufe „Schnell“: 13 Clips (Statisch an zwei Motiven) + 3 Kontrollen
     (≈ 21 min). Kleiner Teil zuerst: Motiv (a), Kontrolle + 3 Fahrten (≈ 6 min).
  2. *Stufe:* die Bestandenen mit 8 Schritten, sonst alles gleich (mit Kontrollen).
  3. *Nummer:* die Bestandenen mit Nummer 22, 8 Schritte (mit Kontrollen).
  4. *Art „Aus Text“:* die Bestandenen je ein Clip mit einem passenden Textmotiv und eigener Kontrolle.
  Ein Baustein wird nur für die Art freigegeben, für die er alle Stufen bestanden hat.
- **Tempo** als eigener Faktor an 3 bestandenen Fahrten: ohne, mit `One continuous shot, no cuts.`, mit `Calm pacing:
  slow, unhurried movement in one long take.`
- **Zusatzfrage:** Kamerasatz vorn oder hinten (3 Fahrten); danach feste Regel in A1.
- **Urteil:** Bewerter 1 bekommt je Clip einen dichten Standbildstreifen (13 Bilder, neu gebautes Rasterbild) mit
  Kennung und benennt die Kamerabewegung aus der Liste plus „keine“; der Kontrollclip ist dabei. Ob es Schnitte gibt und
  wie das Tempo wirkt, beantwortet er in getrennten Fragen, bevor er die Bewegung benennt. Dazu misst ein Skript
  die Bewegung getrennt für Bildrand (Hintergrund) und Bildmitte (Motiv), sofern das mit vorhandenem ffmpeg und der
  Standardbibliothek geht – das trennt Kamerafahrt von Motivbewegung. Sascha sieht die Finalisten als ganze Clips,
  verblindet, und benennt die Bewegung.
- **Aufnahmeregel:** in jeder Stufe richtig erkannt und vom Kontrollclip unterschieden; keine Schnitte; Person und Raum
  bleiben dieselben; „Statisch“ besteht, wenn der Hintergrund sich messbar weniger verschiebt als im Kontrollclip oder
  gar nicht. Gespiegelte Fassungen (links, unten) kommen nur dazu, wenn ihre Grundfassung besteht und sie selbst die
  Stufen 1 bis 3 bestehen.
- **Look-Gruppen bei Videos sind nicht Teil dieser Fassung** (bei „Aus Bild“ trägt das Startbild den Look; für „Aus
  Text“ bräuchte es eine eigene Probe).

### P3 Vorlagen am Bearbeiten (Qwen-Image 2.1, Turbo)

- Kandidaten (7): **Packshot**, **Produkt-Makro**, **Produkt in der Hand**, **Studio-Porträt aus Selfie**, **Haut
  natürlich retuschieren**, **Farbstimmung ändern**, **Behandlung nach Foto mit Teamporträt** (Bild 1: Foto des
  richtigen Handgriffs, Bild 2: Porträt; Haltung und Hände wie Bild 1, Person wie Bild 2). Wortlaut deutsch nach
  STUDIO.md Abschnitt 7.
- **Gepaart:** je Vorlage 2 Eingaben × 2 Nummern, und **dieselben** Eingaben und Nummern mit einem einfachen
  Vergleichsprompt (ein Satz ohne die Vorlage): 7 × 8 = 56 Bilder, ≈ 14 min. Verblindet je Paar: Original offen,
  Vorlage und Vergleich mit Kennung.
- **Aufnahmeregel:** Die Vorlage erfüllt den Zweck in 4 von 4 und ist in mindestens 3 von 4 Paaren besser als der
  Vergleichsprompt (sonst braucht es sie nicht); Produkt und Etikett bzw. Gesicht bleiben (Etikett Zeichen für Zeichen,
  Gesicht in Originalgröße); bei „Haut“ sind Poren noch zu sehen. Der bestandene Wortlaut wird eingefroren und mit
  Befund als Kommentar in den Code übernommen.
- **Gegenprobe Anzeigenposter:** dasselbe Motiv einmal mit von Qwen gemalter Überschrift, einmal mit nachträglich
  gesetzter Überschrift (Atelier oder HTML, Hausschrift), bei Handybreite verglichen. Erwartung: nachträglich gewinnt;
  dann gibt es keine Poster-Vorlage, sondern beim Packshot den Hinweis „Text im Atelier setzen“.

## Teil A: Bausteine im Auftrag (Scheiben S1a Bild, S1b Video)

### A1 Daten und Satzbau

- `werkstatt\studio_bausteine.json` (neu, im Repository): `schema`, `gruppen` (id, name, Reihenfolge),
  `bausteine` (id wie `licht.fenster`, gruppe, name, `text`, optional `text_je_art`, `arten` = wofür bestanden,
  `herkunft`, `geprueft` = Datum und Zahlen der Probe). Enthält nur, was die Probe bestanden hat.
- Freigabe je Art: Look-Gruppen nur `bild`; Kamerafahrt und Tempo nur `video_bild` und `video_text`, jeweils nur die
  dort bestandenen Bausteine.
- **Satzbau** an einer Stelle im Server (Python), mit Fassungsnummer (`fassung: 1`) und festen Erwartungstexten in
  `werkstatt\tests\zusatz_faelle.json`, die auch die JS-Prüfung der Vorschau benutzt: Look-Teile in Gruppenreihenfolge
  als `Look: <t1>; <t2>; … .`, Kamerafahrt als `The camera <t>.`, Tempo als eigener Satz, danach „Eigener Zusatz“
  unverändert. Die Stelle im Prompt (vorn oder hinten) legt die Probe je Art fest; sie steht dann als feste Regel im
  Code und wird je Auftrag mit eingefroren (`stelle`).

### A2 Auftragsfeld `zusatz`

- Neues optionales Feld bei `bild`, `video_text`, `video_bild`. Zwei Eingabeformen:
  - **Auswahl** (neuer Auftrag, auch aus „Mit Änderungen“):
    `zusatz: { "stand": <Katalogstand>, "gruppen": { "<gruppe>": { "id": "<baustein-id>" } | { "teil": { "id", "name", "text" } }, … }, "eigen": "<Freitext>" }`.
    Je Gruppe entweder eine **aktuelle Kennung** (der Server löst sie aus dem Katalog auf) oder ein **früherer Teil**
    mit seinem damaligen Wortlaut (wird wörtlich benutzt). Weicht `stand` vom aktuellen Katalogstand ab, lehnt der Server
    mit dem eigenen Fehlercode `katalog_geaendert` ab („Die Bausteine haben sich geändert“; der Statuscode 409 allein
    reicht nicht, `erzeugen` benutzt ihn schon für ComfyUI-Fehler), die Oberfläche lädt nach und zeigt die Vorschau neu – so wird nie
    ein anderer Wortlaut gerechnet als angezeigt. Der Server setzt den Text mit dem aktuellen Satzbau zusammen.
  - **Eingefroren** (identische Wiederholung): `zusatz: { "eingefroren": { teile, eigen, text, stelle, fassung } }` –
    der Server benutzt `text` und `stelle` **wörtlich**, ohne Katalog und ohne neuen Satzbau. Ein späterer Wechsel von
    Satzbau, Gruppenreihenfolge oder Stelle ändert alte Aufträge deshalb nicht.
  Gespeichert wird in beiden Fällen `zusatz: { teile, eigen, text, stelle, fassung }`.
- **Prüfung am Eintritt** von `_pruefen`, vor allen frühen Rückgaben, und **zusätzlich am Eintritt von `folge_neu` bzw.
  `_folge_pruefen`** (die Szenenfolge baut ein eigenes Dictionary und würde das Feld sonst still fallen lassen):
  `zusatz` ist nur erlaubt bei den drei Arten und nicht zusammen mit „Person tauschen“, Szenenfolge, Weiterführen,
  Video-Hilfen und 3D; sonst Fehler in Klartext. Grenzen: höchstens 8 Teile, je Gruppe einer, Gruppe bekannt und für die
  Art freigegeben, Kennung kurz, Name ≤ 40, Text ≤ 600, `eigen` ≤ 600, keine Steuerzeichen, zusammengesetzt ≤ 2.000
  Zeichen, Prompt + Zusatz ≤ 6.000 Zeichen (die vorhandene Promptgrenze); unbekannte Unterfelder werden abgelehnt.
  Unbekannte oder ausgeblendete aktuelle Kennung → Fehler. Eine leere Auswahl mit leerem eigenem Zusatz gilt als „kein
  Zusatz“: Das Feld entfällt, Graph und Begleitdaten bleiben die alten.
- **Rechnen:** gesendeter Prompt bei `stelle: "hinten"` = Prompt ohne Leerraum am Ende + (Punkt, falls kein Satzzeichen
  am Ende steht) + Leerzeichen + Zusatztext; bei `"vorn"` = Zusatztext + Leerzeichen + Prompt. Diese Regel ist Teil der
  Fassung und wird nicht geändert, nur durch eine neue Fassung ergänzt. **Ohne `zusatz` wird der Prompt nicht angefasst
  – auch kein Punkt.** Der Zusatz wird genau einmal eingesetzt, in den eigenen Prompt, bevor Transparenzrahmen,
  Ausformulieren und Realismus-Auslöser ihn weiterverarbeiten.
- **Zwischenspeicher von ComfyUI:** Derselbe gesendete Text kann aus verschiedenen Rezepten entstehen (Look als Baustein
  gewählt oder von Hand in den Prompt geschrieben). Ohne Vorkehrung liefert ComfyUI dann die vorhandene Datei mit dem
  anderen Rezept. Deshalb:
  1. Aufträge **mit** Zusatz bekommen am Speicherknoten die zusätzliche Eingabe `werkstatt_rezept` = Prüfsumme des
     Grundprompts **und** des eingefrorenen Zusatzes zusammen („Empfang“ und „Empfang.“ ergäben sonst mit demselben
     Zusatz denselben gesendeten Text und dieselbe Prüfsumme), gesetzt vor dem ersten ComfyUI-Aufruf und beim
     Nachspeichern beibehalten (das Muster gibt es schon mit `werkstatt_auftrag`: ComfyUI rechnet nicht neu, speichert aber
     eine eigene Datei). So bekommt jedes Rezept seine eigene Datei mit eigener Begleitdatei; „Nochmal“ desselben Rezepts
     trifft weiter die vorhandene Datei („gibt es schon“). Aufträge ohne Zusatz bleiben unverändert.
  2. `_rechnen` **ersetzt nie eine vorhandene Begleitdatei**: Im Zwei-Sekunden-Fenster, in dem eine frische Datei als
     „neu“ gilt, wird die Begleitdatei ausschließlich neu angelegt; gibt es sie schon, gilt die Datei als vorhanden.
  3. Bevor `_rechnen` bei einem Auftrag mit Zusatz einen Pfad aus ComfyUIs Zwischenspeicher übernimmt (`_ausgaben`
     nimmt heute jeden vorhandenen Pfad), prüft es, ob die Begleitdatei dort dasselbe Rezept trägt (Feld `rezept` =
     dieselbe Prüfsumme). Fehlt sie oder passt sie nicht – ein Dateiname kann nach dem Verschieben neu belegt sein –,
     wird neu gespeichert statt übernommen.
- Mit „Wunsch ausformulieren“: nach P1 (Zusatzfrage 3). Bleibt der Zusatz erkennbar, steht er im Wunsch; sonst sind
  Bausteine bei gesetztem Häkchen ausgegraut, mit einem Satz Erklärung. Keine Graph-Änderung in dieser Fassung.
- Begleit-JSON (`_meta`): `prompt` bleibt der eigene Text; dazu `zusatz` (teile, eigen, text, stelle, fassung) und
  `rezept` (die Prüfsumme aus Punkt 1).
  Aufträge ohne `zusatz` schreiben nichts Neues.

### A3 Wiederholen – drei Wege, alle zu prüfen

- **„Nochmal“ und „Variation“** in der Bibliothek bauen in `wiederAnfrage` (`studio.js`) aus `e.info` eine neue Anfrage
  mit einzeln aufgezählten Feldern. `zusatz` kommt dort als Form **„eingefroren“** dazu – mit dem fertigen Text.
- **„Wiederholen“** eines fehlgeschlagenen oder abgebrochenen Auftrags (`aktion('wiederholen')`) benutzt den
  gespeicherten Auftrag; dort steht der Zusatz schon fertig.
- **„Mit Änderungen“** füllt das Formular: Prompt, „Eigener Zusatz“ und je Teil die Auswahl. Gibt es den Baustein noch
  mit genau diesem Text für diese Art, ist er normal gewählt (aktuelle Kennung). Sonst erscheint er in seiner Gruppe
  als „Früherer Baustein: <Name>“ – wörtlich erhalten, nicht änderbar, abwählbar – und geht als `teil` in die Form
  „Auswahl“. Frühere und aktuelle Bausteine lassen sich so mischen; nichts wird über Textsuche erraten.
- **„Ausformuliert übernehmen“** macht den ausformulierten Text zum eigenen Prompt; Auswahl **und „Eigener Zusatz“**
  werden dabei geleert, mit dem Hinweis „Der Look steckt schon im Text“.

### A4 Oberfläche (`werkstatt\web`)

- Unter dem Prompt-Feld eine einklappbare Zeile **„Look“** (neues Bild) bzw. **„Kamera“** (Video): je Gruppe eine
  Auswahlliste mit „–“ als Standard, dazu das Feld „Eigener Zusatz“. Zugeklappt zeigt die Zeile die gewählten Namen.
- **Vorschau** „Wird angehängt: …“ (grau, markierbar). Die Oberfläche setzt sie nach derselben Regel zusammen; maßgeblich
  ist der Server, die gemeinsamen Erwartungstexte halten beide gleich.
- „Zurücksetzen“ leert alle Gruppen. Die Auswahl wird je Art gemerkt: `formMerken` schreibt die neuen Felder
  ausdrücklich mit, und nach dem Laden des Katalogs wird die Auswahl je Art wiederhergestellt (`formEinrichten` lädt
  heute nur einmal).
- Großansicht und Kachel: Zeile „Look: Fensterlicht · Warm bernstein · 85 mm“ aus `zusatz.teile`; der volle Text steht bei
  den Einstellungen.
- Texte deutsch, aus Nutzersicht. Keine neuen Farben (Design „Bernstein-Kommandozentrale“).

### A5 Schnittstelle

- `GET /api/studio/bausteine`: Katalog für das Formular (Gruppen, sichtbare Bausteine je Art, eigene Vorlagen,
  ausgeblendete Standard-Vorschläge) und `stand`. Mit `?verwaltung=1` zusätzlich alle ausgeblendeten und geänderten
  Einträge samt Standardwert.
- `einstellungen()` wird alle paar Sekunden abgefragt und bekommt nur `bausteine_stand`. Ändert er sich, lädt die
  Oberfläche den Katalog neu und zeichnet Auswahllisten und Vorschlagsliste neu.
- Der Skill liest denselben Katalog und schickt die Form „Auswahl“ mit dessen `stand` (Teil E).

## Teil B: Verwaltung in der Oberfläche (Scheibe S2)

- Zahnrad im Studio-Formular öffnet **„Bausteine und Vorlagen verwalten“** mit zwei Reitern.
- **Bausteine:** Liste je Gruppe. Je Eintrag: Name, Text (je Art, wenn verschieden), Herkunft („Standard, geprüft am …“ /
  „Standard, angepasst“ / „Eigener“), sichtbar ja/nein, Reihenfolge. Aktionen: neu anlegen, ändern, ausblenden, löschen
  (nur eigene), „Auf Standard zurücksetzen“ (einzeln und alle). Ein geänderter Standard-Baustein verliert „geprüft“.
  Ein eigener Baustein nennt die Arten, für die er gelten soll (im Rahmen der Gruppe).
- **Vorlagen:** „Aktuelles Formular als Vorlage speichern …“ (Name, Art, Prompt, optional Hinweis und markierter Teil,
  Größe/Format/Qualität und der Zusatz als Teile mit Gruppe, Kennung, Name und Wortlaut). Beim Einsetzen gilt dieselbe
  Regel wie bei „Mit Änderungen“: aktueller Baustein, wenn er noch genau so existiert, sonst „Früherer Baustein“ –
  gesendet wird immer mit dem gerade angezeigten Katalogstand. Eigene Vorlagen erscheinen in der Vorschlagsliste ihrer Art unter „Eigene“.
  Aktionen: umbenennen, Text ändern, löschen; Standard-Vorschläge ausblenden und wieder einblenden; „Als eigene Vorlage
  kopieren“. Standard-Vorschläge selbst bleiben im Code (geprüfter Wortlaut, Sonderverhalten).
- **Vorschlagsliste im Code:** `vorschlagEinsetzen` löst Standard- und eigene Kennungen gemeinsam auf;
  `vorschlaegeZeichnen` zeichnet neu, wenn sich Art **oder** Katalogstand ändert. Das bisherige Verhalten bleibt
  erhalten: `groesse`, `format`, `qualitaet`, das Moodboard-Raster (`familie`, `raster`, Formatwarnung), der Sonderfall
  „Person tauschen“ und der markierte Text (`wahl` der Vorschläge – nicht zu verwechseln mit der Baustein-Auswahl).
- **Speichern:** `POST /api/studio/bausteine` mit `aktion` (`baustein_speichern`, `baustein_loeschen`,
  `baustein_zuruecksetzen`, `alles_zuruecksetzen`, `reihenfolge`, `vorlage_speichern`, `vorlage_loeschen`,
  `vorschlag_ausblenden`) und `stand`. Die Route liegt hinter demselben Schutz wie die übrigen schreibenden Routen
  (Host, Origin, `X-Werkstatt: 1`) und hat eine eigene Körpergrenze von 64 KiB, die **vor** dem Lesen geprüft wird;
  fehlende oder negative Längen werden abgelehnt. Der Server prüft (Gruppe bekannt, Name 1–40 Zeichen, Baustein-Text
  1–600, **Vorlagen-Text höchstens so lang wie ein Prompt sein darf (6.000 Zeichen, dieselbe Konstante wie in der
  Auftragsprüfung)**, keine Steuerzeichen, höchstens 300 Bausteine und 200 Vorlagen), schreibt den Nutzerstand
  vollständig neu (Nebendatei, dann ersetzen, unter einer Sperre), erhöht `stand` und antwortet mit dem neuen Katalog.
- **Kennungen eigener Einträge** vergibt der Server mit einem Zufallsteil (`eigen.<12 Zeichen>`); sie werden nie
  wiederverwendet, auch nicht nach „Mit Standard neu beginnen“.
- **Zwei Fenster:** Passt `stand` nicht, antwortet der Server mit 409. Die Oberfläche lädt dann den aktuellen Katalog
  über `GET` nach, behält den ungespeicherten Entwurf im Dialog und sagt in einem Satz, dass sich die Liste geändert hat
  (`api()` verwirft heute den Antwortkörper eines Fehlers – deshalb der zweite Abruf).
- **Nutzerstand** `werkstatt\daten\studio_bausteine.json`: `schema` (Fassung des Dateiaufbaus), `stand` (dauerhafter
  Änderungszähler), `eigene`, `geaendert` (Kennung → Name/Text), `ausgeblendet`, `reihenfolge`, `vorlagen`,
  `vorschlaege_ausgeblendet`. Fehlt die Datei, gilt der Standardsatz. Ist sie unlesbar, gilt der Standardsatz, die
  Oberfläche sagt das, und Speichern ist gesperrt, bis Sascha „Mit Standard neu beginnen“ bestätigt; die unlesbare Datei
  wird dabei umbenannt, nicht gelöscht.
- **Zusammenführung:** Standard, darüber `geaendert`, plus `eigene`; **`ausgeblendet` wird zuletzt angewendet** und gilt
  auch für eigene Einträge. Ein neuer Standardsatz (späteres Update im Repository) überschreibt nie Saschas Änderungen.
  Der gemeldete `stand` setzt sich aus Zähler, Prüfsumme des Standardsatzes, **Satzbaufassung und Stelle** zusammen:
  Ändert sich nur der Satzbau oder die Stelle, gilt eine offene Vorschau ebenfalls als veraltet.
- Löschen oder Ändern eines Bausteins ändert keine vorhandenen Dateien oder Aufträge (ihr Text ist eingefroren).

## Teil D: Tests (Standardbibliothek, ohne Netz und ohne Grafikkarte)

- `werkstatt\tests\test_bausteine.py`: Zusammenführung Standard + Nutzerstand (ändern, ausblenden – auch eigene –,
  zurücksetzen, neuer Standardsatz); Prüfgrenzen (Vorlage mit 6.000 Zeichen speicherbar und ausführbar, mit 6.001
  beides nicht); veralteter `stand` → Ablehnung (Verwaltung: 409; Auftrag: Fehlercode `katalog_geaendert`), auch
  wenn sich nur Satzbaufassung oder Stelle geändert haben; eigene Vorlage mit Zusatz nach Löschen ihres Bausteins; unlesbarer Nutzerstand → Standardsatz und
  Schreibsperre; Schreiben über Nebendatei; Kennungen nie wiederverwendet, auch nach Neubeginn; Satzbau gegen
  `zusatz_faelle.json`; Form „Auswahl“ mit aktueller Kennung, mit früherem Teil und gemischt; Form „eingefroren“ ergibt
  nach geändertem Satzbau, geänderter Gruppenreihenfolge und geänderter Stelle denselben gesendeten Prompt wie vorher;
  gelöschter, umbenannter und textgleicher Baustein; `zusatz` bei verbotenen Arten und Optionen wird am Eintritt
  abgelehnt, **auch über `folge_neu`**; gesendeter Prompt mit und ohne Satzzeichen am Ende.
- **Zwischenspeicher:** zwei Aufträge mit gleichem gesendetem Text, einer mit Baustein, einer mit ausgeschriebenem Look:
  unterschiedliche Graphen (wegen `werkstatt_rezept`), zwei Dateien, zwei richtige Begleitdateien. Dasselbe mit
  „Empfang“ und „Empfang.“ als Grundprompt. Ein neu belegter Dateiname im Zwischenspeicher wird nicht übernommen,
  sondern neu gespeichert. Am echten System auf **derselben** ComfyUI-Instanz mit gleicher Variationsnummer prüfen (der
  Prozesszusatz `-2` ergäbe sonst ohnehin zwei Dateien). Ein Cachetreffer im
  Zwei-Sekunden-Fenster ersetzt keine vorhandene Begleitdatei.
- **Unveränderter Altweg:** Für je einen Auftrag `bild`, `video_text`, `video_bild` ohne `zusatz` – und ebenso mit vollständig leerer Auswahl – ist der erzeugte Graph
  gleich einem vor der Änderung festgehaltenen Stand (Vergleich als Datei im Testordner), die Begleitdaten ebenso.
- Oberfläche (vorhandene Art von JS-Prüfungen): Vorschau gegen `zusatz_faelle.json`; `wiederAnfrage` trägt den Zusatz
  eingefroren weiter; „Mit Änderungen“ mit vorhandenem, geändertem und gelöschtem Baustein und gemischter Auswahl;
  „Ausformuliert übernehmen“ leert Auswahl und eigenen Zusatz; Vorschlagsliste zeichnet nach Katalogänderung neu;
  Moodboard-Formatwarnung und „Person tauschen“ wie vorher.
- Beide bestehenden Testläufe bleiben grün.

## Teil E: Skill und Doku (Claude, fester letzter Schritt)

- `Skills\aktiv\bild-video-studio`: `studio.py bausteine` (Katalog zeigen), `--look licht=fenster,farbe=warm`,
  `--kamera heranfahren`, `--zusatz "<Freitext>"`. Der Skill schickt die Form „Auswahl“; bei `katalog_geaendert` lädt er den Katalog
  einmal neu und meldet, wenn eine Kennung nicht mehr existiert. Eine ältere Werkstatt ohne `bausteine_stand` erkennt er
  und bricht mit Klartext ab, statt den Zusatz still wegzulassen.
- STUDIO.md: Abschnitt 3 (Bausteine), 6 (neue Vorlagen), 7 (Look und Kamerafahrt), 8 (was durchfiel, mit Zahlen), 9
  (Begleitdaten `zusatz`), 10 (Schnittstelle). PLAN.md: Proben mit Zahlen, Entscheidungen, Abnahme. AGENTS.md: ein
  Absatz. `ki-werbevideo\references\lokal-studio.md`: Verweis.

## Scheiben und Reihenfolge

| Scheibe | Inhalt | Voraussetzung |
|---|---|---|
| P3 | Probe Vorlagen | Saschas Ja zur Dauer |
| V | Bestandene Vorlagen als Standard-Vorschläge in den Code (kleine Änderung in `studio.js`, unabhängig vom Rest) | P3 |
| P1, P2 | Proben Look (Bild) und Kamerafahrt (Video) | Saschas Ja zur Dauer |
| S1a | Zusatz im Auftrag, Look-Auswahl beim neuen Bild | mindestens sechs bestandene Bausteine aus P1 und P2 zusammen |
| S1b | Kamera-Auswahl bei Videos | S1a, bestandene Fahrten aus P2 |
| S2 | Verwaltung in der Oberfläche, eigene Vorlagen | S1a |
| E | Skill und Doku | nach jeder Scheibe für deren Teil |

Bau je Scheibe durch Codex Sol (xhigh) im eigenen Worktree, Abnahme durch Claude am echten Studio. Bestehen in P1 und
P2 zusammen weniger als sechs Bausteine, entfällt die Auswahl in der Oberfläche; die bestandenen stehen dann als
Textbausteine in STUDIO.md Abschnitt 7 und im Skill. Die Vorlagen (Scheibe V) hängen davon nicht ab.

## Grenzen für den Bau

- Keine neuen Pakete, Modelle, Knoten, Downloads; ComfyUI bleibt unverändert. Alles nur an 127.0.0.1.
- `werkstatt\daten` bleibt außerhalb des Repositorys. Bestehende Begleitdateien werden nie überschrieben.
- Standard-Vorschläge im Code werden nicht umformuliert.
- Keine Commits oder Pushes ohne Saschas Auftrag.

## Nicht Teil

- Freefield oder andere Nachbauten installieren; neue lokale Modelle oder LoRAs.
- Bausteine bei Bearbeiten, Verbessern, Weiterführen, Szenenfolge, Tauschen, Video mit Referenz; Look-Gruppen bei
  Videos (später, eigene Probe).
- Mehrere Kamerafahrten hintereinander; Genre und Ära; eigene Gruppen.
- Später, als eigene kleine Vorhaben (Ideen aus den Runden): ruhige Kamerafahrt aus einem Foto ohne KI (ffmpeg), für
  Webseiten-Hintergründe; Beschnittvorschau für Website, Feed und Story; Detailansicht, die beim Wechsel der Variante
  denselben Ausschnitt hält; „drei Startbilder, Favorit animieren“ als Bedienweg; Ausschussgrund beim Verwerfen
  erfassen („Handgriff“, „Identität“, „Etikett“).
- „Farbe entschärfen“ für H3-Videos (Idee aus Openjutsu) – eigene Probe.

## Abnahme (Claude, am echten Studio)

- **S1a:** (1) Neues Bild mit drei Bausteinen und eigenem Zusatz: Begleit-JSON enthält `prompt` unverändert und
  `zusatz` mit Teilen, Text, Stelle und Fassung; der an ComfyUI übergebene Graph enthält Prompt + Zusatz genau einmal.
  (2) „Nochmal“: nach Neustart von ComfyUI (kein Zwischenspeicher) gleiche Bilddaten (RGBA-Vergleich, nicht
  Dateivergleich). (3) „Variation“ ändert nur die Nummer. (4) „Wiederholen“ eines abgebrochenen Auftrags behält den
  Zusatz. (5) „Mit Änderungen“ stellt Auswahl und eigenen Zusatz wieder her; nach Ändern und nach Löschen des Bausteins
  erscheint „Früherer Baustein“, er lässt sich mit einem neuen Baustein einer anderen Gruppe mischen, und „Nochmal“ der
  alten Datei ergibt weiter dieselben Bilddaten. (6) Derselbe Look einmal als Baustein und einmal von Hand in den Prompt
  geschrieben: zwei Dateien, jede mit ihrem eigenen Rezept in der Begleitdatei. (7) Ein Bild von vor der Änderung,
  dessen Prompt ohne Satzzeichen endet: „Nochmal“ nach ComfyUI-Neustart ergibt dieselben Bilddaten wie die alte Datei;
  ein zweites „Nochmal“ binnen zwei Sekunden lässt die vorhandene Begleitdatei unverändert. (8) Katalog in einem zweiten
  Fenster geändert, im ersten abgeschickt: Ablehnung mit Nachladen, kein Auftrag mit anderem Wortlaut als angezeigt.
  (9) Skill: `--look` ergibt denselben gesendeten Text wie die Oberfläche bei gleicher Auswahl. (10) Beide Testläufe
  grün.
- **S1b:** Video „Aus Bild“ und „Aus Text“ mit Kamerafahrt laufen durch; „Nochmal“ ergibt gleiche Bild- und Tonpakete
  (nach ComfyUI-Neustart); ein Video von vor der Änderung ebenso; bei „Person tauschen“ und Szenenfolge gibt es keine
  Auswahl, und ein von Hand geschickter `zusatz` wird abgelehnt (auch bei der Szenenfolge).
- **S2:** (1) Baustein anlegen, ändern, ausblenden (auch einen eigenen), löschen, zurücksetzen – jeweils nach Neuladen
  der Seite und nach Neustart der Werkstatt noch so. (2) Eigene Vorlage speichern (auch eine lange wie ein Moodboard),
  benutzen, löschen. (3) Zwei Fenster: das zweite Speichern mit altem Stand wird abgelehnt, der Entwurf im zweiten
  Fenster bleibt stehen, nichts geht verloren. (4) Nutzerstand von Hand beschädigt: Studio startet mit Standardsatz,
  sagt es und sperrt das Speichern bis zur Bestätigung; danach vergebene Kennungen sind neu. (5) Ein zu großer Körper
  (über 64 KiB) wird abgelehnt, bevor er gelesen ist.

## Entscheidungen nach den Runden

1. Der **Server setzt den Zusatz zusammen und friert den fertigen Text samt Stelle und Fassung ein**; identische
   Wiederholungen schicken die eingefrorene Form und werden wörtlich benutzt (Runde 1 und 2).
2. **Auswahl je Gruppe: aktuelle Kennung oder früherer Teil**, gegen den angezeigten Katalogstand geprüft (Runde 2).
3. **Eigene Datei je Rezept** über `werkstatt_rezept`; vorhandene Begleitdateien werden nie ersetzt (Runde 2).
4. **Sprache je Probe**, Namen deutsch; **Freigabe je geprüfter Art**; Look bei Videos gestrichen (Runde 1 und 2).
5. Standardsatz im Repository, Änderungen als Überlagerung mit festen, nie wiederverwendeten Kennungen und dauerhaftem
   Zähler; Standard-Vorschläge bleiben im Code.
6. **Verblindete Probe** mit offener Referenz, gezählten Kontrollfehlern und gepaarten Vergleichen; Sascha bewertet die
   Finalisten vor dem Aufdecken.
7. **Getrennte Baufreigaben** für dieses Dokument und für die Cloud; Vorlagen unabhängig von der Bausteine-Hürde.

## Stand des Gegenlesens

Drei Runden mit Astra (max), kein „APPROVED“. Runde 3 nannte für dieses Dokument kein P0 mehr, vier P1 und zwei P2;
alle sind oben eingearbeitet (Prüfsumme über Grundprompt und Zusatz, Prüfung übernommener Cachepfade, Katalogstand mit
Satzbau und eigenem Fehlercode, Vorlagen mit Teilen, Tests am selben ComfyUI-Prozess, Ersatzfälle und getrennte
Tempo-Frage in der Probe). Diese letzte Einarbeitung ist **nicht** mehr gegengelesen. Astra: „Die Proben P1–P3 können
beginnen.“ Das Diff-Review nach dem Bau von S1a prüft die Punkte der Runde 3 ausdrücklich mit.

## Risiken und offene Fragen

- **Wirkung bei Qwen und H3 ist offen.** Freefield hat die Bausteine mit FLUX 3 Klein und LTX-2.5 geprüft.
- **Kamerafahrten bei H3:** H3 gilt bei der Prompt-Treue als schwach. Fällt die Mehrzahl durch, bleibt die Gruppe klein;
  echte Kamerafahrten sind dann ein Grund für Cloud-Videos.
- **Bewerter 1** kann selbst irren. Deshalb die gezählten Kontrollfehler und Saschas Urteil über die Finalisten.
- **Die Änderung an `_rechnen`** (Begleitdatei nie ersetzen) berührt auch Aufträge ohne Zusatz, aber nur den Fall, dass
  es die Begleitdatei schon gibt; das ist dort ein behobener Fehler, kein neues Verhalten für neue Dateien.
- **Arbeitsstand:** `werkstatt\studio.py` und `werkstatt\web\studio.js` haben ungecommittete Änderungen („Gesicht
  verbessern“). Der Bau beginnt erst auf einem Stand, der diese enthält.
