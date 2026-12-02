# KI-Zentrale – Arbeitsregeln für Agenten

Lokale Apps für Saschas zwei Grafikkarten: seit 14.10.2026 zwei RTX 3090 mit je 24 GiB – „RTX 3090 FE“ = Karte 0
(gpu:0, Steckplatz 02; Monitor 16.–20.10.2026 und seit 01.12.2026) und „RTX 3090 Suprim“ = Karte 1 (gpu:1, Steckplatz 04;
Monitor bis 16.10.2026 und 20.10.–01.12.2026, seither Hauptkarte). Die RTX 3080 (20 GB) ist seit 22.10.2026 Karte 2,
seit 23.10.2026 am M.2-Steckplatz (Bus 87, PCIe 4.0 ×4, 6,6 GB/s; vorher USB4, 3,1 GB/s), und ist **Nebenkarte** (`nebenkarte` in `zentrale\config.json`): Vorrang nur für LightOnOCR und
Whisper, wenn sie ganz darauf passen; für Strata und verteilte Modelle ungeeignet (Strata am M.2 am 23.10.2026 neu gemessen: weiter halb bis ein Drittel so schnell beim Schreiben).
**Seit 04.11.2026 ist die 3080 ausgebaut** (PCIe-Fehler am M.2): Was sie bevorzugt, nimmt eine 3090; ComfyUI-Prozess 3
startet die Zentrale ohne seine Karte nicht mit (PLAN.md, 04.11.2026). Der Eintrag „2“ in `karten` bleibt für den Wiedereinbau. Ollama sieht sie nicht (Benutzervariablen
`CUDA_VISIBLE_DEVICES` = UUIDs der 3090 und `OLLAMA_VULKAN=0`; Rückweg in PLAN.md 22.10.2026) – Programme, die eine Karte
brauchen, setzen `CUDA_VISIBLE_DEVICES` mit `CUDA_DEVICE_ORDER=PCI_BUS_ID` selbst.
Keine Karte ist für bestimmte Modelle reserviert; Zentrale und Studio wählen nach freiem Platz (README.md, „Kartenwahl“).
Bedienung und Aufbau: [README.md](README.md). Entscheidungen, Stufen, Abnahme: [PLAN.md](PLAN.md).
Studio (Bild & Video) im Detail – Arten, LoRAs, Rezepte, Prompt-Regeln, Grenzen, Schnittstelle: [STUDIO.md](STUDIO.md).
Agenten erzeugen Bilder und Videos über den gemeinsamen Skill `bild-video-studio` (`C:\Workstation\Skills\aktiv\bild-video-studio`).
Ebenen-Layouts im Atelier (Thumbnail, Flyer, Social) und Fibo 2.0 – nur nicht-kommerziell – über den Skill `atelier`
(`C:\Workstation\Skills\aktiv\atelier`); nie direkt an die Ports.

