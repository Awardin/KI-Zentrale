# Spec: Studio-Schalter „Gesicht verbessern“ (kleine Gesichter in H3-Videos nachrechnen)

_Stand 26.11.2026, Claude, nach Astra-Runden 1–3 (Reste entschieden von Claude; Protokoll `SPEC-video-gesichter-einbau-REVIEW-LOG.md`)._ Auftrag Sascha
nach der Probe (PLAN.md, „Kleine Gesichter in Videos mit H3 nachrechnen: Probe“): „bau einfach einen schalter ein.“ Das
Verfahren ist das in der Probe freigegebene **L2** (Porträt, S92); eine zweite Nummer gibt es noch nicht, die Abnahme
liefert sie. Die erste Fassung ist bewusst eng: **eine Person, genau 5 s, die sechs Studio-Videoformate.**

## Ziel

Bei „Aus Bild“ und „Mit Referenz“ gibt es ein Häkchen **„Gesicht verbessern“**. Ist es gesetzt, rechnet das Studio nach
dem fertigen Video von selbst das Gesicht der Person nach, wenn es klein ist (Totale, Halbtotale). Dabei hilft das
Start- bzw. Referenzbild als Porträt. Dasselbe gibt es als Knopf **„Gesicht verbessern“** in der Großansicht eines
fertigen Studio-Videos, das aus einem Bild oder mit Bild-Referenz entstand. Ergebnis ist ein **neues Video**
`Gesicht_…mp4` mit Begleit-JSON in der Bibliothek, das Original bleibt unverändert. Außerhalb des Gesichts bleibt jedes
Pixel gleich (vor dem Kodieren), der Ton ist der Originalton (Pakete bitgleich).

Ist das Gesicht schon groß genug, nicht sicher zu verfolgen oder ist mehr als eine Person zu sehen, rechnet das Studio
nichts und sagt das in einem Satz; es entsteht keine Datei.

## Verfahren (aus der Probe übernehmen, nicht neu erfinden)

Referenz ist `C:\Worktrees\gesicht-probe\gesicht_probe.py` (Probeskript, 20 Tests in `test_gesicht_probe.py`) mit dem
Probeplan [SPEC-video-gesichter.md](SPEC-video-gesichter.md). Übernommen wird die **Hauptfassung von L2**:

1. **Finden (ComfyUI):** Graph wie `finden_graph` der Probe: `video_freistellen_graph` mit SAM 3.1 („face“, Schwelle 0,5,
   `max_objects` 4), je Objekt `SAM3_TrackToMask` → `MaskToImage` → `SaveImage`. Im selben Graph, mit Knoten-IDs, die
   mit dem Videoteil nicht kollidieren: Porträt laden (`LoadImage`), `SAM3_Detect` „face“; gebraucht wird nur dessen
   **`bboxes`-Ausgang**, als Text über `PreviewAny` aus der History gelesen (wie Breite/Höhe bei „Stelle per Wort“), dazu
   die Bildgröße über `GetImageSize`. Keine Porträt-Maskendateien (`SaveImage` scheitert bei null Treffern). Format und
   Koordinatensystem der Rahmen prüft der Builder in `comfy_extras\nodes_sam3.py` und deckt null, einen und mehrere
   Rahmen ab. Den Graphen von „Stelle per Wort“ (`finden_graph`, verkleinerte Vereinigungsmaske) **nicht**
   wiederverwenden.
2. **Spur und Ausschnitt (CPU):** `spur`, `ausschneiden`, `gueltigkeit`, `fuehrungston`, `video_schreiben`
   (Ausschnitt 768 × 768 verlustfrei FFV1/MKV, Seite = 2,5 × geglättete Gesichtshöhe, mindestens 64 px; Glättung Mitte 21,
   Höhe 51 Bilder; Plausibilität: Sprung > 0,5 Gesichtshöhen oder Höhenänderung > 30 % = unklar; Gewicht 0 auf unklaren
   Bildern, Einblenden über 6 Bilder an Lücken; Stopp bei > 25 % unklar oder Lücke > 12 Bilder).
3. **Neu rechnen (ComfyUI):** Graph wie `rechnen_graph` der Probe mit Porträt: ref2va INT8 + acc8-LoRA (1,0) +
   schnelle Aufmerksamkeit, `MiniMaxH3ReferenceToVideo` (Prompt leer, 768 × 768, `ref_image_size` „match“,
   `ref_image_0` = Porträt-Ausschnitt, Video-VAE und Ton-VAE angeschlossen), Ausschnitt über die fp16-Video-VAE kodiert,
   Führung `MiniMaxH3AddGuide` (`frame_idx` 0, Ton auf genau die Positionen des Ziel-Latents gebracht wie in der Probe),
   euler, `ManualSigmas` **S92** `0.923077, 0.903403, 0.878049, 0.845375, 0.800000, 0.735333, 0.631579, 0.446545, 0.0`,
   `RandomNoise` = Variationsnummer, Dekodieren mit der INT8-VAE, `SaveImage`. Der VAE-Kontrollzweig der Probe entfällt.
