# SPEC: FLYX als Starter für llama.cpp-Einträge, Kartenwechsel in den Tests (01.12.2026)

Auftrag Sascha (01.12.2026): „FLYX als Eintrag in die Zentrale aufnehmen und verschiedene Kontextfenster-Optionen
zum Auswählen gleich mit einbauen.“ Dazu: „Der Monitor bleibt an der FE, als Hauptkarte eher die Suprim nutzen.“

## Hintergrund

- FLYX v0.2.3 (`C:\LLM\runtimes\FLYX\v0.2.3\flyx-0.2.3-windows-x86_64-cuda13\bin\flyx.exe`) ist ein Sprachmodell-Server
  mit OpenAI-API, ähnlich `llama-server`. Gemessen läuft er mit Qwen Concept 27B auf der Suprim schneller beim Schreiben.
- Startzeile von Hand (funktioniert so):
  `flyx.exe serve <modelldatei> --host 127.0.0.1 --port 8116 --name <modell_id> --no-browser --no-monitor
  --no-request-log --sessions 1 --ctx 262144 --mmproj <mmproj> --drafter mtp`
  mit Umgebung `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `CUDA_VISIBLE_DEVICES=<karte>`, `HF_HUB_OFFLINE=1`.
- `GET /health` antwortet z. B. `{"status":"ok","model":"qwen-concept-27b","queued":0,"loaded":true,"load":"ready"}`.
  Solange FLYX lädt, ist `load` nicht `"ready"` bzw. `loaded` nicht `true` (genauen Wert nicht annehmen).
- FLYX belegt die Karte nicht sofort ganz: Es nimmt beim Start den freien Speicher als Budget und wächst mit langem
  Kontext hinein (128K: 17,7 GB nach dem Start, bei 256K nach 200K Token 23,3 GB). Darum ist der Bedarf im Eintrag der
  Höchstwert, nicht der Startwert.

## Umsetzung

Kein neuer `art`-Wert. Ein Eintrag mit `"art": "llamacpp"` bekommt optional `"starter": "flyx"`. Ohne das Feld (oder
mit `"starter": "llama-server"`) bleibt alles bitgenau wie bisher.

1. **Start** (`zentrale/aktionen.py`, `_llamacpp_starten`): bei `starter == "flyx"` die Startzeile
   `[programm, "serve", modelldatei, "--host", "127.0.0.1", "--port", str(port), "--name", modell_id,
   "--no-browser", "--no-monitor", "--no-request-log"]` + (`["--mmproj", mmproj]` falls gesetzt) + `argumente`
   (der gewählten Variante). Umgebung wie bisher plus `HF_HUB_OFFLINE=1` (FLYX soll nie ins Netz). Arbeitsordner,
   Log (`logs\<id>.out.log/.err.log`), `starte_losgeloest`, Kartenwahl, Startfrist: wie bei llama-server.
2. **Bereit** (Start-Warteschleife in `aktionen.py` und Zustandserfassung in `zentrale/erfassung.py`): Für
   `starter == "flyx"` gilt ein Dienst erst als bereit, wenn `/health` `status == "ok"` **und** `load == "ready"`
   meldet (fehlt `load`, reicht `loaded is True`). Für llama-server unverändert `status == "ok"`.
3. **Erkennen/Beenden**: bleibt bei `ist_llamacpp` (Programmpfad = `programm`, Kommandozeile enthält
   `--port <port>` und die Modelldatei). Prüfen, dass das für `flyx.exe` so greift; nichts lockern.
   Laufende Variante wie bisher über `kennung` in der Kommandozeile.
4. **Neuer Eintrag** in `zentrale/config.json` direkt nach `qwen-concept-27b` (Format wie die Nachbarn, Varianten je
   eine Zeile):
   - `"id": "flyx-concept-27b"`, `"art": "llamacpp"`, `"starter": "flyx"`, `"gruppe": "Sprachmodelle"`,
     `"name": "Qwen Concept 27B · FLYX · RTX 3090 Suprim"`,
     `"untertitel": "FLYX 0.2.3 · MTP · Kontext wählbar 64K / 128K / 256K · mit Bildern · fest auf der RTX 3090 Suprim"`,
     `"wofuer"`: kurz deutsch (gleiche Datei wie qwen-concept-27b, FLYX statt llama-server; auf der Suprim gemessen
     Schreiben etwa 1,2–1,6-mal so schnell, Einlesen etwa 0,7-mal; OpenAI-API auf Port 8116),
     `"farbe": "#2F6F8F"`, `"programm"`: Pfad oben, `"modelldatei": "C:\\LLM\\models\\Qwen-Concept-27B\\qwen-concept-27b-Q4_K_M.gguf"`,
     `"mmproj": "C:\\LLM\\models\\Qwen3.8-27B-GSQ-RCO\\mmproj-Qwen3.8-27B-BF16.gguf"`, `"modell_id": "qwen-concept-27b-flyx"`,
     `"port": 8116`, `"karten": ["RTX 3090"]`, `"feste_karte": 1`, `"startzeit_max_s": 180`.
   - `argumente` je Variante: `["--sessions", "1", "--ctx", "<N>", "--drafter", "mtp"]`.
   - `varianten` (`kennung` = `"--ctx <N>"`):
     `64k` „64K Kontext (ganz auf der Karte)“, N 65536, `bedarf_je_karte_mib` 20500;
     `128k` „128K Kontext“, **Standard**, N 131072, 23000;
     `256k` „256K Kontext (ab 88K im Arbeitsspeicher, 7 GB)“, N 262144, 23500.
     Eintragsweite `argumente` und `bedarf_je_karte_mib` = die der Standardvariante.
   - `bedarf_hinweis`, `argumente_grund`, `karten_grund` kurz deutsch mit Datum 01.12.2026 (Inhalt aus „Hintergrund“).
5. **Oberfläche** (`zentrale/web/app.js` u. a.): nur falls irgendwo `art` und nicht der Eintrag entscheidet und FLYX
   dadurch falsch angezeigt würde; sonst nichts ändern.

## Kartenwechsel (schon in `zentrale/config.json` erledigt, Tests ziehen nach)

Die Konfiguration im Arbeitsbaum enthält bereits den Kartenwechsel: `ninfer` fest auf Karte 1 (Suprim),
`ninfer-2` fest auf Karte 0 (FE, Monitorkarte), `qwen27-unsloth` und `daisyrose-27b` fest auf Karte 1, bei `apex-35b`
heißt die kleine Variante jetzt `128k-fe` mit `feste_karte` 0 (vorher `128k-suprim`/1), dazu Namen und Begründungen.
Acht Tests in `zentrale/tests` scheitern deshalb, weil sie die alte Zuordnung festschreiben
(`test_karten`, `test_llamacpp`, `test_ninfer2`, `test_strata`). Diese Tests an die neue Zuordnung anpassen, **ohne
ihren Zweck zu verlieren**: Wo ein Test eine Konfliktlage baut (z. B. ein anderes Modell belegt die feste Karte →
Plan muss `beenden:…` enthalten), die Lage auf die neue Karte verschieben, statt die Erwartung leer zu machen.
Testnamen dürfen umbenannt werden (z. B. `…_fest_auf_der_suprim`). Die Konfiguration selbst nicht ändern (außer
Punkt 4).

## Tests (neu, `zentrale/tests/test_flyx.py`)

- Startzeile für `starter: "flyx"` je Variante (Reihenfolge wie oben, `--mmproj` nur wenn gesetzt), Umgebung mit
  `CUDA_VISIBLE_DEVICES` = gewählte Karte, `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `HF_HUB_OFFLINE=1`.
