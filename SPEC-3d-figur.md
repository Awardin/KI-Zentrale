# Spec: 3D-Übungsfigur mit Skelett und Bewegungen (Studio, Stufe 3y)

_Stand 21.11.2026, Claude. **Eingefroren** nach Astra (high) R1–R5 („APPROVED“ in R5) und Fable (high) R1–R3 („APPROVED“
in R3); Befunde und Antworten in [SPEC-3d-figur-REVIEW-LOG.md](SPEC-3d-figur-REVIEW-LOG.md). Bau ab 21.11.2026._

## Anlass und Auftrag

Auftrag Sascha (21.11.2026): „Starte einen neuen Chat und bespreche den Ablauf mit Astra und Fable auf high. Dann baue
alles was nötig ist ein und lade auch alles was wir brauchen entsprechend runter. Versuche alles was geht selbst zu
installieren und einzurichten.“ Anlass: Video „New Best 3D AI Workflow for Game-Ready Characters“ (PixelArtistry,
`Janlg9BOt1A`: Figur → 3D → Skelett mit Mixamo/AccuRig/SkinTokens → Animation in Blender).

## Ziel, Meilensteine, „fertig“

Eine **lokale, wiederholbare Kette** im Studio: Figur als Bild → Drehblatt → 3D-Modell (Pixal3D „leicht“) →
**„Figur bewegen“**: Skelett, Gewichte, Bewegungen, Video je Bewegung, Standbilder, GLB mit Skelett und Animationen,
Blender-Datei. Erster Anwendungsfall: **Übungsfigur für Praxis und Reels** mit **Kniebeuge, Schulterkreisen und
Brücke**. Kein Unreal, kein Cloud-Dienst, kein Konto.

| Meilenstein | Bedeutung | Beleg |
|---|---|---|
| M1 Kern | Scheibe 1 an zwei echten Figuren: **Testfigur 2** besteht alle drei Übungen in einem Lauf; **Testfigur 1** besteht Kniebeuge und Schulterkreisen in einem Lauf, ihre Brücke läuft getrennt und darf mit einem benannten Kontaktbefund (Dutt) enden; Videos, GLB, .blend | `ergebnis.json` je Lauf, Kontrollbilder, Videos, three.js-Prüfung, Karten-Nachweis |
| M2 Studio (= **„fertig“** laut Auftrag) | Sascha sieht im Studio eine Figur mit Skelett und **mindestens zwei** Übungsbewegungen; Weg in STUDIO.md und Skill dokumentiert und wiederholbar; Downloads mit Quelle und Prüfsumme in PLAN.md (hier: keine) | Studio-Kacheln, Begleitdaten, Testlauf Skill, Doku |
| M3 alle drei | Alle drei Übungen technisch bestanden und gezeigt | Prüfgrößen + Sichtprüfung mit Bildnummern |
| M4 fachlich | Saschas Abnahme je Übung (Checkliste unten) | Saschas Antwort; Korrekturen über `bewegungen.json` |

M1–M3 nimmt Claude ab; M4 folgt nach dem Bau.

**Downloads:** Der geprüfte Plan braucht **keine neuen Modelle oder Programme** (Blender 5.2.2, SDPose, Pixal3D, Qwen
sind da). SAM 3D Body (~2 GB) und TRELLIS.2 (5,25 GB) werden bewusst nicht geladen (beide Prüfer: beantworten keine
offene Frage dieses Baus; siehe „Später“).

## Befund am Bestand (21.11.2026)

- **Schon da:** Drehblatt (Qwen, `drehblatt --haltung`), Art `modell3d` (Pixal3D, „leicht“ 150.000 Dreiecke, GLB +
  Drehteller-MP4, `modell_3d` und `detail` in den Begleitdaten), SDPose (`sdpose_wholebody_fp16`, Art `pose`),
  **Blender 5.2.2 LTS portabel** (`C:\LLM\runtimes\blender-5.2.2\blender.exe`, 14.10.2026, SHA-256 geprüft),
  `gemeinsam\winapi.Prozessgruppe` (Job Object mit `KILL_ON_JOB_CLOSE`), `studio.video_masse` (Maße aus der MP4).
- **Testfigur 1** (Projekt „3D-Figur-Test“): `Bild-2_00001_.png` (Frau, A-Haltung, Funktionsshirt, Leggings, flache
  Schuhe, **Haare im Dutt** – verstößt gegen Entscheidung 10, siehe Abnahme) → Drehblatt `Bearbeitet-2_00001_.png` →
  `Modell_00002_.glb` (Pixal3D „leicht“, 105 s): 147.766 Dreiecke, 104.753 Punkte, 1.603 lose Stücke (UV-Nähte), ein
  Netz, ein Material, Höhe 0,98 Einheiten, Blick −Y, Z oben. Nach dem Verschweißen (1e-5 · H): 72.141 Punkte, 236 offene
  Randkanten, 1.525 nicht-mannigfaltige Kanten, 7 Teile. **SDPose auf ihrer Vorderansicht** (Cycles auf dem Prozessor,
  768 × 1024 orthografisch, Ausschnitt wie 1.2.6; ComfyUI mit Platz-Anmeldung): eine Person, Pflichtpunkte Konfidenz
  0,79–1,0 (ein Wert 1,01), Hände und Füße erkannt, linke Körperseite im Bild rechts, 3,3 s.
- **Testfigur 2** (regelkonform): `Bild_00002_.png` (Mann, 50er, breite Schultern, kurze Haare, Sport-Tights, Shirt)
  → Drehblatt `Bearbeitet-2_00002_.png` (die erste Nummer hatte zwei gleich gerichtete Profile und schied aus) →
  `Modell_00004_.glb` (Pixal3D „leicht“, 92 s).
- **Ersatznetz-Schnitte an beiden echten Figuren** (auf 1,70 m skaliert, verschweißt, Voxel-Remesh 0,005 · H in
  0,08 s; geschlossen, 0 Randkanten): Knöchelhöhe 2 Schleifen, Kniehöhe 2, Hüfthöhe 3 (Rumpf + Hände), Ellbogenhöhe 3
  (Rumpf + Arme), Schulter- und Halshöhe 1. Vereinzelt winzige Splitter (3–7 Punkte) und eine im Rumpf liegende
  Kleinschleife. Ein Schnitt auf dem verschweißten Originalnetz wäre dagegen offen (236 Randkanten).
- **Vorversuch** (Claude, Blender headless, Figur „Anna“ `Modell_00006_.glb` mit Schürze; Skripte im Scratchpad):
  Bone Heat direkt aufs Netz scheitert vollständig; **Ersatznetz** → Bone Heat → Data Transfer `POLYINTERP_NEAREST`:
  0 Punkte ohne Gewicht, 1,3 s. Blenders IK-Constraint knickte die Knie nach hinten; **analytische
  Zwei-Knochen-IK** im Armature-Raum ergab eine erkennbare Kniebeuge – aber nur an Schlüsselbildern, Gelenke per Hand,
  Wirbelsäule geknickt, Kopf kippt mit, Schürze klappt hoch. **Eevee** rechnet über OpenGL auf irgendeiner Karte →
  verworfen. **Cycles GPU mit fester Karte** (OptiX, `CUDA_DEVICE_ORDER=PCI_BUS_ID` + `CUDA_VISIBLE_DEVICES`, mit
  Platz-Anmeldung): 50 Bilder 1080 × 1920, 32 Samples + OptiX-Entrauschen, direkt als MP4 in **22,8 s (0,46 s/Bild)**;
  `nvidia-smi` zeigte `blender.exe` auf Bus 02 (FE). Blender 5.x braucht für Video `image_settings.media_type = 'VIDEO'`
  vor `file_format = 'FFMPEG'`. glTF-Export mit mehreren Actions lief; ohne Auswahl landeten Ersatznetz und eine
  Hilfskugel mit in der GLB (11,2 MB statt 6,3 MB Quelle).
- **Recherche** (Quellen am Ende): UltraTex braucht ComfyUI ≥ 0.45 und das gesperrte FLUX.2 Klein Base 9B; Kimodo das
  gesperrte Llama 3; SkinTokens ein frei benanntes Skelett und eigene Pakete; AccuRig/Mixamo/Rodin Konten.

## Entscheidungen

1. **Skelett und Bewegung in Blender headless, gesteuert von der Werkstatt** – kein Konto, kein Cloud-Dienst, kein
   neues Paket.
2. **Festes Skelett, 22 verformende Knochen** mit Mixamo-ähnlichen Namen ohne Präfix: `Hips`, `Spine`, `Spine1`,
   `Spine2`, `Neck`, `Head` und je Seite (`Left…`/`Right…`) `Shoulder`, `Arm`, `ForeArm`, `Hand`, `UpLeg`, `Leg`, `Foot`,
   `ToeBase`; nicht verformende Enden `HeadTop_End`, `LeftToe_End`, `RightToe_End`. Hierarchie: `Hips` → `Spine` →
   `Spine1` → `Spine2` → `Neck` → `Head` → `HeadTop_End`; `Spine2` → `…Shoulder` → `…Arm` → `…ForeArm` → `…Hand`;
   `Hips` → `…UpLeg` → `…Leg` → `…Foot` → `…ToeBase` → `…Toe_End`. **Rollwinkel**: lokale Z-Achse senkrecht zur
   Knochenachse und möglichst nach vorn (−Y); bei Knochen, die selbst nach vorn zeigen (Fuß, Zehen), nach oben (+Z).
   Ruhepose = A-Haltung des Modells. **Grenze:** gleiche Namen bedeuten keine Mixamo-Kompatibilität (A- statt T-Haltung,
   andere Rollwinkel). Keine Fingerknochen.
3. **Gelenke automatisch aus SDPose plus Ersatznetz**: orthografische Vorderansicht → SDPose → Gelenk in (x, z);
   Tiefe y aus Schnitten durch das **geschlossene Ersatznetz**; Füße und Hände aus dem Netz. Vorher prüft das Netz die
   **Blickrichtung**; eine Figur, die nicht nach vorn schaut, wird abgelehnt (nicht gedreht, nicht „repariert“).
   Mehrdeutige Gelenke → verständlicher Fehler mit Gelenkname. Korrektur von Hand ist nicht Teil von 3y.