4. **Einsetzen (CPU):** wie `zuruecksetzen`, nur Fassung „haupt“: Rahmenmaske aus dem beobachteten Rahmen (Fenster 5),
   erweitert um 0,25 und weich über 0,2 Gesichtshöhen, Farbangleich „zeitlich geglättet, begrenzt“ (9 Bilder, Verstärkung
   0,8–1,25), Alpha genau einmal `a = m · w · gültig`, vormultipliziert zurückprojiziert, `neu = original · (1 − a') +
   (farbe·a)'`. H.264 CRF 16, yuv420p, 24 fps, Ton `-c:a copy`. Danach prüfen: Bildzahl, Ton-Start und -Dauer wie im
   Original (Ende der Tonpakete, nicht die Kopfangabe – Korrektur aus der Probe), MD5 der Tonpakete gleich, Pixel
   außerhalb der Maske vor dem Kodieren gleich. Jede Abweichung ist ein Fehler, keine Datei.

Nebenfassungen, Schärfungs-Kontrolle, Spurvideo, Nulltest, Vergleichsbogen, Sigma-Nachrechnung gegen ComfyUI und alles
Probe-Spezifische (feste Clips, `--zweites-objekt`, Lippenmarke) kommen **nicht** in den Einbau.

## Was im Einbau anders ist als in der Probe

Die Probe hatte Claude als Auswahl und Prüfer. Im Einbau entscheidet das Studio selbst, deshalb eng und vorsichtig.
Diese Regeln sind neu und in der Probe nicht geprüft; die Abnahme prüft sie.

- **Nur die sechs Studio-Videoformate** aus `studio.video.formate` (960 × 544, 1344 × 768, 544 × 960, 768 × 1344,
  704 × 704, 992 × 992) und **genau 124 Bilder bei 24 fps** (Studio-Länge „etwa 5 s“; nur das ist gemessen). Gemessen
  wird an den tatsächlich dekodierten Maßen; sie laufen durch alle Schritte (Masken, Gültigkeit, Rückprojektion,
  Farbstatistik), jede Maskenreihe wird gegen sie geprüft. Andere Maße oder Längen → „Bisher nur für 5-s-Videos in den
  Studio-Formaten.“
- **Gewichtsgrenzen** an der **kürzeren Seite** `k`: `lo = 110 · k / 1080`, `hi = 180 · k / 1080` (bei 544 wie in der
  Probe 55/91 px, bei 768 rund 78/128 px).
- **Genau eine Person.** Ein SAM-Objekt zählt als Gesicht, wenn seine Maske in mindestens 6 Bildern nicht leer ist.
  **Jedes andere** Objekt mit Maske (auch kürzer als 6 Bilder) wird bildweise wie die zweite Person der Probe geprüft
  (`maske_pruefen`, Einsetzmaske mit `w = 1`, vor H3): Berührt sie dessen Maske → „Ein zweites Gesicht kommt dem
  Gesicht zu nahe – nichts geändert.“
  Entscheidung in dieser Reihenfolge, die erste zutreffende gilt:
  1. kein Gesicht → „Im Video wurde kein Gesicht gefunden.“
  2. mehr als ein Gesicht (auch wenn die Objektgrenze 4 erreicht ist) → „Im Video ist mehr als ein Gesicht zu sehen –
     bisher geht nur eine Person.“
  3. `spur` stoppt (zu viele unklare Bilder, zu lange Lücke) → „Das Gesicht lässt sich nicht sicher verfolgen – nichts
     geändert.“
  4. **Wirkung zu klein**: Rechnen nur, wenn mindestens die Hälfte der Bilder mit sichtbarem Gesicht `w ≥ 0,5` hat und
     dort `a'` den beobachteten Rahmen zu ≥ 95 % mit mindestens `0,5 · w` deckt (Wirksamkeitsregel der Probe). Sonst,
     wenn die meisten Bilder Gewicht 0 haben → „Das Gesicht ist groß genug – hier gibt es nichts nachzurechnen.“, sonst
     → „Das Gesicht ist nur teilweise klein genug – nichts geändert.“
  5. sonst rechnen. Wahlbild = erstes Bild, in dem das Objekt bestätigt ist.
- **Porträt mit genau einem Gesicht.** EXIF-Drehung wie ComfyUIs `LoadImage` (PIL `ImageOps.exif_transpose`), Rahmen
  aus der Einzelmaske in Originalkoordinaten. Kein Gesicht oder kleiner als 96 px → „Im Porträt ist kein ausreichend
  großes Gesicht – nichts geändert.“ Mehr als ein Gesicht → „Im Porträt ist mehr als ein Gesicht – nichts geändert.“
  Ausschnitt: Quadrat 2,5 × Gesichtshöhe um die Gesichtsmitte, am Bildrand verschoben (nicht aufgefüllt), höchstens so
  groß wie die kürzere Bildseite. Bei „Aus Bild“ muss der Porträtrahmen im tatsächlich verwendeten Ausschnitt des
  Startbilds liegen (derselbe mittige Beschnitt auf das Videoformat wie beim Erzeugen, `studio.py` beim Startbild);
  sonst → „Das Gesicht im Startbild liegt außerhalb des Videobilds – nichts geändert.“
