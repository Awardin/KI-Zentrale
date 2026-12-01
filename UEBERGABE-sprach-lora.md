# Übergabe: Regelwerk per LoRA in ein lokales Sprachmodell (Stand 20.11.2026)

## Anlass

Video von Simon Høiberg „The big labs no longer get to brainwash your AI“ (https://www.youtube.com/watch?v=usUv-0RS11Q,
20.11.2026).
- **Nous Research (Arete):** Nous hat Qwen 3.8 mit ~53 Mio. Token nachtrainiert. Der Anteil der Antworten mit
  chinesischer Parteilinie sank von 22 % auf 1 %, im allgemeinen Benchmark verlor das Modell kaum etwas. Modell, Test
  und Daten sind offen: https://nousresearch.com/arete
- **Høibergs Firmenbeispiel:** Sein Outreach-Agent hat 116 Regeln. Mit den Regeln im Systemprompt rutschte Qwen in
  langen Gesprächen trotzdem durch. Eine LoRA, gelernt ohne Regelwerk im Prompt, hielt sie danach zuverlässiger.
  Belegt ist das nur mit Beispielen, nicht mit einer Messung.

Sascha findet das interessant, weil es bisher hieß, Feintuning lohne nicht. Diese Lehre kam aus dem Studio: Die
Garten-Stil-LoRA brachte nichts, weil die Anweisung allein schon reichte (KI-Zentrale `PLAN.md`, Stufe 5). Hier ist die
Lage anders: Die Anweisung reicht gerade **nicht** zuverlässig.

## Methode (Context Distillation)

1. **Regelwerk** schriftlich festlegen (harte Regeln, Ton, verbotene Floskeln, was immer an einen Menschen geht).
2. **Situationen erzeugen:** ein paar tausend Fälle, dazu einige hundert längere Gespräche mit Druck („mach es
   werblicher“, „wir liegen hinten“, „bist du eine KI?“).
3. **Musterantworten:** Das Basismodell schreibt sie selbst, **mit** dem vollen Regelwerk im Prompt. Ein
   Frontier-Modell ist nicht nötig.
4. **Filtern:** Jede Antwort mit Regelbruch fliegt raus (bei Høiberg blieben ~1.350 von einigen tausend).
5. **Trainieren ohne Regelwerk** im Prompt, sodass das Modell die Regeln selbst lernen muss. Auf **ganzen Gesprächen**
   trainieren, nicht nur auf Einzelnachrichten (sonst erfindet es in langen Verläufen Dinge).
6. **LoRA** (~150 MB) über llama.cpp auf das unveränderte Basismodell legen.

## Was es hier schon gibt

- **Hardware:** zwei RTX 3090 (24 GiB). FE = Karte 0 ohne Monitor, Suprim = Karte 1 mit Monitor. Die 3080 ist
  ausgebaut. Alles läuft über die Zentrale (Port 3894) und ihr Platz-Tor (`/api/platz`).
- **Basismodelle, lokal laufend (Zentrale):**
  - `daisyrose-27b`: RL-Finetune von Qwen3.8 27B, Q4_K_M, Port 8111, FE, 128K, Denkstufen medium/low/xhigh,
    72 Token/s
  - `qwen27-unsloth`: Qwen3.8 27B UD-Q4_K_XL, Port 8106, FE, 128K
  - beide auf llama-server b12549 (`C:\LLM\runtimes\llama-b12549-cuda`), mit MTP und Bildteil
- **Einbinden:** llama-server kennt `--lora <datei.gguf>` (und `--lora-scaled`). Eine LoRA wäre in der Zentrale nur eine
  weitere Variante des Eintrags. Ungeprüft ist, ob MTP mit LoRA noch gut Vorschläge macht; sonst ohne
  `--spec-type draft-mtp`.
- **Training:** AI Toolkit (`C:\LLM\runtimes\ai-toolkit`) kann nur Bild-LoRAs. Für Sprachmodelle gibt es noch
  **kein** Werkzeug (z. B. Unsloth oder Axolotl). Ein neues Programm braucht Saschas Ja.
- **Volle Gewichte** (BF16/safetensors) von Qwen3.8 27B oder DaisyRose fürs Training liegen **nicht** vor, nur GGUF.
  Training braucht sie (Unsloth lädt 4-Bit selbst, aber aus den HF-Gewichten). Den Download nur auf Saschas Auftrag.
- **Speicher:** QLoRA eines dichten 27B auf einer 3090 geht nur knapp und nur mit kurzen Sequenzen; lange Gespräche
  passen eher nicht. Alternative wie im Video: eine gemietete GPU. Ein Cloud-Konto legt Sascha selbst an.

## Vorschlag zur Reihenfolge

1. **Regelwerk wählen (Sascha):** eines, das heute trotz Prompt oft durchrutscht. Kandidaten: Praxistexte im
   Osteokinetics-Ton, feste Formulierungen der Patientenkommunikation, Agenten-Abläufe.
   **HWG/Compliance nie allein einer LoRA überlassen**; das prüft weiter das Hauptmodell.
2. **Erst messen, ohne Training:** 30–50 Testfälle mit Druck und langen Verläufen anlegen, dazu eine Prüfliste je
   Regel. DaisyRose bzw. Qwen 27B **mit** Regelwerk im Prompt laufen lassen und die Regelbrüche zählen. Bewertet wird
   regelweise (Claude oder ein Skript), nicht nach Gefühl.
3. **Nur wenn spürbar oft gebrochen wird:** Werkzeug und Trainingsort mit Sascha entscheiden (lokal QLoRA oder
   gemietete GPU), danach Daten erzeugen und filtern wie oben.
4. **Training** auf ganzen Gesprächen, LoRA nach GGUF umwandeln, als Variante in der Zentrale.
5. **Abnahme:** dieselben Testfälle **ohne** Regelwerk im Prompt, mit LoRA. Verglichen werden die Regelbrüche gegen
   Schritt 2. Dazu kommt eine Stichprobe, ob das Modell sonst schlechter geworden ist. Alles in `PLAN.md`
   festhalten.

## Regeln, die gelten

- **Bauen und Code:** Codex Sol auf xhigh im eigenen Worktree (Skill `codex-build`). Abnahme beim Hauptmodell gegen den
  Verifikationsplan.
- **Lokale Modelle:** nur nutzen, wenn die Zentrale sie gestartet hat. GPU-Läufe über ~15 min vorher mit Dauer
  bestätigen lassen.
- **Neues nur auf Saschas Ja:** keine neuen Programme, Umgebungen oder Modell-Downloads ohne seine Zustimmung.
  Getestete Modelle nie löschen, sondern nach `D:\LLM-lokal\Testmodelle` verschieben.
- **Trainingsdaten:** keine Patientendaten, keine Zugangsdaten. Testbelege nach `Arbeitsmaterial\Prompts`.
- **Git:** Commits und Pushes nur auf Saschas Auftrag.

## Offene Fragen an Sascha

- Welches Regelwerk zuerst, und gibt es es schon schriftlich?
- Basismodell DaisyRose oder Qwen 27B?
- Training lokal (neues Werkzeug, volle Gewichte laden) oder auf gemieteter GPU?