4. **Gewichte über dasselbe Ersatznetz** (Voxel-Remesh einer verschweißten Arbeitskopie → Bone Heat → Übertragung aufs
   unveränderte Ausgabenetz), höchstens 4 Einflüsse, normiert; dazu Messwerte und einseitige Beugeproben.
5. **Bewegungen je Bild gelöst und gebacken**: Ein Bewegungsparameter t (mit Ein-/Ausschwingen) läuft über die Zeit; für
   **jedes Ausgabebild** werden Ziele berechnet, die IK gelöst und alle Knochen als Schlüssel gesetzt (Quaternionen mit
   stetigem Vorzeichen). Parameter als Daten in `bewegungen.json` (mit `fassung`), Logik je Übung in Python.
6. **Rendern mit Cycles auf der GPU der angemeldeten Karte** (OptiX, sonst CUDA), Karte über
   `CUDA_DEVICE_ORDER=PCI_BUS_ID` + `CUDA_VISIBLE_DEVICES=<Kartenindex der Zentrale>` (so startet die Zentrale ihre
   Dienste). Das Blender-Skript bricht ab, wenn nicht genau ein GPU-Gerät aktiv ist – kein stiller Rückfall auf den
   Prozessor. Schritte ohne Grafikkarte laufen mit `CUDA_VISIBLE_DEVICES=-1`. Eevee wird nicht benutzt.
7. **Zwei Phasen mit getrennten Anmeldungen und Arbeitern**: Phase „pose“ im ComfyUI-Arbeiter (Vorderansicht auf dem
   Prozessor, dann SDPose mit der üblichen Studio-Anmeldung), **Übergabe** an einen eigenen Blender-Arbeiter (Phase
   „blender“) mit eigener Anmeldung (Schlüssel `figur`) auf genau der Karte, auf der Cycles rechnet. Die Zentrale ordnet
   diese Blender-Prozesse dem Schlüssel `figur` zu (Anrechnung ohne Doppelzählung). Eine gemeinsame Hilfe
   (`figur\platz_figur.py`) meldet an, hält und meldet Verlust – für den Arbeiter und für `probe.py` gleich.
8. **Prozesse in einer Prozessgruppe** (`winapi.Prozessgruppe`): Abbrechen, Zeitgrenze und verlorene Anmeldung beenden
   genau diese Gruppe; endet die Werkstatt, beendet Windows die Gruppe mit. Kein Beenden per gemerkter PID.
9. **Ablage mit einer Hauptkachel**: Das erste Video des Auftrags besitzt GLB und .blend über den gleichen Stamm (wie
   `Modell_…mp4` + `.glb`); weitere Videos und Standbilder sind eigenständige Kacheln mit Auftragshinweis.
   Veröffentlichung über versteckte Namen und ein Protokoll, das ein Neustart zu Ende führt.
10. **Übungsfigur-Regeln** (Rezept und Prüfung): eng anliegende Sportkleidung, A-Haltung (Arme ~35°, Hände offen, leer,
    mit Abstand zu den Oberschenkeln), Füße hüft- bis schulterbreit mit leicht ausgedrehten Spitzen, flache Schuhe, Haare
    kurz oder flach am Kopf (kein Dutt/Zopf am Hinterkopf – stört in Rückenlage), kein Rock, keine Schürze, kein Hut.
11. **Harte Prüfgrößen und Warnungen getrennt**: Hart (Auftrag scheitert, keine Dateien): Bodenkontakt, Fußdrift,
    Durchdringung, Winkelbereiche, Export, Kamera-Rand. Warnung (in den Begleitdaten und der Großansicht, Dateien
    entstehen): Symmetrie, Kantendehnung, Schwerpunkt-Näherung, Halsbeugung in Rückenlage.
12. **Nicht in 3y** (Gründe unten): SAM 3D Body, TRELLIS.2-Vergleich, durchsichtiger Hintergrund, fremde GLB-Dateien,
    Körpergröße in der Oberfläche, Gelenkkorrektur von Hand, UltraTex, SkinTokens, Kimodo, AccuRig/Mixamo/Rodin, Finger,
    Kleidungsphysik.

## Ablauf für Sascha (fertige Kette)

1. **Bild** mit Rezept „Übungsfigur“ (ganze Figur von vorn, A-Haltung, Sportkleidung, weißer Grund).
2. **Drehblatt** (Bearbeiten, Vorschlag „Drehblatt (Figur)“, zwei Nummern, die mit sauberer Rück- und Seitenansicht
   wählen).
3. **3D-Modell**, Stufe **leicht**.
4. **Figur bewegen**: 3D-Modell wählen (Knopf in der Großansicht), Bewegungen ankreuzen, Wiederholungen, Kamera, Format
   → je Bewegung ein Video, Standbilder, auf der ersten Kachel GLB und Blender-Datei. Zeit: etwa 1 min + 0,5–0,6 s je
   Bild (Standard 2 Wiederholungen, alle drei Übungen 780 Bilder: Kniebeuge 300, Schulterkreisen 180, Brücke 300 ≈
   7–9 min).

## Scheibe 1: Kern – die Blender-Kette (`werkstatt\figur\`)

Wird zuerst gebaut und von Claude an beiden echten Testfiguren über `probe.py` abgenommen (M1), bevor Scheibe 2
beginnt.

### 1.1 Dateien

- `werkstatt\figur\blender_figur.py` – läuft **in Blender** (`-b --factory-startup --python-exit-code 1 --python …
  -- --schritt <ansicht|figur|pruefen> --auftrag <json>`), importiert nur `bpy`, `bmesh`, `mathutils`, Standardbibliothek
  und `figur_bewegungen.py` aus demselben Ordner.
- `werkstatt\figur\figur_bewegungen.py` – Bewegungslogik, IK-Werkzeuge, Prüfgrößen (läuft in Blender).
- `werkstatt\figur\bewegungen.json` – Parameter, Phasen, Kamera-Vorgaben, Prüfgrenzen (hart/Warnung), Skelett-Anteile,
  `fassung` (Zahl).
- `werkstatt\figur\gelenke.py` – reines Python: SDPose-Antwort lesen, prüfen, Gelenkdatei schreiben.
- `werkstatt\figur\lauf.py` – Blender starten, überwachen, beenden, Ergebnis lesen.
- `werkstatt\figur\platz_figur.py` – Kartenwahl, Anmeldung (`werkstatt\platz.py`), Halten alle 20 s, Verlustsignal;
  benutzt von `probe.py` (Scheibe 1) und dem Blender-Arbeiter (Scheibe 2).
- `werkstatt\figur\probe.py` – Kommandozeile für Claudes Abnahme ohne Werkstatt, in Teilschritten:
  - `probe.py ansicht <glb> --ausgabe <ordner>` → `vorn.png`, `ansicht.json`, `vorbereitet.blend`; nennt den Pfad von
    `vorn.png`.
  - `probe.py pose --ausgabe <ordner>` → schickt `vorn.png` des Ordners selbst an ComfyUI (127.0.0.1:8188, Graph wie
    2.2 (4), Inhaltsname `figur_vorn_<sha12>.png`) mit Platz-Anmeldung (`bild-video`, Bedarf und Karte wie die Art `pose` im
    Studio: `studio.bedarf_hilfe_mib`, Rolle `fest`) und **derselben überwachten Übergabe wie das Studio**: eigene `prompt_id` (UUID) im Aufruf
    von `/prompt` (wie `studio.py`), danach Warten, bis ComfyUI diese `prompt_id` als beendet meldet oder sie weder läuft
    noch wartet – auch wenn die HTTP-Antwort auf `/prompt` verloren geht; die Anmeldung wird bis dahin gehalten und erst
    dann freigegeben. Ergebnis: `pose.json` = {`herkunft` `comfyui`, `prompt_id`, SHA-256 von `vorn.png` und Quell-GLB,
    `ansicht_fassung`, `antwort` (roher PreviewAny-Text)} – die Bindung entsteht **beim Absenden**, nicht nachträglich.
  - `probe.py gelenke --ausgabe <ordner> [--sdpose-roh <antwort.json>]` → liest `pose.json` des Ordners, prüft deren
    SHA-256 von `vorn.png` und GLB sowie `ansicht_fassung` gegen `ansicht.json` und den Ordner (sonst Ablehnung) und
    schreibt `gelenke.json` mit `herkunft`. `--sdpose-roh` (nur Tests und Läufe ohne ComfyUI) nimmt eine rohe Antwort ohne
    Bindung; `gelenke.json` und `ergebnis.json` tragen dann `herkunft: ungeprueft`. **M1 zählt nur mit `herkunft:
    comfyui`.**
  - `probe.py figur --ausgabe <ordner> [--karte <index>] [--bewegungen …] [--format …] [--kamera …]
    [--wiederholungen n] [--ohne-render] [--kontrollbilder]` → Skelett, Gewichte, Bewegungen, Prüfgrößen, Export,
    Videos, dann Schritt `pruefen`. Mit `--karte` meldet `probe.py` selbst über `platz_figur.py` an (wie der Arbeiter,
    einschließlich Verlust → Abbruch); ohne `--karte` kein GPU-Render. `--kontrollbilder`: Vorder- und Seitenansicht mit
    eingezeichneten Knochen (Prozessor, klein).