- **Nur eindeutige Porträts:** „Mit Referenz“ nur mit **genau einer Referenz der Rolle für Bilder** und **keiner** Referenz
  der Rolle für Clips (Rollennamen wie in `studio.py`, laut Astra `bild`/`clip`; der Builder prüft sie). Ein Clip bringt
  fremden Ton und fremde Personen mit; Raumgeräusch ließ in L1 eine stumme Frau reden. `ton_behalten` allein schließt
  nicht aus (Clip B hat es gesetzt, aber nur ein Bild). Sonst → „Bisher nur für Videos mit genau einem Referenzbild und
  ohne Referenzclip.“ **Dieselbe Regel** gilt für Häkchen, Knopf, Folgeauftrag und Skill (eine Funktion).
- **Führungston:** `fuehrung = ton`, wenn der Prompt der Quelle `<d>` enthält; sonst `stille` (gleiche Länge und
  Positionen, samplegenau stumm). Die Entscheidung steht im Auftrag und in der Begleitdatei. Der fertige Ton ist in
  beiden Fällen der Originalton.

## Umsetzung

### A1 Werkzeug für die CPU-Schritte (`werkstatt\gesicht_werkzeug.py`, neu)

- Eigenständiges Skript, läuft im **Python des ComfyUI-venv** (`<comfy_ordner>\.venv\Scripts\python.exe`, so wie die
  Zentrale es ableitet; numpy, PIL, av sind dort; die Werkstatt selbst bleibt bei der Standardbibliothek). Die Werkstatt
  startet es mit `-I` in einer eigenen `winapi.Prozessgruppe` (Job Object, Vorlage `auftraege.py` für watch), liest die
  Ergebnis-Zeile und beendet beim Abbrechen nur diesen Prozessbaum (samt ffmpeg). ffmpeg/ffprobe über `PATH` (dort liegt
  die WinGet-Fassung); fehlt es → klare Meldung. Ungültige oder fehlende Ergebnis-Zeile → Fehler mit kurzer Meldung.
- Befehle mit JSON-Ausgabe auf stdout (eine Zeile) und Fehlertext auf stderr. Die Werkstatt übergibt **geordnete
  Dateilisten** (aus der History der eigenen Prompt-ID, nur von den erwarteten Knoten, mit Prüfung von Anzahl, Typ,
  Unterordner, Präfix und lückenloser Folge), keinen Ordner zum Einsammeln – als **UTF-8-Manifestdateien** im
  Versuchsordner, nie als Kommandozeilentext (Clip B ergäbe ~68.000 Zeichen):
  - `ausschnitt --quelle <mp4> --masken <manifest.json> --portraet <bild> --portraet-rahmen <json-datei>
    --startbeschnitt <json-datei|-> --arbeit <ordner> --fuehrung ton|stille --einstellungen <json-datei>` →
    Entscheidung (Regeln oben), Spur, Ausschnitt-Video, Führungston, Porträt-Ausschnitt, `transform.json`. Ergebnis
    `{ergebnis: "rechnen"|"nichts", grund, objekt, wirksamkeit, portraet_rahmen, spur_fingerabdruck, …}`.
    `spur_fingerabdruck` = SHA-256 eines kanonischen JSON aus Objektnummer und je Bild Rohrahmen, Mitte, Seite und
    Gewicht (auf 1e-4 gerundet) – ohne Pfade und Zwischenmedien.
  - `einsetzen --quelle <mp4> --arbeit <ordner> --bilder <manifest.json> --ziel <mp4>` → fertiges Video im Arbeitsordner
    mit allen Prüfungen (Abschnitt „Verfahren“, Punkt 4).
- Code aus `gesicht_probe.py` übernehmen (Geometrie, Spur, Farbangleich, Einsetzen, Mux-Prüfung mit der Paket-Korrektur),
  ohne die Probe-Teile. Feste Probe-Konstanten (960 × 544, Studio-Pfade) werden Parameter. Bei 124 Bildern gilt die
  Tonauffüllung der Probe (165.600 Samples bei 32 kHz); andere Längen kommen gar nicht an.
