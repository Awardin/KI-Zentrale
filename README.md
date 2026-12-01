# KI-Zentrale

Zwei lokale Apps rund um die beiden Grafikkarten: seit 14.10.2026 zwei RTX 3090 mit je 24 GiB, „RTX 3090 FE“
(Steckplatz 02, Karte 0) und „RTX 3090 Suprim“ (Steckplatz 04, Karte 1, Monitor). Im Task-Manager heißen sie
GPU 1 und GPU 2 (GPU 0 ist die Intel-Grafik). Keine Karte ist für bestimmte Modelle reserviert: Was auf eine Karte
passt, startet dort, wo Platz ist, und mehrere Modelle teilen sich eine Karte (Abschnitt „Kartenwahl“).
Seit 22.10.2026 dazu die „RTX 3080“ (20 GiB, Karte 2), seit 23.10.2026 am M.2-Steckplatz (Bus 87, PCIe 4.0 ×4,
6,6 GB/s; vorher USB4 am eGPU-Dock AG02, 3,1 GB/s) – als **Nebenkarte**
für LightOnOCR und Whisper (Abschnitt „Kartenwahl“). **Seit 04.11.2026 ausgebaut** (PCIe-Fehler am M.2-Steckplatz;
nvidia-smi meldet nur die zwei 3090): Was sie bevorzugt, nimmt dann eine 3090, ComfyUI 3 bleibt aus. Steckt sie wieder
am selben Steckplatz, gilt alles wie unten beschrieben.

- **Modellzentrale** (fertig): Wer belegt die Karten? Sprachmodelle starten, laden,
  entladen, wechseln; Bild & Video starten; GPU freigeben.
- **Werkstatt** (fertig): Videos und YouTube-Links mit watch transkribieren, mit wählbaren
  Modellen zusammenfassen, eigenes Studio für Bilder und Videos mit Bibliothek und Projektordnern
  (auch einzelne Stellen verbessern, etwa Hände reparieren), PDFs und Scans mit LightOnOCR lesen
  (Texterkennung), Messungen.
  Siehe [PLAN.md](PLAN.md).
- **Atelier** (seit 22.10.2026): Ebenen-Editor für YouTube-Thumbnails, Flyer und Social-Media-Bilder –
  Bilder, Objekte, Text und Formen frei anordnen; mit Fibo 2.0 Bilder erzeugen und bearbeiten, freistellen über das
  Studio. Spec: [SPEC-atelier.md](SPEC-atelier.md).

## Modellzentrale bedienen

Start: Doppelklick auf **Modellzentrale starten** in `C:\Workstation`. Das öffnet
ein eigenes Fenster (Edge im App-Modus) und startet vorher bei Bedarf den kleinen
Hintergrunddienst auf `http://127.0.0.1:3894/`. Ein zweiter Doppelklick öffnet
nur ein weiteres Fenster, keinen zweiten Dienst.

- **Belegungsleiste:** ein Kästchen je GiB, eingefärbt nach Belegung. Die Farben
  entsprechen dem Streifen links an jedem Eintrag. „Windows & Programme“ ist der
  Rest bis zur vom Treiber gemessenen Belegung; die Programmnamen stehen im
  Tooltip.
- **Messwerte:** Temperatur, Auslastung, Leistung mit Limit, Lüfter und ein
  Verlauf der letzten 10 Minuten. Die Speichertemperatur liefert der Treiber
  bei GeForce-Karten nicht.
- **Starten/Laden:** Passt ein Modell nicht mehr, zeigt ein Dialog, was dafür
  weichen muss, mit Vorher/Nachher-Leiste. Nichts wird ohne Bestätigung
  beendet. „Ohne Freigabe“ startet trotzdem (kann scheitern oder langsam werden).
- **GPU freigeben:** listet nur, was die Zentrale selbst freigeben darf, jeweils
  abwählbar. Fremde Programme und laufende Transkriptionen werden nur genannt.
- **Bild & Video:** startet ComfyUI (Bilder und Videos entstehen im Studio der Werkstatt; 2Wild ist seit
  24.09.2026 stillgelegt, ein noch laufendes 2Wild beendet „Beenden“ mit). „GPU freigeben“ entlädt
  nur die Modelle aus ComfyUI, der Dienst läuft weiter. Läuft gerade ein
  Auftrag, wird nichts entladen; Beenden verlangt dann eine eigene Bestätigung.
- **Texterkennung:** „LightOnOCR-3 · Texterkennung“ startet einen llama.cpp-Server auf der RTX 3080, wenn dort Platz
  ist, sonst auf einer RTX 3090 (Port 8096, etwa 4,4 GiB, bereit nach wenigen Sekunden). Ihn nutzt die Werkstatt im Reiter „Texterkennung“.
  Die Karte wählt die Zentrale (Abschnitt „Kartenwahl“); die Anzeige nennt die gemessene Karte. Für Strata
  (braucht beide Karten) muss er weichen; der Startdialog bietet das an.
- **Ornith über PolyStrata** (seit 18.10.2026): „Ornith 1.5 · PolyStrata“ startet PolyStratas Server
  (`C:\LLM\runtimes\PolyStrata`, Engine `strata-poly`) mit der unveränderten Ollama-Datei Ornith Q4_K_M auf **einer**
  RTX 3090, 128K Kontext, mit Bildern; OpenAI-API auf Port 8097, „Chat öffnen“ wie bei Strata. Gemessen 182 Token/s
  Text, 200–211 Code (auch mit Temperatur), Bild ~1 s, etwa 23 GiB. Die Karte wählt die Zentrale (praktisch die
  Karte ohne Monitor, seit 20.10.2026 wieder die FE) und übergibt sie mit `--gpu`; der Server läuft mit Strata's Python-Umgebung
  (nur gelesen). Die Ollama-Einträge Ornith Q4/Q5 bleiben daneben; nicht beide gleichzeitig laden, wenn der Platz fehlt.