- `werkstatt\tests\test_figur.py` und Testdaten unter `werkstatt\tests\daten\figur\` (`sdpose_modell00002.json` und
  `sdpose_modell00004.json` liegen bereit: echte rohe Antworten zur Vorderansicht beider Testfiguren im Ausschnitt
  1.2.6, aus dem Vorversuch, ohne Bindung – nur für Tests und Läufe mit `--sdpose-roh`; für M1 rechnet `probe.py pose`
  neu).
- `gemeinsam\winapi.py`: `Prozessgruppe` bekommt den optionalen Parameter `ausgabe` (offene Datei; stdout und stderr
  dorthin statt in Rohre) und prüft die Rückgaben von `SetInformationJobObject` und `NtResumeProcess`; bei Fehler
  Kindprozess beenden, Handles schließen, `OSError`. Ohne `ausgabe` bleibt das Verhalten wie heute.

### 1.2 Schritt „ansicht“ (Prozessor)

1. GLB laden (Prüfsumme vorher und nachher gleich; die Datei wird nie geschrieben). Hat sie ein Skelett, mehr als
   `max_dreiecke` (aus dem Auftrag, Standard 200.000 – derselbe Wert wie in der Werkstatt, 2.4) oder keine Textur →
   Ablehnung (bei zu vielen Dreiecken: „Bitte das 3D-Modell in der Stufe „leicht“ rechnen.“). Alle Netz-Objekte zu einem **Ausgabenetz** zusammenführen,
   Transformationen anwenden, gleichmäßig skalieren auf `H = koerpergroesse_cm / 100` m (Standard 170), Füße auf z = 0,
   Mitte der Grundfläche auf x = y = 0. Alle Längen ab hier relativ zu H.
2. **Arbeitskopie** (nur intern): verschweißt mit 1e-5 · H. **Ersatznetz**: Voxel-Remesh der Arbeitskopie mit
   **0,005 · H** (8,5 mm bei 170 cm); muss geschlossen sein (0 Randkanten), sonst einmal mit 0,008 · H, dann Fehler.
3. **Blickrichtung aus dem Netz**: Je Fuß (Punkte unter 0,06 · H, getrennt nach x < 0 / x > 0) die Ausdehnung vom
   Schwerpunkt des Knöchelschnitts (0,045 · H) nach −Y und nach +Y. Verlangt: je Fuß Ausdehnung nach −Y ≥ 1,5 ×
   Ausdehnung nach +Y, und die mittlere Fuß-Hauptrichtung höchstens ±15° von −Y; Verhältnisse und Winkel kommen in
   `ansicht.json`/`ergebnis.json`. Sonst Ablehnung: „Die Figur schaut nicht
   nach vorn. Bitte ein 3D-Modell aus einem Drehblatt mit sauberer Vorderansicht nehmen.“
4. **Beine getrennt**: Schnitt des Ersatznetzes auf Kniehöhe (0,28 · H) mit genau zwei Beinschleifen (Splitter unter
   den Grenzen von 1.4 zählen nicht), sonst „Die Beine sind nicht getrennt zu erkennen – Rock, Kleid oder Schürze? Bitte
   eine Figur mit eng anliegender Kleidung nehmen.“ (Die Armprüfung folgt in „figur“ auf der gemessenen Ellbogenhöhe.)
5. Licht gleichmäßig, weißer Grund, Cycles auf dem Prozessor, 16 Samples.
6. **Ausschnitt (`ansicht_fassung` 1)**: orthografische Kamera bei −Y mit Blick nach +Y, **768 × 1024,
   `ortho_scale` = 1,10 · H (deckt die Bildhöhe), Kamera bei x = 0, z = H/2** → `vorn.png`. `ansicht.json`: exakte
   Abbildung Pixel ↔ Welt (x, z), `ansicht_fassung`, SHA-256 der GLB, H. `vorbereitet.blend`: Ausgabenetz,
   Arbeitskopie, Ersatznetz, Kamera – Schritt „figur“ arbeitet mit genau dieser Geometrie und Abbildung.

### 1.3 Gelenke (`gelenke.py`)

- Erwartet die `PreviewAny`-Ausgabe von `SDPoseKeypointExtractor` (JSON-Text): genau ein Bild, `canvas_width/height`
  = 768/1024, **genau eine plausible Person** (mehrere: die größte nehmen, wenn alle anderen zusammen < 10 % ihrer
  Fläche haben, sonst Fehler). OpenPose-18-Indizes fest: 0 Nase, 1 Hals, 2/5 Schulter R/L, 3/6 Ellbogen, 4/7
  Handgelenk, 8/11 Hüfte, 9/12 Knie, 10/13 Fußgelenk, 14–17 Augen/Ohren. **Pflichtpunkte 0–13** mit Konfidenz ≥
  `mindest_konfidenz` (0,3); Werte knapp über 1 sind gültig (gemessen 1,01). Alle Werte endlich und im Bild. Fußpunkte
  werden nicht gebraucht (Füße aus dem Netz).
- **Seiten**: Die Figur schaut laut Netz nach vorn, also liegt ihre linke Seite im Bild rechts. Sind **Schultern,
  Hüften, Knie und Fußgelenke einheitlich** vertauscht, werden sie getauscht und das vermerkt (SDPose-Verwechslung);
  uneinheitlich → Fehler.
- **Höhen ausgleichen**: Die z-Werte der Paare Schulter, Hüfte, Knie, Fußgelenk werden gemittelt (beide Seiten gleich
  hoch); weicht ein Paar mehr als 0,02 · H ab → Fehler. x bleibt je Seite gemessen; die Arme bleiben ganz je Seite
  gemessen.
- **Plausibilität**: Hüfte unter Schulter, Knie unter Hüfte, Fußgelenk unter Knie, Handgelenk seitlich der Hüfte um
  mindestens 0,03 · H, Schulterbreite 0,15–0,30 · H. Fehlertext aus Sicht der Nutzerin („Die Gelenke der Figur wurden
  nicht sicher erkannt: <Gelenk>. Die Figur muss von vorn in A-Haltung stehen, Hände frei.“).

### 1.4 Schritt „figur“: Skelett

- (x, z) aus dem Pixelpunkt über `ansicht.json`. **Tiefe y** aus der **Geraden parallel zu Y durch (x, z)**, geschnitten
  mit dem **geschlossenen Ersatznetz** (BVH-Strahl von vorn nach hinten, nach jedem Treffer um 1e-6 · H weiter): Die
  Treffer ergeben paarweise (Eintritt/Austritt) die **belegten Tiefenintervalle**; eine ungerade Trefferzahl → Fehler.
  Lücken unter 0,005 · H werden geschlossen (Voxelrauschen). **Genau ein Intervall** → y = Vorderkante + `tiefe_anteil`
  × Länge (je Gelenk in `bewegungen.json`, Start 0,5). **Kein Intervall** (Punkt knapp neben der Silhouette) → die
  Gerade wird in x um bis zu ± 0,01 · H versetzt (kleinster Versatz zuerst), sonst Fehler. **Mehrere Intervalle** →
  Fehler mit Gelenkname (z. B. Hand vor dem Körper). Gilt für Hals, Schultern, Ellbogen, Handgelenke, Hüften, Knie und
  Fußgelenke; Intervalle und Versatz kommen in `gelenke.json`. (Eine Schnittebene ist dafür nicht nötig: Die Gerade
  trifft das Netz unabhängig von jeder Ebene, die sie enthält.)
- **Schnitte** (für die Prüfungen in 1.2 und die Armprüfung hier): waagerechte Schnitte des Ersatznetzes zu Schleifen
  verbinden; Splitter (< 8 Punkte oder Umfang < 0,01 · H) verwerfen; eine Schleife, die ganz in einer anderen liegt,
  gehört zur äußeren.
- **Arme getrennt**: Der Schnitt auf der gemessenen Ellbogenhöhe muss neben dem Rumpf je Seite eine eigene Armschleife
  haben, sonst „Die Arme liegen am Körper an. Bitte eine Figur in A-Haltung mit Abstand zwischen Armen und Körper
  nehmen.“
- `Hips` = Mitte der Hüftpunkte, `Spine`/`Spine1`/`Spine2` gleichmäßig bis zur Halsbasis, `Neck` vom Halspunkt bis
  Kinnhöhe (Anteil zwischen Hals und Nase), `Head` bis `HeadTop_End` (höchster Netzpunkt über dem Kopf). `Shoulder` von
  der Halsbasis (seitlich versetzt) zum Schultergelenk.
- **Füße aus dem Netz**: Punkte unter Knöchelhöhe je Seite → Hauptrichtung in der Ebene, Ferse (hinterster Punkt) und
  Spitze (vorderster). `Foot` vom Fußgelenk zum Ballen (0,72 der Ferse–Spitze-Länge ab Ferse, Höhe 0,02 · H), `ToeBase`
  vom Ballen zur Spitze.
- **Hände**: `Hand` vom Handgelenk in Unterarmrichtung bis zum fernsten Handpunkt in dieser Richtung, höchstens 0,12 · H.
- Knie mit kleiner Vorbeugung nach vorn, Ellbogen nach hinten (eindeutige Beugeebene). Rollwinkel nach Entscheidung 2.
- **Kontrollbilder** (`--kontrollbilder`): Vorder- und Seitenansicht mit Knochen und den gewählten Tiefenpunkten; in der
  Seitenansicht müssen Schulter, Hüfte, Knie und Fußgelenk sichtbar im Körper liegen (Sichtprüfung M1).

### 1.5 Gewichte

- Bone Heat auf dem Ersatznetz aus 1.2; scheitert es (Warnung oder > 1 % ohne Gewicht) → Ersatznetz mit 0,008 · H neu,
  zweiter Versuch; dann Fehler „Das Skelett ließ sich nicht an die Figur binden.“
- Übertragung aufs Ausgabenetz (`DATA_TRANSFER`, `VGROUP_WEIGHTS`, `POLYINTERP_NEAREST`); Nähte des Ausgabenetzes
  bekommen so gleiche Gewichte. Dann höchstens 4 Einflüsse, Normierung, Restpunkte an den nächsten Knochen.
- **Messwerte** (`ergebnis.json`): Punkte, Ersatzpunkte, Voxel, Versuche, Anteil ohne Gewicht vor der Reparatur,
  Übertragungsabstand (95 %-Wert und Maximum, relativ zu H).
- **Einseitige Beugeproben** (Testposen, nicht im Export), hart: je Seite Oberschenkel 60° vor, Knie 90°, Oberarm 60°
  seitlich, Ellbogen 90°, dazu Kopf 30° gedreht. Punkte der Gegenseite (|x| > 0,05 · H auf der anderen Seite)
  verschieben sich höchstens 0,005 · H; Rumpfpunkte bei Arm-/Beinproben höchstens 0,01 · H außerhalb eines Bands von
  0,08 · H um das bewegte Gelenk. **Kantendehnung** (verformte/ruhende Kantenlänge) an Leiste und Achsel in den Proben
  und in den Bewegungen: Warnung ab 3,0.

### 1.6 Bewegungen (`figur_bewegungen.py`, `bewegungen.json`)

- Werkzeuge: `richte(knochen, richtung)` (kleinste Drehung aus der Ruhelage unter dem aktuellen Elternteil),
  `drehe_achse(knochen, grad)` (Drehung um die eigene Achse, z. B. Handflächen nach unten), `zwei_knochen(ober, unter,
  ziel, pol)` (analytisch; Ziel auf [|l1 − l2| + ε, (l1 + l2) · 0,999] begrenzt; Ziel im Ursprung oder Pol parallel zur
  Zielrichtung → Pol aus der Ruhelage), `rumpf_starr(…)`, Kopfausgleich. Alles im Armature-Raum über `pose_bone.matrix`.
- Je Bewegung: ID, deutscher Name, eine Zeile Beschreibung, Phasen mit Dauern, Parameter, `kamera_passend` je Format,
  Kameraregion (`ganz`/`oberkoerper`), Prüfgrößen. 30 Bilder/s. Jede Bewegung beginnt und endet in ihrer
  Ausgangsstellung (erstes = letztes Bild), damit das Video als Schleife läuft. Die Ruhepose (A-Haltung) bleibt
  Bindungspose.
- **Schwerpunkt-Näherung** (nur Warnung/Steuerung): segmentweise nach Winter (Kopf+Hals 8,1 %, Rumpf 49,7 %, je
  Oberarm 2,8 %, Unterarm 1,6 %, Hand 0,6 %, Oberschenkel 10,0 %, Unterschenkel 4,65 %, Fuß 1,45 %), Segmentschwerpunkt
  auf der Knochenstrecke nach Winters Anteilen – nicht der Mittelwert der Netzpunkte.

### 1.7 Szene, Kamera, Rendern

- **Cycles GPU** nach Entscheidung 6; 32 Samples, OptiX-Entrauschen, 30 Bilder/s. Farbmanagement View Transform
  **„Standard“**, Look keiner. **Weißer Grund mit Kontaktschatten**: zuerst ohne Komposition – Film nicht transparent,
  Welt für Kamerastrahlen weiß, Bodenfläche als Schattenfänger (Cycles kann das seit 3.0 auch mit undurchsichtigem
  Film); klappt das nicht, Film transparent + Komposition über Weiß, Compositor ausdrücklich auf dem Prozessor. Prüfung
  am PNG-Standbild: Eckpixel ≥ 250 in allen Kanälen, Schatten unter den Füßen sichtbar dunkler.
- Licht: weiches Flächenlicht schräg vorn oben, Umgebung weiß.
- **Kamera** je Bewegung und Format, perspektivisch, für die ganze Bewegung fest: Ausschnitt aus der Vereinigung der
  projizierten Hüllen der **Kameraregion** (`ganz` = ganzer Körper, `oberkoerper` = alles über Hüftgelenkhöhe
  − 0,05 · H) über alle Bilder, mindestens 5 % Rand. Formate: `reel` 1080 × 1920 (Standard), `quadrat` 1080 × 1080,
  `breit` 1920 × 1080. `kamera`: `passend` (Standard, je Bewegung und Format), `vorn`, `schraeg`, `seitlich`.
- **Ausgabe direkt aus Blender**: MP4 (FFmpeg, H.264, Qualität „HIGH“, yuv420p, ohne Ton) je Bewegung – keine
  Einzelbilder auf der Platte. Standbilder (Standard an): PNG des ersten Bilds und des je Übung festgelegten
  Kennbilds (unten).
- Vorher Plattenplatz prüfen (≥ 2 GB frei im Arbeitsordner).

### 1.8 Export und Schritt „pruefen“

- **GLB**: nur Ausgabenetz und Armature ausgewählt (`use_selection`), `export_def_bones`, `export_influence_nb=4`,
  `export_animation_mode='ACTIONS'`, `export_frame_range=False`, `export_anim_slide_to_zero=True`,
  `export_force_sampling=True`, Y oben, Texturen eingebettet wie in der Quelle. Je gewählter Bewegung eine Action mit
  Fake-User und passendem Slot an der Armature (Blender 5) und eine stummgeschaltete NLA-Spur gleichen Namens.
- **.blend**: Ausgabenetz mit Gewichten, Armature, alle Actions (Fake-User + NLA), je Bewegung eine benannte Kamera,
  Licht, Schattenfänger, Texturen gepackt; ohne Arbeitskopie, Ersatznetz, Probeposen, Kontaktgruppen und Hilfsobjekte.
- **Schritt „pruefen“** (eigener Blender-Lauf, `--factory-startup`, ohne Karte):
  - GLB neu importieren → genau ein Netz, ein Skin, 22 Gelenke mit den Namen, Animationen = gewählte Bewegungs-IDs mit
    Dauer ± 1 Bild, Textur vorhanden, Bytes gemeldet. **Höhe in der Bindungspose** = H ± 1 %.
  - **Inhalt je Clip**: Am Kennbild jedes Clips stimmen nach dem Neuimport Hüfthöhe und zwei weitere Gelenkpositionen
    (je Übung festgelegt) auf 2 mm mit der Quelle überein (erkennt Clips, die in Ruhepose exportiert wurden).
  - .blend neu öffnen → alle Actions, keine Hilfsobjekte, Texturen gepackt.
  - **Dekodiertest** jeder MP4 in Blender (als Film laden): Bilderzahl, Bildrate 30, Größe; erstes und letztes Bild
    dekodierbar.
  - Ergebnis in `ergebnis.json` unter `pruefen`.

### 1.9 Prüfgrößen

Gemessen an der **gebackenen Animation und am verformten Netz**, unabhängig von den gesetzten Zielen. Jede Prüfgröße
hat **Körperregion, Phase, Toleranz und Art** (hart/Warnung, Entscheidung 11); Tabellen je Übung unten; Grenzwerte in
`bewegungen.json`. Harte Verletzung → Fehler mit Bewegung, Prüfgröße, Phase und Bildnummer (Text aus Sicht der
Nutzerin, Einzelheiten in `ergebnis.json`).

- **Kontaktflächen** sind geometrische Teilflächen, in der Ruhepose einmal bestimmt (Punktgruppen, nicht im Export):
  **Ferse** (Fußpunkte im hinteren Viertel der Fußlänge, unterste 1,5 cm), **Ballen** (Fußpunkte bei 60–85 % der
  Fußlänge, unterste 1,5 cm), **hinterer Brustkorb** (Punkte mit Gewicht auf `Spine1`/`Spine2`, Normale nach +Y,
  zwischen Achsel- und Brustbeinhöhe), **Hinterkopf** (Kopfpunkte mit Normale nach +Y, höchstens 2 cm über Ohrhöhe – ein
  Dutt darüber zählt nicht), **Handflächen** (Handpunkte mit Normale zur Körpermitte in der A-Haltung). Geprüft wird je
  Fläche das tiefste Zehntel der Punkte gegen das Band, nicht jeder Punkt.
- **Allgemein** (alle Übungen, Phase `ganz`, hart): tiefster Netzpunkt ≥ −0,5 cm; erstes = letztes Bild
  (Knochenmatrizen gleich); Kameraregion in allen Bildern mit ≥ 5 % Rand.
- **Durchdringung** (hart), zwei Teile je Bild: (a) Schnitttest der Dreiecke (`mathutils.bvhtree.BVHTree.overlap`)
  zwischen den Teilnetzen Hand/Oberschenkel und Unterarm/Rumpf, Treffer = 0; (b) **Innenprüfung** gegen
  **Prüfkapseln**, die per Konstruktion geschlossen sind und mit den Knochen mitgehen: je Oberschenkel eine Kapsel um
  die Strecke `…UpLeg`-Kopf → Knie, Radius = 0,8 × kleinster Halbmesser des Oberschenkelschnitts (Ersatznetz, Ruhepose,
  Mitte des Oberschenkels); Rumpf eine Kapsel um `Hips` → `Spine2`-Ende, Radius = 0,8 × halbe kleinere Ausdehnung
  (Breite/Tiefe) des Taillenschnitts. Ein Punkt liegt innen, wenn sein Abstand zur je Bild aus den Knochen berechneten
  Strecke kleiner als der Radius ist – ohne Strahlen, unabhängig von einer Richtung. Punkte der Hand-Teilfläche dürfen
  in keiner Oberschenkelkapsel liegen, Unterarmpunkte nicht in der Rumpfkapsel. Radien in `ergebnis.json`.
- **Gerichtete Winkel**: Winkel in der Sagittalebene der Figur mit Vorzeichen (z. B. Brücke: Hüfte unter der Linie
  Schulter–Knie = Beugung < 180°, darüber = Überstreckung > 180°).
- **Gegenproben** im Integrationstest: für jede harte Prüfgröße ein absichtlich falsches Bild (Ferse 3 cm angehoben,
  Hand kreuzt den Oberschenkel → (a), Hand ganz im Oberschenkel → (b), Brücke überstreckt, Kreis vorwärts, Knie nach
  innen) – die Prüfung muss es melden; dazu eine **freie Hand** dicht am Oberschenkel (2 cm), die nicht gemeldet werden
  darf.

### 1.10 `lauf.py` (Blender starten und überwachen)

- `starten(schritt, auftrag, arbeitsordner, karte=None, zeitgrenze_s, soll_abbrechen, fortschritt)`: argv wie 1.1,
  Umgebung aus `os.environ` ohne geerbte CUDA-Variablen, dann `CUDA_VISIBLE_DEVICES=-1` (ohne Karte) bzw.
  `CUDA_DEVICE_ORDER=PCI_BUS_ID` + `CUDA_VISIBLE_DEVICES=<karte>`. Start in einer `Prozessgruppe` mit
  `ausgabe=<arbeitsordner>\blender.log`.
- Fortschritt über `status.json` (Schritt, Bild x von y), jede Sekunde gelesen; dabei `soll_abbrechen()` (Abbruch,
  verlorene Anmeldung) und Zeitgrenze prüfen → `beenden()` der Gruppe, auf bestätigtes Prozessende warten (Handle),
  dann `Abgebrochen` bzw. Fehler.
- Rückgabecodes: 0 ok (`ergebnis.json`), 2 fachliche Ablehnung (`fehler.json` mit Text für die Nutzerin), 3 keine bzw.
  nicht genau eine GPU, sonst Fehler mit den letzten Logzeilen (das Log enthält keine Prompts; Pfade nur aus dem
  Arbeitsordner und dem Studio).
- Zeitgrenze = 300 s + 3 s × Bilderzahl (Schritt „figur“), 120 s für „ansicht“ und „pruefen“.

### 1.11 `platz_figur.py`

- Kartenwahl aus dem Stand der Zentrale: engste Karte, deren `frei` (enthält die Reserve schon) den Bedarf deckt. Die
  **Monitorkarte nur, wenn danach noch ≥ 2 GiB frei bleiben**, und dann wird **Bedarf + 2.048 MiB** angemeldet: so prüft
  die Zentrale den Monitorrest atomar in derselben Reservierung, und niemand belegt ihn während des Laufs. (Strenger als
  bei ComfyUI, wo die Monitorkarte nur nachrangig ist.)
- Optional **feste Karte** (`probe.py --karte <index>`): dann nur diese Karte, mit denselben Regeln (Monitorkarte nur mit
  Rest ≥ 2 GiB und Aufschlag).
- `anmelden({karte: mib}, 'Figur bewegen (Studio)', dauer_s=120, schluessel='figur')`; `409` → Grund zurückgeben
  (Aufrufer wartet 10 s); Halten alle 20 s in eigenem Faden. **Verlustsignal** (`verloren()` wird wahr), wenn die
  Anmeldung unbekannt ist (404, z. B. Zentrale neu gestartet) oder das Halten zweimal hintereinander scheitert. **Keine
  Neuanmeldung während des Renders**: Die Zentrale nähme die schon belegten Gigabyte als neue Grundlinie und rechnete
  den Bedarf doppelt. Der Render wird kontrolliert beendet, der Auftrag lässt sich wiederholen. Abmelden erst, wenn der
  Aufrufer das Prozessende bestätigt.
- Hinweis M1: Bis Scheibe 2 ordnet die Zentrale `blender.exe` noch keinem Schlüssel zu; sie zeigt den Render dann
  zusätzlich als „andere“ (Doppelzählung nur während der Probe).

### 1.12 Tests (Scheibe 1)

- Ohne Blender: `gelenke.py` mit `sdpose_modell00002.json`/`sdpose_modell00004.json` und Varianten (keine Person,
  zwei Personen, Seiten einheitlich/uneinheitlich vertauscht, Punkt außerhalb, NaN, niedrige Konfidenz, Nase fehlt,
  Höhenpaar weicht ab, `pose.json` mit fremder GLB- oder Bild-Prüfsumme, **vertauschte Antworten** beider Figuren in
  gebundener Form → Ablehnung); `probe.py pose` mit Attrappe von ComfyUI und Zentrale (Bindung, eigene `prompt_id`,
  Antwort auf `/prompt` geht **nach Annahme** verloren → Anmeldung bleibt bis zum gemeldeten Ende, dann Freigabe; Fehler
  vor der Annahme → sofortige Freigabe); `lauf.py` mit einem Python-Ersatzprogramm statt Blender (Abbruch beendet Gruppe samt
  Kindprozess, Zeitgrenze, Rückgabecodes, Log in Datei statt Rohr, Umgebungsvariablen je Karte); `Prozessgruppe(ausgabe=…)`
  und Fehlerpfade; `platz_figur.py` mit Attrappe der Zentrale (Kartenwahl, feste Karte, Monitor-Aufschlag, 409, 404 →
  Verlust ohne Neuanmeldung, Halten scheitert zweimal → Verlust).
- **Blender-Integrationstest** (übersprungen, wenn Blender fehlt; ohne Grafikkarte; Render aus oder 3 Bilder in
  64 × 114 auf dem Prozessor): synthetische Figur aus Grundkörpern (A-Haltung, getrennte Beine und Arme, Füße mit
  **realistischer Ferse** nach +Y und Spitze nach −Y, **asymmetrische Marke** an der linken Hand) mit passenden
  Gelenkpunkten → Skelett (22 Knochen, Namen, Hierarchie, Rollwinkel), Marke hängt an `LeftHand`, Gewichte (0 ohne
  Gewicht, ≤ 4 Einflüsse, Beugeproben bestanden), alle drei Bewegungen mit allen harten Prüfgrößen, Gegenproben,
  Schritt „pruefen“ bestanden. Dazu Ablehnungen (Rückgabe 2): dieselbe Figur um 180° gedreht (Blickrichtung), Figur
  mit zusammengewachsenen Beinen, Figur mit am Körper anliegenden Armen.

## Bewegungen im Detail (Startwerte in `bewegungen.json`, Abnahme Sascha)

Phasen je Wiederholung; `start`/`ende` = Vor- und Nachlauf einmal je Clip. Bilderzahl = (Vorlauf + n × Wiederholung +
Nachlauf) × 30, n = `wiederholungen` (1–5, Standard 2).

### Kniebeuge (`kniebeuge`)

- **Je Wiederholung 5,0 s**: `ab` 2,0 s, `halten` 0,5 s, `auf` 2,0 s, `stehen` 0,5 s; kein Vor-/Nachlauf. Füße bleiben,
  wo das Modell sie hat.
- **Tiefe** `parallel`: Hüftgelenk in `halten` auf Kniehöhe (0 bis +3 cm). Schienbeinneigung höchstens
  `schienbein_max_grad` 35°. `tiefe_erreicht` wird nur gesetzt, wenn die Zielhöhe mit Schienbein ≤ 35° und Rumpf
  30–50° an den Gelenkgrenzen von `zwei_knochen` scheitert (bei üblichen Proportionen nicht zu erwarten); dann bleibt die
  Beuge flacher, und vermerkt werden die erreichte Hüfthöhe und die Grenze, an der es scheiterte.
- **Rumpf** gerade: Becken kippt mit dem Rumpf, Rumpfneigung etwa parallel zum Schienbein, so gesteuert, dass der
  Schwerpunkt (1.6) über dem mittleren Teil des Fußes bleibt; die Steuerung **klemmt die Zielneigung der tiefsten
  Stellung (`halten`) auf 30–50°** (harte Grenze dort), darüber hinaus gilt für den Schwerpunkt nur die Warnung. In `ab`
  und `auf` wird mit t zwischen aufrecht (Start/Ende) und Zielneigung überblendet. **Knie** in Richtung der Fußspitzen. **Arme**
  gestreckt nach vorn auf Schulterhöhe. **Kopf** in Verlängerung, Halsstreckung relativ zum Rumpf ≤ 15°, Blick schräg
  nach vorn unten.
- **Kamera passend**: schräg 45° von vorn-seitlich, leicht erhöht, Region `ganz`. **Kennbild**: Mitte von `halten`
  (Gelenkvergleich: Hüfte, linkes Knie, rechtes Handgelenk).

| Prüfgröße | Region | Phase | Toleranz | Art | Gegenprobe |
|---|---|---|---|---|---|
| Ferse und Ballen am Boden | Ferse, Ballen | ganz | z in [−0,5; +0,5] cm, waagerechte Drift ≤ 0,5 cm | hart | Ferse 3 cm angehoben |
| Fußausrichtung | Fußknochen | ganz | Änderung < 1° | hart | Fuß 5° gedreht |
| Tiefe | Hüftgelenk, Knie | halten | Hüfte − Knie in [0; +3 cm] oder `tiefe_erreicht` mit benannter Grenze | hart | Hüfte 8 cm über Knie ohne Vermerk |
| Rumpfneigung | Hips→Spine2 | halten | 30–50° zur Senkrechten | hart | 70° |
| Wirbelsäule gerade | Spine, Spine1, Spine2 | ganz | untereinander < 5° | hart | 12° Knick |
| Hals | Neck, Head zu Spine2 | ganz | Streckung ≤ 15° | Warnung | 30° |
| Knie zur Fußachse | je Seite Knie, Fußachse | ab, halten, auf | Abweichung des Knies zur Fußlinie nach innen ggü. Ausgangshaltung ≤ 2 cm (je Seite, Wert mit beiden Figuren prüfen) | hart | Knie 5 cm nach innen |
| Schwerpunkt | Segmente (1.6) | halten | Lot in den mittleren 60 % Ferse–Spitze | Warnung | Rumpf aufrecht, Lot hinter Ferse |
| Symmetrie | Paare | ganz | gespiegelt ≤ 1 cm | Warnung | – |

### Schulterkreisen (`schulterkreisen`)

- **Vorlauf** `start` 0,5 s einmal: Arme senken sich aus der A-Haltung auf ~10° Abspreizung, Ellbogen ~10° gebeugt –
  aber nur so weit, dass zwischen Hand und Oberschenkel am verformten Netz **mindestens 2 cm** bleiben (bei breiten
  Figuren also weniger tief; der wirksame Winkel kommt in `ergebnis.json`).
  **Je Kreis 2,5 s**, Richtung **rückwärts**: Anheben → Zurücknehmen → Senken → Vorschieben, fließend, beide Seiten
  zugleich. **Nachlauf** `ende` 0,5 s einmal: zurück in die A-Haltung.
- Bewegt wird der **Schultergürtel** (`…Shoulder`): Anheben ~20°, Zurücknehmen ~15°, Senken ~5°, Vorschieben ~12°; die
  Oberarme drehen gegenläufig, sodass sie locker hängen bleiben (Richtung in der Welt bleibt). Rumpf, Becken, Kopf und
  Füße ruhig.
- Extremstellungen des Schultergelenks (Kopf von `…Arm`) im rumpffesten System: höchste = max z, hinterste = max y
  (+Y = hinten), tiefste = min z, vorderste = min y.
- **Kamera passend**: `reel`/`quadrat` Region `oberkoerper`, schräg 35° von vorn; `breit` Region `ganz`. **Kennbild**:
  höchste Stellung im ersten Kreis (Gelenkvergleich: Hüfte, linkes und rechtes Schultergelenk).

| Prüfgröße | Region | Phase | Toleranz | Art | Gegenprobe |
|---|---|---|---|---|---|
| Richtung | Schultergelenke | je Kreis | Extreme in der Reihenfolge höchste → hinterste → tiefste → vorderste | hart | Kreis vorwärts |
| Weg | Schultergelenke | je Kreis | Anheben ≥ 0,02 · H, Zurücknehmen ≥ 0,012 · H | hart | halber Weg |
| Rumpf und Kopf ruhig | Hips, Spine2, Head | Kreise | Drehung < 2° | hart | Kopf nickt 8° |
| Becken und Füße ruhig | Hips, Füße | ganz | < 0,3 cm | hart | Becken 2 cm |
| Arme hängen | Oberarme | Kreise | Richtung in der Welt ändert sich < 8° | Warnung | Arm schwingt 25° |
| Hände frei | Hand/Oberschenkel | ganz | Durchdringung 0 | hart | Hand im Oberschenkel |
| Kantendehnung | oberer Rücken/Schulterblatt | Kreise | ≤ 2,0 | Warnung | – |

### Brücke (`bruecke`, Beckenheben in Rückenlage)

- **Ausgangsstellung** Rückenlage (beginnt liegend): Hinterkopf, hinterer Brustkorb und Gesäß am Boden, Blick zur
  Decke, Füße hüftbreit flach am Boden, Knie gebeugt; die Ferse steht so nah am Gesäß, dass das Schienbein **in der
  oberen Stellung 0–15° zur Senkrechten** steht (Startwert 10°, daraus Fußposition berechnet). Arme gestreckt neben dem
  Körper am Boden, **Handflächen unten** (`drehe_achse`). Bodenhöhe: Figur so gesetzt, dass Sohlen, hinterer Brustkorb
  und Hinterkopf am verformten Netz auf z = 0 liegen.
- **Je Wiederholung 5,0 s**: `hoch` 1,5 s, `halten` 1,5 s, `ab` 1,5 s, `liegen` 0,5 s. Das Becken hebt, indem der Rumpf
  **als starres Stück** um eine Querachse dreht, bis Schulter–Hüfte–Knie (gerichtet) **172°** bilden. Die Achse liegt
  bei `drehpunkt_anteil` entlang `Spine1`→`Neck` (in `bewegungen.json`, Start: Schulterhöhe). **Nachführen je Bild**:
  Nach der Drehung wird die Figur senkrecht so verschoben, dass der tiefste Punkt von hinterem Brustkorb, Schultern und
  Hals am verformten Netz auf z = 0 liegt; der Kopf gleicht so aus, dass der Hinterkopf am Boden bleibt. Füße bleiben
  (IK je Bild), Knie hüftbreit, Kopf, oberer Rücken und Arme am Boden.
- **Kamera passend**: `breit` seitlich, Region `ganz`; `reel` und `quadrat` schräg von der Fußseite, erhöht (~30°).
  **Kennbild**: Mitte von `halten` (Gelenkvergleich: Hüfte, linkes Knie, Kopf).

| Prüfgröße | Region | Phase | Toleranz | Art | Gegenprobe |
|---|---|---|---|---|---|
| Hüftstreckung | Schulter, Hüfte, Knie (gerichtet) | halten | 165–180° | hart | 150° (zu tief) |
| Keine Überstreckung | Schulter, Hüfte, Knie (gerichtet) | ganz | nie > 180° | hart | 190° (Hohlkreuz) beim Heben |
| Rumpf starr | Spine, Spine1, Spine2 | ganz | untereinander < 5° | hart | 12° Knick |
| Schienbein oben | Knie→Fußgelenk | halten | 0–15° zur Senkrechten | hart | 35° |
| Sohlen am Boden | Ferse, Ballen | ganz | [−0,5; +1,0] cm, Drift ≤ 0,5 cm | hart | Ferse 3 cm hoch |
| Oberer Rücken und Kopf am Boden | hinterer Brustkorb, Hinterkopf | ganz | [−0,5; +1,0] cm | hart | Kopf 3 cm hoch |
| Hände am Boden | Handflächen | ganz | [−0,5; +1,5] cm | hart | Hand 4 cm hoch |
| Knie hüftbreit | Kniepunkte | halten | Abstand = Hüftbreite ± 2 cm | hart | Knie 6 cm zusammen |
| Halsbeugung | Neck, Head zu Spine2 | ganz | ≤ 35° (Kopf liegt, Rumpf ~20–30° geneigt: Beugung ≈ Rumpfwinkel) | Warnung | – |

### Checkliste für Saschas Abnahme (M4, je Übung an ganz abgespielten Zyklen)

Kniebeuge: Tiefe, Fersen bleiben unten, Knie über den Füßen, Rücken gerade, Kopfhaltung, Tempo. Schulterkreisen:
Richtung, sichtbarer Schultergürtel statt Armschwingen, Arme locker, Kopf ruhig. Brücke: Hüftstreckung ohne Hohlkreuz,
Schienbein senkrecht, Knie hüftbreit, Kopf und Schultern am Boden. Je Punkt „passt“ oder Bildnummer + Wunsch → Claude
ändert `bewegungen.json` (neue `fassung`) und rechnet neu.

## Scheibe 2: Werkstatt – Art „Figur bewegen“ (`figur`)

### 2.1 Auftrag

- Neue Gruppe `FIGUR_ARTEN = ('figur',)`, Grundname `Figur`. Vorlage: **genau eine Studio-3D-Kachel** (`Modell_…mp4`,
  Rolle `modell`), als Kachelpfad gespeichert (damit `_in_arbeit` sie sperrt). Die GLB über das Feld `modell_3d` ihrer
  Begleitdaten (gleicher Ordner, existiert, `.glb`), SHA-256 in den Auftrag. Modelle mit `detail.dreiecke` über 200.000
  („fein“) lehnt schon `_figur_pruefen` ab („Bitte das 3D-Modell in der Stufe „leicht“ rechnen.“).
- Felder: `bewegungen` (1–3 aus `kniebeuge`, `schulterkreisen`, `bruecke`, ohne Doppelte), `wiederholungen` (1–5,
  Standard 2), `kamera` (`passend`|`vorn`|`schraeg`|`seitlich`), `format` (`reel`|`quadrat`|`breit`), `standbilder`
  (ja/nein). Körpergröße nur aus der Einstellung (170 cm). Pflichtfelder wie bei `modell3d` (`prompt` '', `variation`,
  `schritte` None …). Neue Felder `phase` (`pose`|`blender`) und `versuch` (Zähler).
- „Nochmal“: neuer Auftrag mit denselben Feldern und derselben Vorlage; fehlt die GLB oder ist ihre Prüfsumme anders →
  Fehler. Ergebnis: neue Dateien; bei gleicher `fassung` und gleichem Skript-Stand gleiche Prüfgrößen. Variation und
  „Prompt kopieren“ aus.
- **„Wiederholen“** (`aktion('wiederholen')`, Z. ~3785): setzt zusätzlich `phase='pose'`, erhöht `versuch`; jeder
  Versuch hat seinen eigenen, frischen Arbeitsordner `werkstatt\daten\figur\<auftrag>-<versuch>`.

### 2.2 Phasen, Arbeiter, Zentrale

- **Phase „pose“** (ComfyUI-Arbeiter; `_naechster` nimmt Figur-Aufträge nur in dieser Phase): (1) `lauf.starten('ansicht',
  …)` ohne Karte und **vor** der Platz-Anmeldung (Sonderfall in `_durchfuehren`), **einmal je Versuch** (liegen
  `ansicht.json` mit passender GLB-SHA und `vorbereitet.blend` schon im Versuchsordner, wird er nicht wiederholt); (2) `_platz` mit dem Bedarf von
  `pose` (Anschluss in `_bedarf`); (3) `vorn.png` unter Inhaltsnamen `figur_vorn_<sha12>.png` in ComfyUIs
  Eingangsordner (wie `werkstatt_maske_<Prüfsumme>.png`: bleibt liegen, wird nie überschrieben, gleicher Inhalt = gleiche
  Datei); (4) Graph `LoadImage` → `SDPoseKeypointExtractor` → `PreviewAny` über einen eigenen Teilschritt von
  `_comfy_rechnen`, der ein JSON-Ergebnis statt einer Mediendatei erwartet; (5) Antwort mit `prompt_id`, Bild- und GLB-SHA und
  `ansicht_fassung` als `pose.json` speichern (Bindung beim Absenden wie `probe.py pose`), `gelenke.py` prüfen und
  `gelenke.json` schreiben; (6) **Übergabe**: `_durchfuehren` endet mit der neuen Ausnahme `Uebergeben`; die Studio-Anmeldung ist da
  schon freigegeben (`finally` in `_durchfuehren`).
- **`_schleife`** behandelt `Uebergeben` als eigenes Ergebnis: unter `self._lock` `phase='blender'`, `zustand='wartet'`,
  `schritt=None`, Meldung „Wartet auf Blender …“, speichern – **kein** `fertig`, kein `beendet`, das Abbruchsignal bleibt
  erhalten (ein Abbruch während der Übergabe wirkt im Blender-Arbeiter sofort). Abschluss (`fertig`/`fehler`/
  `abgebrochen`, `beendet`) schreibt nur der Arbeiter, der den Auftrag gerade hat. Log-Zeile in `_schleife` (Z. ~4016)
  nennt bei Figur-Aufträgen Bewegungen und Bilderzahl statt Größe.
- **Phase „blender“** (eigener **Blender-Arbeiter**, ein Faden, ein Auftrag zugleich, nimmt nur Figur-Aufträge in dieser
  Phase, gleiche Ergebnisbehandlung wie `_schleife`): Plattenplatz → `platz_figur` (Kartenwahl, Anmeldung; `409` →
  `_schritt('platz', Grund)`, Abbruch geprüft, 10 s warten) → `lauf.starten('figur', …, karte, soll_abbrechen=Abbruch
  oder verloren())` → Abmelden nach bestätigtem Prozessende → `lauf.starten('pruefen', …)` (ohne Karte) → `video_masse`
  als zweite Sicht → Veröffentlichen (2.3). Verlust der Anmeldung → Fehler „Die Anmeldung bei der Modellzentrale ging
  verloren; der Auftrag wurde angehalten. Bitte wiederholen.“
- **Neustart der Werkstatt**: Ein laufender Figur-Auftrag endet wie heute als abgebrochen, mit eigenem Text („Die
  Werkstatt wurde neu gestartet; Figur bewegen bitte wiederholen.“ statt des ComfyUI-Texts); der Blender-Prozess endet
  mit der Prozessgruppe. Ein in „blender“ **wartender** Auftrag bleibt wartend, wenn sein Arbeitsordner samt
  `gelenke.json` und `vorbereitet.blend` da ist, sonst zurück auf `pose` mit neuem Versuch. Die Aufräumregel „höchstens
  die letzten 5 Fehler-Ordner“ löscht nie Ordner offener Aufträge.
- **Zeitschätzung** (`_erwartet`): 60 s + Bilderzahl × `zeit_je_bild_s` (Median der eigenen Läufe, Start 0,6).
- **Zentrale**: `zentrale\erfassung.py` ordnet einen `blender.exe`-Prozess, dessen Kommandozeile
  `\werkstatt\figur\blender_figur.py` enthält, dem Schlüssel `figur` zu und führt ihn als eigenen Verbraucher;
  `zentrale\config.json` bekommt dafür unter `nur_anzeigen` den Eintrag `figur` (Name „Figur bewegen (Studio)“, Farbe
  wie die Studio-Einträge). Andere Blender-Prozesse (Saschas eigenes Blender) bleiben „andere“.
- `bedarf_mib` Startwert 4.096; in der Abnahme die Spitze messen und mit Abstand festlegen.

### 2.3 Ablage, Veröffentlichen, Begleitdaten

- **Namen** unter `self._lock`: Für das Hauptvideo eine Nummer N, bei der `Figur_N_` mit **allen** Endungen frei ist
  (`.mp4`, `.mp4.json`, `.glb`, `.blend`, `.png`, `.png.json`); für jedes weitere Video und jedes Standbild eine eigene,
  ebenso freie Nummer. Nie „(2)“-Namen, nie überschreiben.
- **Veröffentlichen** (alle Dateien liegen fertig und geprüft im Arbeitsordner):
  1. Protokoll `veroeffentlichen.json` im Arbeitsordner schreiben (Liste Quelle → versteckter Name → Zielname, Zustand
     „läuft“).
  2. Alle Dateien ins Projekt unter **versteckten Namen** verschieben (`.figur-<auftrag>-<zielname>`; die Bibliothek
     zeigt Dateien mit Punkt am Anfang nicht).
  3. In fester Reihenfolge umbenennen (`os.rename`, scheitert am vorhandenen Ziel): Standbilder und weitere Videos je
     erst `.json`, dann Datei; dann GLB und .blend des Hauptvideos; dann `Figur_N_.mp4.json`; **zuletzt
     `Figur_N_.mp4`**. Eine Kachel erscheint so erst mit ihren Begleitdaten, das Hauptvideo erst mit GLB und .blend.
  4. Protokoll „umbenannt“ (mit Auftrag, Versuch und Zieldateiliste).
  5. Der Arbeiter speichert den Auftrag `fertig` **samt `dateien`** dauerhaft.
  6. **Erst danach** Protokoll und Arbeitsordner löschen.
  - **Kollision** (ein Ziel ist plötzlich belegt): sofort melden; schon umbenannte und versteckte Dateien dieses
    Auftrags zurück in den Arbeitsordner, Auftrag „Fehler“ (Ausnahme statt stillem `_anlegen_exklusiv`).
  - **Sperre**: Solange ein Protokoll offen ist, gelten alle seine Zieldateien als „in Arbeit“ (`_in_arbeit`):
    Verschieben, Papierkorb und neue Aufträge mit ihnen als Vorlage werden abgelehnt.
  - **Neustart**: Beim Start gleicht die Werkstatt offene Protokolle ab, **bevor** sie laufende Aufträge pauschal als
    abgebrochen markiert: Zustand „läuft“ → fehlende Umbenennungen nachholen (bei Kollision zurücknehmen wie oben,
    Auftrag „Fehler“) und weiter wie „umbenannt“; Zustand „umbenannt“ → Auftrag auf `fertig` mit `dateien` aus dem
    Protokoll setzen (falls noch nicht), dann Protokoll und Ordner löschen. Ein so abgeschlossener Auftrag wird nicht
    als abgebrochen markiert. Versteckte Reste ohne Protokoll werden nie angefasst.
- **Besitz**: `Figur_N_.mp4` besitzt `Figur_N_.glb` und `Figur_N_.blend` (gleicher Stamm). `.blend` kommt dafür in
  `ist_3d`/`_begleiter`/`verschieben`/`papierkorb`/`datei` dazu (wie die GLB bei `modell3d`). **Verschieben in ein
  anderes Projekt** plant den Satz (Video, `.mp4.json`, GLB, `.blend`) als Einheit: ein gemeinsamer Stamm, bei dem im
  Ziel **alle** Endungen frei sind; Begleiter laut Begleitdaten (`modell_3d`, `blender_datei`), nicht aus dem Stamm
  geraten; erst Begleiter, zuletzt das Video; scheitert ein Schritt, werden schon verschobene
  Teile zurückgeholt (gilt ebenso für `Modell_…`-Sätze). Weitere Videos und
  Standbilder sind eigenständige Kacheln; ihre Begleitdaten nennen `figur_auftrag` (ID) und `figur_hauptdatei` nur als
  Hinweis.
- **Begleitdaten** je Video: `art` `figur`, Projekt, Bewegung (ID, Name, `fassung`, wirksame Parameter),
  Wiederholungen, Kamera, Format, Breite/Höhe, Bilder/s, Bilderzahl, Dauer, Vorlage (Kachelpfad) und Quell-GLB (Name,
  SHA-256), Körpergröße, Gelenke (Pixel und 3D), Gewichts-Messwerte, Prüfgrößen und **Warnungen** der Bewegung, Karte,
  Rechenzeit, Blender-Version, Skript-Stand (SHA-256 von `blender_figur.py` + `figur_bewegungen.py` +
  `bewegungen.json`); nur das Hauptvideo: `modell_3d`, `blender_datei` (Namen, Bytes). Standbilder: Bewegung,
  Bildnummer, Hinweis aufs Video.

### 2.4 Einstellung (`werkstatt\config.json`, `studio.figur`)

`blender` (Pfad), `skript_ordner`, `koerpergroesse_cm` 170, `mindest_konfidenz` 0,3, `bedarf_mib`, `monitor_rest_mib`
2048, `fps` 30, `formate`, `standard` (Bewegungen, Wiederholungen 2, Kamera, Format, Standbilder), `zeit_je_bild_s`,
`max_dreiecke` 200.000, `grund` (Herkunft, Messwerte). Verfügbar (`figur_verfuegbar`), wenn Blender, Skripte und das
SDPose-Modell da sind.

### 2.5 Oberfläche (Reiter Bild & Video)

- Art-Gruppe „3D“: „Figur bewegen“ (sichtbar, wenn verfügbar). Vorlage: ein 3D-Modell aus der Bibliothek; Hinweis „Am
  besten eine Figur in A-Haltung mit eng anliegender Kleidung und freien Händen.“
- Felder: Bewegungen (Kästchen mit Name und einer Zeile Beschreibung), Wiederholungen, Kamera („passend“ Standard),
  Format (Reel 9:16 Standard, Quadrat, Breit), Standbilder. Zeitschätzung sichtbar (ehrlich, mehrere Minuten).
- Großansicht eines 3D-Modells: Knopf „Figur bewegen“ (setzt Art und Vorlage). Großansicht eines Figur-Videos: „Im
  Ordner zeigen“, Warnungen der Prüfgrößen als Hinweis; nur beim Hauptvideo „GLB speichern …“ und „Blender-Datei öffnen“
  (startet Blender losgelöst mit der .blend, nur auf Klick). Kachel-Marke „Figur · <Bewegung>“.
- Keine neuen Zeitgeber oder Neuladungen.

### 2.6 Skill `bild-video-studio`

`scripts\studio.py figur <modell-mp4> --bewegung kniebeuge,schulterkreisen,bruecke [--wiederholungen 2]
[--kamera passend|vorn|schraeg|seitlich] [--format reel|quadrat|breit] [--ohne-standbilder] [--projekt …]`; `status`
meldet `figur`; Ausgabe nennt Videos, Standbilder, GLB, .blend und Warnungen. SKILL.md: Kette, Regeln der Übungsfigur,
Grenzen. `references\webseiten.md`: GLB mit Animationen im Web (three.js `GLTFLoader` + `AnimationMixer`, Clip-Namen =
Bewegungs-IDs).

### 2.7 Rezept „Übungsfigur“

Rezept beim neuen Bild nach Entscheidung 10 (Text wird in den Wunsch übernommen); im Drehblatt-Vorschlag die Haltung
„A-Haltung mit leeren, offenen Händen“.

### 2.8 Tests (Scheibe 2)

Felder und Vorlage (Auflösung über `modell_3d`, Prüfsumme, „fein“ abgelehnt); Phasen: ComfyUI-Arbeiter nimmt nur
„pose“, Blender-Arbeiter nur „blender“, `Uebergeben` setzt weder `fertig` noch `beendet`, Abbruch während der Übergabe
wirkt; „Wiederholen“ → `pose`, neuer Versuch, frischer Ordner; Neustart mit wartendem Auftrag (Ordner da / fehlt);
Platz mit Attrappe (409, Verlust → Gruppe beendet, Fehler, Abmeldung nach Prozessende); Veröffentlichen (Reihenfolge,
versteckte Namen, Kollision → Rücknahme, Neustart mit offenem Protokoll in beiden Zuständen → zu Ende geführt, **Ende
der Werkstatt nach dem letzten `rename` und vor dem Speichern von `fertig` → nach dem Start genau ein fertiger Auftrag
mit genau einem Dateisatz**, Sperre der Zieldateien während des offenen Protokolls); Neustart mitten in Schritt 2 (ein Teil schon unter
versteckten Namen, ein Teil noch im Arbeitsordner) → zu Ende geführt; Verschieben in ein Ziel, in dem nur eine
gleichnamige `.blend` liegt (neuer gemeinsamer Stamm), Fehler nach dem ersten Verschieben → Rücknahme; Projektwechsel
eines älteren Modells, dessen `modell_3d` auf `… (2).glb` zeigt (Begleiter aus den Begleitdaten, nicht aus dem Stamm
geraten); Verschieben/Papierkorb
nehmen GLB und .blend des Hauptvideos mit, nicht die anderen; Begleitdaten; Zeitschätzung; Zentrale: Einordnung eines
Blender-Prozesses mit und ohne Figur-Skript, Anrechnung der Anmeldung.

## Später (nicht in 3y)

- **Bewegung aus einem Video** (SAM 3D Body, Kernknoten in ComfyUI 0.37): eigener Versuch an einer freigegebenen echten
  Aufnahme mit definierter Bildrate, Einheiten, Achsen, Rumpfdrehung und Fußkontakten; Download dann ~2 GB (Comfy-Org).
- **TRELLIS.2 / Teile** nur bei einem benannten, wiederholbaren Geometriefehler der fertigen Übungsfigur (z. B. Hände).
- **Durchsichtiger Hintergrund** (WebM mit Alpha), **Gelenkkorrektur von Hand**, **fremde GLB**, Körpergröße in der
  Oberfläche, eine Wiederholung rendern und aneinanderhängen (spart Zeit), weitere Übungen (Ausfallschritt, Armheben,
  Rumpfdrehung).
- **Nicht jetzt:** UltraTex (ComfyUI ≥ 0.45, gesperrtes FLUX.2 Klein Base), SkinTokens (frei benanntes Skelett, eigene
  Pakete), Kimodo (gesperrtes Llama 3), AccuRig/Mixamo/Rodin (Konten, Cloud), WTiVo/LODTailor (fremde CUDA-Pakete im
  ComfyUI-venv), Finger, Gesicht, Kleidungsphysik, mitlaufende Kamera.

## Bau, Worktree, fremde Änderungen

- Bau durch **Codex Sol xhigh** (Skill `codex-build`) im Worktree `C:\Worktrees\ki-zentrale-figur` (Zweig
  `bau/figur` von `HEAD`), **zwei Scheiben nacheinander**; Abnahme durch Claude nach jeder Scheibe. Neues in neuen
  Dateien; an `studio.py`, `server.py`, `web\*`, `werkstatt\config.json`, `zentrale\erfassung.py`,
  `zentrale\config.json`, `gemeinsam\winapi.py` nur die nötigen Anschlüsse.
- Im Haupt-Arbeitsordner liegen **fremde, nicht eingecheckte Änderungen** (u. a. `studio.py`, `config.json`, `web\*`,
  PLAN.md, STUDIO.md). Vorgehen ohne Stash und ohne den Arbeitsordner anzufassen: Im Worktree wird `git diff HEAD` des
  Arbeitsordners angewendet, Spec und Testdaten von Hand dazugelegt, alles mit `git add -A` in den Index gelegt und die
  Basis mit `git write-tree` festgehalten (kein Commit). Codex arbeitet ohne `git add`/Commit; sein Anteil ist
  `git diff <Basisbaum>` plus neue Dateien. Vor der Rückführung prüft Claude per SHA-256, dass die fremd geänderten
  Dateien im Arbeitsordner seit der Basis gleich sind (Zeilenenden: PLAN.md/STUDIO.md haben LF, `autocrlf` ist an);
  dann `git apply --check` und `git apply` ohne `--3way`/`--index`, sonst je Datei `git merge-file`, beide Seiten
  erhalten. Commits nur auf Saschas Auftrag.

## Verifikationsplan (Abnahme)

1. Werkstatt- und Zentrale-Tests grün, einschließlich Blender-Integrationstest mit echtem Blender (außerhalb des
   Codex-Sandkastens).
2. Diff-Review: nur die genannten Dateien; keine neuen Pakete; Beenden nur über die Prozessgruppe; Schreibzugriffe nur
   in `Arbeitsmaterial\Studio`, `werkstatt\daten\figur` und (Inhaltsname) ComfyUIs Eingangsordner; Quell-GLB unverändert.
3. **M1 – Scheibe 1 an beiden echten Figuren** per `probe.py` (Teilschritte `ansicht` → `pose` → `gelenke` →
   `figur`, `herkunft: comfyui`): Kontrollbilder der Knochen und Tiefenpunkte (Sichtprüfung vorn und seitlich); Gewichts-Messwerte und
   Beugeproben; alle drei Bewegungen im Format Reel, passende Kamera, auf der GPU über `--karte`; alle harten
   Prüfgrößen bestanden, Warnungen benannt; Schritt „pruefen“; jeder Clip zusätzlich in einem unabhängigen Player
   (three.js-Testseite im eingebauten Browser über einen vorübergehenden Server an 127.0.0.1) einzeln ab Zeit null, auch
   die Brücke direkt nach der Kniebeuge; **Karte nachgewiesen** (`nvidia-smi` zeigt `blender.exe` auf dem angemeldeten
   Bus, je ein Lauf auf FE und Suprim); Zeit und Speicherspitze. **Matrix:** Testfigur 2 – ein Lauf mit allen drei Übungen, alle
   harten Prüfgrößen bestanden; Testfigur 1 – ein Lauf Kniebeuge + Schulterkreisen bestanden, dazu ein getrennter
   Brücken-Lauf, der bestehen oder mit einem benannten Kontaktbefund (Hinterkopf/Dutt) scheitern darf.
4. Ablehnungen: ein Gegenstand (vorhandenes Studio-Modell, z. B. Hochbeet) und „Anna“ mit Schürze (Meldung
   verständlich oder, falls sie durchkommt, Befund benennen).
5. **Ehrliche Sichtprüfung** der Videos: Hände, Achseln, Leiste, Knie in der Hocke, Schultern beim Kreisen, Rücken auf
   dem Boden; Fehler mit Bildnummer.
6. **M2/M3 – Scheibe 2 am echten System** (Werkstatt neu gestartet): Auftrag mit allen drei Bewegungen (Reel, passend) →
   Dateien und Begleitdaten vollständig; zweiter Lauf „quadrat“/„breit“; „Nochmal“ und „Wiederholen“; Abbrechen in jeder
   Phase (Ansicht, Pose, Übergabe/Warten auf Platz, Rendern, Prüfen) → kein Blender-Prozess, keine Anmeldung, keine
   sichtbaren Teildateien; ein selbst geöffnetes Blender läuft weiter; Werkstatt **hart beendet** während des Renderns →
   Blender beendet, nach dem Start kein halber Stand; Hauptvideo in anderes Projekt verschieben → GLB und .blend gehen
   mit; Papierkorb; Skill-Aufruf `studio.py figur …`; Lauf neben belegter Karte wartet mit klarem Grund; Zentrale zeigt
   „Figur bewegen (Studio)“ als Verbraucher und zählt nicht doppelt.
7. **Doku**: PLAN.md (Stufe 3y, Messwerte, Befunde, keine neuen Downloads), STUDIO.md („Figur bewegen im Detail“,
   Zeile „Blender ist nicht installiert“ berichtigen), Skill (SKILL.md, `scripts\studio.py`, `references\webseiten.md`),
   AGENTS.md Kurzeintrag.

## Risiken / offene Fragen

- Schulter- und Hüfttiefe aus Rumpfschnitten (Arm/Bein und Rumpf in einer Schleife): Schwerpunkt kann nach vorn/hinten
  verschoben sein → Kontrollbilder; Anteile in `bewegungen.json` nachstellbar.
- Verschmolzene Finger und Leiste bei Pixal3D „leicht“; lineares Skinning ohne Volumenerhalt (Knie, Leiste, Achsel) –
  ehrlich zeigen.
- Schattenfänger mit undurchsichtigem Film ungetestet (Rückfall Komposition).
- Speicherbedarf von Cycles bei 1080 × 1920 mit Textur: in der Abnahme messen.
- SDPose auf gezeichneten Figuren (Comic-Stil): Konfidenz kann niedriger sein → Fehlertext statt Raten.
- Brücke: Lage des Drehpunkts (`drehpunkt_anteil`) und Halsbeugung an Testfigur 2 prüfen; Kopf am Boden verlangt eine
  Halsbeugung etwa in Höhe des Rumpfwinkels.
- Toleranz „Knie zur Fußachse“ an zwei Figuren festlegen (Ausgangshaltung von Testfigur 1: Knie ~5,5 cm enger als die
  Fußgelenke).

## Quellen

- Transkript `Arbeitsmaterial\watch\Technik-und-KI\New Best 3D AI Workflow for Game-Ready Characters [Janlg9BOt1A]`.
- Blender-Handbuch Kommandozeile (`--python-exit-code`, `--factory-startup`), glTF-2.0-Exporter (installierter Code
  `io_scene_gltf2`), Cycles-Geräteauswahl und Schattenfänger.
- Installierter ComfyUI-Knoten `comfy_extras\nodes_sdpose.py` (Ausgabeformat).
- Winter, D. A.: Biomechanics and Motor Control of Human Movement (Segmentmassen).
- Übungen: Oxford University Hospitals „Shoulder exercises“ (Schulterkreisen); Royal Berkshire NHS „Strength and
  conditioning exercise class“ (Brücke); PMC11307177 (Kinematik der Kniebeuge).
- github.com/Comfy-Org/ComfyUI/pull/17636 (UltraTex); huggingface.co/Comfy-Org/sam-3d-body; github.com/VAST-AI-Research/
  SkinTokens; github.com/nv-tlabs/kimodo.