- Tests (`werkstatt\tests\test_gesicht_werkzeug.py`, überspringt sich ohne numpy, läuft im ComfyUI-venv): Tests der
  Probe übernehmen (synthetischer Clip, Viertelpixel-Bewegung, Bildrand, ≤ 0,25 px; Tonpositionen; Mux-Prüfung mit
  gerundeter Kopfangabe und AAC-Vorlauf), Geometrie-Rundlauf in **allen sechs Formaten** mit Marke an allen vier
  Rändern, Außenpixel gleich; Entscheidungsregeln (kein, ein, zwei Gesichter; 4 Objekte; großes Gesicht; teilweise
  klein; Stopp; kurze Nebenspur (5 Bilder) im Einsetzbereich → Stopp, außerhalb → rechnen; Porträt ohne, mit zu
  kleinem, mit zwei Gesichtern; EXIF-gedrehtes Porträt; Porträtgesicht außerhalb des Startbild-Beschnitts);
  Stille-Führung samplegenau stumm, Originalton im Ergebnis unverändert; fehlende/vertauschte PNG, Maskenreihe mit
  falschen Maßen → Fehler; Fingerabdruck stabil bei gleicher Eingabe, anders bei geänderter Spur.

### A2 Einstellungen (`werkstatt\config.json`, `studio.video.gesicht`)

```json
"gesicht": {
  "aktiv": true,
  "rezept": "gesicht_v1",
  "sigmas": "0.923077, 0.903403, 0.878049, 0.845375, 0.800000, 0.735333, 0.631579, 0.446545, 0.0",
  "ausschnitt": 768,
  "faktor": 2.5,
  "glaettung": {"mitte": 21, "hoehe": 51, "rahmen": 5, "farbe": 9},
  "gewicht_je_1080": [110, 180],
  "min_bilder_gesicht": 6,
  "portraet_min_px": 96,
  "bilder": 124,
  "sam": {"modell": "sam3.1_multiplex_fp16.safetensors", "schwelle": 0.5, "max_objekte": 4},
  "zeit": {"grund_s": 100, "je_bild_s": 1.0},
  "bedarf_mib": {"haupt": 22528, "neben": 10240},
  "grund": "Probe 26.11.2026 (PLAN.md): L2 freigegeben, eine Nummer; Kartenspitzen (nvidia-smi, ganze Karte) FE 23.230 / Suprim 10.002 MiB; ≈3,7 min warm. Bedarf wie Hochrechnen, in der Abnahme gemessen."
}
```

LoRA, Modell, VAEs und Aufmerksamkeit kommen aus den vorhandenen Einträgen (`acc8`, `modelle`, `dekoder.int8_v1`,
`schnelle_aufmerksamkeit`). `acc8` hat kein Prüfsummenfeld: Die SHA-256 der LoRA-Datei wird beim Anlegen berechnet
(Zwischenspeicher je Pfad, Größe, Änderungszeit wie beim Hochrechnen), **nie unter dem gemeinsamen Lock**.

### A3 Auftrag (`werkstatt\studio.py`)

- Neue Art `video_gesicht` in `VIDEO_HILFS_ARTEN`, Rollen `original` (genau ein Studio-Video) und `portraet` (genau ein
  Bild). Verdrahtung nach dem Muster von `video_hochrechnen` an allen Stellen (Verfügbarkeit `gesicht_verfuegbar()` im
  Status, `_bedarf`, `_erwartet`, Meta, Präfix „Gesicht“, Bezeichnung „Gesicht verbessert“).
- **Ein serverseitiger Prüfer** für Knopf, Häkchen-Folgeauftrag und Skill: Quelle ist ein MP4 unter der Studio-Wurzel
  (nicht unter `_…`), mit Begleitdatei, deren Art `video_bild` (Rolle `start`) oder `video_referenz` mit **genau einem
  Bild** und ohne Referenzclip ist (Regeln oben); Porträt = dieses Start- bzw. Referenzbild, vorhanden. Ohne
  Begleitdatei oder ohne Bild-Referenz → „Nur für Videos aus einem Bild oder mit Bild-Referenz – das Gesicht braucht ein
  Porträt.“ Ton
  vorhanden, Maße und Bildzahl wie oben. `quell_sha256`, `portraet_sha256` beim Anlegen. Hat der Elternauftrag bzw.
  die Begleitdatei der Quelle `gesicht_portraet_sha256` (A3, Folgeauftrag), muss sie passen („Das Porträt wurde seit
  dem Video verändert.“); bei älteren Videos ohne diesen Wert gilt das Porträt ab dem manuellen Start.