- **Edge0 145B** (seit 14.11.2026): „Edge0 145B · Q3_K“ (Art `polystrata`, Port 8109) ist ein Umbau von Flash-Next
  („Latent MoE“, Edge0-AI). Engine `edge0-strata` 0.1.55 und Python kommen fertig aus dem Windows-Paket
  (`C:\LLM\runtimes\Edge0\paket\…`), die CUDA-Dateien aus Strata's Python-Umgebung; Modell `C:\LLM\models\Edge0-145B-q3k`
  (98 GiB, davon 47,7 GiB PLE-Tabelle, direkt von der SSD gelesen). Eine RTX 3090 nach Kartenwahl, 128K, ohne Bilder.
  Standard seit 14.11.2026 (Sascha) ist „eine Karte · 128K · RAM sparen“ (`--resident-experts`, Einstellung
  `…-1gpu-128k-ram-sparen.json`): **~36 GiB Arbeitsspeicher**, bis ~40 GiB mit Gesprächsspeicher, 42–44 Token/s Text,
  51–58 Code, 70K-Prompt 1.210 Token/s – etwa halb so schnell wie Flash-Next auf beiden Karten. Variante
  „eine Karte · 128K · schnell“ (`…-1gpu-128k.json`, alle Experten fest im RAM): ~46 GiB, 45–48 Token/s Text, 54–61 Code,
  70K-Prompt 1.470 Token/s. Beide Karten gehen mit Engine 0.1.55 nicht (Schichtaufteilung stürzt ab,
  Edge0-AI/Edge0#205; Suprim als Experten-Hilfscache liefert NaN). Pfade in `env` der Einstellung mit `/` schreiben,
  sonst findet die Engine `labels.bin` nicht.

### Reiter „Monitor“ (seit 21.10.2026)

Zeigt Stratas eigene Monitor-Seite (`http://127.0.0.1:8095/#monitor`, bei PolyStrata Port 8097): Token/s beim Lesen und
Schreiben, laufende und letzte Anfragen, Grafikspeicher, Temperatur, Leistung, PCIe, CPU und Kontext. Die Seite gibt es
nur, solange Strata oder PolyStrata in der Zentrale läuft; laufen beide, wählt man oben, welcher. Für Ollama, NInfer und
llama.cpp gibt es dort keine Anzeige. „In eigenem Fenster“ öffnet sie im Browser.

### Reiter „Chat“ (seit 21.10.2026)

Oben rechts wechselt die Zentrale zwischen **Modelle**, **Monitor** und **Chat**. Der Reiter Chat zeigt die Oberfläche von Strata
(`C:\LLM\runtimes\Strata\apps\host`, gebaut mit Node 24 portabel unter `C:\LLM\runtimes\node-v24.22.0-win-x64`) als
eigenen Dienst auf `http://127.0.0.1:8791/`. „Chat-App starten“ startet ihn losgelöst (er läuft weiter, wenn die Zentrale
neu startet), „Chat-App beenden“ beendet nur diesen Prozess, „In eigenem Fenster“ öffnet ihn im Browser.

- **Modelle:** In der App sind die Modelle der Zentrale als Verbindungen eingetragen: Flash-Next (Strata, 8095),
  Ornith Q4 (PolyStrata, 8097), Qwen3.8-27B (NInfer, 8080), Ornith Q6 (Ollama) und zum Testen Ornith 122B
  (llama.cpp, 8098). Laden und Entladen bleibt hier im Reiter Modelle; im Chat oben das geladene wählen.
  **Achtung Ollama:** Wählt man im Chat ein Ollama-Modell, das nicht geladen ist, lädt Ollama es selbst – an der
  Zentrale vorbei. Ollama-Modelle deshalb vorher im Reiter Modelle laden.
- **Abgesichert gestartet:** keine Downloads oder Installationen (`STRATA_NO_ACQUIRE`), keine mitgelieferte Engine,
  nur `127.0.0.1`; Tunnel (Cloudflare) und Freigabe nach außen nur auf eigenen Klick – nicht benutzen. Die App weist
  Steueraufrufe fremder Webseiten ab; ihre Modell-Schnittstelle `/v1` ist wie bei Strata ohne Schlüssel erreichbar.
- **Ordner:** Einstellungen und Chats in `C:\LLM\runtimes\Strata-App\daten`, Arbeitsordner des Agenten
  `C:\Workstation\Arbeitsmaterial\Strata-Chat`, Protokoll `C:\LLM\runtimes\Strata-App\logs`.
- **Aktualisieren:** Die App ist Teil des Strata-Ordners; nach einem Strata-Update mit Node 24 neu bauen
  (`npm ci --ignore-scripts`, `npm run build` in `apps\host`).

### Kartenwahl (seit 14.10.2026)

- **Eine beliebige Karte** (`karten` + `bedarf_je_karte_mib`): NInfer, LightOnOCR, Ornith über PolyStrata und ComfyUI. Passt es ohne
  Freigabe auf mehrere Karten, nimmt die Zentrale die engste – kleine Modelle teilen sich eine Karte, die andere
  bleibt für große frei. Die Monitorkarte (nvidia-smi `display_attached`) füllt sie nur so weit, dass dort noch
  `monitor_puffer_mib` (2 GiB) für Windows frei bleiben, solange die andere Karte reicht. Passt es nirgends, schlägt
  sie die Karte vor, auf der am wenigsten weichen muss. NInfer startet mit `CUDA_VISIBLE_DEVICES` auf der gewählten
  Karte, LightOnOCR ebenso.
- **Nebenkarte RTX 3080** (seit 22.10.2026, `nebenkarte` in `karten`; **seit 04.11.2026 ausgebaut**): schmaler angebunden (M.2, PCIe 4.0 ×4, 6,6 GB/s statt 13 GB/s der 3090; bis 23.10.2026 USB4, 3,1 GB/s), deshalb nur für
  Einträge, die „RTX 3080“ in `karten` nennen (LightOnOCR), und für Whisper. Passt es ohne Freigabe auf sie, hat sie Vorrang
  vor jeder 3090 – die 3090 bleiben für große Modelle frei. Whisper (Werkstatt) nimmt sie, wenn sie alle Worker trägt
  (gemessen 984 s Ton mit zwei Workern: 78 s statt 53 s auf der FE). NInfer, PolyStrata, Fibo, Strata und ComfyUI nutzen sie
  nicht (ComfyUI 1 sieht nur `comfy_karten` = 0, 1).
- **Alle Karten zusammen** (`bedarf_gesamt_mib`): Ornith Q5, Q6 und Q4. Ollama verteilt selbst; gezählt wird der freie
  Platz der Karten aus `gesamt_karten` (die zwei 3090). **Ollama sieht die 3080 nicht:** Benutzervariablen
  `CUDA_VISIBLE_DEVICES` = UUIDs der beiden 3090 (`nvidia-smi -L`) und `OLLAMA_VULKAN=0` (sonst nimmt Ollama sie über
  Vulkan); gemessen mit 3080 37 Token/s, ohne 154–156. Andere Programme, die keine Karte vorgeben, sehen damit auch nur die
  3090; Zentrale und Werkstatt setzen die Karte selbst. Rückweg: beide Benutzervariablen löschen, Ollama über die App
  beenden und neu starten (PLAN.md, 22.10.2026). Reicht es, ein einzelnes Modell freizugeben, schlägt die Zentrale das kleinste passende vor.
- **Feste Karten** (`bedarf_mib`): Strata braucht beide Karten.
- **Hauptkarte Suprim** (seit 01.12.2026, Sascha): Der Monitor bleibt an der FE. Einträge mit `feste_karte` stehen
  darum auf der Suprim (Karte 1): NInfer 1, Qwen 27B Unsloth, DaisyRose, Qwen Concept und FLYX. Auf der FE mit Monitor
  liegen nur die kleineren Fassungen (NInfer 2 mit 96K, Apex „128K · fest auf der FE“). Die Monitorkarte erkennt die
  Zentrale live; ein Umstecken braucht keine Codeänderung, nur die festen Karten in `config.json`.
- **FLYX statt llama-server** (seit 01.12.2026): Ein `llamacpp`-Eintrag mit `"starter": "flyx"` startet
  `flyx.exe serve <modelldatei> --host 127.0.0.1 --port … --name <modell_id> --no-browser --no-monitor
  --no-request-log [--mmproj …] <argumente>` mit `HF_HUB_OFFLINE=1` (nie ins Netz) und gilt erst als bereit, wenn
  `/health` `load: "ready"` meldet. Erkennen, Beenden und Varianten wie bei llama-server. Eintrag
  `flyx-concept-27b`: Port 8116, fest auf der Suprim, Kontext 64K / 128K (Standard) / 256K (ab 88K im Arbeitsspeicher).
  Spec: [SPEC-flyx.md](SPEC-flyx.md).
- **Varianten** (`varianten`, seit 14.10.2026): Unter dem Eintrag steht eine Auswahl „Laden mit“ bzw. „Starten mit“,
  solange er aus ist; der Bedarf darunter wechselt mit. Ornith Q4: 256K Kontext (Standard, 26,5 GiB) oder 32K
  (22,5 GiB, gemessen). Strata: seit 01.11.2026 **Q4 als Standard** (belegt 35,8 statt 44,9 GiB Arbeitsspeicher,
  startet also auch mit ~45 GiB frei mit Luft; DSH, Hermes und Skills laufen unverändert, Strata nimmt jeden
  Modellnamen an), dazu **Q4 · 256K mit Bildern** (`strata-unsloth-ud-iq4_xs-2gpu-256k.json`, Kontextspeicher im RAM,
  RAM-Prüfung 42 GiB, gemessen 96–119 Token/s), daneben IQ3_XXS 128K mit Bildern (schneller) oder IQ3_XXS 256K ohne Bilder (Einstellung
  `strata-iq3_xxs-2gpu-256k.json`, geprüft 14.10.2026: 79 % der Experten auf den Karten, 95–106 Token/s) oder
  **Q4** (seit 16.10.2026: Unsloth UD-IQ4_XS, genauer, 128K mit Bildern, `strata-unsloth-ud-iq4_xs-2gpu-128k.json`,
  32 GiB RAM-Rahmen, RAM-Prüfung 40 GiB; braucht die feste Auslagerungsdatei 64 GB, gemessen 89–98 Token/s Text,
  108–116 Code, 2.681 Token/s Einlesen). Die Zeile im Betrieb nennt die laufende Fassung aus Strata selbst
  (Modellname und Kontext laut `/health`). Ornith Q5 bleibt fest bei 128K, weil Hermes es
  ohne Optionen anfragt. Was geladen ist, zeigt die Zeile („Kontext 32.768“) aus dem Programm selbst. Die Werkstatt
  schickt Ollama den Kontext mit, mit dem das Modell geladen ist; ein Programm, das Q4 ohne `num_ctx` anfragt, lädt es
  mit Ollamas Standard (256K) neu (gemessen: 6,3 s).
- **Studio:** wählt je Auftrag (Werkstatt, `karten_waehlen`): ein Bild möglichst ganz auf einer Karte (dort, wo
  ComfyUI seine Modelle schon hält, sonst die engste), sonst geteilt; Videos seit 16.10.2026 ganz auf einer Karte, aber nie auf der
  Monitorkarte (sonst geteilt, das Videomodell nicht auf der Monitorkarte). Mit zwei ComfyUI-Prozessen (Stufe 8) rechnet
  ComfyUI 2 die Videos auf der Suprim und ComfyUI 1 Bilder daneben auf der FE. Seit 22.10.2026 rechnet **ComfyUI 3**
  (Port 8190, nur die RTX 3080) Bilder und Hilfsabläufe, die auf die 3080 passen – sie gehen zuerst dorthin, auch wenn
  Strata beide 3090 belegt (seit 23.10.2026 auch Bilder über 2 MP); Videos und „Ausformulieren“ bleiben bei den 3090. Fehlt die 3080 (seit
  04.11.2026 ausgebaut), startet die Zentrale ComfyUI 3 nicht mit („ComfyUI 3 (RTX 3080) läuft nicht mit: Die Karte ist
  nicht eingebaut.“, ebenso in der Zeile von Bild & Video); Bilder rechnen dann ComfyUI 1 und 2. Passt ein Auftrag gerade
  nirgends, wartet er in der Schlange, bis ein rechnender Prozess frei wird. Drei leere ComfyUI-Prozesse halten zusammen
  etwa 6 GiB Arbeitsspeicher; Strata prüft beim Start 42 GiB – reicht es nicht, Bild & Video vorher beenden. Abläufe ohne Kartenwahl (Pose, schnelles Freistellen, Stelle per Wort, Zeitlupe, Video
  freistellen, 3D) rechnen auf ComfyUIs Standardkarte 0 (FE).

Der Dienst misst nur, solange ein Fenster offen ist (danach Ruhe nach 90 s).
Er belegt selbst keinen Grafikspeicher.

Meldet die Werkstatt eine Transkription an, erscheint der noch nicht belegte Teil als
„Transkription (angemeldet)“ in der Leiste und zählt beim Starten und Wechseln mit.

**Fibo 2.0 · Bild & Bearbeiten** (seit 22.10.2026, Art `python_dienst`): startet `fibo\dienst.py` mit der eigenen
Umgebung `C:\LLM\runtimes\Fibo2\.venv` auf einer RTX 3090 (Port 8098; Modelle unter `C:\LLM\models\Fibo-2.0-dev` und
`…\Fibo-2.0-edit-turbo`). Mit CPU-Offload liegt das Modell im Arbeitsspeicher (≈36 GB zugesagt) und belegt beim Rechnen
17,4 GiB (Dev) bzw. 18,8 GiB (Edit Turbo). Weil es im Leerlauf kaum Grafikspeicher braucht, hält die Zentrale auf seiner
Karte 19.500 MiB als „Fibo 2.0 … (reserviert)“ frei. „Atelier öffnen“ öffnet den Editor. **Nur nicht-kommerziell**
(CC BY-NC 4.0).

## Werkstatt bedienen

Start: Doppelklick auf **Werkstatt starten** in `C:\Workstation` (Dienst auf
`http://127.0.0.1:3895/`, eigenes Fenster).

- **Hinzufügen:** Dateien oder ganze Ordner aus dem Explorer hineinziehen, „Dateien
  wählen …“ oder YouTube-Links bzw. Dateipfade einfügen (einer pro Zeile). Playlists und
  Kanäle werden abgelehnt. Beim Hineinziehen erkennt die Werkstatt die Dateien an ihrer
  Markierung im Explorer; vom Desktop geht das nicht, dann „Dateien wählen …“.
- **Modus:** 0 = nur Transkript, 0b = Transkript plus Originalbilder. Sprache automatisch
  (bei YouTube aus dessen Angabe, sonst erkannt), Deutsch oder Englisch.
- **Warteschlange:** ein Auftrag nach dem anderen; wartende lassen sich verschieben,
  umstellen (0/0b) und entfernen. „Anhalten“ lässt den laufenden Auftrag zu Ende laufen.
  Abbrechen beendet sofort alle Whisper-Worker; „Wiederholen“ schreibt dann in einen
  neuen Unterordner `transkript-<Zeit>`.
- **Erledigtes:** Liegt schon ein vollständiges Transkript (bei 0b auch die Bilder) vor,
  wird der Auftrag übersprungen; fehlen nur die Bilder, werden nur sie nachgeholt.
- **Grafikkarten:** Vor jeder Transkription fragt die Werkstatt die Modellzentrale und
  meldet ihren Bedarf an (2,8 GiB je Worker). Passen beide Karten, bekommt jede einen
  Worker; sonst beide auf eine Karte oder nur ein Worker. Fehlt Platz, wartet der Auftrag
  und nennt, wer belegt. Freigeben geht nur in der Modellzentrale, mit Bestätigung.
- **Ergebnisse** wie bei watch üblich unter `C:\Workstation\Arbeitsmaterial\watch`:
  YouTube in `<Titel> [Video-ID]`, lokale Dateien in `<Dateiname> [datei-<Prüfsumme>]`
  mit Verweis auf das Original (keine Kopie). „Ordner öffnen“ zeigt den Ordner.

### Zusammenfassung

Reiter **Zusammenfassung** (oder „Zusammenfassen“ an einem fertigen Auftrag):

- **Links** alle Transkripte aus `Arbeitsmaterial\watch`, durchsuchbar – oben im Arbeitsordner und eine Ebene
  tiefer in den Bereichsordnern des Skills watch (`<Bereichsordner>\<Titel> [ID]`, seit 25.10.2026); der Bereich
  steht leise in der Listenzeile, Ordner mit `_` bleiben außen vor.
- **Auswerter** anhaken, mehrere zugleich: Codex (Modelle und Denkstufen aus der Codex-App),
  Claude (eigene Anmeldung der Kommandozeile, Abo), DeepSeek direkt (Flash, V4 Pro; Schlüssel wird aus
  DSH Desktop gelesen, `~\.dsh\.credentials.yaml`; Denkstufe ohne Nachdenken/niedrig/hoch/maximal),
  OpenRouter nur mit kostenlosen Modellen (Schlüssel in `00_Secrets\OpenRouter`; bei Überlastung bis zu
  drei neue Versuche, ebenso bei DeepSeek) oder lokal (NInfer-Qwen, Ornith Q5/Q4, sofern in der
  Modellzentrale geladen). „Auswerter verwalten …“ legt neue an (Anbieter, Modell, Denkstufe).
  Nicht nutzbare Auswerter sind ausgegraut und nennen den Grund (nicht angemeldet, kein
  Guthaben, nicht geladen). Cloud-Auswerter sind als „Cloud“ markiert: Das Transkript geht dorthin.
- **Anweisungen** anhaken, ebenfalls mehrere: Kurzzusammenfassung, Ausführliche Analyse,
  Gezielte Frage (mit Fragefeld) oder eigene. „Ansehen“ öffnet den Text zum Ändern,
  „Als neue Anweisung speichern“ legt eine Variante an. Gespeichert wird in der
  Promptsammlung `C:\Users\sasch\Desktop\Meine-Wissens-Prompts.md`, Abschnitt
  „Werkstatt: Anweisungen für Zusammenfassungen“; dort lässt sich auch direkt ändern.
  Der „Rahmen“ wird jeder Anweisung vorangestellt.
- **Auswerten** erzeugt je Auswerter × Anweisung eine Fassung. Die Fassungen stehen
  nebeneinander zum Vergleich, mit Dauer, Token und (bei DeepSeek/OpenRouter) Kosten. DeepSeek-Kosten
  rechnet die Werkstatt aus der Preisliste in `werkstatt\config.json` (außerhalb der Hauptzeit halber
  Preis); Codex und Claude laufen im Abo und zeigen keine Einzelkosten.
- **Dateien:** `<Videoordner>\zusammenfassungen\<Anweisung> – <Auswerter>.md`, mit Kopf
  (Quelle, Modell, Anweisungsstand, Dauer, „Entwurf, nicht geprüft“).
- Lokale Modelle rechnen seit 16.10.2026 auch neben Whisper, Bildern und Texterkennung (keine gemeinsame
  GPU-Sperre mehr); das Modell ist schon geladen und braucht keinen neuen Platz.
  Cloud-Fassungen laufen zu zweit parallel.

### Prompts

Der Reiter **Prompts** sammelt Coding- und Kreativprompts unter
`C:\Workstation\Arbeitsmaterial\Prompts\<Kennung>\prompt.md`. Seit 08.11.2026 öffnet er mit dem
**Composer** („Neuer Prompt“) und **Entdecken**; die linke Leiste zeigt „Neuer Prompt“, „Bibliothek“ und die
zuletzt geöffneten Einträge (unter 1.100 px Fensterbreite als Kopfzeile).

**Composer:** Rohprompt eingeben, Zielmodelle ankreuzen (Qwen 27B lokal, Flash-Next lokal, Claude, OpenAI/Codex),
Prompt-Typ (Auto oder ein fester Typ), Schreibmodell und Modus „Prompt“ oder „Vorlage“ (wechselnde Angaben als
`[Platzhalter]`) wählen. Für jedes angekreuzte Ziel entsteht ein eigener Schärfen-Lauf mit den Regeln dieses Modells;
das Schreibmodell formuliert alle Fassungen. Bei Typ Bild oder Video ist das Ziel Qwen-Image 2.1 bzw. MiniMax-H3: Der
fertige Prompt wird im Reiter Bild & Video eingesetzt, erzeugt wird nichts. „Weitere Angaben“ enthält Titel, Hinweise,
Ablage (eigener Prompt oder vorhandener Wissensprompt aus der Sammlung) und die Auftragsvorschau. Darunter stehen nur
Hinweise zur aktuellen Auswahl, alle nicht verfügbaren Modelle eingeklappt unter „Nicht verfügbare Modelle (n)“.
Strg+Enter sendet, Esc schließt das oberste Menü. Typen, Zielregeln, Modi und Generatorregeln stehen in einer Datei,
`C:\Workstation\Skills\aktiv\prompt-schaerfen\references\werkstatt-profile.json` (`prompts.profile` in
`werkstatt\config.json`); sie wird bei jedem Auftrag frisch gelesen.

Claude und OpenAI/Codex schreiben nur mit bestätigter **Abo-Anmeldung** (Kennzeichnung „Abo“, „API“ oder
„Abo-Anmeldung nicht bestätigt“); unmittelbar vor dem Aufruf wird erneut geprüft, Codex startet ohne
API-Schlüssel-Variablen, eine Ausweichroute zur API gibt es nicht. Qwen 27B (`qwen27-unsloth`, `qwen27-iq3s`) steht als
lokales Modell bereit, sobald die Zentrale es geladen hat.

Jede Sendung trägt eine eigene Kennung (`Prompts\_Auftraege\<Kennung>.json`). Geht die Bestätigung verloren, bietet der
Reiter „Status prüfen“ an, statt doppelt zu senden. Ein neuer eigener Prompt wird mit „Fassung 1“ angelegt; gültige
Ergebnisse kommen als weitere Fassungen dazu, bei Sammlungseinträgen nur als Vorschlag. Die Ergebnisgruppe des zuletzt
gestarteten Auftrags zeigt je Ziel Zustand, Original und neue Fassung nebeneinander, Kopieren, „Testen …“, „Nochmal …“,
bei Fehler oder Abbruch „Wiederholen“ und während des Wartens „Abbrechen“.

**Material und Kontext:** Die Büroklammer nimmt bis zu fünf Textdateien (aus dem Browser nur Inhalt und Dateiname, sonst
über einen Pfad unter den `dateiwurzeln`) oder eine vorhandene Antwort, zusammen höchstens `feld_max_zeichen` Zeichen.
PDF, Office, Bilder, Audio und Video werden mit Hinweis abgelehnt, nichts wird still gekürzt. Kontextbausteine
(Projekt- und Sachkontext) liegen als `Prompts\_Kontext\<Kennung>.md` (Titel und ein Textkasten, je höchstens
20.000 Zeichen), lassen sich anlegen, bearbeiten und auswählen; nur ausgewählte gehen an das Schreibmodell.

**Entdecken** zeigt die Sammlungskästen nach ihren `##`-Abschnitten (ohne den Werkstatt-Abschnitt) und eigene Prompts
nach Prompt-Typ; Einträge mit Typ Auto stehen unter dem zuletzt erkannten Typ, sonst unter „Weitere Prompts“.

**Bibliothek:** Titel, Quelle, Schlagworte und Fassungen
durchsuchen sowie Herkunft und getestet/ungetestet filtern. Rechts stehen Kopf und Fassungen
als unveränderter Text. „Bearbeiten“, „Neue Fassung“ und „Als bevorzugt“ speichern in der
Datei; Handänderungen bleiben erhalten. Bei einem veralteten Stand bitte neu einlesen.
Mehrdeutige oder unlesbare Dateien bleiben sichtbar und lassen sich über „Im Ordner öffnen“ prüfen.

Wissensprompts bleiben ausschließlich in `C:\Users\sasch\Desktop\Meine-Wissens-Prompts.md`.
Der Reiter liest ihre Kästen außerhalb des Werkstatt-Abschnitts und öffnet die Sammlung zur
Handbearbeitung. Vorhandene Belegköpfe unter `tests\` bestimmen den Teststatus und die Testliste;
Belege und spätere Vorschläge zu Sammlungskästen liegen in `_Sammlung` mit `eintrag.json`.
Bei unklarer Zuordnung zeigt die Liste die möglichen Kästen mit „Diesem Kasten zuordnen“.
Der Sammlungstext wird dabei nicht verändert.

**Testen …** öffnet die Fassungs- und Auswerterauswahl. Felder wie `[Transkript]` lassen sich mit
Text, „Aus Datei …“, einem Dateipfad oder „Aus Transkript …“ füllen (nur unter den `dateiwurzeln`;
`00_Secrets` und `.env`-Dateien sind gesperrt, Zugangsdaten gehen nie in einen Prompt). Gezogene Dateien werden als
Text mit Dateiname übernommen. „wörtlich lassen“ erhält die Klammer; leere Felder bleiben ebenfalls
stehen. Der Rahmen der Zusammenfassung kommt nur über das entsprechende Häkchen dazu.

Die einklappbare **Vorschau** zeigt den Auftrag, leere Felder, Modell, Verarbeitung lokal/Cloud und
Tokenschätzung mit Kontextreserve. Bei Strata/PolyStrata zählt der tatsächlich geladene Kontext laut
`/health`. Zu lange Aufträge werden vor dem Einreihen und vor dem Senden abgelehnt.
Codex: Sandbox nur lesend, kann Dateien lesen und Befehle ausführen, liest seine globale `AGENTS.md` mit.
Claude bleibt ohne Werkzeuge mit seinem festen Systemprompt.

Je Fassung × Auswerter entsteht beim Einreihen ein **Beleg** unter `tests\`: Kopf, ursprüngliche Fassung,
Eingaben und später die Antwort. Enthaltenes HTML wird zusätzlich daneben gespeichert und lässt sich
über „Im Browser öffnen“ ansehen. „Gesendet anzeigen“ baut den Auftrag aus dem Beleg neu auf.
Transkripte bleiben Verweise mit Prüfsumme; geänderte oder fehlende Transkripte verhindern das Senden.

Beleg und gemeinsame Warteschlange zeigen **wartet**, **laeuft**, **fertig**, **fehler** oder **abgebrochen**.
Nach einem Dienstneustart lassen sich unterbrochene und unvollständig eingereihte Belege wiederholen.
Ist die Antwort schon gespeichert, erledigt „Wiederholen“ nur die fehlende Nacharbeit ohne erneuten
Modellaufruf. „Entfernen“ nimmt nur den Warteschlangeneintrag heraus; die Datei bleibt erhalten.
Urteil **offen/gut/schwach** und Notiz (beim Verlassen des Felds) ändern nur den Belegkopf.
**Nochmal …** füllt einen neuen Testdialog aus dem Beleg und meldet geänderte oder fehlende Quelldateien
je Feld. Prompt-Tests zählen nicht in den Zusammenfassungs-Messungen.

**Schärfen ▾** bietet „Schärfen“, „Erst klären“ und „Kürzen“ am Eintrag und an jeder Fassung.
Im Dialog werden Schreibmodell, Zielmodell, Hinweise und optional eine Testantwort als Material gewählt.
Das Schreibmodell führt die Überarbeitung aus; das Zielmodell beschreibt den späteren Einsatz im frischen Chat.
Vor dem Start ist eine aktuelle Vorschau nötig. Der Skill wird zur Laufzeit gelesen und zusammen mit dem
Material als Momentaufnahme unter `schaerfen\` gespeichert; Änderungen der Quellen berühren den Lauf danach nicht.
Gültige Antworten werden bei Ordnereinträgen als neue Fassung in `prompt.md` übernommen, ohne die ursprüngliche
Fassung zu ersetzen. Bei Sammlungseinträgen entsteht ausschließlich ein **Vorschlag, nicht übernommen** im
Schattenordner. „Erst klären“ liefert Fragen und legt keine neue Fassung an.
Der Abschnitt „Schärfen“ zeigt Original und neue Fassung nebeneinander, darunter die Stichpunkte und neue Platzhalter.
Wiederholen erledigt bei vorhandener Antwort die Übernahme ohne weiteren Modellaufruf oder doppelte Fassung.
Schärfen-Läufe haben kein Urteil; die neue Fassung wird über Tests beurteilt.

### Bild & Video

ComfyUI starten und beenden geschieht in der Modellzentrale, die vorher den Platz prüft; ist es aus,
zeigt das Studio einen Hinweis und „Erstellen“ bleibt gesperrt. 2Wild ist stillgelegt und nicht mehr eingebettet.

**Studio** (Bilder mit Qwen-Image 2.1, Videos mit MiniMax-H3, lokal). Arten, LoRAs, Rezepte, Prompt-Tipps, was nicht
geht, Dauer und die Schnittstelle stehen ausführlich in **[STUDIO.md](STUDIO.md)**. Agenten nutzen den gemeinsamen Skill
`bild-video-studio` (`C:\Workstation\Skills\aktiv\bild-video-studio`). Hier nur die Bedienung:

- **Erstellen** (links): Projekt wählen oder „Neu …“, Art wählen (Bild: Neu, Bearbeiten, Verbessern, Freistellen,
  Pose; Video: Aus Text, Aus Bild, Mit Referenz, Weiterführen), beschreiben, Format bzw. Größe, Qualität, Variationsnummer (zufällig oder
  fest; gleiche Nummer + gleiche Einstellungen = dasselbe Ergebnis), Anzahl 1–4. „Vorschlag“ bzw. „Vorschlag
  einsetzen …“ füllt geprüfte Rezepte ein und markiert, was man anpassen soll. Strg+Enter startet.
  - Bearbeiten: bis zu 10 Vorlagen aus der Bibliothek („Als Vorlage“, ohne Kopie) oder „Aus Datei …“; die erste
    bestimmt Seitenverhältnis und Ausschnitt, „↑“ holt eine andere nach vorn. „Größe“: wie Vorlage 1, 2 MP oder 4 MP
    (hochskalieren) oder ein Format. Häkchen „Details auffrischen“ nur für schwache Fotos.
  - Neu: einklappbare **Look-Bausteine** unter der Beschreibung (3× Licht, 6× Farbe inkl. Schwarzweiß, 1× Schärfe)
    hängen geprüfte englische `Look: …`-Zusätze sichtbar an den Prompt an (`Strg+Z`-fähig); Häkchen „Durchsichtiger Hintergrund“ für ein Motiv ohne Hintergrund (PNG, nur das Motiv beschreiben);
    Häkchen „Wunsch ausformulieren lassen“: ein lokales Sprachmodell schreibt aus einem kurzen Wunsch die ausführliche
    Beschreibung (15–34 s statt 7 s; „ohne Schrift“ dazuschreiben, wenn keine gewünscht ist). Formate bis Banner 3:1
    und Panorama 4:1.
  - Neue Bildaufträge rechnen mit den INT8-Fassungen von Qwen und der schnelleren Aufmerksamkeit, etwa doppelt so
    schnell bei gleicher Qualität (Turbo-Bild 1328² ~7 s); „Identisch wiederholen“ älterer Bilder bleibt wie damals.
  - Ein Feld „Vermeiden“ gibt es nicht mehr (es wirkte bei CFG 1 nicht); Ausschlüsse in die Beschreibung schreiben.
- **Verbessern:** Bild wählen (Großansicht „Stelle verbessern …“ oder „Aus Datei …“), die Stelle im eigenen Fenster
  markieren (Pinsel/Radierer B/E, Größe [ ], Mausrad zoomt, rechte Maustaste oder Leertaste verschiebt, Strg+Z/Y,
  Alles löschen, Umkehren, Einpassen 0), beschreiben, was dort sein soll, „Wie viel darf sich ändern“ wählen.
  Statt zu markieren geht auch „Oder Stelle per Wort finden“ mit einem englischen Wort („hand“, zwei Hände „hand:2“).
  Freiwillig ein **Vorbild für die Stelle** (Porträt, Logo, Produktfoto; „Aus Datei …“ oder in der Großansicht „Für
  die Stelle“), im Text „Bild 2“; Vorschläge „Kopf/Logo/Gegenstand nach Vorbild“ (seit 05.10.2026, STUDIO.md).
  Ergebnis ist eine neue Datei `Verbessert_…png`; das Original bleibt unverändert.
- **Videos mit Personen & Sprache:** Häkchen „Realistische Personen“ (Realism-LoRA, seit 05.10.2026) für natürlichere Haut und
  Gesichter; bei Räumen ohne Personen weglassen. Knopf „Als Sprechtext“ unter der Beschreibung (bzw. in jeder Szene) setzt markierten Wortlaut in `<d>[Deutsch] …</d>` oder `<d>[English] …</d>` und warnt vor Klammerfehlern, Überlänge und „Schnell“ (DMAD) bei Sprache.
- **Szenenfolge** (Video, seit 05.10.2026): oben den gemeinsamen Teil (Figuren, Ort, Licht, Stil), darunter die Szenen mit
  Länge; „Szenenfolge starten“. Nach jeder Szene oben in der Bibliothek „Passt“ oder „Nochmal“ (oder Häkchen „Nach
  jeder Szene prüfen“ weg, dann läuft alles durch). Heraus kommt ein Video mit allen Szenen. „Realistische Personen“
  gibt es dort je Szene (seit 09.10.2026).
- **Person tauschen** (seit 09.10.2026): „Video mit Referenz“, Clip = das Video, Bild 1 = die neue Person, Vorschlag
  „Person tauschen“, im Text nur ändern, wer ersetzt wird (englisch). Etwa 7–8 min je 5 s.
- **Zeitlupe und Video freistellen** (seit 09.10.2026): in der Großansicht eines Videos „Zeitlupe 1,5×/2×“ (ohne Ton, in
  Sekunden) bzw. „Person freistellen“ (WebM mit durchsichtigem Hintergrund, ohne Ton, etwa 1 min je 5 s).
- **Seit 11.10.2026:** „Turbo“ bei Bildern rechnet mit dem offiziellen Qwen-Turbo-Modell; „Schnell“ bei Videos aus Text
  oder Bild mit DMAD (natürlichste Haut, halbe Zeit von „Schnell beste“) – für Personen die erste Wahl.
- **3D-Modell** (seit 11.10.2026): Art-Gruppe „3D“ – aus einem Drehblatt (beim Bearbeiten Vorschlag „Drehblatt (Figur)“
  oder „(Gegenstand)“, zwei Variationen rechnen, Rückansicht prüfen) oder aus einem Bild (Großansicht „3D-Modell“) rechnet
  Pixal3D ein texturiertes 3D-Modell. In der Bibliothek erscheint ein Drehteller-Video, die GLB liegt daneben („GLB
  speichern …“, „Im Ordner zeigen“, „In ComfyUI ansehen“). Detailstufe „fein“ oder „leicht“ (fürs Web). Einige Minuten
  je Modell; Einzelheiten und Grenzen in STUDIO.md, „3D-Modell im Detail“.
- **Querformat 4:3** (1472 × 1104) bei den Bildformaten; „Ausformuliert übernehmen …“ in der Großansicht setzt den
  ausformulierten Text als Prompt ein. Die Zeitschätzung lernt aus den eigenen Aufträgen (seit 09.10.2026).
- **Freistellen:** Bild wählen (Großansicht „Freistellen“ oder „Aus Datei …“), unter „Was soll bleiben?“ nichts
  (Hauptmotiv, schnell in etwa 1 s) oder etwa „den Hund“ eintragen (Qwen, 15–30 s). Ergebnis `Freigestellt_…png` mit
  Transparenz.
- **Pose:** aus einem Bild mit der gewünschten Haltung ein Pose-Skelett machen (Art „Pose“ oder Großansicht
  „Pose-Skelett“, 1–2 s; alle Personen im Bild, dicht überlappende nur einmal). In dessen Großansicht „Als
  Pose-Vorlage“: Bearbeiten mit dem Vorschlag „Pose übernehmen“, die Person als Bild 2 dazu.
- **Video weiterführen:** in der Großansicht eines Videos „Verlängern …“, „Davor setzen …“, „Schleife schließen …“
  oder „Verbinden …“ (dann beim zweiten Video „Als Clip danach“); oder Art „Weiterführen“ mit „Wie weiterführen?“.
  Clips nur aus der Bibliothek. Beschreiben, was im neuen Stück geschieht (der Prompt des Clips steht schon da), die
  Länge des neuen Stücks wählen, bei Bedarf das Ende des Clips davor bzw. den Anfang des Clips danach kürzen. Ergebnis
  ist ein neues, ganzes Video `Video_…mp4`; die Clips bleiben unverändert.
- **Bibliothek** (rechts): alle Bilder und Videos, neueste zuerst; Suche in Prompts, Filter nach Projekt und
  Bild/Video. Laufende und wartende Aufträge stehen als Kacheln vorn, mit Fortschritt und „Abbrechen“; fehlgeschlagene
  mit „Wiederholen“. Ältere Dateien ohne `.json` werden aus ihren Metadaten erschlossen.
- **Großansicht** (Kachel anklicken, ← → blättern): alle Einstellungen, **„Neue Variation“** (`N`, neue Nummer, Hauptknopf), **„Identisch wiederholen“** (gleiche Nummer; Hauptknopf bei „Gesicht verbessert“ und Pose), **„Mit Änderungen …“** (`M`, füllt das Formular), „Prompt kopieren“, „Verschieben“, „Im Ordner zeigen“, **„In den Papierkorb …“** (`Entf`, Fokus auf „Behalten“, Tasten `1`–`5` für optionalen Ausschussgrund nach `werkstatt\daten\studio_ausschuss.jsonl`, danach öffnet automatisch die nächste Datei).
  - „Bearbeiten:“ „Stelle verbessern …“, „Freistellen“, „Hochskalieren“ (nächste Stufe, die größer ist als das Bild),
    „Pose-Skelett“, „Als Vorlage“; bei freigestellten und durchsichtig erzeugten Bildern nur „Als Vorlage“, bei einem
    Pose-Skelett nur „Als Pose-Vorlage“. Ausformulierte Bilder zeigen die Beschreibung unter „Ausformuliert“.
  - „Für Video:“ als Startbild („Zu Video“), Endbild oder Referenz; ein Video als Referenz-Clip oder
    „Weiterführen:“ (verlängern, davor setzen, Schleife schließen, verbinden).
  - „Vorher zeigen“ (Taste V) bei verbesserten, freigestellten und „wie Vorlage 1“ bearbeiteten Bildern.
    Durchsichtiges steht auf einem Schachbrett.
- **Auswählen:** mehrere Kacheln wählen, dann verschieben oder in den Papierkorb (rückholbar).
- **Ablage:** ComfyUI speichert direkt in `C:\Workstation\Arbeitsmaterial\Studio\<Projekt>\` (Startoption der
  Zentrale), daneben `<datei>.json` mit Prompt und allen Einstellungen. Keine Kopien. Was früher 2Wild erzeugt hat,
  liegt in `Studio\gencenter` („Aus 2Wild“).
- **Grafikkarten:** Ein Auftrag fragt die Zentrale nach Platz und meldet seinen Bedarf an (`schluessel` „bild-video“;
  die Zentrale zieht ab, was ComfyUI seit der Anmeldung belegt). Er rechnet neben Transkription, Texterkennung und
  lokalen Modellen, auch auf derselben Karte, wenn der Speicher reicht (seit 16.10.2026, keine gemeinsame GPU-Sperre);
  fehlt Platz, wartet er und nennt, wer belegt. Ein fremder ComfyUI-Auftrag ohne Anmeldung lässt andere warten.
- **Abbrechen:** ComfyUI hört erst am Ende des laufenden Rechenschritts auf (bei Videos ein Schritt: 5 s ~15 s,
  7 s ~32 s, längere Clips mehr); so lange
  zeigt die Kachel „Wird abgebrochen …“ und die Grafikkarten bleiben für andere gesperrt – ohne Frist, bis ComfyUI
  wirklich steht (seit 27.09.2026; vorher gab die Werkstatt nach 90 s auf). Antwortet ComfyUI eine Weile nicht, wartet
  ein Auftrag weiter, statt ihn für beendet zu halten; verloren ist er erst, wenn ComfyUI nachweislich beendet wurde.
- **Lizenz** (entschieden von Sascha, 24.09.2026): Die Bilder aus Qwen-Image 2.1 und der Turbo-LoRA dürfen privat und
  gewerblich genutzt werden, etwa für YouTube. Eine Lizenz wäre erst nötig, wenn das System weitergegeben wird, etwa
  zusammen mit einem PC ausgeliefert.

### Texterkennung

„PDF/Scan lesen“: PDFs, Scans und Bildschirmfotos (PDF, PNG, JPG) werden lokal mit LightOnOCR-3 als Markdown
gelesen, mit Überschriften und Tabellen (als HTML-Tabellen).

- **Voraussetzung:** LightOnOCR in der Modellzentrale starten. Die Werkstatt startet oder beendet es nie; läuft es
  nicht, steht oben ein Hinweis mit „Modellzentrale öffnen“, und ein Auftrag scheitert mit klarer Meldung.
- **Hinzufügen:** wie bei der Transkription hineinziehen (im Reiter Texterkennung), „Dateien wählen …“ oder Pfade
  einfügen; Ordner werden nach PDFs und Bildern durchsucht. „Seiten“ leer = alle, sonst etwa `1-5, 8`.
- **Ablauf:** ein Auftrag nach dem anderen. Die Seitenbilder rendert das vorhandene PDF-Werkzeug
  (PyMuPDF in `Werkzeuge\PDF\venv`, längste Kante 2.048 px); sie werden nicht gespeichert. Gerechnet wird, sobald
  die Zentrale über `/api/platz` keinen Grund zum Warten meldet – seit 16.10.2026 auch neben Whisper, lokalen
  Zusammenfassungen und Studio-Aufträgen (ein laufender ComfyUI-Auftrag ist kein Grund). Etwa 6–9 s je Seite.
- **Ergebnis** in `C:\Workstation\Arbeitsmaterial\Texterkennung\<Dateiname>\`: `Seite 001.md` … je Seite,
  `Volltext.md` mit Kopf (Quelle, Seiten, SHA-256, Modell, Status „nicht geprüft“) und `lauf.json` (Einstellungen,
  Zeit und Zeichen je Seite). Die Quelle bleibt unverändert. Abbrechen oder ein Fehler behält die fertigen Seiten;
  „Fortsetzen“ macht danach weiter.
- **Grenzen:** sehr genau, aber gelegentlich **Fehlwörter, die echt aussehen** („Sehnenvorlauf“ statt
  „Sehnenverlauf“) – für Wissensquellen Stichproben gegen das Original. Abbildungen erscheinen nur als Platzhalter
  `![image](image_1.png)` ohne Bilddatei. Bei Bildschirmfotos fehlen Randbereiche (Browserleiste) oft.

Agenten (Claude, Codex, Hermes) nutzen den gemeinsamen Skill **`texterkennung`**
(`C:\Workstation\Skills\aktiv\texterkennung`, `scripts\ocr.py lesen <pfad> [--seiten …]`): startet bei Bedarf
LightOnOCR über die Zentrale – nur, wenn dafür nichts weichen muss – und beendet ein selbst gestartetes Modell danach
wieder. Schnittstelle (nur `127.0.0.1:3895`, Kopfzeile `X-Werkstatt: 1` bei POST): `GET /api/texterkennung`
(Aufträge, `modell.bereit`), `POST /api/texterkennung` mit `aktion` `hinzufuegen` (`text` = Pfade, eine je Zeile,
`seiten`; Antwort mit `auftraege` = IDs der neuen bzw. schon offenen Aufträge), `abbrechen`/`wiederholen`/
`entfernen`/`ordner`/`volltext` (`id`) oder `aufraeumen`.

### Messungen

Alles entsteht automatisch aus echten Läufen:

- **LLM-Messlauf** per Knopf für ein in der Zentrale geladenes lokales Modell: fester Text
  (`werkstatt\messtext.txt`), Aufwärmen, 256 Token Antwort; Prefill, Decode, erste Antwort und
  Spitzenwerte je Karte. Seit 16.10.2026 ohne GPU-Sperre: für saubere Werte nichts anderes daneben rechnen lassen.
- **Transkription:** Tempo je Aufbau aus allen `run.json` (Median; Läufe mit sehr wenig Sprache
  zählen nicht) und die letzten Läufe.
- **Zusammenfassung:** Dauer, Token/s und Kosten je Auswerter.
- **Bild & Video:** Rechenzeiten der Studio-Aufträge (je Art, Größe, Schritte), Auftragsdauern aus
  2Wild (`data\jobs.json`, ohne Prompts) und sonstige ComfyUI-Läufe.
- **Historisch:** die 141 Läufe aus GPU-Lab (einmalig übernommen, GPU-Lab ist stillgelegt).

Ablage ins Wissen, Auswertung mit Bildern und OCR bleiben bei den Agenten (Skill `watch`).

## Atelier bedienen

Start: Doppelklick auf **Atelier starten** in `C:\Workstation` (Dienst auf `http://127.0.0.1:3896/`, eigenes Fenster).
Layout, Text und Export gehen ohne Grafikkarte; die KI-Aktionen brauchen Fibo (in der Zentrale starten), Freistellen
braucht Werkstatt und ComfyUI. Projekte liegen in `C:\Workstation\Arbeitsmaterial\Atelier\<Projekt>\`
(`projekt.json`, `ebenen\`, `export\`), Fibo-Rohergebnisse in `…\Atelier\_fibo\<Datum>\`.

- **Formate:** YouTube-Thumbnail 1280×720, Instagram 1080×1080, Story 1080×1920, Flyer A5/A4 hoch, eigenes.
- **Ebenen:** Bild (hineinziehen, Studio-Bibliothek, Fibo), Text (Windows-Schriften, Kontur, Schatten – Text immer als
  echte Ebene, weil Fibo Schrift nicht verlässlich schreibt), Rechteck/Kreis. Verschieben, Skalieren, Drehen,
  Hilfslinien, Rückgängig, automatisches Speichern; Leertaste + Ziehen verschiebt die Ansicht, Strg + Mausrad zoomt.
- **KI:** *Bild erzeugen* (DeepSeek Flash schreibt die Bildbeschreibung – nur der Text geht in die Cloud, nie Bilder –
  oder „direkt“; Dev, 30 Schritte ≈100 s); *Ebene bearbeiten* und *Bereich ändern* mit Maske (Edit Turbo, 4 Schritte
  ≈20–35 s; Dev ≈6 min, selten besser); *Freistellen* (Studio, BiRefNet ≈1 s); *Zusammenführen* (nur Bild-Ebenen, Turbo;
  Text und Formen bleiben obenauf); *Beschreibung ändern* (nur neu erzeugte Fibo-Bilder: Licht, Kamera … ändern, gleicher
  Seed).
- **Lizenz:** Fibo-Ebenen tragen „Fibo · nicht-kommerziell“; der Export warnt und legt eine JSON mit den Quellen daneben.
  Für Praxis- und Werbematerial bleibt das Studio (Qwen-Image) der Weg.
- Grenzen (Abnahme 22.10.2026): mehrere Referenzbilder in einem Auftrag scheitern; Stilwechsel (Aquarell) schwach;
  Fibo liefert ≈1 MP, für A4-Druck vergrößert das Atelier mit Hinweis „unscharf beim Druck“.

### Schnittstelle Atelier und Fibo für Agenten

Agenten nutzen beides über den Skill **`atelier`** (`C:\Workstation\Skills\aktiv\atelier`, Skript `scripts\atelier.py`) –
nicht direkt. Kurzüberblick der Schnittstellen, nur `127.0.0.1`:

- **Zentrale (3894)**, Kopfzeile `X-Zentrale: 1`: `POST /api/plan {"id":"fibo2","aktion":"starten"}` → bei `schritte` ≠ leer
  oder `genug_platz: false` nicht starten (fremde Modelle müssten weichen); sonst `POST /api/starten {"id":"fibo2",
  "schritte":[]}` (läuft im Hintergrund) und `/health` von Fibo abfragen; `POST /api/stoppen {"id":"fibo2"}` ohne
  `erzwingen`. GPU-Besitz vorher mit `gpu_fahrplan.py claim --stufe fibo` eintragen.
- **Fibo-Dienst (8098)**, POST nur mit `X-Atelier: 1`: `GET /health` (`status` loading/ok/error, `aktiv`, `karte`, `laufend`,
  `warteschlange`); `POST /api/auftrag` (`art` bild|bearbeiten, `prompt` Text oder VGL-Objekt, `beschreiber` keiner|deepseek,
  `breite`/`hoehe`, `schritte`, `seed`, `bilder` Base64, `maske` Base64 weiß = neu, `modell` dev|turbo) → `id`;
  `GET /api/auftrag/<id>` (Zustand, Schritt, Ergebnis mit `/api/datei/<id>.png`); `POST /api/auftrag/<id>/abbrechen`.
  Rohergebnisse mit Begleit-JSON (inkl. Lizenz) unter `C:\Workstation\Arbeitsmaterial\Atelier\_fibo\<Datum>\`.
- **Atelier (3896)**, POST nur mit `X-Atelier: 1`: Projekte (`/api/projekte`, `/api/projekt`, `/api/projekt/neu`,
  `/api/projekt/speichern`), Bilder ins Projekt (`/api/hochladen`, `/api/studio/uebernehmen`, `/api/fibo/uebernehmen`),
  Freistellen über die Werkstatt (`/api/freistellen/status`, `/api/freistellen`). Der Export rendert im Browser – ohne
  Editor kein Export.
- Regeln: Fibo nur nicht-kommerziell; an DeepSeek nur Text, nie Bilder; Agenten legen nur **neue** Projekte an (der offene
  Editor speichert automatisch und würde fremde Änderungen überschreiben); Fibo nur beenden, wenn man es selbst gestartet hat.

## Verwaltete Einträge

| Eintrag | Art | Belegung (gemessen 23.09.2026 mit RTX 3090 + 3080; seit 14.10.2026 zwei RTX 3090) |
|---|---|---|
| Qwen3.8 27B · NInfer, 128K | eigener Server, Port 8080, eine RTX 3090 | 21,8 GiB (14.10.2026: auf der FE, 22.286 MiB) |
| Qwen3.8 27B · Unsloth Q4 (UD-Q4_K_XL, MTP), 128K, Bilder, Denkstufe low/high | llama.cpp b11838, Port 8106, fest auf der FE | 30.10.2026: 22.716–22.760 MiB (Bildteil im Arbeitsspeicher), Schreiben 54,6 Token/s, 72K-Prompt 994 Token/s; Bedarf 23.000 MiB |
| Ornith 1.5 Q5, 128K | Ollama `ornith-q5-128k:latest`, verteilt | 14.10.2026: 14.633 (FE) + 12.787 MiB (Suprim) |
| Ornith 1.5 Q6, 256K | Ollama `ornith-q6-256k:latest` (Q6_K, num_ctx und num_batch 256 im Modelfile), beide Karten | 19.10.2026: 18.742 (FE, inkl. ~1,1 GiB Windows) + 15.644 MiB (Suprim), 31,2 GiB ganz im Grafikspeicher, bereit nach 9 s, 121 Token/s; Bedarf 33.500 MiB |
| Ornith 1.5 Q4 | Ollama `ornith-1.5:35b`, verteilt | 14.10.2026: 14.051 + 12.411 MiB bei 256K Kontext (Ollama wählt ihn nach dem Grafikspeicher; mit 3090 + 3080 waren es 32K, 13,0 + 9,4 GiB) |
| Qwen3.8 Flash-Next · Strata, IQ3_XXS, 128K, Bilder | eigener Server, Port 8095, beide Karten | Seit 24.11.2026 zusätzliche Wahl „Q4 v3.1 + Engram Q8 · Strata 0.2.21 (neu, im Test)“ aus der zweiten Installation `C:\LLM\runtimes\Strata-0.2.21` (Engine 0.1.67, MTP): 22.375 (FE) + 22.745 MiB (Suprim), Geschichte 94 / Code 117 Token/s statt 86 / 110, Einlesen 32K 2.193 statt 2.012 Token/s, erstes Token in Agenten-Runden 2,2 statt 4,1 s; seit 25.11.2026 auch mit 256K und Bildern (179K-Prompt mit 2.584 Token/s eingelesen, RAM frei ~7 GiB); Standard bleibt die alte Installation (PLAN.md, 24.11.2026). Strata-Code v0.2.1.3 mit Engine 0.1.45.3 (seit 20.10.2026; Monitor an der Suprim, Reserven 700 / 1.800 MiB): 23.361 (FE) + 23.358 MiB (Suprim), 84 % der Experten auf den Karten, 115–117 Token/s Text, 159–179 Code, 70K 3.895 Token/s, Bild 1,6 s; Q4 86–93 / 100–117 / 2.673. Gleich gemessen: Engine 0.1.46 106–116 / 134–160 / 3.745–3.752 (Q4 82–85 / 89–112 / 2.570), alte Engine 0.1.45 104–105 / 133–151 / 3.858 (Q4 72–81 / 83–98 / 2.531). Strata 0.1.45 (18.10.2026; Monitor an der FE: 106–116 Token/s Text, 142–158 Code, 70K 3.863 Token/s). Strata 0.1.44.1 (14.10.2026): 23.382 (FE) + 22.324 MiB (Suprim, 1 GiB Luft für Windows), 84 % der Experten auf den Karten, 112–113 Token/s Text, 145–162 Code, Prompt 3.675 Token/s; Bedarf 23.400 + 22.000 MiB (vorher mit 3080: 23.359 + 19.299 MiB) |
| Ornith 1.5 · PolyStrata (Q4_K_M aus Ollama, 128K, Bilder) | PolyStrata 0.1.45-poly.1 (`strata-poly`), Port 8097, eine RTX 3090 | 18.10.2026: 23.329 MiB auf der Suprim, alle Experten auf der Karte, 182 Token/s Text, 200–211 Code, 70K-Prompt 2.393 Token/s; Bedarf 23.000 MiB, RAM-Prüfung 24 GiB |
| Qwen3.5 4B · 3D-Coder (CCORE-Finetune, Q8_0, Bilder), 128K | llama.cpp b11838, Port 8107, RTX 3080, sonst eine RTX 3090 | 01.11.2026 auf der Suprim: ~8.340 MiB nach dem Start, Spitze ~8.700 MiB; 103–121 Token/s; Bedarf 9.000 MiB. Nur für Three.js-Szenen (eine HTML-Datei); Sampling der Modellkarte als Servervorgabe, Denken an, kein MTP. Neigt zu Denkschleifen – Szene notfalls neu rechnen (PLAN.md, 01.11.2026) |
| LightOnOCR-3 · Texterkennung (4B, Q4_K_M, Bilder) | llama.cpp b10754, Port 8096, eine RTX 3090 | 4.311–4.535 MiB, gemessen 11.10.2026 (14.10.2026: 4.350 MiB auf der Suprim); Bedarf 4.700 MiB |
| ComfyUI (Bild & Video; 2Wild stillgelegt) | Port 8188, Ausgabe nach `Arbeitsmaterial\Studio` | im Leerlauf 0,4 GiB, nach einem Qwen-Bild 14,5 GiB |
| DSH Desktop | Programm | keine nennenswerte |

Pfade, Startoptionen und Bedarfswerte stehen in `zentrale\config.json`. Andere
Modelle (D:\LLM-lokal, weitere Ollama-Tags) werden nicht gesucht und nicht
angeboten; ein fremd geladenes Ollama-Modell erscheint aber in der Belegung und
lässt sich über „GPU freigeben“ entladen.

## Sicherheitsgrenzen

- Alles nur an `127.0.0.1`. Fremde Host-Namen werden abgewiesen, eingreifende
  Aufrufe brauchen die Kennung der eigenen Oberfläche; fremde Webseiten können
  die Zentrale nicht steuern.
- Beendet wird nur, was eindeutig passt: NInfer über Programmpfad **und**
  `--port 8080` in der Kommandozeile; ComfyUI (und ein noch laufendes, stillgelegtes 2Wild) über Port,
  Skript und Python aus dem ComfyUI-Ordner. Ollama-Modelle werden über Ollama entladen,
  der Ollama-Dienst bleibt.
- Strata wird nur über den bestätigten Programmpfad von `strata.exe` bzw. `strata-vision.exe`
  oder Python mit dem bestätigten Skriptpfad und `--port 8095` beendet. Vor dem Start
  prüft die Zentrale, ob mindestens 42 GiB physischer Arbeitsspeicher frei sind.
  Die Belegung des Bildprozesses zählt zu Strata; beendet wird zuerst die Engine, dann der Bildprozess, dann Python.
- LightOnOCR (Art `llamacpp`) wird nur erkannt und beendet, wenn Programmpfad (`llama-server.exe` aus
  `C:\LLM\runtimes\llama-b10754-cuda`), `--port 8096` und die eingetragene Modelldatei in der Kommandozeile passen.
  Ein anderer llama-server (anderer Port, anderes Modell) bleibt unberührt und zählt zu „Windows & Programme“.
- Programme wie DSH Desktop lassen sich mit „Beenden“ nach einem Hinweis auf verlorene Aufgaben und Eingaben
  schließen. Nur Prozesse mit exakt passendem Programmpfad werden angefasst: zuerst alle Top-Level-Fenster
  (auch unsichtbare) sanft schließen, bis zu 8 s warten, dann verbliebene Prozesse nach erneuter Pfadprüfung
  hart beenden. Nach weiteren höchstens 5 s wird geprüft, ob alle passenden Prozesse beendet sind.
- Die Chat-App (Reiter „Chat“) wird nur erkannt und beendet, wenn sie auf Port 8791 lauscht, ihr Programm die
  eingetragene `node.exe` ist und die Kommandozeile das Skript `apps\host\server\index.mjs` aus dem eingetragenen
  Ordner nennt.
- Keine Downloads, keine Modellkopien, kein Autostart, keine Firewall- oder
  Systemänderungen. Das Protokoll `logs\zentrale.log` enthält nur Aktionen,
  PIDs, Ports und Zeiten, keine Prompts.

## Technik

Python 3.12 nur mit Standardbibliothek (vorhandenes uv-Python unter
`%APPDATA%\uv\python\cpython-3.12.14-…`, dasselbe wie unter `watch`), Oberfläche
als HTML/CSS/JS ohne externe Bibliotheken. Nichts wurde installiert. Ausnahme ist der Reiter „Chat“: Er zeigt die
Strata-App, die mit Node 24 portabel und ihren npm-Paketen gebaut ist (siehe oben).

```
KI-Zentrale\
  gemeinsam\winapi.py     Prozesse, Ports, VRAM je Programm, Kartenzuordnung,
                          Prozessgruppen, Prozess-Handles (bestätigtes Ende), Dateidialog (ctypes)
  gemeinsam\gpu.py        nvidia-smi
  gemeinsam\dienst.py     HTTP-Grundgerüst mit den Sicherheitsprüfungen
  gemeinsam\starter.py    Dienst bei Bedarf starten + Edge-App-Fenster
  zentrale\erfassung.py   echter Zustand aller Einträge und der Belegung
  zentrale\planung.py     wer weichen muss, Anmeldungen (reine Logik, getestet)
  zentrale\aktionen.py    starten, beenden, laden, entladen, öffnen
  zentrale\server.py      Dienst und Schnittstelle
  zentrale\start.py       Starter
  zentrale\web\           Oberfläche
  werkstatt\platz.py      Kartenwahl (getestet) und Nachfrage bei der Zentrale
  werkstatt\watch_lauf.py YouTube-IDs, Vorhandenes erkennen, Fortschritt aus watch-Dateien
  werkstatt\quellen.py    Links, Pfade, Explorer-Markierung, Ordner ausklappen
  werkstatt\auftraege.py  Warteschlange und Ablauf je Auftrag
  werkstatt\auswertung.py Auswerter (Codex, Claude, DeepSeek, OpenRouter, lokal) und Fassungen
  werkstatt\anweisungen.py Anweisungen im Werkstatt-Abschnitt der Promptsammlung
  werkstatt\studio.py     Studio: Abläufe für ComfyUI (Qwen-Image, MiniMax-H3, Stelle verbessern, Freistellen, Pose,
                          Stelle per Wort, Ausformulieren, Video weiterführen), Aufträge, Bibliothek, Metadaten,
                          Markierungen (Lauflängen, Ausschnitt, Graustufen-PNG, PNG-Leser), MP4-Leser
  werkstatt\ausformulieren_t2i.txt  Systemtext des Prompt-Enhancers (aus der ComfyUI-Vorlage)
  werkstatt\messungen.py  Messwerte aus echten Läufen, LLM-Messlauf, GPU-Lab-Übernahme
  werkstatt\texterkennung.py Texterkennung: Aufträge, Seitenwahl, Anfragen an LightOnOCR, Markdown-Ablage
  werkstatt\pdf_seiten.py Seitenbilder; läuft als externer Aufruf im Python des PDF-Werkzeugs (PyMuPDF), nicht in
                          der Werkstatt selbst
  werkstatt\messtext.txt  fester Text für den LLM-Messlauf
  werkstatt\server.py     Dienst und Schnittstelle
  werkstatt\start.py      Starter
  werkstatt\web\          Oberfläche
  werkstatt\daten\        Warteschlange, Fassungen, Auswerter, Studio- und Texterkennungs-Aufträge (JSON)
  logs\                   Protokolle (ohne Inhalte, nur Aufträge, Schritte, Zeiten)
```

Schnittstelle der Zentrale für andere Apps (nur 127.0.0.1, Kopfzeile `X-Zentrale: 1`):
`POST /api/platz` liefert je Karte den freien Speicher (nach Reserve und Anmeldungen),
Auslastung und Belegung; mit `bedarf_mib` und `reservieren` wird geprüft und angemeldet
(sonst 409 mit Begründung). `POST /api/platz/halten` verlängert, `/api/platz/freigeben` löst.

Tests im Ordner `KI-Zentrale`: `python -m unittest discover -s zentrale\tests` und
`python -m unittest discover -s werkstatt\tests`.
Für eine Browserabnahme des Reiters Prompts ohne echte Modelle:
`python -m werkstatt.tests.abnahme_harness --datenordner <Ordner im Temp-Verzeichnis oder unter _uebergabe>`,
dann `http://127.0.0.1:3897/#prompts`. Das Harness nutzt nur Port 3897 und Fake-Anbieter; Verzögerungen und Fehler je
Ziel stellt `steuerung.json` im Datenordner ein, `aufrufe.json` zählt die Aufrufe. Die Regeldatei der Tests ist
`werkstatt\tests\werkstatt-profile.json` (Kopie der Skill-Datei zum Testzeitpunkt).