- Ohne `starter` bleibt die llama-server-Startzeile unverändert (Gegenprobe).
- Bereitschaft: `/health` mit `load: "loading"` → nicht bereit; `load: "ready"` → bereit; llama-server-Eintrag mit nur
  `status: ok` → bereit.
- Erkennung: Prozess `flyx.exe` mit passendem Pfad, Port und Modelldatei → `flyx-concept-27b`; anderer Port oder
  anderer Pfad → keiner.
- Konfiguration: Eintrag vorhanden, drei Varianten, genau eine Standard (`128k`), Kennungen eindeutig, Port nicht doppelt
  belegt, `feste_karte` 1.
- Muster der bestehenden Tests übernehmen (Attrappen statt echter Prozesse/HTTP).

## Grenzen

- Nur `zentrale/aktionen.py`, `zentrale/erfassung.py`, ggf. `zentrale/server.py`/`zentrale/web/*` (nur wenn nötig),
  `zentrale/config.json` (nur Punkt 4), `zentrale/tests/*`. Nichts in `werkstatt/`, `gemeinsam/`, `atelier/`, `fibo/`.
- Keine neuen Pakete, keine Netzzugriffe, keine echten Prozesse starten oder beenden, keine Dateien unter `C:\LLM`.
- Oberflächentexte deutsch, aus Sicht der Nutzerin/des Nutzers.
- Nicht committen.

## Nachweis

`python -m unittest discover -s zentrale\tests` – alle grün (vorher 213 Tests, davon 8 rot wegen des Kartenwechsels).