- **Eingefroren** im Auftrag und vollständig in der Begleitdatei (versioniertes Rezept): `gesicht = {rezept, sigmas,
  ausschnitt, faktor, glaettung, gewicht_je_1080, min_bilder_gesicht, portraet_min_px, bilder, sam {modell,
  modell_sha256, schwelle, max_objekte}, modell, clip, vae_kodieren, vae_audio, vae_dekoder {datei, sha256}, lora,
  lora_sha256, aufmerksamkeit, fuehrung}` sowie `quell_sha256`, `portraet` (Pfad), `portraet_sha256`, `variation`. Nach
  dem Lauf kommen in die Begleitdatei zusätzlich Porträt-Rahmen, gewähltes Objekt, `spur_fingerabdruck` und die
  Wirksamkeit. „Nochmal“ schickt `gesicht`, Quelle, Porträt, Prüfsummen, `variation` und den `spur_fingerabdruck` des
  Vorbilds zurück; der Server prüft gegen die tatsächlichen Dateien (wie beim Hochrechnen, die SAM-Datei über ihre
  Prüfsumme), nie gegen den aktuellen Standard; fehlt eine Datei oder passt eine Prüfsumme nicht → Fehler statt stillem
  Ersatz. Weicht nach Stufe 2 der Fingerabdruck ab, rechnet der Auftrag weiter, bekommt aber den `hinweis` „Die
  Gesichtssuche fand diesmal eine etwas andere Spur; das Ergebnis kann vom ersten abweichen.“ „Mit Änderungen“ ist für
  diese Art aus.
- **Ablauf in einem Auftrag**, Platzanmeldung bei der Zentrale (`bild-video`, Prozess 1) vom Anfang bis zum Ende gehalten.
  Bedarf ist der von Stufe 3 als **geteilte Verteilung** (`haupt`/`neben`, wie Hochrechnen), von Anfang an angemeldet
  und bis zum Ende gehalten, wie bei jedem Auftrag mit zwei Graphen („Stelle per Wort“). **Keine zweite Platzprüfung**
  vor Stufe 3 (sie würde gegen die eigene Reservierung rechnen und nie frei werden). SAM rechnet in Stufe 1 auf der
  Standardkarte von Prozess 1; liegt sie nicht in der Hauptrolle der Verteilung, kommt der SAM-Bedarf (wie
  `freistellen`) über `standard_zusatz` dazu – der Builder nimmt den vorhandenen Weg in `verteilungen()`. **Vor Stufe 3**
  einmal die Anmeldung verlängern (`halten`); antwortet die Zentrale nicht mit Erfolg (Ticket verloren, etwa 404), wird
  vor H3 neu angemeldet wie beim Start (`_platz`, sonst warten), und Haltefaden und Abmelden benutzen die neue ID.
  Bekanntes Restrisiko (Astra Runde 3, nicht Teil dieses Baus): Gibt ComfyUI während SAM zwischengespeicherte Modelle
  frei, deckt das gültige Ticket nur den beim Start berechneten Zusatz; ein fremder Auftrag könnte den frei gewordenen
  Platz nehmen. Das gilt heute schon für „Stelle per Wort“; eine Lösung bräuchte absolute Zielbedarfe in der Zentrale.
- Phasen in der Oberfläche als **eigene Angabe** neben dem Comfy-Zustand (der bei jedem Graphen `rechnet` setzt):
  „Gesicht suchen“ → „Ausschnitt vorbereiten“ → „Gesicht neu rechnen“ → „Einsetzen“. Rechenzeit und Zeitschätzung
  über den ganzen Auftrag ab Beginn. Stufe 1 und 3 sind zwei ComfyUI-Graphen nacheinander in `_rechnen()` nach dem
  Muster von „Stelle per Wort“ (`_stelle_finden()` vor `verbessern_graph()`: dieselbe Platzanmeldung, `prompt_id`
  aktuell, `prompt_ids` gesammelt). **Vor Stufe 1** Quelle, Porträt und SAM-Datei, **vor Stufe 3** zusätzlich LoRA und
  INT8-VAE gegen die eingefrorenen Prüfsummen. `_ausgaben()` meldet für diese Art **nichts** aus ComfyUI als Ergebnis.
- **Ergebnis „nichts“** aus Stufe 2 → keine Stufe 3, keine Datei; der Auftrag ist erledigt (nicht Fehler), der Satz
  steht dauerhaft als `hinweis` (nicht als `meldung`, die beim Abschluss geleert wird). Die Liste zeigt ihn, Knöpfe für
  Ergebnisdateien erscheinen nicht.
- **Veröffentlichen:** Das Werkzeug schreibt das fertige MP4 in den Arbeitsordner. Die Werkstatt wählt einen freien Namen
  `Gesicht_NNNNN_.mp4`, bei dem weder MP4 noch `.mp4.json` existiert, und speichert vor der ersten Datei dauerhaft
  `veroeffentlichen = {ziel, versuch}` im Auftrag (Phase „veröffentlicht gerade“). Dann: Begleitdatei (mit `auftrag`
  und `versuch`) **vollständig im Versuchsordner** schreiben und schließen, **ohne Überschreiben** auf den Zielnamen
  umbenennen (`os.rename`, scheitert unter Windows, wenn es das Ziel gibt → Kollision ausdrücklich zurückmelden, nächster
  Name; der vorhandene Helfer `_anlegen_exklusiv()` verschluckt `FileExistsError` und taugt hier nicht), **danach** das
  MP4 ebenso ohne Überschreiben an seinen Platz. Scheitert das MP4, wird die eigene Begleitdatei (gleicher Versuch)
  wieder entfernt. So sieht die Bibliothek nie ein MP4 ohne passende Begleitdatei. Danach in einem Schritt `fertig`
  mit `dateien` und `veroeffentlichen` entfernt. **Beim Start der Werkstatt** nur für Aufträge, die noch
  `veroeffentlichen` tragen: MP4 und eigene Begleitdatei (gleicher Auftrag und Versuch) da → `fertig` mit dieser Datei
  statt `abgebrochen`; nur die eigene Begleitdatei da → sie entfernen. Fertige Aufträge werden nie angefasst.