- **Modellzentrale** (`zentrale\`, Port 3894): fertig und abgenommen am 23.09.2026. Seit 05.10.2026 mit Eintrag
  „Qwen3.8 Flash-Next · Strata“ (Art `strata`, Port 8095, beide Karten; seit 07.11.2026 Standard Q4 v3.1 (Unsloth Dynamic v3.1)
  mit Engram Q8 128K mit Bildern, RAM-Prüfung 40 GiB, dazu v3.1 + Q8 256K, Q4 alt 128K/256K und IQ3_XXS 128K/256K,
  RAM-Prüfung je 42 GiB bei 256K;
  [SPEC-strata.md](SPEC-strata.md), Abnahme in PLAN.md). Seit 18.10.2026 startet Strata mit `--fit-max-tokens`
  (`fit_max_tokens` im Eintrag): zu große `max_tokens` werden auf den Restplatz gekürzt statt mit 400 abgelehnt (DSH).
  Seit 18.11.2026 laufen alle Strata-Engines (Flash-Next, Edge0, PolyStrata, Strata-DeepSeek) ohne Route Tail Skip
  (`STRATA_ROUTE_TAIL_SKIP=0` im `env` jeder Einstellung, Wunsch Sascha: überall aus; Flash-Next ~4 % langsamer beim
  Schreiben). Neue Strata-Einstellungen bekommen den Eintrag ebenfalls (PLAN.md 18.11.2026).
  Seit 24.11.2026 gibt es dazu die Wahl „Q4 v3.1 + Engram Q8 · Strata 0.2.21 (neu, im Test)“ (`q4-v31-q8-s21`): Strata
  v0.2.21 / Engine 0.1.67 aus der zweiten Installation `C:\LLM\runtimes\Strata-0.2.21` (Daten `…\Strata-0.2.21-data`),
  gleicher Port 8095, MTP; Schreiben 6–9 % schneller, Agenten-Runden etwa doppelt so schnell beim ersten Token. Seit
  25.11.2026 auch mit 256K und Bildern (`q4-v31-q8-s21-256k`, RAM-Prüfung 42 GiB, gleich schnell). Standard
  bleibt die alte Installation. Strata-Varianten dürfen `python`, `server_skript`, `engine`, `vision_exe` und `konfig`
  überschreiben; die Zentrale erkennt die Prozesse aller so genannten Installationen. Das Setup der neuen Fassung nur mit
  `STRATA_SETTINGS_FILE=C:\LLM\runtimes\Strata-0.2.21\settings-test.json` und `--data-dir` aufrufen, sonst sammelt es
  die Modelldateien der alten Installation ein ([SPEC-strata-zweite-installation.md](SPEC-strata-zweite-installation.md),
  PLAN.md 24.11.2026). **Seit 26.11.2026 steht dieser Ordner auf v0.2.22 mit Engine 0.1.69** (Name bleibt, Rückweg
  `setup.py --rollback-engine`); die s21-Wahlen sind damit noch nicht gestartet (PLAN.md 26.11.2026). Komponenten der
  Testinstallation (etwa `strata-inkling`) liegen in `Strata-0.2.21-data\components`: Setup-Aufrufe zusätzlich mit
  `STRATA_COMPONENTS_DIR=C:\LLM\runtimes\Strata-0.2.21-data\components`.
- **Inkling 2 Mini · SQ-20 · Strata** (26.11.2026, Auftrag Sascha): Eintrag `inkling-2-mini` (Art `polystrata`, Port
  8114, eine RTX 3090 nach Kartenwahl, 128K, Bilder auf dem Prozessor), Strata-Testinstallation mit eigener Engine
  `strata-inkling` 0.1.69, Modell `C:\LLM\models\Inkling-2-Mini` (SHA-256 geprüft). Varianten ohne DSpark (Standard,
  84–86 Token/s Text, 83 Code) und mit DSpark (Code 100, Text 73); Einlesen 2.070–2.430 Token/s, Bedarf 22.500 MiB.
  DSH-Vergleich 26.11.: Tarif 7/7 in 69 s, Recherche 4/4 (DaisyRose ebenfalls 7/7 und 4/4, aber 2–3-mal
  langsamer). Sprachtest Physio-Experte 26.11.: schnell, aber ohne Kalkulation, D4 nicht geliefert, Sinnfehler –
  dafür nicht geeignet (DaisyRose liefert, rechnet aber falsch und ist 4-mal langsamer). PLAN.md 26.11.2026.
- **Werkstatt** (`werkstatt\`, Port 3895): fertig und abgenommen am 23.09.2026 – Transkription,
  Zusammenfassung, Studio (Bilder, Videos, Bibliothek), Messungen. Claude ist angemeldet, DeepSeek direkt
  angebunden (Schlüssel wird aus DSH Desktop gelesen), OpenRouter nur für kostenlose Modelle. Ornith hat
  `num_batch 256` jetzt auch im Ollama-Modelfile (Hermes nutzt Ornith).
- **Studio** (Stufe 3a Bilder + 3b Videos, abgenommen 23.09.2026; 3d Stellen verbessern, abgenommen 24.09.2026):
  Qwen-Image und MiniMax-H3 über ComfyUI, Ablage in `C:\Workstation\Arbeitsmaterial\Studio\<Projekt>\` mit
  `<datei>.json` daneben, Bibliothek im Reiter Bild & Video. „Verbessern“ rechnet nur einen Ausschnitt um eine
  markierte Stelle neu (Qwen 2.1, nur Kernknoten) und setzt ihn weich ins Original; Flux2 Klein war nicht nötig.
  3e (24.09.2026): Größe beim Bearbeiten (`groesse_von`, Charakterblatt), Bilder bis 4 MP. Der Studio-Shift 3,1 bleibt
  (gleichwertig zum offiziellen Zeitplan); ohne neue Angabe bleibt „Nochmal“ alter Bilder Byte für Byte gleich.
  Stufe „Turbo“ (6 Schritte, `turbo: true`) mit der Viggle-Turbo-LoRA v0.2.1, die am 24.09.2026 auf Auftrag in
  `ComfyUI\models\loras` geladen wurde (SHA-256 geprüft). Nur Kernknoten mit `ManualSigmas`.
  3f (24.09.2026): Freistellen (Qwens Maske auf den Originalpixeln, 1 px Randabzug, Durchsichtiges weiß),
  Hochskalieren beim Bearbeiten (`aufloesung` 1440/2048, ohne Angabe 1024 wie bisher) und Rezepte als Vorschläge.
  „Muster aus Bild 2“ scheiterte (nur das Muster kam heraus) und ist nicht drin; Hex-Farben nur mit Farbnamen.
  3g (24.09.2026): „Details auffrischen“ (`details: true`, nur Bearbeiten) mit Elusarcas Detail-LoRA, die Sascha
  bereitgestellt hat (in `ComfyUI\models\loras`); Rezept „Foto auffrischen“. Die CharSheet-LoRA wurde geprüft und nicht
  übernommen (kopflose Figur, kein Qualitätsgewinn); sie liegt wieder in Saschas „Downloads“.
  3i (24.09.2026): Vorschläge „Figur in neue Szene“ (Porträt als Vorlage, dieselbe Person über mehrere Bilder) und
  „Logo aufbringen“ (Logo-Datei als Vorlage 2, Schriftzug nicht ausschreiben). Befunde und Grenzen in STUDIO.md.
  3j (25.09.2026): Vorschläge „Moodboard hoch/breit/quadratisch“ (englischer Rastertext, abgenommen mit festen Nummern;
  setzen Format und Turbo; Warnung bei unpassendem Format). Styleguide-Boards mit exakter Schrift und Hex-Farben baut
  der Skill `moodboard` hybrid (`scripts\board.py`, HTML + Edge headless).
  3k (26.09.2026): Häkchen „Durchsichtiger Hintergrund“ bei neuen Bildern (`durchsichtig: true`, Rahmen-Prompt plus
  Aufräumen), Formate Banner 3:1 und Panorama 4:1 (bis 4096 px je Seite), „schneller rechnen“ mit INT8-Aufmerksamkeit
  (`schnell: true`, nur neue Bildaufträge; alte Bilder bleiben bei „Nochmal“ gleich). Stil-Vorlage, schnelles
  Hochskalieren und Sampler `seeds_2` geprüft und verworfen.
  3l (27.09.2026): Modelle auf Saschas Auftrag von Comfy-Org geladen (SHA-256 geprüft). Neue Bildaufträge rechnen mit
  den INT8-Fassungen (`int8: true`, etwa doppelt so schnell, gleichwertig; alte Bilder bleiben BF16). Freistellen ohne
  Beschreibung mit BiRefNet (`verfahren: 'schnell'`, ~1 s), „Stelle per Wort“ beim Verbessern (SAM3.1, `stelle`),
  Art „Pose“ (SDPose-Skelett, mit `personen: true` alle Personen über SAM3-Rahmen) mit Vorschlag „Pose übernehmen“,
  Häkchen „Wunsch ausformulieren“ (Qwens
  Prompt-Enhancer, fest auf gpu:0; läuft in ComfyUI als Teil des Bildauftrags, mit Anmeldung und `/api/platz` wie
  jedes Bild – kein Sprachmodell der Zentrale). Depth Anything 3 und Lucida geprüft, nicht genutzt (im Papierkorb).
  Aufgeräumt 27.09.2026: Testdateien in „Werkstatt-Abnahme“ im Papierkorb; behalten sind Ausgangsbilder, abgenommene
  Moodboards und Testvideos (PLAN.md, „Offen“).
  3m (27.09.2026): Art „Weiterführen“ (`video_weiter`, `modus` verlaengern/davor/verbinden/schleife) aus Kernknoten:
  vorn hält `MiniMaxH3AddGuide` die letzten 39 Bilder samt Ton des Clips davor, hinten führt ein einzelnes Endbild in
  den Clip danach; `ConcatenateVideo` setzt zusammen (unveränderte Clips bitgleich, Ton exakt an den Bildgrenzen).
  Clips nur aus der Bibliothek, mit Prüfsumme; `mp4_info` prüft sie. Dazu gilt für alle Aufträge: keine Antwort von
  ComfyUI ist kein Stillstand – gewartet wird, bis der Prozess (Handle) bestätigt beendet ist; Abbrechen ohne Frist.
  Anlass: Video „Mini Video Editor Timeline Node for H3“ (ChanonDevs); Plan mit Astra geprüft (PLAN.md, Stufe 3m).
  3n (05.10.2026): „Vorbild für die Stelle“ beim Verbessern – ein Porträt, Logo oder Produktfoto als „Bild 2“ (Rolle
  `vorbild`, höchstens 1, auf 1 MP verkleinert); dann ist der Ausschnitt doppelt statt dreifach so groß wie die
  Markierung (Logo-Schriftzug und Gegenstände sonst unsauber). Ohne Vorbild bleibt Verbessern unverändert.
  3o (05.10.2026): Häkchen „Realistische Personen“ für Videos (`realismus: true`, Realism-LoRA von fal, auf Auftrag
  geladen, SHA-256 geprüft): natürlichere Haut bei Personen; nicht für Räume ohne Personen (dort schlechter).
  Head-Swap-LoRA BFS v1.1 am 05.10.2026 verglichen und nicht übernommen (Gesichter nicht ähnlicher); bei mehreren
  Personen „Kopf nach Vorbild“ statt „Kopf tauschen“.
  3p (05.10.2026): Art „Szenenfolge“ – gemeinsamer Teil + bis 8 Szenen, Szene 1 eigener Clip, jede weitere verlängert
  die freigegebene Szene davor (mit Satz „ohne Schnitt“ gegen harte Sprünge), nach jeder Szene „Passt“/„Nochmal“.
  Referenzbilder beim Weiterführen geprüft: kein Gewinn, nicht eingebaut.
  3q/3r (09.10.2026, Auftrag „alles Festgehaltene einbauen“): Format 4:3; „Realistische Personen“ je Szene; „Ausformuliert
  übernehmen“; Zeitschätzung lernt nach; „Person tauschen“ (Character-Swap-LoRA, mit Turbo); 8-Schritt-LoRA (PDD, Kijai)
  für neue Referenz-Videos mit 8 Schritten, nicht beim Tauschen; Zeitlupe (RIFE) und Video freistellen (SAM3 + BiRefNet,
  WebM mit Alpha). FLUX.2 Klein 4B geladen und verglichen: Gesichter bleiben, Gewinn aber nur klein – nicht eingebaut.
  16-Bilder/s-Trick passt nicht zu H3 (fester 24-fps-Ton). Befunde in PLAN.md, Stufe 3r.
  3s (11.10.2026): Stufe „Turbo“ (Bilder) rechnet neue Aufträge mit dem offiziellen Qwen-Image 2.1 Turbo (`turbo_modell`);
  „Schnell“ (4 Schritte) bei Video aus Text/Bild mit DMAD full critic (`dmad`, lcm, Verschiebung 12/2). Testläufe direkt an
  ComfyUI nur mit Platz-Tor (keine Transkription/kein LLM auf den Karten, Zusatzbedarf anmelden). PLAN.md, Stufe 3s.
  3t (11.10.2026, Auftrag „überrasch mich“): Art „3D-Modell“ (`modell3d`) mit **Pixal3D** (TencentARC, MIT; Comfy-Org-Dateien
  auf Auftrag geladen, SHA-256 geprüft; Kernknoten unseres ComfyUI 0.37.0) aus einem **Drehblatt** (vier Ansichten, Vorschlag
  „Drehblatt (Figur/Gegenstand)“ beim Bearbeiten, Panorama 4:1), aus Einzelansichten oder aus einem Bild (Einzelbild-Modell +
  MoGe). Ergebnis `Modell_…glb` neben einem Drehteller-Vorschauvideo `Modell_…mp4` (gleicher Stamm; Verschieben/Papierkorb
  nehmen die GLB mit). Detailstufen „fein“ (Comfy-Org-Vorlage) und „leicht“ (fürs Web). Skill: `drehblatt`, `modell3d`.
  STUDIO.md „3D-Modell im Detail“, PLAN.md Stufe 3t.
  3u (17.10.2026, Auftrag „go für das was Sinn macht“): neue MiniMax-Videos (Text, Bild, Referenz, Weiterführen,
  Szenenfolge) rechnen mit der schnelleren Aufmerksamkeit (`schnell: true`, Kernknoten `ModelAttentionBackend`, Knoten 29;
  `studio.video.schnelle_aufmerksamkeit`): ein Viertel bis ein Drittel kürzer, gleichwertig (zwei Nummern, Whisper-Abgleich);
  alte Videos bleiben bei „Nochmal“ gleich. Veda/SageAttention-Paket nicht eingebaut. PLAN.md, Stufe 3u.
  3v (05.11.2026, Anlass Video Ok Todd AI): neue Videos mit der INT8-Fassung der H3-Video-VAE (Auftragsfeld
  `vae_dekoder`, Kennung `int8_v1` mit Datei + SHA-256; Dekodieren 36–40 % kürzer, gleichwertig); solche Videos dürfen
  ganz auf die Monitorkarte (19.456 MiB). Alte Videos bleiben bei „Nochmal“ gleich. Sol-VAE/ComfyUI 0.44 nicht
  eingebaut ([SPEC-comfyui-044.md](SPEC-comfyui-044.md), Phase B). PLAN.md, Stufe 3v.
  3w (05.11.2026, nach Test A): Knopf „Hochrechnen 1080p“ (`video_hochrechnen`, Open-H3-Regenerate-2K, LoRA umgerechnet
  mit `werkstatt\regenerate_lora.py`): Studio-Video bis 5 s in 1920 × 1088, Originalton, ~6 min auf Prozess 1 (Modell nie
  auf der Monitorkarte); nicht ganz originalgetreu (Gesichter jünger). [SPEC-video-hochrechnen.md](SPEC-video-hochrechnen.md),
  PLAN.md „Video hochrechnen“.
- **Zwei Studio-Aufträge gleichzeitig** (Stufe 8, 16.10.2026): zwei ComfyUI-Prozesse (8188 beide Karten, 8189 nur Suprim),
  je ein Arbeiter im Studio; Dateien aus Prozess 2 mit `-2`; Anmeldung je Prozess (`bild-video`, `bild-video-2`).
  MiniMax-H3 passt auf eine 3090 (gemessen, nicht langsamer): Videos rechnet Prozess 2 auf der Suprim, Bilder daneben
  Prozess 1 auf der FE (Video + Bild gleichzeitig; nie ein Video allein auf der Monitorkarte – außer mit der INT8-VAE seit 05.11.2026, Stufe 3v).
  Seit 24.11.2026 weicht ein Video auf den freien Prozess aus, bei dem es jetzt passt (etwa die FE, wenn Windows-Programme
  die Suprim über 4.352 MiB füllen), und ein schon genommenes geht dafür zurück in die Schlange (PLAN.md 24.11.2026).
  Seit 22.10.2026 **Prozess 3** (8190, nur RTX 3080, `bild-video-3`, Dateien `-3`, `comfy_weitere` in `zentrale\config.json`):
  nur Bilder und Hilfsabläufe, die auf die 3080 passen, keine Videos; Bilder gehen zuerst an ihn (3090 bleiben frei, auch
  neben Strata). Passt ein Auftrag gerade nirgends, wartet er in der Schlange auf einen rechnenden Prozess (PLAN.md 22.10.2026).
  Fehlt die 3080 (seit 04.11.2026 ausgebaut), bleibt Prozess 3 aus; Bilder rechnen Prozess 1 und 2.
  Werkstatt-Design seit 16.10.2026 „Bernstein-Kommandozentrale“ (Saschas Wahl; Farben vorher mit ihm abstimmen). PLAN.md, Stufe 8.
- **Eigene Edit-LoRAs** (Stufe 5, 12.10.2026, Auftrag Sascha nach dem Video „QWEN IMAGE 2.1 EDIT LORA TRAINING“):
  AI Toolkit (Ostris, MIT) auf Auftrag in `C:\LLM\runtimes\ai-toolkit` (eigenes venv), Training damals auf der RTX 3080, künftig auf einer freien 3090, nur über
  das Platz-Tor. Erstes LoRA „Garten-OS-Stil“ v1 (20 Paare) geprüft und **nicht übernommen**: Die Anweisung allein trifft
  den Stil schon. Stattdessen Vorschlag „Als Garten-Illustration“ (Skill `garten`). Lehre und nächste Ideen: PLAN.md, Stufe 5.
- **Texterkennung** (Stufe 4, 11.10.2026): Zentrale-Eintrag „LightOnOCR-3 · Texterkennung“ (Art `llamacpp`,
  `llama-server` b10754, Port 8096, seit 22.10.2026 bevorzugt die RTX 3080 (Nebenkarte), sonst die engste RTX 3090 mit
  genug freiem Speicher, ~4,4 GiB; auf einer 3090 muss es für Strata weichen). Werkstatt-Reiter „Texterkennung“
  („PDF/Scan lesen“): Seitenbilder über `werkstatt\pdf_seiten.py` im PDF-venv (PyMuPDF, externer Aufruf), Anfragen nur,
  wenn die Zentrale LightOnOCR gestartet hat, nach `/api/platz` (seit 16.10.2026 auch neben Bildern und Whisper); Ablage
  `Arbeitsmaterial\Texterkennung\<Name>\` (Markdown je Seite, `Volltext.md`, `lauf.json`). Echt aussehende Fehlwörter
  möglich → Stichproben. Agenten lesen über den gemeinsamen Skill `texterkennung` (`scripts\ocr.py lesen`).
  Schnittstelle in README.md, Befunde in PLAN.md, Stufe 4.
- **Ornith über PolyStrata** (18.10.2026, Auftrag Sascha): Zentrale-Eintrag „Ornith 1.5 · PolyStrata“ (Art
  `polystrata`, Port 8097, eine RTX 3090 nach Kartenwahl, `--gpu`), PolyStrata v0.1.45-poly.1 in
  `C:\LLM\runtimes\PolyStrata` (Handaufbau ohne Setup, Engine-Zip SHA-256 geprüft, nutzt Strata's venv nur lesend),
  Ornith Q4_K_M als unveränderte Ollama-Datei, 128K, Bilder. Ollama-Ornith bleibt daneben. Messung und Vergleich mit
  llama.cpp: `Projekte\Lokale-Wissensextraktion\auswertungen\2026-10-18-polystrata.md`. Seit 19.10.2026 mit
  `--fit-max-tokens` wie Strata.
- **Ornith Q6 auf beiden Karten** (19.10.2026, Auftrag Sascha): Eintrag „Ornith 1.5 · Q6“ (`ornith-q6`, Ollama-Fassung
  `ornith-q6-256k:latest` mit num_ctx 262144 und num_batch 256 im Modelfile, Bedarf 33.500 MiB, 31,2 GiB gemessen,
  121 Token/s). DSH Desktop kennt Ornith Q6 (Ollama) und Ornith Q4 (PolyStrata) als Anbieter. Für Agentenarbeit
  (Webseiten bauen) Flash-Next statt Ornith nehmen – Ornith scheiterte über DSH an den Werkzeugen. PLAN.md, 19.10.2026.
- **Qwen3.8 27B IQ3_S auf der RTX 3080** (29.10.2026, Auftrag Sascha): Zentrale-Eintrag `qwen27-iq3s` (Art `llamacpp`,
  Port 8103, llama-server b11838, ISTA GSQ-RCO IQ3_S + Bildteil, 128K, q8-Cache, RTX 3080 vor RTX 3090, Bedarf noch
  geschätzt 17.500 MiB), in DSH Desktop als Anbieter „Qwen 27B – RTX 3080 lokal“. Gedacht neben Strata auf beiden 3090.
  Noch nicht gestartet und nicht gemessen; PLAN.md, 29.10.2026.
- **Zwei NInfer** (29.10.2026, Auftrag Sascha): `ninfer` fest auf der FE (128K, Port 8080) und `ninfer-2` fest auf der
  Suprim (96K, Port 8081), Feld `feste_karte`; in DSH „NInfer 1 – FE“ und „NInfer 2 – Suprim“. PLAN.md, 29.10.2026.
- **Qwen 27B Unsloth Q4 auf der FE** (30.10.2026, Auftrag Sascha, gebaut von Codex Terra): Eintrag `qwen27-unsloth`
  (Art `llamacpp`, Port 8106, UD-Q4_K_XL mit MTP, 128K, Bildteil im Arbeitsspeicher, Denkstufe low/high, `feste_karte` 0,
  Bedarf 23.000 MiB), in DSH „Qwen 27B Q4 – FE (128K)“. Gegen NInfer gemessen: Einlesen 45–50 % schneller, Schreiben
  gleich; für Wissensarbeit auf einer 3090 vorgesehen. PLAN.md, 30.10.2026.
- **Qwen3.5 4B 3D-Coder** (01.11.2026, Auftrag Sascha): Eintrag `qwen35-3d-coder` (Art `llamacpp`, Port 8107, CCORE-Finetune
  Q8_0 + Bildteil, 128K, Sampling der Modellkarte, kein MTP, RTX 3080 vor RTX 3090, Bedarf 9.000 MiB). Schreibt
  Three.js-Szenen als eine HTML-Datei; neigt zu Denkschleifen. Test und Vergleich mit dem 27B: PLAN.md, 01.11.2026.
- **Qwen3.5 4B GLB-3D-Coder** (07.11.2026, Auftrag Sascha): Eintrag `qwen35-glb-coder` (Art `llamacpp`, Port 8108, eigenes
  CCORE-Finetune vom 05.11. für Low-Poly-Spiel-Assets, Q8_0 + Bildteil des 3D-Coders, 128K, Sampling 0,8/0,95/40/Min-P 0,
  RTX 3080 vor RTX 3090, Bedarf 9.000 MiB, gemessen ~8.340). Three.js-Seite mit „Export GLB“: Einzel-Assets in 2,5–3 min
  meist lauffähig, Szenen mit vielen Teilen nicht. Systemprompt der Modellkarte, englische Prompts. PLAN.md, 07.11.2026.
- **Edge0 145B** (14.11.2026, Auftrag Sascha nach Video): Eintrag `edge0-145b` (Art `polystrata`, Port 8109, eine RTX 3090
  nach Kartenwahl, Q3_K, 128K, ohne Bilder), Flash-Next-Umbau mit eigener Engine edge0-strata aus dem Windows-Paket
  (`C:\LLM\runtimes\Edge0`). Standard „RAM sparen“ (`--resident-experts`, Sascha 14.11.2026): ~36–40 GiB RAM, 42–44 Token/s
  Text, 1.210 Token/s Einlesen; Variante „schnell“: ~46 GiB RAM, 45–48 Token/s, 1.470 Token/s. Beide Karten gehen mit
  Engine 0.1.55 nicht (Edge0#205, Hilfscache NaN). Bildteil von Flash-Next passt (Breite 2560, Test richtig), ist aber
  noch nicht eingebaut. [SPEC-edge0.md](SPEC-edge0.md), PLAN.md 14.11.2026.
- **Apex-35B** (18.11.2026, Auftrag Sascha nach Video): Eintrag `apex-35b` (Art `llamacpp`, Port 8110, Q4_K_M,
  Agenten-Finetune von Qwen3.6-35B-A3B, ohne Bilder). Varianten 256K (Standard, 23.800 MiB, nur auf einer Karte ohne
  Monitor), 128K (22.500) und 128K fest auf der Suprim (`128k-suprim`, `-ub 256`, 21.800, geprüft mit 124K). Schreibt 170 Token/s bei kurzem und 48 bei 240K Kontext. In DSH Desktop Anbieter
  „Apex-35B – lokal“ mit Modell 256K und 128K (passend zur gestarteten Variante wählen); Zusammenfasser in der Werkstatt.
  Großer DSH-Vergleich gegen Qwen 27B/Flash-Next nicht gewünscht (Sascha testet selbst). PLAN.md 18.11.2026.
- **DaisyRose-27B** (19.11.2026, Auftrag Sascha nach Video): Eintrag `daisyrose-27b` (Art `llamacpp`, Port 8111,
  RL-Finetune von Qwen3.8 27B, Xylolabs Q4_K_M + Bildteil Q8, SHA-256 geprüft, MTP, 128K, `feste_karte` 0,
  Denkstufen medium (Standard)/low/xhigh, Bedarf 23.000 MiB, gemessen 22.289). Läuft mit eigenem llama-server b12549 (`C:\LLM\runtimes\llama-b12549-cuda`;
  b11838 kennt die zusammengelegten Tensoren nicht), schreibt 72–73 Token/s (57 bei 60K). In DSH Desktop Anbieter
  „DaisyRose 27B – FE (128K)“. Seit 19.11.2026 läuft auch `qwen27-unsloth` auf b12549 (8–20 % schneller beim
  Schreiben); die übrigen llama.cpp-Einträge bleiben auf ihren Servern. PLAN.md 19.11.2026.
- **Qwen Concept 27B** (01.12.2026, Auftrag Sascha): Testeintrag `qwen-concept-27b` (llama-server b12549, Port 8115,
  Q4_K_M mit MTP, Bildteil des normalen Qwen 27B, 128K, `feste_karte` 1 = Suprim, Denkstufen nur xhigh/medium/low).
  Denkt weniger und lief nicht aus dem Ruder, wo die Basis abbrach (erste Runde). Dazu Eintrag `flyx-concept-27b`
  (dieselbe Datei mit FLYX v0.2.3 aus `C:\LLM\runtimes\FLYX`, `art` `llamacpp` mit `"starter": "flyx"`, Port 8116,
  Suprim, Kontext 64K/128K/256K): schreibt 1,2–1,6-mal so schnell, liest ~0,7-mal so schnell ein wie llama.cpp.
  **Seit 01.12.2026 hängt der Monitor an der FE, Hauptkarte ist die Suprim** (Sascha): feste Einträge (NInfer 1,
  Qwen 27B Unsloth, DaisyRose, Concept, FLYX) auf Karte 1; NInfer 2 (96K) und Apex „128K · fest auf der FE“ auf der FE.
  Strata-Reserven seit 01.12.2026 `--vram-reserve-mib 1800` (FE) / `--vram-reserve-later-mib 1000` (Suprim) in allen
  Einstellungen beider Installationen, Bedarf 22.700 FE + 23.200 Suprim, geprüft ohne Auslagerung. PLAN.md 01.12.2026,
  [SPEC-flyx.md](SPEC-flyx.md).
- **Ausgeblendete Einträge** (01.12.2026, Sascha nutzt nur Flash-Next und Concept FLYX): `"ausgeblendet": true` in
  `zentrale/config.json` legt einen Eintrag in den zugeklappten Abschnitt „Weitere Modelle“ der Zentrale und aus der
  Modellwahl der Werkstatt (außer er ist geladen). Die Modelle von 27B/35B/4B-Einträgen, Inkling und Edge0 liegen in
  `D:\LLM-lokal\Testmodelle\<Ordner>`: Reaktivieren nur auf Saschas Wunsch, Ordner nach `C:\LLM\models` zurückkopieren
  (SHA prüfen), `ausgeblendet` entfernen, DSH-Anbieter aus `zentrale\dsh-anbieter-ausgeblendet.yml` zurückholen.
  [SPEC-modelle-ausblenden.md](SPEC-modelle-ausblenden.md), PLAN.md 01.12.2026.
- **Zwei RTX 3090, freie Kartenwahl** (Stufe 6, 14.10.2026, Auftrag Sascha): NInfer, LightOnOCR und ComfyUI nehmen die
  engste passende Karte (Monitorkarte nur bis 2 GiB Rest), Ornith verteilt Ollama (Gesamtbedarf), Strata braucht beide.
  Das Studio wählt je Auftrag: Bild ganz auf einer Karte, sonst geteilt; Videos seit Stufe 8 ganz auf einer Karte,
  nie auf der Monitorkarte (sonst geteilt, Videomodell nicht auf der Monitorkarte). Strata-Code v0.2.1.3 mit Engine 0.1.45.3 (Update 20.10.2026, vorher 0.1.45; Engine 0.1.46 gemessen und
  langsamer beim Einlesen, liegt in `engine\.previous`; Engine von Hand aus dem Release-Paket, `UPDATE.bat` bringt bei
  dieser Quellcode-Installation keine neue Engine mehr – PLAN.md, „Strata 0.2.0-beta, dann v0.2.1.3“) mit Reserve für die
  Monitorkarte (seit 01.12.2026 Monitor an der FE: `--vram-reserve-mib 1800` FE, `--vram-reserve-later-mib 1000`
  Suprim; 20.10.–01.12. Monitor an der Suprim: 700 / 1800): 115–117 Token/s Text, 159–179 Code, Prompt 3.895 Token/s; ohne
  die Reserve lagert Windows aus (16–19 Token/s). Ornith Q4 läuft jetzt
  Kontext wählbar (Varianten): Ornith Q4 256K oder 32K, Strata 128K mit Bildern, 256K oder Q4 mit Bildern (UD-IQ4_XS, genauer, seit 16.10.2026; braucht feste
  Auslagerungsdatei 64 GB); Q5 fest 128K. PLAN.md, Stufe 6.
- **Reiter „Chat“** (21.10.2026, Auftrag Sascha): die Strata-Oberfläche (`C:\LLM\runtimes\Strata\apps\host`, gebaut mit
  Node 24 portabel) als Dienst auf 127.0.0.1:8791, gestartet/beendet von der Zentrale (`zentrale\chat_app.py`, Eintrag
  `chat_app`), abgesichert (`STRATA_NO_ACQUIRE`, keine mitgelieferte Engine); Tunnel/Freigabe nicht benutzen.
  Modelle der Zentrale sind darin als Verbindungen eingetragen. README.md „Reiter Chat“, PLAN.md 21.10.2026.
  Reiter **„Monitor“** (21.10.2026) bettet Stratas eigene Monitor-Seite ein (8095 bzw. PolyStrata 8097, nur wenn laufend).
- **Fibo 2.0 und Atelier** (22.10.2026, Auftrag Sascha): Zentrale-Eintrag `fibo2` (neue Art `python_dienst`: Erkennung
  über Skript + `--port`, uv-Starter mit Kindprozess, Prozessbaum beim Stoppen, Platzreserve auf der von `/health`
  gemeldeten Karte), Dienst `fibo\dienst.py` (Port 8098, Umgebung `C:\LLM\runtimes\Fibo2\.venv`, nur `X-Atelier: 1`),
  App `atelier\` (Port 3896, Fabric.js 6.4.3 lokal in `atelier\web\vendor`, nie ändern). Fibo ist **CC BY-NC 4.0, nur
  nicht-kommerziell**; an DeepSeek geht nur der Text-Prompt von „Bild erzeugen“, nie Bilder. Bau: DeepSeek V4.1 Flash in
  Scheiben, Abnahme Claude. Spec und Messwerte: [SPEC-atelier.md](SPEC-atelier.md), README „Atelier bedienen“.
- **2Wild ist stillgelegt** (Stufe 3c, 24.09.2026): wird nicht mehr gestartet oder eingebettet.
- **Lizenz** (entschieden 24.09.2026, Einschätzung Sascha): Die Bilder aus Qwen-Image 2.1 und der Turbo-LoRA dürfen privat
  und gewerblich genutzt werden (z. B. YouTube); eine Lizenz braucht es erst bei Weitergabe des Systems (z. B. mit einem
  PC ausgeliefert). Thema abgeschlossen, nicht erneut ansprechen. **MiniMax-H3 (Videos):** Befund 06.10.2026: Die MiniMax H3 Community License (Videomodell, ebenso die H3-LoRAs) nimmt die EU, Großbritannien, Südkorea und die USA vom Lizenzgebiet aus; Nutzung des Modells und seiner Ergebnisse dort ist nach dem Wortlaut nicht erlaubt, MiniMax bietet dafür eine eigene Lizenz an. Sascha hat
  den Befund am 06.10.2026 zur Kenntnis genommen; das Studio rechnet Videos weiter (seine Einschätzung). Nicht erneut
  ansprechen, außer es kommt Neues dazu. Stand, Befunde und Abnahme in [PLAN.md](PLAN.md), Abschnitt Stufe 3 und „Offen“.
- **Studio-Cloud über kie.ai** (01.12.2026, S3a/S3b/S4, [SPEC-studio-cloud.md](SPEC-studio-cloud.md)): ausdrückliche Wahl je
  Auftrag im Studio und über `studio.py cloud-angebot` / `cloud-bestellen` / `cloud-stand` (`werkstatt\cloud.py`, eigener
  Bestand `werkstatt\daten\studio_cloud.sqlite` mit Schätzgrenzen je Auftrag/Monat, kein GPU-Bedarf, kein laufendes ComfyUI
  nötig, niemals automatischer Rückfall von lokal auf Cloud). Geprüfte Profile in `werkstatt\studio_cloud_modelle.json`
  (`nano-banana-pro`, `gpt-image-2-6`, `nano-banana-2-1`, `seedream-5-5`, `kling-4-0`, `seedance-2-5`); Vorlagen nur PNG aus
  der Studio-Bibliothek, im Arbeitsspeicher blockweise bereinigt; Cloud-Videos prüfen Maße, Dauer, Bildrate und Ton und bieten
  lokale Folgeaktionen nur bei passender Datei an. Bezahlte Bestellungen immer erst nach Saschas ausdrücklichem Ja zum konkreten Angebot.

## Feste Grenzen

- Alles nur an `127.0.0.1`. Keine Firewall-, Autostart- oder Systemänderungen.
- Nur die in `zentrale\config.json` bestätigten Einträge verwalten. Keine Laufwerks- oder Modellsuche.
  `D:\LLM-lokal` bleibt tabu.
- Prozesse nur nach eindeutiger Prüfung beenden (Programmpfad, Port, Kommandozeile). Nie pauschal
  `python.exe`, `node.exe` oder `ollama.exe` beenden. watch-Läufe der Werkstatt nur über ihre
  eigene Prozessgruppe beenden.
- Ollama-Modelle über die Ollama-Schnittstelle entladen. Den Ollama-Dienst nicht beenden.
- Anzeigen immer aus dem echten Zustand ableiten, nie aus gemerkten Klicks.
- Die Werkstatt steuert die Zentrale nicht: Sie fragt über `/api/platz` und meldet an.
  Freigeben und Entladen bleiben in der Zentrale, mit Bestätigung.
- `watch.py` ist ein gemeinsamer Skill (Codex, Hermes, Claude) und bleibt unverändert.
  Die Werkstatt liest den Fortschritt aus seinen Dateien.
- 2Wild Studio ist ein fremdes GitHub-Projekt mit lokalen Änderungen und seit Stufe 3c stillgelegt.
  Nicht umbauen, nicht wieder starten oder einbetten, keine Dateien darin anlegen.
- Logs ohne Prompts, Transkriptinhalte, API-Schlüssel oder persönliche Daten.
- Anweisungen für Zusammenfassungen leben nur in der Promptsammlung (Abschnitt „Werkstatt: …“).
  Die Werkstatt ändert ausschließlich diesen Abschnitt; keine zweite Promptablage für Wissensprompts anlegen.
  Coding-/Kreativprompts und alle Testbelege liegen unter `Arbeitsmaterial\Prompts` (Reiter Prompts);
  Wissensprompts bleiben in der Sammlung, die Werkstatt schreibt dort weiterhin nur im Werkstatt-Abschnitt.
- Lokale Sprachmodelle nur nutzen, wenn die Zentrale sie geladen hat; nie selbst laden oder entladen,
  Ollama-Anfragen mit `keep_alive: -1` und den `ollama_optionen` des Eintrags (Ornith: `num_batch 256`,
  sonst lädt Ollama neu und der bekannte CUDA-Absturz kommt zurück), dazu `num_ctx` = Kontext, mit dem das Modell
  laut `/api/ps` geladen ist (Kontextwahl der Zentrale; sonst lädt Ollama mit anderem Kontext neu). Seit 16.10.2026 (Sascha: „Sperre raus“)
  keine gemeinsame GPU-Sperre: Whisper, Studio, Texterkennung, lokale Zusammenfassung und Messlauf rechnen nebeneinander,
  auch auf derselben Karte, wenn der Speicher reicht. Schutz ist allein die Anmeldung bei der Zentrale (`/api/platz`).
- Von 2Wild wird nur `data\jobs.json` gelesen (Prompts alter Dateien, Messungen), nie verändert. GPU-Lab ist stillgelegt.
- Studio: ComfyUI schreibt nur nach `Arbeitsmaterial\Studio` (Startoption der Zentrale). Keine Kopien von
  Bildern anlegen; Vorlagen aus der Bibliothek per `<pfad> [output]`. Begleitdateien (`.json`) bestehender
  Dateien nie überschreiben. Löschen nur in den Papierkorb und nur auf Wunsch. Bild- und Videoaufträge melden
  ihren Speicher vorher an (`/api/platz`, `schluessel` „bild-video“, auch ohne Zusatzbedarf) und halten die Anmeldung bis zum
  Ende; beim Abbrechen
  warten, bis ComfyUI wirklich steht.
- Verbessern: Das Original nie verändern; das Ergebnis ist eine neue Datei. Markierungen gehen als
  `werkstatt_maske_<Prüfsumme>.png` in ComfyUIs Eingangsordner. Bilder von außerhalb des Studios nur zeigen,
  wenn Sascha sie gewählt hat oder ein Studio-Bild bzw. Auftrag auf sie verweist (`vorlage_datei`).
- Keine Anmeldungen, Schlüssel oder Guthaben für Cloud-Anbieter anlegen – das macht Sascha.

## Arbeiten am Code

- **Git** (seit 18.10.2026, Wunsch Sascha): der Ordner ist ein Repository, verbunden mit dem privaten
  `github.com/Awardin/KI-Zentrale` (Zweig `main`). Nicht im Repository (`.gitignore`): `werkstatt\daten` (Aufträge mit
  Prompts), `logs`, Python-Zwischendateien, `.claude`. Keine Schlüssel oder persönlichen Daten einchecken; Commits und
  Pushes nur auf Saschas Auftrag.
- Oberflächentexte auf Deutsch, aus Sicht der Nutzerin bzw. des Nutzers. Zustände nicht aus Technikbegriffen ableiten.
- Tests im Ordner `KI-Zentrale`: `python -m unittest discover -s zentrale\tests` und
  `python -m unittest discover -s werkstatt\tests`
  (Python: `%APPDATA%\uv\python\cpython-3.12.14-windows-x86_64-none\python.exe`).
- Einen Dienst neu starten: Prozess auf Port 3894 (Zentrale) bzw. 3895 (Werkstatt) beenden, aber nur
  wenn seine Kommandozeile `KI-Zentrale\zentrale\server.py` bzw. `KI-Zentrale\werkstatt\server.py`
  enthält. Danach `zentrale\start.py --ohne-fenster` bzw. `werkstatt\start.py --ohne-fenster`.
  Ein Neustart der Werkstatt bricht einen laufenden Auftrag ab (er lässt sich wiederholen).
- Änderungen am Verhalten am echten System prüfen und in PLAN.md festhalten. Jede Studio-Änderung (Art, Option, Format,
  LoRA, Rezept, geprüfter Befund „geht“/„geht nicht“, Schnittstelle) zusätzlich in STUDIO.md nachtragen und im Skill
  `bild-video-studio` ergänzen, was andere Agenten zum Benutzen brauchen (SKILL.md, `scripts\studio.py`,
  `references\webseiten.md`); bei Moodboards auch im Skill `moodboard`. Das ist der feste letzte Schritt jeder
  Studio-Änderung (Wunsch Sascha, 26.09.2026).