- **Karten:** nur Prozess 1; Stufe 3 wie Hochrechnen (Modell auf einer Karte ohne Monitor, Text-Encoder/VAE auf der
  anderen; Verteilungen mit Modell auf der Monitorkarte vorher verwerfen, sonst warten).
- **Arbeitsordner je Versuch:** `Arbeitsmaterial\Studio\_gesicht\<auftrag-id>-<versuch>\` mit `versuch` = neue
  Zufallskennung je Start (auch bei „Wiederholen“ desselben Auftrags und nach einem Werkstatt-Neustart). Die Werkstatt
  legt ihn **exklusiv** an (existiert er → Fehler), merkt sich seinen tatsächlichen Pfad im Auftrag und gibt ComfyUI nur
  Pfade darin (`<pfad> [output]` zum Lesen, `SaveImage`-Präfix zum Schreiben). Die Bibliothek überspringt `_…`.
  **Entfernen** am Ende des Versuchs (fertig, nichts, Fehler; Abbruch erst nach bestätigtem Stillstand von ComfyUI und
  Ende des Werkzeugs) nur, wenn: tatsächlicher Pfad (`realpath`) liegt direkt unter `<Studio>\_gesicht\`, Name passt zu
  Auftrag und Versuch, weder der Ordner noch `_gesicht` ist ein Reparse Point (Junction/Link), und der Pfad ist der im
  Auftrag gemerkte. Sonst stehen lassen und protokollieren. **Kein Aufräumen beim Start:** Ein Versuch, den ein
  Werkstatt-Neustart unterbrochen hat, kann in ComfyUI noch laufen; sein Ordner bleibt stehen (in der Bibliothek
  unsichtbar) und wird höchstens von Hand entfernt. Sonst wird nichts gelöscht.
- **Interne Dateien schützen:** Datei-, Vorlagen-, Verschiebe- und Papierkorb-Zugriffe der Werkstatt lehnen Pfade unter
  `_gesicht\` ab.
- **Abbrechen:** wie bei anderen Aufträgen – ComfyUI bis zur Bestätigung abwarten, laufendes Werkzeug beenden (nur
  dessen Prozessbaum), Anmeldung freigeben, danach Arbeitsordner entfernen (Regeln oben).
- **Folgeauftrag aus dem Häkchen:** Videoaufträge „Aus Bild“ und „Mit Referenz“ (genau ein Referenzbild, ohne Referenzclip)
  bekommen das Feld `gesicht: true`. Die SHA-256 der **tatsächlich an ComfyUI übergebenen** Daten des
  Start- bzw. Referenzbilds (an der Stelle, wo die Vorlage hochgeladen wird) wird als `gesicht_portraet_sha256` am
  Auftrag und in seiner Begleitdatei gespeichert. Die Absicht hat
  einen Zustand `gesicht_folge`: `offen` → `angelegt` (mit `gesicht_auftrag` = Kind-ID) oder `abgelehnt` (mit Grund).
  Ist ein solcher Auftrag **fertig** und hat eine Ergebnisdatei, prüft die Werkstatt **außerhalb des Locks**
  (Prüfsummen!) mit dem gemeinsamen Prüfer und baut den Auftrag `video_gesicht`: Quelle = diese Ergebnisdatei, Porträt
  = Startbild bzw. Referenzbild, `variation` = die des Videos, Projekt wie das Video, `eltern` = ID des Videos. Danach
  **unter dem Lock in einem Schritt**: letzte Duplikatprüfung (gibt es schon einen Auftrag mit `eltern` = diese ID →
  nur Zustand `angelegt` mit dessen ID), sonst Kind einreihen, `gesicht_folge = angelegt`, `gesicht_auftrag`,
  speichern. Lehnt der Prüfer ab → `abgelehnt` und `hinweis` „Gesicht verbessern ließ sich nicht starten: …“ am Video,
  nie `fehler`. **Beim Start der Werkstatt** werden Elternaufträge mit `gesicht_folge = offen`, Zustand `fertig` und
  vorhandener Ergebnisdatei nachgeholt; `angelegt` und `abgelehnt` nie erneut. Bei Fehler oder Abbruch des Videos kein
  Folgeauftrag (auch nicht, wenn ein Neustart ein schon gerechnetes Video als abgebrochen markiert – dann bleibt der
  Knopf). Das Feld ändert nichts am Videograph und zählt nicht
  für die „Nochmal“-Gleichheit des Videos; „Nochmal“ eines solchen Videos übernimmt das Häkchen. Liefert ComfyUI für
  das Video ein zwischengespeichertes Ergebnis, gilt trotzdem der Wert des **aktuellen** Auftrags.

### A4 Oberfläche (`werkstatt\web`)

- Häkchen **„Gesicht verbessern“** bei „Aus Bild“ und „Mit Referenz“ (neben den anderen Video-Häkchen), nur wenn
  `gesicht_verfuegbar`; nur bei Länge „etwa 5 s“ und den Studio-Formaten wählbar, sonst aus mit Titel, warum. Bei „Mit
  Referenz“ nur mit genau einem Referenzbild und ohne Referenzclip. Titel: „Rechnet danach ein kleines Gesicht
  (Totale) mit dem Bild als Porträt neu – schärfer und näher am Bild. Etwa 4 Minuten mehr. Große Gesichter bleiben, wie
  sie sind; bisher eine Person je Video und nur 5-s-Videos.“ Gemerkt wie die übrigen Formularwerte.
- Großansicht eines MP4, Zeile „Bearbeiten:“: Knopf **„Gesicht verbessern“** (nur wenn verfügbar). Ob er aktiv ist,
  entscheidet eine Abfrage beim **Server-Prüfer** (kein eigener JS-Nachbau); sonst deaktiviert mit dessen Satz als Titel.
  Meldung nach dem Start: „Das Gesicht wird nachgerechnet (etwa 4 Minuten).“
- Detailzeile: „Gesicht verbessert mit Porträt <Name>, Führung Originalton|Stille“. Hinweise aus „nichts“ wörtlich.

### A5 Tests (`werkstatt\tests\test_gesicht.py`, Standardbibliothek)

- Prüfer: ohne Ton, falsche Bildzahl, fremdes Format, MOV/externe Datei, `_gesicht`-Pfad, ohne Begleitdatei, nur
  Clip-Referenzen, Bild + Clip, zwei Bilder, ein Bild mit `ton_behalten` (erlaubt), Porträt fehlt, Porträt-Prüfsumme
  weicht ab; Quelle/Porträt verändert → Fehler schon vor Stufe 1.
- Eingefrorenes Rezept (Einstellung ändern → alter Auftrag rechnet mit altem Wert; geänderte Quelle/Porträt/LoRA/SAM-Modell
  → Fehler), „Nochmal“ übernimmt das Rezept.
- Graphen: Knoten, Verbindungen, keine ID-Kollision, Sigmas, Porträt-Zweig, Stille-Führung, alle Ausgaben unter dem
  Arbeitsordner des Versuchs; History-Auswertung nimmt nur erwartete Knoten und lehnt fehlende/überzählige/falsch
  sortierte Bilder ab.
- Kartenwahl: nur Prozess 1, Modell nie auf der Monitorkarte, in beiden Monitorlagen; SAM-Bedarf auf der Standardkarte
  berücksichtigt; eine Anmeldung über beide Graphen, keine zweite Platzprüfung; Ticket vor Stufe 3 verloren → neu
  angemeldet, Haltefaden und Abmelden mit der neuen ID.
- Ablauf mit gefälschtem ComfyUI und Werkzeug: rechnen, nichts (als `hinweis`), Fehler, Abbruch in jeder Phase (Werkzeug-
  Prozessbaum beendet, Anmeldung frei, Ordner weg), zwei Versuche desselben Auftrags mit getrennten Ordnern, Ordner-
  Entfernen verweigert bei Junction, fremdem Namen, falschem Ort; beim Start wird kein Ordner entfernt; Porträt mit null
  Rahmen → `nichts` mit Hinweis, kein H3.
- Veröffentlichen: freier Name, JSON im Versuchsordner geschrieben und ohne Überschreiben umbenannt (Kollision →
  nächster Name), MP4 danach ohne Überschreiben, vorhandene gleichnamige Dateien bleiben bytegleich, Fehler beim MP4
  räumt nur die eigene JSON weg; Start nach Absturz zwischen JSON und MP4 (eigene JSON weg) und nach MP4 vor `fertig`
  (Auftrag wird `fertig`); ein längst fertiger Auftrag, dessen MP4 verschoben wurde, bleibt beim Start unberührt.
- Folgeauftrag: genau einmal, nur bei fertig, Porträt-Prüfsumme aus den hochgeladenen Daten, nicht bei mehreren Referenzbildern
  oder Referenzclip, Nachholen nur bei `offen`, kein Duplikat (Prüfung unter dem Lock), Ablehnung → `abgelehnt`
  + `hinweis`, nie erneut.
- „Nochmal“: ersetzte SAM-Datei gleichen Namens → Fehler vor Stufe 1; abweichende Spur → Hinweis, rechnet weiter.
- Interne Pfade von Datei-, Vorlagen-, Verschiebe- und Papierkorb-Zugriffen abgelehnt.
- Bestehende Tests bleiben grün.

### A6 Skill und Doku (Claude)

`scripts\studio.py`: `--gesicht` bei `video` und Befehl `gesicht <video.mp4> [--variation n]` (vor der Abnahme, die ihn
braucht); SKILL.md, STUDIO.md, README, PLAN.md nach der Abnahme. Die Werkstatt-Schnittstelle nimmt dafür eine
ausdrückliche `variation` an (ohne Angabe die des Quellvideos).

## Grenzen für den Bau

- Bau in einem eigenen Worktree; Grundlage ist der aktuelle Arbeitsstand von `main` **einschließlich** der dort noch
  nicht committeten Änderungen (Bild-CFG, Negativtext, Zeitschätzung, Statuszeile). Diese Änderungen nicht anfassen,
  nicht zurückdrehen, nicht „aufräumen“.
- Keine Commits, keine neuen Pakete, kein ComfyUI-Update, keine Dateien außerhalb des Worktrees; die Probe in
  `C:\Worktrees\gesicht-probe` nur lesen.
- Keine GPU-Läufe, keine Anfragen an die laufende Zentrale (3894), Werkstatt (3895) oder ComfyUI; alles mit
  Fälschungen testen. Die echten Läufe macht Claude in der Abnahme.
- Keine periodischen Neuladungen oder Zeitgeber in der Oberfläche ohne Vorgabe.
- Nachweis: `python -m unittest discover -s zentrale\tests` und `python -m unittest discover -s werkstatt\tests`
  (Standard-Python, `%APPDATA%\uv\python\cpython-3.12.14-windows-x86_64-none\python.exe`; im Sandkasten „falls
  möglich“, `tempfile` scheitert dort), dazu `test_gesicht_werkzeug.py` im ComfyUI-venv (Aufruf im Bericht nennen).

## Nicht Teil

Mehrere Personen je Video, Videos außer 124 Bildern, eigene Größen außerhalb der sechs Formate, „Aus Text“ ohne Porträt
(L1/L3: fremdes Gesicht), Szenenfolge/Weiterführen, Maske im Latent, Nachschärfen, Schalter „Diese Person spricht“,
ComfyUI-Update, neue Pakete, Änderungen an bestehenden Videoarten außer dem Feld `gesicht` und dem Folgeauftrag,
Neustart-Abgleich mit ComfyUIs Warteschlange und automatisches Aufräumen verwaister Versuchsordner (ein verwaister Lauf
schreibt nur in seinen eigenen Ordner), „Mit Referenz“ mit mehreren Bildern oder übernommenem Ton.

## Abnahme (Claude, am echten Studio)

1. Tests grün (Werkstatt, Zentrale, Werkzeug im ComfyUI-venv). Diff gelesen.
2. **Clip B wie L2:** `studio.py gesicht Gesicht-Test/Video_00001_.mp4 --variation 1` (Schnittstelle mit Variation;
   der Knopf nimmt die des Videos, hier 7): Ergebnis bei 1× und laufend angesehen wie L2 (klar besser als das Original,
   Frau aus `Bild_00027_`, keine Naht, kein Flackern); einziger Unterschied zu L2 ist der Porträt-Ausschnitt. Ton-MD5
   gleich, ≤ 5 min warm, Spitzenspeicher je Karte notiert. Danach der Knopf in der Großansicht einmal mit seinem
   Standard (Variation 7).
3. **Häkchen, neue Nummer:** „Mit Referenz“, anderes Porträt, Totale, eine Person spricht einen Satz mit m/b →
   Folgeauftrag läuft von selbst; Bewertung wie 2 plus Lippenschluss ±1 Bild. Das ist die zweite Nummer.
4. **Stille-Führung:** „Mit Referenz“, Totale, Person spricht nicht → H3 lief wirklich (Datei entstanden, Führung
   `stille` in der Begleitdatei), im Ergebnis bewegt sich der Mund nicht.
5. **Großes Gesicht:** Knopf an `Lippen-Test/Video_00001_.mp4` → „groß genug“ als Hinweis, keine Datei, kein H3-Lauf.
6. Abbruch während „Gesicht neu rechnen“ → ComfyUI steht, Arbeitsordner weg, keine Datei; danach normales Video läuft.
7. Doku und Skill nachgezogen.

Grafikkarte zusammen etwa 25–30 min (zwei neue Videos à ~2–4 min, drei Gesichtsläufe à ~4 min, ein Suchlauf, ein
abgebrochener Lauf).

## Risiken

- Automatische Auswahl und Porträt-Ausschnitt sind ungeprüft; die Regeln sind eng, unklare Fälle enden mit einem Satz.
- Stille als Führung ist ungeprüft (Abnahme 4).
- Speicherbedarf ist aus Kartenwerten der Probe abgeleitet; die Abnahme misst nach.
