# KI-Zentrale: Plan, Entscheidungen und Abnahme

Stand 24.09.2026. Diese Datei ersetzt als aktive Fassung die Codex-Übergabe
`Projekte\Lokale-Wissensextraktion\auswertungen\2026-09-22-modellzentrale-bauuebergabe.md`
(deren Umfang, Sicherheitsregeln und Abnahmekriterien wurden übernommen).

## Reiter Prompts – Scheibe 3 (06.11.2026, gebaut, technische Abnahme)

Aufbauend auf Scheibe 2 (`4bc8bf46`): „Schärfen“, „Erst klären“ und „Kürzen“ mit Schreib- und Zielmodell,
aktueller Vorschau und gemeinsamer Warteschlange (`art: schaerfen`). Skill und gekürztes Material werden beim
Einreihen eingefroren; die Schärfen-Datei entsteht vor dem Warteschlangeneintrag. Antwortprüfung erhält alle
vorhandenen Platzhalter. Ordnereinträge bekommen eine neue Fassung, Sammlungseinträge ausschließlich einen
Vorschlag. Wiederholen nach einem Absturz zwischen Anhängen und Ergebnisvermerk sendet nicht erneut und
erkennt die vorhandene Fassung am Stand. Original und neue Fassung stehen nebeneinander mit Stichpunkten;
Rückfragen bleiben ohne Übernahme. Schärfen-Läufe haben keine Urteile.

Technische Prüfung: 382 Werkstatt-Tests grün (1 übersprungen), darunter zählende Fake-Schreibmodelle,
Absturz-Injektion, unveränderte Sammlung, gespeichertes Material trotz geänderter/gelöschter Quelle,
HTTP-Handler ohne Dienst und JavaScript-Bedientest mit DOM/Fake-HTTP. Keine Dienste oder echten Modellaufrufe;
keine Änderungen an echten Arbeitsdaten, Skill oder BETRIEB.md. Live-Abnahme durch Claude am 06.11.2026 abends
aus dem Worktree (Port 3897): Schärfen-Lauf „Hühnerfarm“ mit Codex Luna als Schreibmodell und lokalem Ornith als
Zielmodell (7 s), Hinweise eingearbeitet, neue Fassung in `prompt.md`, Ergebnis mit Original und neuer Fassung
nebeneinander; Nachbesserung Claude: `null`-Kind in der Ergebnisanzeige gefiltert.
Die eingefrorene Spec-Datei bleibt unverändert.

## Reiter Prompts – Scheibe 2 (06.11.2026, gebaut, technische Abnahme)

Aufbauend auf Scheibe 1 (`12b1109`): Prompt-Tests mit Feldern, Dateiinhalten und Transkriptverweisen,
Vorschau und SHA-Prüfung, Beleganlage vor dem Einreihen und gemeinsamer Warteschlange (`art: prompt`).
Antwort vor HTML/Kopf gespeichert; Wiederholen erledigt vorhandene Antworten ohne zweiten Modellaufruf.
Zustände werden im Beleg gespiegelt, unterbrochene und verwaiste Belege beim Start wiederhergestellt.
Geladener Kontext wird vor Vorschau und Senden geprüft; Fehlerlogs enthalten ausschließlich Metadaten,
Fehlerklasse und festen Code. Urteil/Notiz, Nochmal, Gesendet und Dateiabgabe im vorhandenen Reiter ergänzt.

Prüfung ausschließlich mit temporären Dateien, Fake-Anbietern und JavaScript-Bedientests (DOM/Fake-HTTP),
einschließlich exklusiv unter Windows gesperrtem Beleg, fortlaufendem Arbeitsfaden und Absturz nach Antwort.
Keine Dienste gestartet oder neu gestartet, keine echten Modellaufrufe, keine echten Arbeitsdaten verändert.
Live-Abnahme durch Claude am 06.11.2026 abends aus dem Worktree (Port 3897, eigener Promptordner, echte Sammlung
nur gelesen): Lauf „Hühnerfarm“ mit Codex Luna (12 s, Beleg mit Antwort, Luna stellte die vom Prompt verlangte
Rückfrage), Urteil und Notiz, „Gesendet anzeigen“, „Nochmal“, Transkriptwahl und Dateifeld in der Vorschau,
Zusammenfassung und Messungen unverändert. Fixrunde (Sol high): Neuladen nur bei aktiven Läufen und ohne Verlust
offener Antworten, deutsche Zustandswörter, abgesicherter Fehlerzweig der Warteschlange, Belegordner öffnen.
Damals blieb Scheibe 3 offen; ihr Baustand steht oben. Die eingefrorene Spec-Datei bleibt unverändert.

## Entscheidungen (Sascha, 23.09.2026)

1. **Zwei getrennte Apps statt einer großen:**
   - *Modellzentrale* für den Betrieb: schlank, muss immer funktionieren,
     auch während ein Video rendert.
   - *Werkstatt* für die Arbeit mit Reitern: Bild & Video, Transkription, Messungen.
   - Die Zentrale *sieht* alles, was die Karten belegt, steuert die Werkstatt aber nicht.
     Die Werkstatt fragt vor großen Aufträgen bei der Zentrale nach.
2. **Ort:** `C:\Workstation\Werkzeuge\KI-Zentrale` (wie Wissenssuche und Watch).
3. **Reihenfolge:** erst Modellzentrale, dann Werkstatt mit Transkription, danach Messungen.
4. **Technik** (Wahl Sascha überlassen): lokale Weboberfläche im Edge-App-Fenster,
   Dienst in Python nur mit Standardbibliothek, keine Installation.
5. **Wechseln:** Passt ein Modell nicht, schlägt die Zentrale vor, was weichen muss,
   und handelt erst nach Bestätigung.
6. **Alte Apps:**
   - Die Benchmark-App *GPU-Lab* wird nur als Idee übernommen und in der Werkstatt neu gebaut
     (falsche Pfade, RTX 5070 Ti fest eingetragen, letzter Eintrag 19.09.).
   - Die *Whisper Workbench* wird nicht wiederbelebt: Umgebung fehlt, für die RTX 5090 gebaut,
     Large-v3-turbo. Ihre guten Ideen wandern in den Transkriptionsreiter auf Basis von `watch`.
7. **2Wild** bleibt unverändert, ein fremdes GitHub-Projekt mit lokalen Änderungen. Keine
   Transkription oder Messung in 2Wild einbauen. Ergänzt 23.09.2026 abends: Die Werkstatt bekommt ein
   **eigenes Studio** (Stufe 3) und löst 2Wild danach ab; 2Wild selbst wird dabei nicht verändert.

## Stufe 1: Modellzentrale (fertig, abgenommen)

Abnahme am 23.09.2026, 13:17–13:25 Uhr, am echten System:

| # | Kriterium (aus der Codex-Übergabe) | Ergebnis |
|---|---|---|
| 1 | Start ohne Installation | Python-Standardbibliothek; Starter `Modellzentrale starten` |
| 2 | NInfer aus gestopptem Zustand | Bereit nach 5 s; `/v1/models` korrekt, Testantwort korrekt, 22.286 MiB auf der 3090, nur 127.0.0.1 |
| 3 | NInfer gezielt stoppen | Port 8080 danach frei |
| 4 | Ornith Q5 laden | 12 s; `ollama ps` zeigt genau `ornith-q5-128k:latest`, Kontext 131.072 |
| 5 | Q5 entladen, Q4 laden und entladen | Wechsel mit Bestätigung, Q4 in 9 s, danach `ollama ps` leer, Speicher frei |
| 6 | Konflikthinweis | Dialog mit Vorher/Nachher-Leiste; veralteter Plan wird mit 409 abgelehnt |
| 7 | DSH öffnen/vorholen | gestartet; zweiter Klick holt das Fenster in den Vordergrund |
| 8 | ComfyUI startet einmal und stoppt sicher | ComfyUI + 2Wild bereit nach 19 s; beenden, Ports 8188/3998 frei |
| 9 | 2Wild nur bei vollständigem Bestand | alle 10 Pflichtdateien geprüft; MiniMax-H3 ist inzwischen vollständig |
| 10 | GPU freigeben nur Verwaltetes | NInfer beendet, ComfyUI-Modelle entladen, Ollama-Dienst und DSH unberührt |
| 11 | Anzeige = Ports = `ollama ps` = nvidia-smi | nach jeder Aktion abgeglichen; Anzeige misst nach jeder Aktion sofort neu |
| 12 | nur lokal | alle Dienste an 127.0.0.1; fremder Host 403, Aufruf ohne Kennung 403, fremde Webseite 403 |

Zusätzlich geprüft:
- Echter Qwen-Bildauftrag (1024², 40 Schritte, 55 s). Während des Auftrags lehnt die
  Zentrale das Entladen und das Beenden ohne Bestätigung ab.
- Port 8080 durch fremdes Programm belegt: Anzeige „Port belegt“, NInfer startet nicht.
- Dunkle Darstellung und 390 px Breite.

Behobene Befunde während der Abnahme:
- Ollama 0.34 lädt Modelle in `lib\ollama\llama-server.exe`; die Belegung wird jetzt Ollama zugeordnet.
- Speicherfreigabe nach dem Entladen kommt verzögert; die Zentrale wartet darauf.
- DSH zeigt sein Fenster erst nach einigen Sekunden; die Zentrale wartet bis zu 15 s.
- Geerbte Electron-Variablen werden gestarteten Programmen nicht weitergegeben.

Abweichungen von der Codex-Übergabe:
- Ollama läuft aus der Desktop-App `%LOCALAPPDATA%\Programs\Ollama`, nicht aus
  `C:\Workstation\Tools\Ollama`; die Zentrale startet bei Bedarf die Ollama-App.
- Der Speicherbedarf ist jetzt gemessen statt geschätzt:
  - Q5: 16,2 + 12,2 GiB.
  - Q4 lädt mit Ollamas Standardkontext 32K.

## Strata-Eintrag (05.10.2026)

Umgesetzt nach der eingefrorenen `SPEC-strata.md`: optionaler Eintrag „Qwen3.8 Flash-Next · Strata“
(IQ3_XXS, 128K, Port 8095), Start mit Prüfung auf 42 GiB freien Arbeitsspeicher,
Bereitschaft und Kontext aus `/health`, gemessene Belegung auf beiden Karten,
gezieltes Beenden (Engine vor Python), Freigabe- und Platz-Pläne sowie „Chat öffnen“.
Bestehende Einträge und die Werkstatt bleiben unverändert.

Prüfung durch Codex: 32 Tests der Modellzentrale und 142 bestehende Werkstatt-Tests grün;
Strata-Systemzugriffe in den Tests gestellt. `config.json` gültig, `node --check zentrale\web\app.js` erfolgreich.
Beim Bau wurden keine Modelle oder Dienste gestartet, beendet oder neu gestartet.
Review-Runde 1: vollständig quotierte Strata-Kommandozeilen erkennen, RAM nur vor einem tatsächlichen Start prüfen und fremde Prozessnamen ohne Detailabfrage überspringen; Regressionstests ergänzt.
Danach 35 Zentrale- und 142 Werkstatt-Tests grün (von Claude selbst ausgeführt).

**Live-Abnahme 05.10.2026 (Claude), bestanden:** Zentrale neu gestartet; „Starten“ → bereit nach 24 s
(„Kontext 131.072 · Port 8095“); Belegung lila auf beiden Karten (22,6 GiB RTX 3090, 18,7 GiB RTX 3080; Bildschirm
hängt seit 05.10. an der CPU-Grafik); „Chat öffnen“ verlinkt `http://127.0.0.1:8095/`; Testfrage über die API
beantwortet; „GPU freigeben“ bot „… Strata beenden (41,4 GiB)“ an und beendete Strata in 4 s; erneuter Start
(24 s) und „Beenden“ beendeten Engine und beide Python-Prozesse in 2 s, Karten danach 0 MiB, Zustand „Aus“.
Bauprotokoll: `SPEC-strata-LOG.md`.

## Strata-Bilder und Beenden für Programme (05.10.2026)

Umgesetzt nach der eingefrorenen `SPEC-strata-bilder-dsh.md`: `strata-vision.exe` wird über den exakten
Programmpfad erkannt (ohne `vision_exe` im Engine-Ordner), seine Belegung Strata zugeordnet und nach der Engine,
vor den Python-Prozessen beendet. Strata-Untertitel enthält „Bilder“, Bedarf 23.500 MiB + 19.400 MiB.
Programme erhalten im Zustand „läuft“ zusätzlich „Beenden“ mit Bestätigungsdialog. Alle Top-Level-Fenster
der über den exakten Programmpfad ermittelten PIDs bekommen WM_CLOSE, auch unsichtbare. Nach höchstens 8 s
werden verbliebene Prozesse mit frisch geprüftem Pfad hart beendet; Abschlussprüfung höchstens 5 s, jede PID
protokolliert. Der vorhandene Serverablauf setzt bereits „stoppt“ und „wird beendet“ für Programme.

Systemzugriffe der neuen Tests sind gestellt. Keine Modelle, Dienste oder Programme beim Bau gestartet,
beendet oder neu gestartet; Werkstatt und Dateien unter `C:\LLM` unverändert. 
**Live-Abnahme 05.10.2026 (Claude), bestanden:** 45 + 142 Tests selbst ausgeführt; Zentrale neu gestartet; laufendes Strata mit Bildern komplett als Strata gezählt (22,9 GiB RTX 3090, 18,9 GiB RTX 3080, kein Rest unter „Windows & Programme“); DSH über „Öffnen“ gestartet, „Beenden“ zeigte den Dialog, 7 Prozesse bekamen WM_CLOSE, 3 hingen im Infobereich und wurden nach 8 s gezielt beendet, nach 9 s keiner mehr; Strata „Beenden“ beendete Engine, `strata-vision.exe` und beide Pythons in 4 s, Karten 0 MiB.
Nachweis durch Codex: 45 Tests der Modellzentrale (`unittest discover -s zentrale\tests -v`) und 142 Tests
der Werkstatt (`unittest discover -s werkstatt\tests`) grün, mit dem vorgegebenen Python 3.12.14.
`config.json` mit `json.load` geprüft; `node --check zentrale\web\app.js` erfolgreich. Keine funktionalen Abweichungen.

## Stufe 2: Werkstatt

Eigener Dienst (Port 3895) und eigenes Fenster, Starter `Werkstatt starten` in `C:\Workstation`;
nutzt `gemeinsam\`.

### Entscheidungen (Sascha, 23.09.2026)

1. **Hineinziehen ohne Kopie:** Das Browserfenster verrät beim Ablegen keinen Speicherort.
   Die Werkstatt liest die Markierung im Explorer und gleicht Name, Größe und Änderungszeit ab.
   Vom Desktop oder bei Mehrdeutigkeit: „Dateien wählen …“ (Windows-Dialog). Keine Kopie.
2. **watch.py bleibt unverändert** (gemeinsamer Skill). Fortschritt kommt aus `run.json`,
   der wachsenden Download-Datei und der Bildzahl.
3. **Abgebrochene Läufe** bleiben unberührt; ein neuer Versuch schreibt in `transkript-<Zeit>\`.
4. **Zusammenfassung in der Werkstatt** (ersetzt „Auswertungsmodi 1–4 bleiben bei den Agenten“):
   - Auswerter zum Anhaken, mehrere gleichzeitig zum Vergleichen: Codex, Claude, DeepSeek
     (direkt mit Saschas Schlüssel aus DSH Desktop; bis 23.09.2026 abends über OpenRouter), lokal als
     weitere Möglichkeit; OpenRouter für kostenlose Modelle.
   - Modelle je Anbieter (etwa Codex Astra/Sol/Luna) werden einmal in den Einstellungen als
     Auswerter angelegt; das Auftragsformular zeigt nur Kästchen.
   - Anweisungen sind in der Werkstatt sichtbar, bearbeitbar und ebenfalls mehrfach wählbar
     (Modell × Anweisung). Die aktive Fassung steht in der Promptsammlung.
   - Die Werkstatt macht 1, 2 und 4 als Entwürfe. Modus 3 (Bilder, OCR) und die Übernahme
     ins Wissen bleiben bei den Agenten.

### Stufe 2a: Transkription (fertig, abgenommen)

Abnahme am 23.09.2026, 14:28–14:47 Uhr, am echten System:

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Datei hinzufügen, Modus 0 | 7-min-Datei: Prüfsumme, Verweis in `quelle\source.json` (keine Kopie), 420 s Ton in 20 s auf beiden Karten |
| 2 | YouTube, Modus 0b | 10,5-min-Video: Download 22 s (81 MB), Transkript 23 s, 228 Originalbilder; Sprache aus der YouTube-Angabe |
| 3 | Erledigtes überspringen | YouTube sofort beim Hinzufügen (Video-ID); lokale Datei über Prüfsumme; reine Tondatei in 0b mit Hinweis „keine Bilder“ |
| 4 | Hineinziehen | im Explorer markierte Datei per Name/Größe/Zeit gefunden; nicht markierte Datei als „nicht zugeordnet“ gemeldet |
| 5 | Dateien wählen | Windows-Dialog erscheint im Vordergrund; Abbrechen fügt nichts hinzu |
| 6 | Abbrechen | alle vier watch-Prozesse (Starter, Hauptprozess, zwei Worker) beendet, Speicher frei, Anmeldung gelöst |
| 7 | Wiederholen | neuer Lauf in `transkript-2026-09-23-143901\`, abgebrochener Teil unberührt |
| 8 | Warten auf Platz | Test-Anmeldung belegt fast alles: Auftrag wartet mit Begründung, startet nach Freigabe sofort |
| 9 | Ornith Q5 geladen | 5,6 + 7,1 GiB frei: Werkstatt verteilt auf beide Karten (je 2,3 GiB gemessen); Zentrale-Plan für NInfer nennt die Transkription und schiebt nichts dazwischen |
| 10 | Anzeige in der Zentrale | Worker erscheinen als „Transkription (watch)“ auf der richtigen Karte, Rest der Anmeldung als „Transkription (angemeldet)“ |
| 11 | nur lokal | beide Dienste an 127.0.0.1; fremder Host, fehlende oder fremde Kennung, fremde Webseite: 403 |
| 12 | Zentrale-Kriterien 6, 11, 12 erneut | veralteter Plan 409; Anzeige nach jeder Aktion frisch; Sicherheitsprüfungen wie oben |

Gemessen: Whisper Medium float16 braucht 2,4–2,5 GiB je Worker (Werkstatt plant 2,8 GiB plus
768 MiB Reserve der Zentrale). 10,7 min Ton: beide Karten 19 s, zwei Worker auf einer Karte 31 s.

Nachgeprüft 23.09.2026, 15:45–15:55 Uhr (mit Test-Arbeitsordner, danach zurückgestellt):
- Warteschlange: Anhalten (nichts beginnt), Verschieben, Modus 0 → 0b, Entfernen, Fortsetzen,
  Wiederholen, Erledigte entfernen.
- Dienst mitten in der Transkription neu gestartet: alle sieben Prozesse des Auftrags beendet (keine
  Waisen), Auftrag „abgebrochen“, Anmeldung in der Zentrale nach 60 s abgelaufen.
- Ganzen Ordner abgelegt: Medien samt Unterordner in natürlicher Reihenfolge, andere Dateien ignoriert.
- Lange Videos: mit 240-s-Fenstern und einem Bild je Sekunde wurden Fenster über 240 Bildern
  halbiert, 815 Bilder, Abdeckung lückenlos.
- Starter ohne Fenster meldet Fehler als Text statt mit einem Meldungsfenster, das Skripte blockiert.

Umsetzung:
- Neue Schnittstelle der Zentrale: `POST /api/platz` (frischer Stand je Karte, mit Bedarf
  prüfen und anmelden in einem Schritt, sonst 409 mit Begründung), `/api/platz/halten`,
  `/api/platz/freigeben`. Anmeldungen verfallen nach 60 s ohne Lebenszeichen und zählen in
  den eigenen Plänen der Zentrale mit.
- Kartenwahl: zwei Karten nur, wenn jede beide Worker tragen könnte (watch legt Abschnitte
  abwechselnd auf die Karten, kurzzeitig auch beide auf eine). Stark ausgelastete Karten
  nachrangig. Quellen bis 6¼ min: ein Worker.
- watch läuft in einer eigenen Windows-Prozessgruppe: Abbrechen beendet genau diese Gruppe;
  endet der Dienst, endet sie mit.
- Lokale Dateien: `Arbeitsmaterial\watch\<Dateiname> [datei-<Prüfsumme>]`, Benennung aus watch.
- Lange Videos: Bilder in 30-min-Fenstern; mehr als 240 Bilder in einem Fenster → Fenster halbieren.

### Stufe 2b: Zusammenfassung (fertig, abgenommen; Claude angemeldet, DeepSeek direkt)

Abnahme am 23.09.2026, 14:55–15:05 Uhr, am echten System:

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Auswerter und Anweisungen als Kästchen, mehrere zugleich | 2 × 1 und 1 × 2 gestartet; jede Kombination eine eigene Fassung |
| 2 | Codex (Astra/Sol/Luna …) | Modellliste und Denkstufen kommen aus der Codex-App; Sol mittel 16 s, Luna niedrig 57 s für 10,5 min Video; Anmeldung der App genutzt |
| 3 | lokal | Ornith Q5: Kurzfassung 26 s, gezielte Frage 8 s, ausführliche Analyse 34 s; `keep_alive -1`, Modell bleibt geladen |
| 4 | nie gleichzeitig mit Whisper | Transkription wartete „bis die lokale Zusammenfassung fertig ist“ und lief danach; zweite lokale Fassung wartete auf die erste |
| 5 | Anweisungen sehen, ändern, neu, löschen | Abschnitt „Werkstatt: Anweisungen für Zusammenfassungen“ in der Promptsammlung; veralteter Stand 409, `~~~` abgewiesen; nach Anlegen+Ändern+Löschen Datei Byte für Byte wie vorher |
| 6 | Vergleich | Fassungen nebeneinander oder untereinander, mit Dauer, Token, ggf. Kosten; Datei öffnen, Kopieren |
| 7 | Ablage | `<Videoordner>\zusammenfassungen\<Anweisung> – <Auswerter>.md` mit Kopf (Quelle, Modell, Stufe, Anweisungsstand, Dauer, „Entwurf, nicht geprüft“) |
| 8 | Claude | eingebaut; Kommandozeile ist außerhalb der App **nicht angemeldet** – Werkstatt zeigt den Anmeldebefehl |
| 9 | OpenRouter | über den API-Schlüssel angeschlossen; kostenlose Modelle laufen (siehe Nachtrag), DeepSeek braucht **Guthaben** (402) – Werkstatt zeigt den Grund |

Befunde:
- Codex liest seine globale `AGENTS.md` trotz `--ignore-user-config` mit (abschaltbar nur mit eigenem
  Codex-Ordner ohne Anmeldung). Deshalb bekommen alle Auswerter denselben „Rahmen“ (eigenständige
  Textaufgabe, keine Dateien/Werkzeuge/Gedächtnis). Codex läuft nur mit Leserechten.
- Claude wird ohne Werkzeuge, ohne Einstellungen und ohne MCP gestartet (`--bare` scheidet aus, es
  verlangt einen API-Schlüssel statt der Anmeldung).
- Cloud-Fassungen laufen zu zweit parallel; lokale nur einzeln und nie neben Whisper.
- Zu lange Transkripte werden je Auswerter vorab abgelehnt (Kontext aus der Modellliste, gut 3 Zeichen je Token).

Nachtrag 23.09.2026, 15:05–15:13 Uhr – **OpenRouter über den API-Schlüssel angeschlossen:**
- Der Schlüssel ist gültig, das Konto hat aber kein Guthaben (0 $). Bezahlte Modelle (DeepSeek)
  bleiben deshalb gesperrt, mit Begründung; Guthaben kauft nur Sascha.
- Kostenlose Modelle (`…:free`, `openrouter/free`) sind sofort nutzbar. Die Werkstatt listet
  21 kostenlose Textmodelle und DeepSeek, kostenlose zuerst.
- Echte Fassung: Nemotron 3 Super (kostenlos) in 86 s, 12.601 Token, 0 $.
- Qwen3.8 27B (kostenlos) war beim Anbieter dauerhaft ausgelastet (429). Die Werkstatt versucht
  nach 20, 45 und 90 s erneut und meldet dann verständlich; „Wiederholen“ später.
- Beim Gratis-Router wird das tatsächlich antwortende Modell im Dateikopf festgehalten.

Nachtrag 23.09.2026, 19:05 Uhr – **Claude-Anmeldung kam nie an:**
- Die Claude-App ist ein Store-Paket. Ihr `%APPDATA%\Claude` liegt in Wirklichkeit unter
  `%LOCALAPPDATA%\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude` und erscheint unter `%APPDATA%`
  nur für Programme, die aus der App gestartet wurden. Der alte Befehl lief deshalb in normaler PowerShell
  ins Leere, und eine selbst gestartete Werkstatt hätte Claude gar nicht gefunden.
- Die Anmeldung in der Claude-App gilt nicht für die Kommandozeile: `~\.claude\.credentials.json`
  enthielt nur Plugin-Anmeldungen, `auth status` meldete „nicht angemeldet“.
- Behoben: Die Werkstatt sucht `claude.exe` zuerst im Paketordner und zeigt diesen Pfad an.
  Claude (Anmeldeprüfung und Fassungen) startet ohne `CLAUDE*`/`ANTHROPIC*`-Variablen einer App-Sitzung.
- Sascha hat sich angemeldet (normale PowerShell,
  `& "$env:LOCALAPPDATA\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude\claude-code\<Version>\claude.exe" auth login`):
  `auth status` = angemeldet, Abo (Max). Echte Fassung Sonnet 5: 17 s.
- Im Abo meldet Claude nur einen rechnerischen API-Preis; die Werkstatt zeigt dann keine Kosten.
  Token zählen jetzt auch die zwischengespeicherte Eingabe mit.

Nachtrag 23.09.2026, 19:10 Uhr – **DeepSeek direkt statt über OpenRouter** (Entscheidung Sascha):
- Sascha hat einen eigenen DeepSeek-Schlüssel, er liegt in DSH Desktop (`~\.dsh\.credentials.yaml`,
  Eintrag `DEEPSEEK_API_KEY`). Die Werkstatt liest ihn dort nur, keine Kopie. Geprüft: gültig, 19,36 $ Guthaben.
- Neuer Anbieter „DeepSeek“: Modelle `deepseek-flash` und `deepseek-v4-pro` (je 1 Mio. Token Kontext),
  Denkstufe ohne Nachdenken (`thinking: disabled`), niedrig, hoch (Standard), maximal (`reasoning_effort`).
  Guthabenprüfung über `/user/balance`, bei Überlastung (429/503) drei neue Versuche wie bei OpenRouter.
- Kosten rechnet die Werkstatt aus der Preisliste in `werkstatt\config.json` (Stand 23.09.2026;
  Hauptzeit Mo–Fr 01–04 und 06–10 Uhr UTC voller Preis, sonst halber Preis).
- OpenRouter nur noch für kostenlose Modelle (`praefixe` leer); der Auswerter „OpenRouter · DeepSeek“
  ist ersetzt durch „DeepSeek · Flash“ und „DeepSeek · V4 Pro“. OpenRouter-Guthaben ist nicht mehr nötig.
- Echte Fassungen (Kurzzusammenfassung, 7,5-min-Transkript, abends = halber Preis):
  Flash 48 s, 15.009 Token, 0,0078 $; V4 Pro 105 s, 10.567 Token, 0,0172 $.
- Tests: `werkstatt\tests\test_deepseek.py` (Kosten, Schlüssel, Katalog, Denkstufen, Wiederholung).

### Stufe 2c: Bild & Video und Messungen (fertig, abgenommen)

Abnahme am 23.09.2026, 15:15–15:55 Uhr, am echten System:

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | 2Wild einbetten | 2Wild setzt keine Sperre gegen Einbetten: läuft vollständig im Reiter (Rahmen), dazu Knöpfe „Studio im eigenen Fenster“, „ComfyUI öffnen“ |
| 2 | Zustand echt | Werkstatt fragt Ports 3998/8188 und ComfyUI-Warteschlange ab; aus → Hinweis „in der Modellzentrale starten“; Starten und Beenden bleiben in der Zentrale (mit Platzprüfung) |
| 3 | Transkriptionstempo automatisch | aus 205 `run.json`: Medium 2 Karten 30,8×, eine Karte 2 Worker 21,4×, ein Worker 20,0× Echtzeit (Median); Läufe mit < 40 Wörtern/min (Musik, Stille) als „wenig Sprache“ gekennzeichnet, nicht im Median |
| 4 | Bild/Video aus 2Wild-Historie | `data\jobs.json` nur lesend, ohne Prompts: Qwen-Bild ~55 s, MiniMax-Video 20 Schritte ~10 min; ComfyUI-Verlauf, solange es läuft |
| 5 | Zusammenfassungen | Dauer, Token/s und Kosten je Auswerter (Kosten nur, wo der Anbieter sie meldet) |
| 6 | LLM-Messlauf per Knopf | fester Text (`werkstatt\messtext.txt`, 1.184 Token), Aufwärmen, eindeutige Kennung gegen Zwischenspeicher, 256 Token, Temperatur 0, Sensor-Spitzen je Karte; nie neben Whisper |
| 7 | GPU-Lab historisch | 141 Läufe einmalig übernommen (`werkstatt\daten\messungen-historisch.json`), 20 Vergleichsgruppen; zweite Übernahme wird abgewiesen |
| 8 | GPU-Lab stillgelegt | lief nicht, keine Verknüpfung; `Dashboard-starten.cmd` → `.stillgelegt`, Notiz `STILLGELEGT.md`; Datenbank unverändert |

Messwerte LLM-Messlauf (23.09.2026, Mittel aus 2–3 Läufen):

| Modell | Laufzeit | Prefill tok/s | Decode tok/s | Erste Antwort |
|---|---|---|---|---|
| Ornith 1.5 Q4 (beide Karten) | Ollama 0.34, `num_batch 256` | 1.530–2.700 | 154 | 0,45–0,8 s |
| Ornith 1.5 Q5 (beide Karten) | Ollama 0.34, `num_batch 256` | 1.620–2.610 | 147 | 0,46–0,75 s |
| Qwen3.8 27B (RTX 3090) | NInfer MTP | 895–914 | 62–70 | 1,4 s |

**Befund Ollama (wichtig):** Mit Standard-Stapelgröße stürzt der Modellprozess von Ornith (Q4 und
Q5) bei Eingaben ab etwa 1.000 Token sporadisch bis regelmäßig ab („CUDA error: an illegal memory
access“ in llama.cpp `mmq.cu`, beide Karten, MoE). Gemessen: Standard 6/12 bzw. 3/6 Abstürze,
`num_batch 256` 0/12 bzw. 0/6. Deshalb:
- Die Zentrale lädt beide Ornith-Einträge mit `ollama_optionen: {num_batch: 256}` (`zentrale\config.json`).
- Die Werkstatt schickt dieselbe Option bei Zusammenfassungen und Messläufen mit; das Modell wird
  dabei nicht neu geladen (geprüft über `/api/ps`).
- Stürzt der Prozess trotzdem ab, versucht die Werkstatt es einmal erneut.
- Andere Programme, die Ornith ohne diese Option ansprechen, lassen Ollama mit Standardwerten neu
  laden und sind wieder absturzgefährdet. Dauerhaft ließe sich das nur im Modelfile festlegen
  (`PARAMETER num_batch 256`), das hieße, die Ollama-Modelle zu ändern – Entscheidung Sascha.

## Stufe 3: Eigenes Studio (3a Bilder, 3b Videos, 3d Stellen verbessern, 3e Charakterblatt, große Formate und Turbo, 3f Freistellen, Hochskalieren und Rezepte, 3g Details auffrischen fertig und abgenommen; 3h Handbuch STUDIO.md und Skill fertig; 3i Figuren und Logos als Vorschläge fertig; 3j Moodboards fertig; 3k durchsichtiger Hintergrund, Banner und schneller rechnen fertig; 3l INT8, schnelles Freistellen, Stelle per Wort, Pose und Ausformulieren fertig; 3m Videos weiterführen fertig; 3c 2Wild stillgelegt)

Übergabe 23.09.2026, 18:30 Uhr, Wunsch Sascha: Das Bild- und Videostudio soll besser werden.
Prompts sollen **zusammen mit den Bildern und Videos gespeichert** werden, damit man sie für ein
neues Bild oder Video wiederverwenden kann. Vorbild ist die frühere „Higgsfield-Ansicht“.

Befunde (nur gelesen, nichts geändert):
- **Frühere Lösung gefunden:** `C:\Users\sasch\OneDrive\Skills\Higgflield Replacement\Claude Skill ersetzt Higgsfield.md`
  (09.08.2026) mit der Bauanleitung für
  - *media-skill* (kie.ai, Cloud, Abrechnung pro Nutzung): Ablage `~/Medien/JJJJ-MM-TT-projekt/` plus
    `meta.json` je Ordner mit Zeit, Datei, Typ, Modell, **Prompt**, Credits und Euro;
  - *Mediengalerie* `galerie.py` → `galerie.html`: Raster mit Vorschau, unter jeder Kachel Prompt,
    Modell, Kosten, Projekt und Datum, Filter nach Typ und Modell, Suche, Gesamtkosten oben, neueste zuerst.
  - Die Skripte liegen noch in `C:\Users\sasch\OneDrive\Claude\claude-skills\media-skill\`
    (`scripts\galerie.py`, `scripts\kie.py`). Die damals erzeugten Medien (`~/Medien`) sind verloren
    (weder in OneDrive noch im Wiederherstellungsbestand). Der Skill ist nicht aktiv.
- **2Wild heute:** speichert Prompt, Einstellungen und Ergebnis je Auftrag in `data\jobs.json` und hat
  „Use this again“. Schnittstelle: `GET /api/jobs`, `/api/view`, `POST /api/generate`, `/api/chain`,
  `/api/cancel`, `/api/forget`. Lücken: Nach „forget“ ist der Prompt weg; neben den Dateien steht
  nichts; im Ausgabeordner `ComfyUI\output\gencenter` liegen 24 Dateien, in `jobs.json` nur 5 Aufträge.
  ComfyUI schreibt den Arbeitsablauf samt Prompt in die PNG-Metadaten.

Vorschlag Claude (noch **nicht** entschieden):
- In der Werkstatt bauen, 2Wild bleibt unverändert (Entscheidung 7 oben).
- Zu jedem fertigen Bild und Video schreibt die Werkstatt eine `<datei>.json` daneben: Prompt,
  Negativ-Prompt, Variationsnummer, Modell, Modus, Größe, Schritte, Dauer, Datum, Referenzbilder.
  Ältere PNGs: Prompt aus den ComfyUI-Metadaten lesen, soweit vorhanden.
- Bibliothek im Reiter Bild & Video: Raster, neueste zuerst, Filter Bild/Video/Modell, Suche in Prompts,
  Großansicht mit allen Einstellungen; „Prompt kopieren“, „Nochmal (neue Variation)“,
  „Mit Änderungen …“, „Zu Video“ – gestartet über die Schnittstelle von 2Wild, nie neben einer
  Transkription (gemeinsame GPU-Sperre).

Antworten Sascha (23.09.2026, abends):
- Frage 3: **eigene Projektordner.**
- Frage 2: Cloud (kie.ai) **eventuell später**. Schlüssel liegt unter `00_Secrets\agenturos\secrets\kie.env`
  (Stand 09.08.2026, Guthaben ungeprüft); auch `fal.env` ist vorhanden. Datenformat soll Cloud später aufnehmen können.
- Frage 1: nach der Übersicht unten entschieden: **C, eigenes Studio in der Werkstatt.**

Befunde zu Frage 1 (nur gelesen, 23.09.2026):
- 2Wild (tonyd2wild, MIT-Lizenz: Ändern und Übernehmen erlaubt) wurde am 20.09.2026 veröffentlicht:
  3 Commits an einem Tag, seitdem keine Änderung. Lokal nur flach geklont (1 Commit).
- Unsere lokalen Änderungen: `server.py` +136 Zeilen (Multi-GPU-Knoten, CFG 1.0), `index.html` +23
  (Qualität „Max“ als Standard, native Videogrößen). Jedes Update von 2Wild müsste dagegen abgeglichen werden.
- 2Wild ist eine Einzeldatei-App (Server 1.706 Zeilen, Oberfläche 996), englisch, mit Pillow für den
  Schritt Bild → Video. Es behält höchstens 200 Aufträge; „Remove“ löscht den Prompt. `jobs.json` enthält
  derzeit nur noch 2 Aufträge zu 24 Dateien.
- Ausgabe fest in `ComfyUI\output\gencenter\` (Präfix im Code von 2Wild). ComfyUI kann per
  `--output-directory` in einen anderen Ordner schreiben; die Zentrale startet ComfyUI (`zentrale\aktionen.py`).
- Alle 16 PNGs tragen den ComfyUI-Arbeitsablauf samt Prompt in den Metadaten, die Videos ebenso
  (MP4-Metadaten). Die Bibliothek kann damit auch alte Dateien ohne 2Wild-Auftrag erschließen.
- 2Wild kennt die GPU-Sperre der Werkstatt und die Platzprüfung der Zentrale nicht.

Optionen zu Frage 1:

| | A: Werkstatt-Bibliothek, 2Wild bleibt Generator | B: 2Wild umbauen | C: eigenes Studio in der Werkstatt |
|---|---|---|---|
| Bedienung | zwei Bereiche: Erstellen (2Wild, englisch) und Bibliothek (deutsch) | eine Oberfläche, englisch | eine Oberfläche, deutsch |
| Projekt vor dem Erstellen wählen | nein, danach einsortieren | ja | ja |
| „Mit Änderungen …“ | braucht ein eigenes Formular (= Teil von C) | ja | ja |
| Schutz vor Kollision mit Transkription | nur für Aufträge aus der Bibliothek | müsste in 2Wild eingebaut werden | vollständig |
| Aufwand | mittel | mittel, in fremdem Code | groß (vier Arten: Bild, Bild bearbeiten, Video aus Bild, Video mit Referenz) |
| Risiko | gering, 2Wild bleibt Rückfall | Entscheidung 7 fällt, Umbau einer fremden Einzeldatei | Nachbau muss 2Wilds abgestimmte Einstellungen treffen; 2Wild bleibt bis zur Abnahme |

Empfehlung Claude war: C, mit A als Zwischenschritt; B nicht. Entscheidung Sascha: C.

Aufteilung (jeder Teil wird einzeln gebaut, abgenommen und erst dann der nächste begonnen):
- **3a Bilder:** Studio-Bereich im Reiter Bild & Video: Projekt wählen oder anlegen, Prompt,
  Negativ-Prompt, Format, Qualität, Variationsnummer, optional Referenzbilder (Bild bearbeiten).
  Ergebnis direkt im Projektordner, daneben `<datei>.json` mit allen Einstellungen. Bibliothek: Raster,
  neueste zuerst, Filter (Bild/Video, Projekt, Modell), Suche in Prompts, Großansicht, „Prompt kopieren“,
  „Nochmal“ (gleiche Variationsnummer), „Variation“ (neue Nummer), „Mit Änderungen …“ (Formular vorbefüllt),
  „In Projekt verschieben“, „Ordner öffnen“. Die 24 vorhandenen Dateien werden erschlossen (Prompt aus
  den Metadaten).
- **3b Videos:** Text → Video, Bild → Video (Start-/Endbild), Video mit Referenz (Personen, Clips),
  „Zu Video“ aus einem Bild der Bibliothek.
- **3c 2Wild stilllegen** wie GPU-Lab, sobald 3a und 3b abgenommen sind: nicht mehr einbetten, nicht
  mehr starten; Dateien von 2Wild bleiben unverändert.
- **Später, nur auf Wunsch:** Cloud (kie.ai) in dieselbe Bibliothek, mit Kosten je Datei.

Technischer Ansatz:
- Die Werkstatt spricht ComfyUI direkt an (`/prompt`, `/history`, `/queue`, `/view`, `/upload/image`,
  `/interrupt`, installierte Modelle). Die Arbeitsabläufe entstehen nach dem Vorbild von 2Wild (MIT,
  Herkunft im Code vermerkt), samt unserer Anpassungen: Diffusionsmodell auf gpu:0, Text-Encoder und VAE
  auf gpu:1, CFG 1.0, „Max“ = 40 Schritte als Standard, native Videogrößen.
- Ablage `C:\Workstation\Arbeitsmaterial\Studio\<Projekt>\`: Die Zentrale startet ComfyUI mit
  `--output-directory` auf diesen Ordner, der Auftrag gibt `<Projekt>/…` als Präfix mit. Keine Kopien.
  Solange 2Wild noch läuft, landet dessen Ausgabe in `Studio\gencenter` (Projekt „Aus 2Wild“); die 24
  vorhandenen Dateien werden dorthin verschoben, damit 2Wilds Verweise gültig bleiben.
- Vor jedem Auftrag: ComfyUI muss laufen (Starten/Beenden bleibt in der Zentrale), Platz über
  `/api/platz`, und die gemeinsame GPU-Sperre: nie neben einer Transkription oder lokalen Zusammenfassung.
- Fortschritt zunächst aus Warteschlange und gemessener Dauer (Qwen-Bild ~55 s), ohne Websocket.
- Nur Standardbibliothek: Zuschneiden für „Zu Video“ im Browser oder mit ComfyUI-Knoten, nicht mit Pillow.

Abnahme 3a (Entwurf): echtes Bild in ein neues Projekt; Datei und `.json` im Projektordner, sonst nirgends;
„Nochmal“ ergibt dasselbe Bild, „Variation“ ein neues; „Mit Änderungen“ übernimmt alle Einstellungen;
Bild bearbeiten mit Referenz; Auftrag wartet während einer Transkription und startet danach; alte 24 Dateien
mit Prompt in der Bibliothek; Suche und Filter; 2Wild unverändert (`git status` wie vorher) und weiter nutzbar.

### Stufe 3a: Bilder und Bibliothek (fertig, abgenommen)

Go Sascha 23.09.2026, 19:25 Uhr; Ort `C:\Workstation\Arbeitsmaterial\Studio` (Vorschlag, ohne Einwand).
Abnahme am 23.09.2026, 19:55–20:12 Uhr, am echten System (Testprojekt „Werkstatt-Abnahme“, neutrale Motive):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Echtes Bild in ein neues Projekt | Projekt über „Neu …“ angelegt; Qwen 1328², 40 Schritte: 85 s (erstes Bild inkl. Laden), danach 74–77 s |
| 2 | Datei und `.json` nur im Projektordner | `Studio\Werkstatt-Abnahme\Bild_00001_.png` + `.json`; alter ComfyUI-Ausgabeordner leer; Einstellungen zusätzlich im PNG („werkstatt“) |
| 3 | „Nochmal“ = dasselbe Bild | neu gerechnet: Bilddaten Byte für Byte gleich wie das Original |
| 4 | „Variation“ = neues Bild | neue Nummer, neues Bild (75 s) |
| 5 | „Mit Änderungen“ | Art, Projekt, Prompt, Qualität, feste Nummer, Vorlagen übernommen; bei altem 2Wild-Bild 1024² als eigene Größe, Nummer 42 |
| 6 | Bild bearbeiten | Vorlage aus der Bibliothek („Als Vorlage“, per `[output]`, keine Kopie): 57 s; Vorlage von außerhalb hochgeladen: 32 s (20 Schritte) |
| 7 | Nie neben einer Transkription | Testton transkribiert, Bildauftrag zeigte „Wartet auf die Grafikkarten …“ und startete direkt danach |
| 8 | Alte Dateien mit Prompt | alle 26 (24 aus 2Wild, 2 ComfyUI-Tests) aus PNG-/MP4-Metadaten bzw. 2Wild-Aufträgen erschlossen, `.json` angelegt |
| 9 | Suche und Filter | Suche in Prompts, Projekt, Bild/Video; Mehrfachauswahl verschieben (hin und zurück), Papierkorb mit Rückfrage |
| 10 | 2Wild unverändert und nutzbar | `git status` wie vorher; 2Wilds Ansicht liefert die umgezogenen Dateien aus `Studio\gencenter` |
| 11 | nur lokal, nur Studio | Dateien nur aus dem Studio-Ordner (Pfadausbruch 404, `.json` 404); Videos mit Teilbereichen (206) |

Umsetzung:
- `werkstatt\studio.py` (Arbeitsabläufe nach 2Wild, MIT; Aufträge; Bibliothek; PNG-/MP4-Metadaten),
  `werkstatt\web\studio.js`, Reiter Bild & Video mit Umschalter „Studio | 2Wild (alt)“.
- Zentrale: ComfyUI startet mit `--output-directory C:\Workstation\Arbeitsmaterial\Studio`
  (`ausgabe_ordner` in `zentrale\config.json`); `/api/platz` liefert zusätzlich `verbraucher` je Karte,
  damit die Werkstatt ComfyUIs eigene Belegung anrechnen kann. Die 24 Dateien aus
  `ComfyUI\output\gencenter` und zwei ComfyUI-Testbilder wurden nach `Studio\` verschoben (keine Kopie).
- `gemeinsam\winapi.in_papierkorb` (SHFileOperation mit Rückholbarkeit).
- Messungen: Studio-Aufträge je Art, Größe und Schritten (Median der echten Rechenzeit).
- Tests: `werkstatt\tests\test_studio.py` (Namen, Pfade, Abläufe, Metadaten, Platz, Bibliothek, Aufträge).

Befunde:
- Grafikspeicher gemessen (nvidia-smi, alle 2 s): Qwen-Bild 1328², 40 Schritte belegt in ComfyUI
  ~14,7 GiB auf der 3090 und nur kurz ~1,3 GiB auf der 3080 (Text-Encoder). Studio plant deshalb 16 + 2 GiB
  (`studio.bedarf_mib`); die Zentrale plant für Bild & Video weiter 20 + 16 GiB (Videos).
- ComfyUI hält nach einem Bild ~13,6 GiB auf der 3090; „GPU freigeben“ in der Zentrale entlädt sie.
- ComfyUI nimmt einen identischen Auftrag aus seinem Zwischenspeicher (nur den jeweils letzten) und
  liefert die vorhandene Datei. Das Studio legt dann keine Kopie an und meldet „Genau dieses Bild gibt es
  schon“; ist die Datei inzwischen verschoben, speichert es sie neu (unbekannte Eingabe an SaveImage).
  Gefunden, weil der erste Test die Begleitdatei des Originals überschrieb (behoben, wiederhergestellt).
- Rechenzeit 1328², 40 Schritte: Median 76 s (4 Läufe); 12 Schritte 28 s. Die Zeitschätzung lernt daraus.

Entschieden (Sascha, 23.09.2026): Testprojekt `Studio\Werkstatt-Abnahme` (7 Bilder) bleibt.

### Stufe 3b: Videos (fertig, abgenommen)

Befunde (nur gelesen, 23.09.2026):
- 2Wild baut Videos mit MiniMax-H3 in zwei Abläufen: `fl2va` (aus Text, oder mit Start- und optional
  Endbild) und `ref2va` (bis 9 Referenzbilder, bis 3 Clips à 2–15 s, Ton des ersten Clips wählbar,
  „ref_image_size“ normal/max). Diffusionsmodell gpu:0, Encoder (Qwen3-VL-32B NVFP4) und beide VAEs gpu:1.
  Bis 8 Schritte hängt 2Wild die Turbo-LoRA an (fl2v: 8-Schritt, ref2v: 4-Schritt), darüber nie.
- Qualitäten: Schnell 4 · Schnell+ 6 · Schnell beste 8 (mit Turbo) · Mittel 12 · Gut 16 · Beste 20.
  Längen 124/192/243/311/362 Bilder = 5/8/10/13/15 s bei 24 fps (Raster 17n+5). Formate 960×544,
  544×960, 704×704 (schneller) und nativ 1344×768, 768×1344, 992×992.
- Ton: H3 spricht selbst; gesprochene Zeilen stehen im Prompt als `<d>[Deutsch] …</d>`. Tipps aus 2Wild:
  etwa 20–24 gesprochene Wörter je 8 s, „scharf“ verlangen (Wörter wie Körnung, Dunst, weich machen weich).
- Das Startbild zieht MiniMax ohne Rücksicht auf das Seitenverhältnis auf das Videoformat (nur das
  Endbild wird mittig beschnitten). 2Wild schneidet deshalb vorher mit Pillow zu. Das Studio erledigt
  das ohne Zusatzpaket mit ComfyUIs `ImageScale` (Mittenbeschnitt) im Ablauf.
- `LoadVideo` kennt wie `LoadImage` die Form `<pfad> [output]`: Bilder und Clips aus der Bibliothek
  gehen ohne Kopie; Dateien von außerhalb lädt ComfyUI in seinen Eingangsordner.
- Gemessen bisher nur ein 2Wild-Video: 960×544, 5 s, 8 Schritte (Turbo) 139 s; 20 Schritte laut
  2Wild-Verlauf ~10 min. Grafikspeicher für Videos noch nicht gemessen (Zentrale plant 20 + 16 GiB).

Plan:
1. Formular: Art in zwei Gruppen, Bild (neues Bild, bearbeiten) und Video (aus Text, aus Bild,
   mit Referenz). Für Video: Format, Länge, Qualität, Variationsnummer; „aus Bild“ mit Startbild und
   optionalem Endbild; „mit Referenz“ mit Bildern und Clips, „wie genau kopieren“ und „Ton des ersten Clips“.
   Vorlagen jeweils aus der Bibliothek oder „Aus Datei …“. Hinweise zu gesprochenen Zeilen und Schärfe.
2. Bibliothek: bei Bildern „Zu Video“ (Formular auf „Video aus Bild“, Format passend zum
   Seitenverhältnis, Hinweis bei Beschnitt); bei Videos „Nochmal“, „Variation“, „Mit Änderungen“.
   Videokacheln mit Länge; Großansicht mit Länge, Ton, Vorlagen.
3. Ablauf: `werkstatt\studio.py` bekommt die beiden Video-Abläufe nach 2Wild (Turbo-Regel, Geräte,
   `ImageScale` für Start-/Endbild), SaveVideo nach `<Projekt>/Video`. Begleitdaten wie bei Bildern,
   zusätzlich eingebettet im MP4 („werkstatt“). Alte 2Wild-Videos bekommen die genaue Art (Text/Bild/Referenz).
4. Grafikkarten: gleiche Sperre und Platzfrage wie bei Bildern; Bedarf für Videos beim ersten Lauf messen
   und eintragen. Zeitschätzung aus eigenen Läufen (Schritte × Pixel × Länge).
5. Messungen: Video-Aufträge mit Format, Länge und Schritten.

Standardwerte (änderbar, das Formular merkt sich die letzte Wahl): 5 s, Breit 16:9 (960×544), „Beste“ (20).

Go Sascha 23.09.2026, 20:15 Uhr. Abnahme am 23.09.2026, 20:37–21:02 Uhr, am echten System
(Testprojekt „Werkstatt-Abnahme“, neutrale Motive, 5-s-Videos 960×544):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Video aus Text | 8 Schritte (Turbo): 136 s, Schätzung 140 s; Begleitdatei + Einstellungen im MP4 („werkstatt“) |
| 2 | „Zu Video“ aus der Bibliothek | quadratisches Bild, Format automatisch 1:1; auf 16:9 umgestellt: Hinweis „wird mittig zugeschnitten“, erstes Videobild mittig beschnitten, nicht verzerrt; Vorlage per `[output]`, keine Kopie; 137 s |
| 3 | Video mit Referenzbild | Hund aus der Bibliothek, 4 Schritte (Turbo-LoRA ref2v): 84 s, Aussehen erhalten |
| 4 | „Nochmal“ = gleiches Video | Bild- und Tondaten (mdat) Byte für Byte gleich, auch nach Neustart von ComfyUI (ebenso ein Bild) |
| 5 | „Variation“ | neue Nummer, anderes Video (123 s) |
| 6 | „Mit Änderungen“ | Art, Format, Qualität, Länge, feste Nummer, Startbild samt Beschnitt-Hinweis übernommen |
| 7 | Abbrechen | ComfyUI stoppt am Ende des Rechenschritts (~5 s); Kachel „Wird abgebrochen …“, erst danach Sperre und Anmeldung frei |
| 8 | Wartet neben Transkription | „Wartet auf die Grafikkarten …“, startete direkt nach der Transkription |
| 9 | Grafikspeicher, Zeiten | ComfyUI ~22 GiB auf der 3090 beim Rechnen, ~6,2 GiB auf der 3080 beim Entschlüsseln; eingetragen 20 + 7 GiB |
| 10 | Alte 2Wild-Videos | 8 Videos mit genauer Art (6 aus Bild, 1 Referenz, 1 aus Text) aus den MP4-Metadaten |
| 11 | 2Wild unverändert | nicht angefasst; Abläufe identisch mit 2Wilds (per Metadaten verglichen, nur der Ablageort unterscheidet sich) |

Befunde:
- Beim ersten Abbrechen gab das Studio Sperre und Anmeldung frei, während ComfyUI noch bis zu einem
  Rechenschritt (~13,5 s bei „Beste“) weiterlief. Behoben: Das Studio wartet, bis ComfyUI steht.
- Ein altes 2Wild-Video (22.09.) mit identischem Ablauf und gleicher Nummer ergab im Studio eine andere
  Szene. Im Studio selbst ist dasselbe reproduzierbar, auch über einen Neustart von ComfyUI hinweg;
  das Original entstand offenbar unter anderen Bedingungen (Startoptionen von damals nicht mehr auffindbar).
- Die Kachel zeigte den Hinweis „gibt es schon“ (3a) nicht an (Reihenfolgefehler); behoben.
- `MiniMaxH3ImageToVideo` zieht das Startbild ohne Rücksicht auf das Seitenverhältnis; `ImageScale` mit
  `crop: center` davor löst das ohne Pillow.

### Stufe 3d: Stellen verbessern (fertig, abgenommen)

Auftrag Sascha 24.09.2026: „Plan ausarbeiten und alles implementieren; falls nötig auch Flux2 Klein laden.“
Anlass: Video „Qwen Image 2.1 … Pose Transfer and Fixing Hands“ (Ok Todd AI, 23.09.2026). Dort wird die Pose
per Prompt mit zwei Bildern übertragen und eine Hand mit Maske und „Inpaint Crop“ repariert (mit Flux2 Klein und
Zusatzknoten von Pixaroma).

Versuche am 24.09.2026 (ComfyUI 0.37, nur Kernknoten, Ergebnisse nur als Vorschau in ComfyUIs temp, nichts im Studio):
- Testbild Qwen 1024², 20 Schritte: Die Hand an der Hüfte war von selbst missraten (kein künstlicher Fehler).
- Ausschnitt 320² um die Hand, auf 1024² vergrößert, 20 Schritte, je 25–34 s:
  - A: Ausschnitt als Vorlage bearbeiten (leeres Latent): gute Hand.
  - B: wie A, aber das Latent des Ausschnitts behalten und nur in der Markierung neu rechnen (Latent-Maske): gute Hand.
  - C: Vorlage mit transparentem Loch: gute Hand, beim Entfernen aber magentafarbene Artefakte.
  - D: nur Text, ohne Vorlage: viel zu große Hand.
- Entfernen (hoher Baum am Horizont): B entfernt sauber. Die Loch-Varianten lassen den Baum stehen oder erzeugen Artefakte.
- Deutsche Prompts wirken wie englische.
- Stärke: 1,0 gestaltet neu, 0,8 lehnt sich an die Form an, 0,6 behält zu viel vom Fehler.
- Außerhalb der weichen Zone ist jedes Pixel gleich dem Original (gemessen; die 8-Bit-Rundreise in ComfyUI ist verlustfrei).
- **Entscheidung Claude:** Verfahren B mit Qwen-Image 2.1. Flux2 Klein ist dafür nicht nötig und wurde nicht geladen.

Umsetzung:
1. **Art „Verbessern“** in der Gruppe Bild: ein Bild (aus der Bibliothek „Stelle verbessern …“ oder „Aus Datei …“),
   Stelle markieren, beschreiben, was dort sein soll. Vorschläge „Hand reparieren“ und „Entfernen“ füllen den Text.
   „Wie viel darf sich ändern“: alles (1,0, Standard), viel (0,8), wenig (0,6). Anzahl 1–4 wie bei Bildern.
2. **Markieren** im eigenen Fenster: Pinsel, Radierer, Größe, Zoom mit dem Mausrad, Verschieben (rechte Maustaste
   oder Leertaste), Rückgängig/Wiederholen, Alles löschen, Umkehren. Die Maske kommt als Lauflängen-Kodierung zum Dienst.
3. **Ablauf** (`werkstatt\studio.py`):
   - Ausschnitt um die Markierung (3 × ihre lange Seite, mindestens 384 px, im Bild gehalten).
   - Arbeitsgröße 1024² bis 1328² in 32er-Schritten.
   - Qwen bearbeitet den Ausschnitt mit ihm selbst als Vorlage und rechnet nur in der Markierung neu (etwas größer).
   - Das Ergebnis kommt weich ins Original: 6 px Rand, 6 px Übergang.
   - Größe und alles außerhalb bleiben wie im Original. Nur Kernknoten.
4. **Ablage** wie immer:
   - Neue Datei `Verbessert_…png` im gewählten Projekt; das Original bleibt unangetastet.
   - Maske, Ausschnitt und alle Einstellungen stehen in der `.json` und im PNG („werkstatt“).
   - Für ComfyUI wird die Maske als kleines Graustufen-PNG in dessen Eingangsordner gelegt (wie Vorlagen von außerhalb),
     benannt nach ihrem Inhalt.
5. **Bibliothek:**
   - Bei verbesserten Bildern „Vorher/Nachher“, „Nochmal“ (gleiches Bild), „Variation“, „Mit Änderungen …“ (Maske und Text im Editor).
   - „Stelle verbessern …“ gibt es auf jedem Bild, auch auf verbesserten.
   - Bilder von außerhalb zeigt die Werkstatt nur, wenn Sascha sie selbst gewählt hat oder ein Studio-Bild auf sie verweist.
6. **Pose übertragen** geht schon über „Bearbeiten“: Vorlagen lassen sich jetzt nach vorn holen (die erste bestimmt
   Größe und Ausschnitt), Hinweis zu „Bild 1“, „Bild 2“ im Text.
7. **Gleiche Regeln wie bei Bildern:**
   - GPU-Sperre und Platzfrage (16 + 2 GiB).
   - Abbrechen wartet, bis ComfyUI steht.
   - Keine Kopien; Begleitdateien werden nie überschrieben.

Abnahme am 24.09.2026, 09:29–09:50 Uhr, am echten System (Testprojekt „Werkstatt-Abnahme“, neutrale Motive,
Qualität Standard = 20 Schritte, Oberfläche im Browser bedient, einzelne Fälle über die Schnittstelle):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Echte missratene Hand | `Bild_00007_` (Qwen 1024², Hand an der Hüfte von selbst missraten). Großansicht „Stelle verbessern …“, im Editor gezoomt (229 %), zwei Striche, „Hand reparieren“: natürliche Hand, Übergang unsichtbar. 30 s (Schätzung 24 s); Ausschnitt 384² auf 1024² |
| 2 | Rest unverändert | Kein Pixel weiter als 13,4 px von der Markierung geändert (Rand 6 + Übergang 6). Original-Hash vorher = nachher. Ergebnis RGB in Originalgröße |
| 3 | „Nochmal“ / „Variation“ | Variation: neue Nummer, andere Hand (24,5 s). Danach „Nochmal“: ComfyUI rechnete neu, Bilddaten Byte für Byte gleich wie das erste Ergebnis |
| 4 | „Mit Änderungen“ | Formular mit Text, Nummer, Qualität, Stärke. Editor öffnet das Original mit der gespeicherten Markierung (0,4 %) |
| 5 | Entfernen | Hoher Baum („Entferne den hohen Baum …“) sauber entfernt, 29,8 s |
| 6 | Bild von außerhalb | Foto aus einem fremden Ordner: Brille entfernt, Gesicht natürlich (29,9 s, Ausschnitt 1120×928). `/studio/vorlage` liefert es nur, weil der Auftrag bzw. das Ergebnis darauf verweist; eine andere Datei gibt 404 |
| 7 | Abbrechen | Nach 8 s Rechnen abgebrochen: „Abgebrochen.“ nach 2 s, erst als ComfyUIs Warteschlange leer war |
| 8 | Neben Transkription | nicht erneut geprüft: gleicher Ablauf (`_durchfuehren`, GPU-Sperre, Platzfrage) wie Bilder und Videos, dort in 3a/3b geprüft |
| 9 | Pose über „Bearbeiten“ | Person in Szene setzen gelingt („Ersetze die Frau in Bild 1 durch den Mann aus Bild 2 …“). Eine fremde Pose übernimmt Qwen nur manchmal: 1 von 4 Versuchen nah dran (Arm erhoben), sonst neben die Frau gestellt, eigene Pose behalten oder Bild 2 wiedergegeben. Hinweis im Formular entsprechend |
| 10 | Nur im Projektordner | neu nur `Werkstatt-Abnahme\Verbessert_0000n_.png` + `.json`; Markierungen als `werkstatt_maske_<Prüfsumme>.png` in ComfyUIs Eingangsordner |
| 11 | Bedienung | Pinsel, Größe, Zoom um den Mauszeiger, Rückgängig/Wiederholen, Anteil („0,4 % des Bildes markiert“), Vorher/Nachher (V), 1440×900 und 800×600 geprüft; Konsole ohne Fehler |

Umsetzung:
- `werkstatt\studio.py`: `maske_pruefen`, `maske_rahmen`, `maske_png` (Graustufen-PNG, nur Standardbibliothek),
  `ausschnitt_berechnen`, `verbessern_graph` (mit `ImageCropV2` + `PrimitiveBoundingBox`, weil `ImageCrop` in 0.37 als
  veraltet markiert ist). Dazu `_verbessern_pruefen`, Upload der Markierung, Aktion `maske`, `vorlage_datei`.
  Masken stehen nicht in der Statusabfrage, nicht in der Bibliotheksliste (nur `hat_maske`) und nicht bei fertigen
  Aufträgen in `studio.json`.
- `werkstatt\web\maske.js` (Editor), `studio.js` (Art, Vorschau, Vorschläge, Großansicht, Nochmal/Variation/Mit
  Änderungen, Vorlagen nach vorn), `index.html`, `style.css`.
- `werkstatt\server.py`: `/studio/vorlage`, Aktion `maske`, POST-Grenze 16 MiB (Markierung als Lauflängen).
- `werkstatt\config.json` (`studio.verbessern`), `werkstatt\messungen.py` („Stelle verbessern“, Ausschnittgröße).
- Tests: 11 neue in `werkstatt\tests\test_studio.py` (Markierung, Rahmen, PNG, Ausschnitt, Ablauf, Prüfung,
  Bibliothek, Bilder von außerhalb); Werkstatt 78/78, Zentrale 11/11.

Befunde:
- FLUX.2 [klein] 4B wäre ohne Anmeldung ladbar (Comfy-Org/flux2-klein: Diffusionsmodell 7,75 GB, Text-Encoder
  Qwen3-4B 8,04 GB, VAE 0,34 GB); ComfyUI 0.37 kann Klein (CLIPLoader-Typ `flux2`, `ReferenceLatent`). Nicht geladen,
  weil nicht nötig.
- Qwen 2.1 hat keinen eigenen Maskeneingang; offiziell gibt es lokale Änderungen per Kreis, Einzeichnung oder Maske als
  weiteres Bild. Die Maske als zweites Bild brachte in den Versuchen keinen Vorteil (+20 % Zeit), beim Entfernen hilft
  nur das Benennen des Gegenstands.
- Die VAE von Qwen 2.1 hat vier Kanäle: eigene Studio-Bilder sind RGBA-PNGs (Alpha voll), verbesserte RGB.
- Das Studio nutzt `ModelSamplingAuraFlow` mit Shift 3,1 (von 2Wild übernommen); ComfyUIs eigene Vorlage für
  Qwen 2.1 setzt keinen Shift (Modellstandard, bei 1024² etwa 2). Auswirkung ungeprüft, nicht geändert.
- Kein Upscaler-Modell vorhanden (`models\upscale_models` leer).

### Stufe 3c: 2Wild stilllegen (erledigt)

Go Sascha 24.09.2026 („alles implementieren“, nach der Übersicht vom selben Tag).

Umfang wie beschlossen:
- Die Zentrale startet unter „Bild & Video“ nur noch ComfyUI.
- Ein noch laufendes 2Wild erkennt sie weiter und beendet es mit.
- Die Werkstatt bettet 2Wild nicht mehr ein: Umschalter und eigene Ansicht entfallen.
- Der Ordner `Studio\gencenter` bleibt, wie er ist (in der Bibliothek „Aus 2Wild“).
- 2Wilds `data\jobs.json` wird weiter nur gelesen (Prompts alter Dateien, Messungen).
- Am 2Wild-Ordner ändert sich nichts, auch keine Notiz darin.
- Rückweg: den Startteil in `zentrale\aktionen.py` und die Ansicht in der Werkstatt zurückholen.

Umgesetzt und geprüft am 24.09.2026:
- Zentrale: Eintrag heißt „ComfyUI“, nur noch Link „ComfyUI öffnen“; `_comfy_starten` startet 2Wild nicht mehr.
  Zustand: kein „teilweise“ mehr; läuft 2Wild noch, steht „Das alte 2Wild Studio läuft noch; ‚Beenden‘ beendet es mit.“
- Werkstatt: Umschalter, eingebettete 2Wild-Ansicht und „2Wild im eigenen Fenster“ entfernt; `/api/bildvideo` nur ComfyUI.
- Am echten System: Zentrale neu gestartet (Hinweis auf das noch laufende 2Wild erschien), „Beenden“ → Ports 8188 und
  3998 frei, „Starten“ → nur ComfyUI (8188), 3998 bleibt frei, Zustand „bereit“ ohne Hinweis.
- 2Wild-Ordner: `git status` wie vorher (`M index.html`, `M server.py`, `?? LOCAL-SETUP.md`).

### Stufe 3e: Anregungen aus „Qwen Image 2.1: Create Character Sheets on 8GB VRAM“ (fertig, abgenommen)

Auftrag Sascha 24.09.2026: „Beurteile, was sich integrieren lässt, und baue es ein oder um. Die Qualität sollte nicht
darunter leiden, sonst frag erst nach.“ Quelle: Video von Tensor Alchemist (24.09.2026, YouTube `uWQrtLT357o`) und
dessen Workflow-JSON (Text zu Bild mit INT8-Dateien, Viggle-Turbo-LoRA überbrückt, automatischer Shift). Gelesen wurden
nur das Transkript und der Workflow; die Bildinhalte des Videos wurden nicht geprüft.

| Idee | Prüfung am echten System | Entscheidung |
|---|---|---|
| Automatischer Shift (`ModelSamplingFlux` 0,5–0,69, entspricht dem offiziellen Zeitplan von Qwen 2.1) statt Studio-Shift 3,1 | Vergleich 1328², 20 und 40 Schritte, gleiche Nummer: Haut gleich (Schärfemaß 178/178 bzw. 194/192), Gesamtbild mit 3,1 minimal detailreicher | nicht übernommen: kein Gewinn, würde „Nochmal“ aller bisherigen Bilder verändern |
| Charakterblatt aus einer Vorlage auf eigener Fläche | Größe wie Vorlage (1024²): nur 3 Ansichten. 16:9 mit 1920×1088: alle 4 Ansichten und Porträt | übernommen: „Größe“ beim Bearbeiten (Standard „Wie Vorlage 1“), Vorschlag „Charakterblatt“ |
| 2, 4 und 8 MP | 4 MP (2752×1536, 20 Schritte): 112–117 s, VRAM 17,3 + 5,9 GiB, stimmig, keine Doppelungen. Autor: bei 8 MP Layoutfehler | übernommen: drei „groß“-Formate bis 4 MP; 8 MP nicht |
| 25 statt 4 Schritte | Studio hat 20, 30 und 40 Schritte | nichts zu tun |
| Viggle-Turbo-LoRA (4, 5 oder 6 Schritte) | nicht vorhanden; Download 340 MB (v0.1, 4 Schritte, r64) bis 1,36 GB (v0.2, r256). Autor: bei Text zu Bild mit 4 Schritten Plastikhaut und Fehler, Charakterblätter brauchbar | zuerst gefragt; auf Auftrag v0.2.1 (6 Schritte) geladen, verglichen und als Stufe „Turbo“ übernommen (Nachtrag unten) |
| INT8-Modell und -Encoder, „Comfy Kitchen attention“ (INT8), Prefix-Cache | gedacht für 8-GB-Karten; INT8 kostet Genauigkeit; der Cache arbeitet ohnehin automatisch | nicht übernommen (ohne Messung eingeschätzt; die Aufmerksamkeit wurde am 26.09.2026 gemessen und als „schneller rechnen“ übernommen, Stufe 3k) |
| „Person einsetzen“ (Befund aus 3d) | – | als Vorschlag ergänzt |

Umsetzung:
- `werkstatt\studio.py`:
  - Neues Feld `groesse_von` (`vorlage` oder `format`). Bei `format` rechnet Qwen auf einer eigenen Fläche
    (`EmptySD3LatentImage`); ohne Angabe bleibt alles wie bisher, auch „Nochmal“ älterer Bilder.
  - Bilder bis 2816 px je Seite und höchstens 4,3 MP; Videos weiter bis 2048 px.
  - Bilder über 2 MP planen 18 + 6 GiB (`bedarf_gross_mib`).
- `werkstatt\config.json`: die Formate „Quadrat 1:1 · groß“ (2048²), „Querformat 16:9 · groß“ (2752×1536) und
  „Hochformat 9:16 · groß“ (1536×2752), außerdem `max_seite`, `max_pixel` und `bedarf_gross_*`.
- `studio.js`, `index.html`:
  - Feld „Größe“ beim Bearbeiten.
  - Vorschläge je Art: beim Verbessern „Hand reparieren“ und „Etwas entfernen“; beim Bearbeiten „Charakterblatt“
    (setzt 16:9 mit 1920×1088; nummerierte Ansichten) und „Person einsetzen“.
  - „Mit Änderungen“ übernimmt die Größe.
- Tests: 3 neue, Werkstatt 81/81.

Abnahme am 24.09.2026, 11:44–11:54 Uhr (Testprojekt „Werkstatt-Abnahme“):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Charakterblatt über die Oberfläche | „Als Vorlage“, dann Vorschlag „Charakterblatt“: Der Text wird eingesetzt, 16:9 gewählt und die Kleidung zum Überschreiben markiert. Ergebnis 1920×1088 in 56 s, `.json` mit `groesse_von: format` |
| 2 | Verlässliche Vorlage | Nummerierte Fassung: 2 von 2 Variationen mit allen vier Ansichten in der richtigen Reihenfolge plus Porträt; die freiere Fassung ergab 3 bzw. 4 Ansichten |
| 3 | Alte Bilder unverändert | „Nochmal“ eines Bearbeitet-Bildes von vor dem Umbau: Bilddaten Byte für Byte gleich |
| 4 | 4 MP über das Studio | 2752×1536 in 117 s (Schätzung 102 s), pixelgleich mit dem Versuch; VRAM 17,3 + 5,9 GiB bei Plan 18 + 6 GiB |
| 5 | „Mit Änderungen“ | Größe richtig übernommen: „Für Video 16:9“ bzw. „Wie Vorlage 1“ |
| 6 | Konsole | ohne Fehler |

Befunde:
- Qwen 2.1 plant offiziell dynamisch (mu 0,5 bei 256 bis 0,9 bei 8192 Token), ComfyUI nimmt fest 0,69. Das Studio
  (von 2Wild übernommen) nutzt Shift 3,1, das entspricht mu ≈ 1,13. Ein sichtbarer Nachteil war nicht messbar.
- Beim Bearbeiten nutzt ComfyUI freien Grafikspeicher zusätzlich als Zwischenspeicher für die Vorlagen (mit zwei
  Vorlagen bis 21,1 GiB auf der 3090). Wird es knapp, weicht er in den Arbeitsspeicher aus; das ist kein harter Bedarf.
- VRAM-Spitzen im 1-s-Takt: 2 MP 16,1 + 3,5 GiB, 4 MP 17,3 + 5,9 GiB (auf der 3090 jeweils mit ~1,4 GiB für Windows).
  Die frühere Messung „~1,3 GiB auf der 3080“ lief im 2-s-Takt und hat kurze Spitzen verpasst.

#### Nachtrag 3e: Stufe „Turbo“ (Viggle v0.2.1, 6 Schritte; fertig, abgenommen)

Auftrag Sascha 24.09.2026: „Ja, lade die 6-Schritte-Version und vergleiche sie.“
- **Download:** `Qwen-Image-2.1-viggle-turbo-v0.2.1-6step-lora-r128.safetensors` von Hugging Face (Viggle, öffentlich, ohne
  Anmeldung). 679.604.800 Byte, SHA-256 `bafb91d0…345b` stimmt mit Hugging Face überein. Abgelegt in
  `ComfyUI\models\loras` (erst als `.part`, nach bestandener Prüfsumme umbenannt).
- **Einstellungen laut Modellkarte:** 6 Schritte mit den Sigmas 1,0 · 0,9375 · 0,875 · 0,75 · 0,5 · 0,25, CFG 1,
  Euler, Stärke 1,0, Bearbeiten mit 1–3 Vorlagen. Wie in Diffusers werden die Sigmas mit dem dynamischen Zeitplan von
  Qwen 2.1 verschoben (mu nach Bildgröße). In ComfyUI umgesetzt mit `LoraLoaderModelOnly`, `ManualSigmas`,
  `BasicGuider` und `SamplerCustomAdvanced`, nur Kernknoten.
- **Vergleich** (gleiche Nummer und gleicher Text wie das 20-Schritt-Bild):

| Fall | Standard 20 | Turbo 6 | Urteil |
|---|---|---|---|
| Neues Bild 1328², Porträt | 38 s (40 Schritte: 74 s) | 14 s | Hautdetail feiner (Schärfemaß Haut 258 gegen 178/194), Aufbau gleich |
| Neues Bild 2 MP, Szene | 49 s | 17 s | stimmig, Hände und Band plausibel |
| Charakterblatt 1920×1088 | 53 s | 24 s | praktisch gleich: vier Ansichten plus Porträt, gleiches Gesicht |
| Hand reparieren | 30 s | 14,5 s | gleich gut, Übergang unsichtbar |
| Person einsetzen, zwei Vorlagen | 37 s | 19 s | sauber, keine Geister oder Doppelungen, Pose sogar näher an der Vorgabe |

  Der einfache Zeitplan des Studios (KSampler „simple“, Shift 3,1) wirkt mit der LoRA etwas härter und verändert den
  Aufbau stärker; deshalb der Zeitplan der Modellkarte.
- **Einbau:**
  - Qualitätsstufe „Turbo“ (6 Schritte) für Bilder, Bearbeiten und Verbessern. Sie erscheint nur, wenn die LoRA im
    Ordner liegt. Die Stufe wird ausdrücklich angefordert (`turbo: true`), deshalb bleiben ältere Bilder bei
    „Nochmal“ unverändert. Der Standard bleibt „Max“.
  - Beim Verbessern mit „viel“ oder „wenig“ läuft nur der untere Teil des Zeitplans (`SplitSigmasDenoise`).
  - `.json` und Metadaten tragen `turbo: true`; die Zeitschätzung rechnet mit Faktor 1,4 je Schritt.
  - Die Messungen zeigen „Qwen-Image 2.1 · Turbo“.
  - Videos bleiben unberührt (dort gibt es die MiniMax-Turbo-LoRAs wie bisher).
- **Abnahme:**
  - Ein Porträt über das Studio ist pixelgleich mit dem Versuch.
  - „Nochmal“ auf ein Turbo-Verbessern-Ergebnis rechnete neu (15 s) und ergab Byte für Byte dieselben Bilddaten.
  - Die Oberfläche zeigt „Turbo, Entwurf, Standard, Hoch, Max“, dazu die passende Schätzung; in der Großansicht
    steht „Turbo (6 Schritte, mit Turbo)“.
  - 4 neue Tests, Werkstatt 85/85.
- **Grenzen laut Modellkarte:** Komplizierte Bearbeitungen, Gesichtstausch und Kompositionen aus mehreren Vorlagen
  können doppelte oder geisterhafte Figuren ergeben; kleiner Text wird schwach. In den Tests trat das nicht auf.

### Stufe 3f: Freistellen, Hochskalieren, Rezepte (fertig, abgenommen)

Auftrag Sascha 24.09.2026: „ja bau alle ein“, zu meinem Angebot aus dem Video „Why I'm Switching to Qwen Image 2.1 for
Editing“ (Ok Todd AI, 22.09.2026, YouTube `aWhqVdzWWAg`): Freistellen samt Aufräumen, Hochskalieren im Seitenverhältnis
der Vorlage und die Prompt-Rezepte als Vorschläge. Zusage: nur übernehmen, was die Qualität hält. Gelesen wurde nur das
Transkript; die Workflow-Datei wurde nicht geladen, und die Bildinhalte des Videos sind ungeprüft.

| Idee | Prüfung am echten System (Projekt „Werkstatt-Abnahme“) | Entscheidung |
|---|---|---|
| Freistellen: Qwen 2.1 gibt echte Transparenz aus | Wiese, Porträt, Hund („den Hund“), breites Praxisbild 2752×1536 („die Therapeutin und den älteren Patienten …“): keine Reste, Kissen, Gerät und Liege sauber weg. Bei starker Vergrößerung ein heller Saum aus Hintergrundfarbe. Vier Aufräum-Varianten auf Qwens roher Maske: 1 Pixel Randabzug nimmt den Saum, ohne dass Arm oder Haare schmaler wirken; eine weichere Rampe allein half nicht | übernommen, mit Randabzug (`kante_px` 1) |
| Freistellen mit Turbo | Porträt in 15 s, so sauber wie mit Standard (30 s) | Turbo geht auch hier |
| Hochskalieren | 688×384-JPEG (Qualität 55, aus dem 4-MP-Praxisbild) auf 2 MP: scharf, ohne Blockartefakte, Gesichter nahe am echten Original (leicht neu gezeichnet), 71 s. Wiese 1024² auf 4 MP (2048²): sichtbar mehr Detail in Haar und Haut, Gesicht leicht verändert, etwas mehr Kontrast, 188 s | übernommen: „Größe“ beim Bearbeiten um 2 MP und 4 MP ergänzt, Vorschlag und Knopf „Hochskalieren“ |
| Farbe per Hex-Code | Hex allein: #4A6FA5 wurde grelles Petrol (Turbo und Standard gleich), #B03A2E wurde Oliv. Mit Farbnamen („gedecktes Stahlblau (#4A6FA5)“, „kräftiges Ziegelrot (#B03A2E)“) stimmten beide | übernommen als „Farbe ändern“ mit Farbnamen, Hex nur in Klammern; Hinweis im Formular |
| Andere Perspektive | Wiese von knapp über dem Boden: tiefer Blickwinkel, Person, Kleid und Pose bleiben | übernommen |
| Gegenstand ersetzen | Behandlungsliege durch graues Sofa: gleiche Lage, gleiches Licht, Raum unverändert | übernommen |
| Kopf tauschen | Kopf der Porträt-Frau auf die Frau auf der Wiese: erkennbar dieselbe Person, Körper, Kette und Kleid bleiben | übernommen |
| Muster aus Bild 2 auf die Wand von Bild 1 | Sechs Versuche (Turbo und Standard, deutsch und englisch, mit „Bild 1/2“ und `<image1>/<image2>`): Qwen gab jedes Mal nur das flache Muster aus. Im Video war Vorlage 2 ein Raumfoto mit Tapete | nicht übernommen |
| Freigestelltes Bild als Vorlage | „Setze die Frau aus Bild 1 an einen Sandstrand bei Sonnenuntergang“: Frau, Kleid und Pose unverändert, 16 s (Turbo) | geht, weil ganz durchsichtige Stellen weiß sind |

Umsetzung:
- `werkstatt\studio.py`:
  - Neue Art `freistellen` mit `freistellen_graph`, nur Kernknoten:
    - Qwen bearbeitet das Original mit einer festen Anweisung aus `config.json` (`freistellen.vorlage`, darin
      `{motiv}`; leer: „the main subject“).
    - Genommen wird nur die Maske (`SplitImageWithAlpha`). Deckung bis 0,4 fällt weg, bis 0,65 steigt sie auf voll
      (`MaskComposite`); dann ein Pixel Randabzug (`GrowMask`), Skalieren auf Originalgröße.
    - Die Maske kommt auf die Originalpixel (`JoinImageWithAlpha`); ganz durchsichtige Stellen werden weiß
      (`ThresholdMask`, `EmptyImage`, `ImageCompositeMasked`). Die Datei wird dadurch auch kleiner (2,1 MB → 0,17 MB).
  - Beim Freistellen gibt man nur an, was bleiben soll (`prompt` = Motiv, höchstens 300 Zeichen); `.json` trägt
    `motiv` und die volle Anweisung.
  - Bearbeiten: neues Feld `aufloesung` (1024, 1440 oder 2048; nur Werte aus `bearbeiten_aufloesungen`). Ohne Angabe
    1024 wie bisher, deshalb bleibt „Nochmal“ älterer Bilder gleich. Über 2 MP plant die Werkstatt 18 + 6 GiB.
  - Zeitschätzung: Beim Bearbeiten „wie Vorlage 1“ und beim Freistellen läuft die Vorlage in gleicher Größe mit. Faktor
    `0,94 + 0,33 × Fläche` (relativ zu 1328², `vorlage_zeit`); damit werden 1, 2 und 4 MP auf etwa ±5 % getroffen.
    Neue Bilder und eigene Formate bleiben linear.
- `studio.js`, `index.html`, `style.css`:
  - Art „Freistellen“ mit Feld „Was soll bleiben?“ (statt Beschreibung und „Vermeiden“).
  - Größenstufen „Wie Vorlage 1 · 2 MP / 4 MP (hochskalieren)“.
  - Vorschläge beim Bearbeiten als Auswahlliste „Vorschlag einsetzen …“ (ab vier Einträgen): Charakterblatt,
    Person einsetzen, Kopf tauschen, Farbe ändern, Andere Perspektive, Gegenstand ersetzen, Hochskalieren. Der
    Hinweis nennt, welche Vorlagen es braucht.
  - Großansicht mit zwei Zeilen: „Bearbeiten:“ (Stelle verbessern, Freistellen, Hochskalieren, Als Vorlage) und
    „Für Video:“. „Hochskalieren“ wählt die nächste Stufe, die größer ist als das Bild. Bei freigestellten Bildern
    nur „Als Vorlage“.
  - „Vorher zeigen“ (V) auch für freigestellte und „wie Vorlage 1“ bearbeitete Bilder, in gleicher Anzeigegröße.
  - Schachbrett hinter Durchsichtigem; Kacheln zeigen „Freistellen: <Motiv>“.
- Tests: 4 neue bzw. erweiterte, Werkstatt 89/89, Zentrale 11/11.

Abnahme am 24.09.2026, 16:29–16:56 Uhr:

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Freistellen über die Oberfläche | Großansicht „Freistellen“: Art, Original und Fokus auf „Was soll bleiben?“ richtig; mit Turbo in 15 s, `.json` mit `motiv`, `turbo`, Original |
| 2 | „Nochmal“ | Freigestellt (Standard) neu gerechnet in 30 s, hochskaliert (2 MP) in 69 s (Schätzung 74 s), altes Bearbeitet-Bild aus 3a in 31 s: jeweils Bilddaten Byte für Byte gleich. Direkt nach dem Erstellen meldet „Nochmal“ wie vorgesehen „gibt es schon“ |
| 3 | „Mit Änderungen“ | Freigestellt: Art, Motiv „den Hund“, Original; hochskaliert: Stufe 4 MP, Vorlage, Rezepttext |
| 4 | Formular | Freistellen blendet Beschreibung, „Vermeiden“, Format und Größe aus; ohne Bild „Erst ein Bild wählen“; Rezept „Hochskalieren“ setzt 2 MP |
| 5 | Konsole | ohne Fehler |

Befunde:
- Qwen 2.1 benennt Vorlagen intern als `<image1>`, `<image2>` (Vorlage im Knoten `TextEncodeQwenImage21`). „Bild 1/2“
  im Text funktionierte bei Person und Kopf trotzdem.
- Bearbeiten-Ergebnisse speichert ComfyUI als RGBA (die VAE hat vier Kanäle); das Studio behandelt sie wie bisher.

### Stufe 3g: „Details auffrischen“ mit Detail-LoRA (fertig, abgenommen); CharSheet-LoRA geprüft, nicht übernommen

Auftrag Sascha 24.09.2026: zwei LoRAs und der Workflow `Ep33 Qwen Image 2.1 Edit.json` in „Downloads“, zum Video „Is this
the Best New Lora for Enhancing an Image with Qwen Image 2.1?“ (Ok Todd AI, 22.09.2026, YouTube `ZtYBksmD9Qk`). Gelesen
wurden Transkript und Workflow; die Bildinhalte des Videos sind ungeprüft. Wie bisher: nur übernehmen, was die Qualität hält.

Dateien:
- `elusarcas-qwen2-1-detailer-v1.safetensors`: 79.744.352 Byte, SHA-256 `c1298f51…4f96`. Trainiert mit ai-toolkit,
  Rang 16, Attention und MLP aller 32 Blöcke, Beschriftung „enhance this image“. Verschoben nach `ComfyUI\models\loras`;
  ComfyUI lädt alle Schlüssel (keine Meldung „lora key not loaded“).
- `CharSheet.safetensors`: 335.602.856 Byte, SHA-256 `9aef911a…c9d1`. Von ModelScope (A964325/JSK), Rang 64,
  Auslösewort „角色卡“; laut Workflow die „portrait2charref“-LoRA. Nur zum Test verschoben, danach zurück nach „Downloads“.
- Workflow: Q8-GGUF, Detail-LoRA mit Stärke 1,0, 40 Schritte (Euler, simple, CFG 1), Enhance-Text des LoRA-Autors.
  Die Vorlage geht in eigener Größe hinein (`resolution 0`), die leere Fläche ist doppelt so groß (JPS-Knoten). Die eigenen
  Knoten (Pixaroma, JPS, GGUF) braucht das Studio nicht.
- Nach dem Neustart des Rechners (18:37 Uhr) liefen Zentrale, Werkstatt und ComfyUI nicht. Für die Tests: Zentrale und
  Werkstatt mit `--ohne-fenster` gestartet, ComfyUI über die Zentrale (Platzprüfung: genug Platz, keine Schritte).

Vergleich (gleiche Nummer, 20 Schritte, 2 MP „wie Vorlage 1“, nur Vorschaubilder):

| Fall | Ergebnis | Entscheidung |
|---|---|---|
| Überbelichtetes 512²-Porträt (künstlich aus `Bild_00009_`) | Studio bisher: bleibt überbelichtet. Mit Detail-LoRA: Belichtung, Hautstruktur, Falten und Hintergrund kommen zurück, nah am echten Original. Enhance-Text ohne LoRA wirkt kaum, Studio-Text mit LoRA gleich gut: Die Wirkung kommt von der LoRA | übernommen als „Details auffrischen“ |
| Komprimiertes 688×384-Foto (aus dem Praxisbild) | mit LoRA etwas mehr Falten- und Haardetail, näher an der Hauttextur des Originals | – |
| Sauberes KI-Bild (Wiese, 1 MP) | mit LoRA schärfer, aber der Inhalt ändert sich (Grasstreifen mitten im Weg, Gesicht stärker retuschiert) | „Hochskalieren“ bleibt ohne LoRA |
| LoRA mit Turbo | gleich gut, 33 statt 69 s | geht |
| Größenlogik des Workflows (Vorlage klein, Fläche groß) | 51 statt 69 s, aber Ausdruck und Augenform weichen stärker ab | nicht übernommen |
| CharSheet-LoRA, Prompt aus dem Workflow, 3:2 (1536×1024) | Sie erzwingt ihr Layout: kopflose Vorderansicht, großes Kopfporträt, Rückansicht, zwei Profilköpfe; fotorealistisch, Gesicht gut getroffen. Derselbe Prompt ohne LoRA ergibt ein vollständiges Blatt im Illustrationsstil. Unser Rezept: vier Ganzkörperansichten und Porträt | nicht übernommen: kein Qualitätsgewinn, die kopflose Figur taugt für echte Personen nicht |
| Farbe laut Notizen („hex color B03A2E“ ohne #, Turbo) | Englisch: Rot stimmt (1 Versuch). Deutsch „Hex-Farbe B03A2E“: Blau | Rezept bleibt bei Farbname mit Hex in Klammern |
| Wand laut Notizen („replace the texture of the wall on <image1> …“) | wieder nur das Muster (siebter Versuch) | bleibt draußen |

Umsetzung:
- `werkstatt\config.json`: Block `details` (LoRA-Datei, Stärke 1,0, Begründung).
- `werkstatt\studio.py`:
  - Neues Feld `details`, nur beim Bearbeiten und nur auf ausdrücklichen Wunsch; fehlt die LoRA, gibt es eine Meldung.
    Ohne Angabe bleibt „Nochmal“ älterer Bilder gleich.
  - `_mit_details` hängt `LoraLoaderModelOnly` (Knoten 25) hinter die Turbo-LoRA und vor den Shift.
  - `.json` und Metadaten tragen `details: true`; der Ablauf wird beim Einlesen erkannt; `details_verfuegbar`.
- `werkstatt\messungen.py`: Modell „Qwen-Image 2.1 · Details“.
- Oberfläche:
  - Häkchen „Details auffrischen (für schwache Fotos)“ beim Bearbeiten, nur wenn die LoRA vorhanden ist; die Schätzung
    sagt „mit Detail-LoRA: kann Kleinigkeiten verändern“.
  - Rezept „Foto auffrischen“: Enhance-Text des Autors, 2 MP, Häkchen an. Andere Rezepte und der Knopf „Hochskalieren“
    schalten es aus.
  - Großansicht „mit Detail-LoRA“, Kachel „· Details“; „Nochmal“ und „Mit Änderungen“ übernehmen es.
- Tests: 2 neue, Werkstatt 91/91.

Abnahme am 24.09.2026, 19:12–19:16 Uhr:

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | „Foto auffrischen“ über die Schnittstelle (überbelichtetes Porträt, Standard) | 70 s; Bilddaten pixelgleich mit dem Versuch |
| 2 | Über die Oberfläche (Vorlage aus der Bibliothek, Rezept, Turbo) | Häkchen gesetzt, 2 MP, Schätzung 30 s, gerechnet 32 s; Kachel „Turbo · Details“; Großansicht „Turbo (6 Schritte, mit Turbo, mit Detail-LoRA)“ |
| 3 | „Nochmal“ und „Mit Änderungen“ | Anfrage mit `details`, Turbo und 2 MP; ältere Bilder ohne `details`; das Häkchen wird übernommen |
| 4 | Konsole | ohne Fehler |

### Stufe 3h: Handbuch STUDIO.md und Skill `bild-video-studio` (fertig)

Auftrag Sascha 24.09.2026: eine MD-Datei führen, die alles Gebaute auflistet und erklärt (Funktionsweise, LoRAs und
Prompts, wofür sie gut sind), sodass auch ein anderer Agent die App versteht. Außerdem einen Skill, der greift, sobald ein
Bild gebraucht wird (besonders beim Bau von Webseiten) und über das lokale Modell erzeugt; ebenso für Videos, gern in
einem Skill.

Umsetzung:
- **[STUDIO.md](STUDIO.md)** (neu, maßgeblich für das Studio): Überblick, Starten, Arten, Qualitätsstufen und LoRAs,
  Formate, alle Rezepte im Wortlaut, Prompt-Regeln, was nicht geht, Ablage und Wiederholbarkeit, Schnittstelle für
  Agenten, Dauer und Grafikspeicher, interne Abläufe. README fasst den Studio-Teil nur noch zur Bedienung zusammen und
  verweist darauf; AGENTS.md verpflichtet, STUDIO.md bei jeder Studio-Änderung mitzuführen.
- **Skill `bild-video-studio`** unter `C:\Workstation\Skills\aktiv\bild-video-studio`, verknüpft für Claude, Codex
  und Hermes (Junctions wie bei den anderen gemeinsamen Skills), in BETRIEB.md eingetragen:
  - `SKILL.md`: wann (Bild/Video gebraucht, besonders Mockups und Webseiten) und wann nicht (Diagramme, Logos,
    UI-Entwürfe), Ablauf (vorhandene Bilder suchen, Bereitschaft, Projekt, 2–3 Variationen, ansehen,
    nachbessern, exportieren, berichten), Befehle, Prompt-Regeln, Regeln der Werkstatt.
  - `references/webseiten.md`: Format je Einsatz, einheitlicher Stil-Zusatz, Musterprompts, Export, HTML-Einbau,
    Alt-Texte, Herkunft festhalten.
  - `scripts/studio.py` (nur Standardbibliothek, Export über ffmpeg): `status`, `start` (Zentrale und Werkstatt ohne
    Fenster, ComfyUI über die Zentrale nur ohne Entladen; sonst Exit 3 und Sascha fragen), `projekt`, `bild`,
    `bearbeiten`, `verbessern --rechteck`, `freistellen`, `hochskalieren`, `auffrischen`, `video` (Text, Start-/Endbild,
    Referenz), `warten`, `bibliothek`, `export` (WebP/JPEG/PNG mit Breite oder genauem Zuschnitt, Transparenz nur bei
    freigestellten Bildern; MP4/WebM ohne Ton, Posterbild).
- Geprüft am echten System (Projekt „Werkstatt-Abnahme“): Status/Start/Bibliothek; zwei Hero-Bilder mit Turbo (15 und
  10 s); Export 2,1 MB PNG → 63 KB WebP (1600 px), JPEG, genauer Zuschnitt 1200 × 630; Freistellen per Skript (14 s)
  und WebP mit Alphakanal; Verbessern per Rechteck (Pflanze → Monstera, 16 s, nahtlos); Video aus Text 5 s (88 s) und
  Export als MP4/WebM ohne Tonspur samt Posterbild.
- **Probelauf mit einem zweiten Agenten**, der nur den Skill kannte: kleine Landingpage „Praxis Lindenhof“ mit Hero und
  zwei Abschnittsbildern. Er suchte zuerst in der Bibliothek, legte einen Stil-Zusatz fest, rechnete 8 Bilder mit Turbo
  (113 s), sah alle an, wählte die besten (Hände geprüft, Gesichter verborgen), exportierte WebP mit Alt-Texten und
  Herkunftsliste und prüfte die Seite bei 1440/1024/390/360 px. Seine Kritik wurde eingearbeitet: `export` nimmt
  Bibliothekspfade, nennt Breite und Höhe und warnt, weil es nicht vergrößert; unbekannte Projektnamen werden abgewiesen
  (neu nur mit `studio.py projekt`); genauere Musterprompts (Kameraposition, Material), realistische Trefferquoten,
  Prüfliste für Hände und Mechanik, Aufruf für PowerShell und Bash. Turbo bei 4 MP gemessen: 39 s.
- Befund dabei: **„Vermeiden“ (Negativ-Prompt) wirkt im Studio nicht.** Es rechnet mit CFG 1; ComfyUI überspringt dann
  den Negativ-Prompt (`comfy/samplers.py`, `cond_scale == 1`), die Turbo-Stufe nutzt ohnehin nur den positiven Text.
  In STUDIO.md, README und Skill vermerkt.
- **Entscheidungen Sascha (24.09.2026, abends):**
  - Einschränkung gestrichen: Der Skill hatte Bilder echter Personen, des Teams und der eigenen Praxisräume ausgeschlossen
    und im Probelauf Gesichter vermieden. Einsatz ist in erster Linie Mockups (Seite, Praxis und Personen erfunden);
    intern gibt es keine Einschränkung bei Gesichtern, Personen, Praxisräumen und Inventar. Bilder, die nach außen gezeigt
    werden, werden als KI-erzeugt gekennzeichnet. Umgesetzt in SKILL.md, `references/webseiten.md` (neue Musterprompts
    mit Gesichtern, Team-Porträt, Außenansicht) und STUDIO.md („Einsatz“).
  - Feld „Vermeiden“ wollte er nicht; es ist aus der Oberfläche entfernt. Neue Aufträge schicken keinen Negativ-Prompt;
    „Nochmal“ älterer Bilder übernimmt den gespeicherten Wert (ohne Wirkung).
- **Befund Sascha:** Das Trainingsbild aus Text hatte mehrere Bänder vor Kopf und Armen (von mir zunächst zu mild als
  „Schlaufe“ beschrieben). Übungen mit Geräten sind aus Text allein unzuverlässig. Daraus:
  - Abschnitt „Vorlage statt Erfinden“ in Skill und STUDIO.md: Foto mit richtiger Haltung als Vorlage, Person, Gesicht,
    Farben per „Bearbeiten“ ändern.
  - Neuer Befehl `studio.py chatbild`: legt ein in den Chat eingefügtes Bild aus dem Sitzungsprotokoll als
    `Vorlage_<Zeit>` ins Studio-Projekt; geprüft mit dem am Morgen eingefügten Bildschirmfoto (2000 × 1136, kein
    Überschreiben). Nur für Claude-Code-Sitzungen; sonst die Datei in den Chat ziehen oder den Pfad nennen.
  - Drei Proben dazu warteten zuerst auf die Grafikkarte (Ornith Q5, von einem Testlauf im Praxis-OS-Chat geladen).
    Nach dem Entladen durch Sascha gerechnet (je 1 Versuch, Turbo, 14–18 s, ≈1 MP, Projekt Werkstatt-Abnahme):
    - `Bearbeitet_00036_` aus `Bild_00022_`: Therapeutin (kurze rote Haare, Sommersprossen, dunkelblau) und Patient
      (dunkle Haut, Bart, weißes T-Shirt) gleichzeitig getauscht; Haltung, beide Hände, Liege, Raum, Licht gleich.
      Das Rot kam knallig gefärbt („natürliches Kupferrot“ wäre genauer).
    - `Bearbeitet_00037_` aus `Bild_00019_`: Frau gegen sportlichen Mann, Band orange; Arme, Fäuste und Bandverlauf
      gleich – einschließlich der seitlich hängenden Bandenden der KI-Vorlage.
    - `Bearbeitet_00038_` aus `Bild_00013_`: Wände hellblau (eher klar als graues Taubenblau), Polster dunkelblau, Holz
      hell; Gestell, Pflanzen, Fenster und Lichtflecken gleich.
    - Folgerung: Bearbeiten mit Vorlage übernimmt Haltung und Gegenstände zuverlässig, auch deren Fehler. Für Übungen
      also ein echtes Foto als Vorlage. In STUDIO.md, SKILL.md und `references/webseiten.md` ergänzt.

### Stufe 3i: Figuren und Logos als Vorlage (getestet und als Vorschläge eingebaut, 24.09.2026)

Anlass: Build-Guide „/generate skill“ (RoboNuggets, PDF von Sascha). Die meisten Punkte hatte das Studio schon
(Begleitdatei mit Prompt und Einstellungen, Bibliothek, Vorlagen, Turbo als günstiger Entwurf). Neu waren zwei
Ideen: Gesichter und Logos nicht beschreiben, sondern als Bild mitgeben. Sascha: „Ja, Teste 1 und 2.“ Alle Bilder liegen
in Werkstatt-Abnahme; je Szene 2 Versuche, Turbo.

- **Figur:** Porträt `Bild_00027_` (hoch45; Variante `_00028_` nicht gewählt).
  - Porträt als Vorlage, Szene nur beschrieben (Behandlung, Empfang, Übung; `Bearbeitet_00039_`–`_00044_`): In 6 von 6
    Bildern klar dieselbe Person, in der Ganzkörperszene etwas schwächer. Ohne Vorlage mit derselben Beschreibung
    (`Bild_00029_`, `_00030_`): 2 von 2 eine andere Frau.
  - Grenzen: Blick und Lächeln des Porträts schlagen durch (am Empfang schaut sie 2 von 2 in die Kamera). „Die Frau
    zeigt einem Mann eine Übung“ scheiterte 2 von 2: Rollen vertauscht bzw. Beine unplausibel, keine Übung zu sehen.
  - Zweistufig (Szene aus Text, dann Rezept „Person einsetzen“ mit dem Porträt als Bild 2; `Bearbeitet_00051_`,
    `_00052_`): 2 von 2 blieben Aufbau, Hände und Patient, das Gesicht wurde die Figur. Einmal lächelte sie danach
    eher zur Kamera.
- **Logo:** Test-Logo `Vorlage_Logo-Test.png`, erfunden und selbst gezeichnet („PHYSIO LINDENHOF“, Blatt im Kreis).
  - Symbol und Schriftzug waren in 6 von 6 Bildern richtig: Stickerei auf dem Porträt (`Bearbeitet_00045_`,
    `_00046_`, 2 MP), Schaufenster (`_00047_`, `_00048_`, 2 MP) und Tasse als neue Szene nur aus dem Logo (`_00049_`,
    `_00050_`, quadrat).
  - Die kleine Unterzeile auf dem Stoff hatte 2 von 2 Fehler („fiür“, „Praxls“), auf Fenster und Tasse war sie richtig.
  - Aus „Folienbeschriftung“ wurde 2 von 2 eine Milchglasfolie über der ganzen Scheibe; die Pflanzen dahinter
    verschwanden.
- Dauer: Porträt in neues Format 13–20 s (die Schätzung zeigte 10 s); 2 MP mit zwei Vorlagen 31–55 s (geschätzt 18 s).
- Nebenbefund: Deutsche Anführungszeichen „…“ in einem PowerShell-Prompt mit `"…"` beenden den Text; das Skript meldet
  „unrecognized arguments“. In SKILL.md vermerkt: in PowerShell `'…'` verwenden, die Bash ist nicht betroffen.
- **Eingebaut** (Auftrag Sascha: „Ja, auf jeden Fall. Bau die Vorschläge ein.“): zwei neue Vorschläge beim Bearbeiten
  in `werkstatt\web\studio.js` (`VORSCHLAEGE.figur`, `VORSCHLAEGE.logo`), nur Oberfläche, kein Dienst-Code.
  - „Figur in neue Szene“: Größe Querformat 16:9, markiert die Szenenbeschreibung, Hinweis zu Porträt, Haltung, Blick,
    Kamera und „Person einsetzen“ für Handlungen zu zweit.
  - „Logo aufbringen“: Größe wie Vorlage 1 mit 2 MP, markiert die Stelle, Hinweis zu Logo-Datei und Glas.
  - Die Schätzzeile nennt beim Format jetzt „Charakterblatt oder Figur in neuer Szene“.
- Prüfung am echten System, alles über die Oberfläche (Vorlage per „Als Vorlage“, Vorschlag gewählt, Turbo):
  - Figur, erster Wortlaut („die Person aus Bild 1 … behandelt die Schulter …“ ohne Haltung und Kamera): 2 von 2 stand
    sie nur lächelnd im Raum (`Bearbeitet_00057_`, `_00058_`).
  - Mit Haltung und Kamera, Patient nicht beschrieben: 1 von 2 gut, 1 von 2 erschien die Figur doppelt
    (`_00060_`, `_00061_`).
  - Endgültiger Wortlaut (wie der erfolgreiche Test `_00039_`, mit beschriebenem Patienten): 2 von 2 richtig, Hände
    sauber (`_00062_`, `_00063_`).
  - Logo ohne ausgeschriebenen Schriftzug: 3 von 3 fehlerfrei samt Unterzeile (`_00053_`, `_00054_` per Skript,
    `_00059_` über die Oberfläche). Auf Glas mit „Die Scheibe bleibt durchsichtig …“: 2 von 2 durchsichtig (`_00055_`,
    `_00056_`).
  - Tests: Werkstatt 91 OK, Zentrale 11 OK, `node --check studio.js` OK. Dienst nicht neu gestartet (die Oberfläche
    wird bei jedem Aufruf frisch gelesen).
  - Die Formulareinstellungen der Oberfläche habe ich nach den Proben zurückgesetzt (Neu, Max, feste Nummer, 1 Bild).
    Der zuletzt eingetragene Prompttext ging dabei verloren.
- Festgehalten in STUDIO.md (Abschnitt 6: zwei Rezepte samt Befunden, 7, 8, 11), SKILL.md („Figuren und Logos als
  Bild mitgeben“) und `references/webseiten.md`.

### Stufe 3j: Moodboards – Vorschläge in drei Formaten und Hybrid-Board (25.09.2026, fertig)

Auftrag Sascha: Moodboard-Rezepte, „Möglichkeiten für hoch, breit, square“, näher an die früheren GPT-Image-2-Boards;
Prompt analysieren, mit Astra abstimmen; nach Freigabe „1“ (Claude baut). Plan und Review (3 Runden, am Ende
APPROVED): `C:\Workstation\AI-Knowledge-System\Workspace\Handoffs\2026-09-25 Moodboard Studio Plan.md` und
`… Astra-Review-Log.md`.

- **Testreihe** (feste Variationsnummern, harte Fehler gezählt, Einzelheiten in STUDIO.md Abschnitt 6): Englisch mit
  festen Positionen schlug den alten und einen inhaltsgleichen deutschen Prompt; Hochformat 9:16 statt 2:3; Mockup im
  Hochformat als volle Zeile; Palettensatz mit getrennten Feldern und Kontur; Textur im Hochformat als ein Foto;
  Standard statt Turbo ohne Gewinn (3× Zeit). Endstand eingefroren: Quadrat/Quer 11, 22, 33 und Hoch 11, 22, 55 ohne
  harten Fehler; Hundezucht mit langem Namen und Umlaut 2 von 2.
- **Oberfläche** (`werkstatt\web\studio.js`, `index.html`): drei Vorschläge unter „Neu“ mit genau den abgenommenen
  Texten. `vorschlagEinsetzen()` setzt jetzt auch `format` und `qualitaet`. Der Formularzustand merkt sich den
  Moodboard-Vorschlag (Rezept-ID, Formatfamilie, Rastersatz; auch nach Neuladen). Passt das Format nicht, erscheint
  `#st-rezept-hinweis`: „Das Raster im Text passt nur zum Hochformat 9:16 oder 2:3 …“; fehlt der Rastersatz:
  „Rasterzuordnung ungeprüft“. Bekannte Formate sind fest ihrer Familie zugeordnet, eigene Größen mit 2 % Toleranz;
  Nutzertext wird nie umgeschrieben, ein geleertes Feld beendet die Zuordnung.
- **Geprüft im echten Studio** (Browser, eigenes Profil): Vorschlag setzt Format und Turbo und markiert den Namen;
  Warnung bei Quadrat und 4:5, keine bei 9:16 klein, 1664 × 2496 und 1152 × 2048; „Rasterzuordnung ungeprüft“ nach
  Entfernen des Rastersatzes; nach Leeren keine Warnung; Erstellen „Moodboard breit“ → `Bild_00074_` fehlerfrei;
  Export als WebP 1920 × 1072 über `studio.py export`. Tests: Werkstatt 92 OK, Zentrale 11 OK, `node --check` OK.
- **Hybrid-Board** (Moodboard-Skill, `C:\Workstation\Skills\aktiv\moodboard\scripts\board.py`, nur
  Standardbibliothek + ffmpeg + Edge headless): eine JSON-Beschreibung → WebP-Assets (Ausschnitte), HTML je Format,
  PNG 2× (2160 × 3840, 3840 × 2160, 2880 × 2880), `style-notes.md`, `manifest.json`. Prüft geladene Bilder/Schriften
  und die PNG-Größe; alle drei Formate in ≈ 7 s. Beispiel mit vorhandenen Studio-Bildern (keine neuen erzeugt):
  `OneDrive\Mood Board\outputs\2026-09-25-physio-lindenhof-hybrid\`; Hex-Werte aus den Farbfeldern von
  `Bild_00051_` gemessen.
- **Moodboard-Skill** neu: neutraler Kern (Weg A Stimmungsboard, Weg B Hybrid-Board, Zählregeln, Prompt-Regeln),
  Profile `profil-praxis.md` und `profil-hundezucht.md`, abgenommene Prompts in `references\prompt-recipes.md`,
  GPT Image 2 nur auf ausdrücklichen Wunsch. OneDrive-`AGENTS.md`: Kopieranweisung ersetzt, `skill-mirror` als
  historische Kopie gekennzeichnet (`HISTORISCH.md`), nichts gelöscht.

### Fehlerbehebung 25.09.2026: „Bild & Video ist aus“ während einer Renderung

- Meldung Sascha: Während eine Videorenderung lief, kam beim Erstellen eines weiteren Auftrags unter dem Knopf „Bild &
  Video ist aus. Bitte in der Modellzentrale starten.“, obwohl ComfyUI lief. Der Auftrag hätte in die Warteschlange
  gehört.
- Ursache, gemessen während der Renderung (6 min, etwa alle 1,5 s): ComfyUIs `/system_stats` antwortete jedes Mal
  erst nach 3,8–4,2 s, `/queue` meist nach 6–20 ms (zweimal 1,4 bzw. 3,5 s). Die Werkstatt fragte bei jeder Zustandsprüfung beide mit 3 s Frist ab. Die Zeitüberschreitung
  galt als „ComfyUI aus“, und `erzeugen` lehnte mit 409 ab. Die Anzeige oben konnte deshalb ebenfalls „aus“ zeigen.
- Behebung (`werkstatt\studio.py`, `comfy_zustand`): Ob ComfyUI läuft, zeigt nur noch `/queue` (Frist 5 s). Die
  Startoptionen mit dem Ausgabeordner liest die Werkstatt aus `/system_stats` einmal je ComfyUI-Prozess (Prozess-ID des
  Ports), mit 15 s Frist. `server.py` (`bildvideo`, Anzeige „ComfyUI bereit“) wartet auf `/queue` jetzt 5 statt 1,5 s.
- Neuer Test `test_comfy_zustand_liest_startoptionen_einmal_je_prozess`; Werkstatt 92 OK, Zentrale 11 OK.
- Neustart der Werkstatt erst, wenn nichts mehr läuft; die laufende Renderung wurde nicht abgebrochen.

### Stufe 3k: Anregungen aus „Qwen Image 2.1 – Runs Locally in ComfyUI“ (26.09.2026, fertig)

Auftrag Sascha: das Video von Nerdy Rodent (YouTube `iJoo2RuAfZ0`) samt Folien auswerten (Skill `watch`, mit
Standbildern), dann „2 und ja 1-7 testen und wenn es funktioniert korrekt implementieren“ (2 = Auswertung als
vorübergehendes Arbeitswissen ablegen). Auswertung, Ideenliste und Ergebnisse:
`C:\Workstation\Arbeitsmaterial\watch\Qwen Image 2.1 - Runs Locally in ComfyUI [iJoo2RuAfZ0]\studio-ideen.md`
(A1–A7 ohne Download, B1–B3 nur mit Download).

Die Versuche liefen als Vorschau direkt über ComfyUI (keine Dateien im Studio), mit den Abläufen aus
`werkstatt\studio.py`, feste Nummern 11 und 22, Turbo, wenn nicht anders genannt.

| Nr. | Idee aus dem Video | Ergebnis | Entscheidung |
|---|---|---|---|
| A1 | Durchsichtige Bilder direkt (Rahmen-Prompt der ComfyUI-Vorlage) | Person, Tasse, Pflanze je 2: 6 von 6 sauber freigestellt, 9–14 s, kein Saum auf Weiß, Magenta und Schwarz. Aber ein Schleier (Deckung 1–5 von 255 auf 24–47 % der Fläche) und Lila (RGB 164, 57, 208) unter durchsichtigen Stellen | übernommen, mit Aufräumen (Häkchen „Durchsichtiger Hintergrund“) |
| A2 | Banner 3:1, Panorama 4:1 | Praxis und Landschaft je 2: Aufbau 8 von 8 stimmig, 26 bzw. 36 s; einmal zwei Liegen, einmal ein seltsames Liegenbein; Freifläche links 4 von 4 | übernommen (`banner31`, `panorama41`, `max_seite` 4096) |
| A3 | Schnelles Hochskalieren ×2 per Bild zu Bild (Lanczos, 6 Schritte, denoise 0,25/0,35) | 2 Bilder → 5,2 bzw. 6,2 MP in 50–66 s, nur leicht schärfer; mit Turbo 21–27 s, aber weich. Unser Hochskalieren holt mehr Details: 2 MP Turbo 32 s, 4 MP Turbo 84–87 s | nicht übernommen |
| A4 | Kleinschrift mit Sampler `seeds_2` | Styleguide-Blatt 1664 × 928 mit 14 Texten; Turbo, Turbo + `seeds_2`, Euler 20, `seeds_2` 16, je 2: alle 8 mit 1–2 Fehlern; Hex 40/40, Farbnamen 39/40, „Segoe UI“ 7/8 falsch, „Farbpalette“ 2/8; 12–23 s, 19 s, 34–35 s, 50 s | Sampler nicht übernommen; Prompt-Regel in STUDIO.md |
| A5 | Bild als Stil-Vorlage | gegenständliche Vorlagen (Aquarell-Leuchtturm, flache Grafik mit Fahrrad und Haus), deutsch, englisch, lang mit „do not copy its content“, Vorlage 1024 und 512 px: 0 von 10, der Inhalt der Vorlage kam jedes Mal wieder. Abstrakte Textur 1 von 2; ohne Vorlage gleich gut | nicht übernommen; Regel „Stil in Worten“ |
| A6 | Schnellere Aufmerksamkeit (`ModelAttentionBackend`, „comfy kitchen attention“, INT8) | Turbo 13,2 → 12,2 s, Standard 38–42 → 34–36 s; zweiter Lauf jeweils pixelgleich; zu PyTorch im Mittel 1,5–2,1 von 255 Abweichung, Gesicht, Hände und Schrift gleichwertig | übernommen als `schnell` für neue Bildaufträge (revidiert die ungemessene Einschätzung aus 3e) |
| A7 | Jeden Finger beschreiben | Zeigen auf ein Poster und Hände auf einer Schulter, mit und ohne, je 2: 8 von 8 plausible Hände | nur dokumentiert (kein Gewinn) |

Umsetzung:
- `werkstatt\studio.py`: `durchsichtig_prompt`/`durchsichtig_beschreibung`, `_mit_durchsichtig` (Knoten 80–95: Schleier
  bis `rest_bis` 0,02 weg, darüber gestreckt, ganz Durchsichtiges weiß), `_mit_schnell` (Knoten 26, als letzter Schritt
  in `bild_graph`, `freistellen_graph` und `verbessern_graph`). `_pruefen` nimmt `durchsichtig` (nur `bild`) und
  `schnell` (nur Bilder, nur wenn eingeschaltet) an, sonst still ignoriert. `einstellungen()` meldet
  `schnell_verfuegbar` und `durchsichtig_verfuegbar`; `einstellungen_aus_graph` erkennt beides im gespeicherten Ablauf;
  Begleitdaten `durchsichtig` und `schnell`. Ohne die Felder bleibt jeder Ablauf wie bisher („Nochmal“ alter Bilder).
- `werkstatt\config.json`: Abschnitte `durchsichtig` und `schnelle_aufmerksamkeit`, Formate `banner31` und
  `panorama41`, `max_seite` 4096 (das Pixelbudget 4,3 MP bleibt die Grenze).
- `studio.js`/`index.html`: Häkchen „Durchsichtiger Hintergrund (Motiv freigestellt, PNG)“ nur unter „Neu“, Hinweis in
  der Zeitschätzung, „Nochmal“ und „Mit Änderungen“ übernehmen es, Detailansicht „· durchsichtiger Hintergrund“,
  Bibliothekskachel mit Schachbrett. Neue Bildaufträge schicken `schnell: true`, wenn verfügbar; „Nochmal“ nur, wenn
  das Original es hatte. `messungen.py`: Zusatz „· schnell“.
- Skill `bild-video-studio`: `bild --durchsichtig` (bricht ab, wenn die Werkstatt es nicht meldet), Formate,
  `schnell` automatisch, Export behält die Transparenz durchsichtiger Bilder; SKILL.md und `references\webseiten.md`.
  Moodboard-Skill: Nachtest Kleinschrift unter „Grenzen“. STUDIO.md: Abschnitte 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.
- Tests: Werkstatt 96 OK (neu: Rahmen-Prompt und Umkehrung, Aufräum-Ablauf, Reihenfolge der Knoten 24 → 25 → 26 → 7,
  Prüfung der Felder, Banner-Grenzen), Zentrale 11 OK, `node --check` OK.

Prüfung am echten System (26.09.2026, 19:48–19:55, Projekt „Werkstatt-Abnahme“, Werkstatt neu gestartet):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Durchsichtig über den Skill | `Bild_00075_` (Tasse), 14,2 s, Schleier 0,1 %, unter durchsichtigen Stellen Weiß; Export als WebP mit Alpha (yuva420p), als JPEG weiß |
| 2 | Durchsichtig über die Oberfläche | Häkchen nur unter „Neu“; `Bild_00078_` (Monstera), 13,8 s, mit `durchsichtig` und `schnell`; Kachel mit Schachbrett |
| 3 | Panorama | `Bild_00076_` 4096 × 1024 in 30,4 s mit `schnell`, sauber; Banner und Panorama in der Formatliste |
| 4 | Schnell in den übrigen Bildarten | `Freigestellt_00010_` (13,6 s) und `Verbessert_00009_` (15,5 s) mit Knoten 26. Das Verbessert-Bild ist inhaltlich unbrauchbar (Hand ohne Arm), weil der Test eine Hand an eine Stelle ohne Arm verlangte; geprüft wurde nur der Ablauf |
| 5 | Alte Bilder unverändert | „Nochmal“ von `Bild_00029_` → `Bild_00077_` pixelgleich, ohne `schnell` |
| 6 | Formular | Einstellungen der Oberfläche nach den Proben wiederhergestellt |

Nachtrag 26.09.2026, 20:05–20:25 – durchsichtige Bilder weiterbearbeiten (beim Nachziehen der Doku aufgefallen: die
Großansicht bot bei durchsichtigen Bildern „Stelle verbessern“, „Freistellen“ und „Hochskalieren“ an):
- Proben über den Skill: Monstera `Bild_00078_` auf 2 MP hochskaliert → `Bearbeitet_00068_` durchsichtig, aber ohne
  Aufräumen (Schleier auf 25 % der Fläche, Lila darunter) und eher gemalt als fotografiert. `Freigestellt_00010_`
  hochskaliert → `_00069_` auf Weiß. Tasse `Bild_00075_` rot gefärbt → `_00070_` auf Weiß. Durchsichtig in 4 MP
  (2048²) → `Bild_00079_` sauber in 31,5 s (Tassenboden am unteren Rand).
- Ein WebP-Export von `_00068_` hätte ohne Transparenz einen lila Hintergrund gezeigt, weil der Export nur markierte
  Bilder als durchsichtig behandelte. Messung aller 158 normalen Bilder: Qwen-Bilder sind nie ganz deckend (Deckung an
  bis zu 97 % der Pixel 220–254, vereinzelt bis 157), aber keines hat Stellen unter 50 %.
- Umgesetzt: Die Großansicht zeigt bei durchsichtig erzeugten Bildern wie bei freigestellten nur „Als Vorlage“
  (`studio.js`). Der Skill erkennt echte Transparenz (mehr als 0,1 % der Pixel unter 50 % Deckung, per ffmpeg; normale
  Bilder 0 %, durchsichtige 32–49 %), lehnt `hochskalieren`, `auffrischen` und `verbessern` dafür mit Alternativen ab,
  weist bei `bearbeiten` darauf hin und behält beim Export die Transparenz auch unmarkierter Bilder; JPEG lehnt er
  ab, wenn darunter kein Weiß liegt. Geprüft: Großansicht Monstera nur „Als Vorlage“, normales Bild alle vier Knöpfe;
  drei Ablehnungen ohne Auftrag; Exporte `_00068_` → WebP mit Alpha (auf Weiß ohne Saum), → JPEG abgelehnt,
  `Bild_00075_` → JPEG weiß und WebP mit Alpha, `Bild_00077_` → WebP und JPEG ohne Alpha; `node --check` OK.
- Nicht gebaut (möglicher nächster Schritt): Bearbeiten eines durchsichtigen Bildes so, dass es sauber durchsichtig
  bleibt (Aufräumen auch beim Bearbeiten, wenn Bild 1 durchsichtig ist). Heute: danach „Freistellen“.

Nicht gebaut, weil ein Download nötig wäre (Entscheidung Sascha, „Offen“): B1 Maske per Wort (SAM3), B2 Pose- oder
Tiefensteuerung, B3 INT8-Modell von Qwen 2.1. Am 27.09.2026 auf Auftrag nachgeholt (Stufe 3l).

### Stufe 3l: Hilfsmodelle und INT8 (27.09.2026, fertig)

Auftrag Sascha: „Bitte alles downloaden und einbauen, was Sinn macht. Wofür das kleinere INT8-Modell von Qwen?“ –
also die Modelle hinter B1–B3 aus 3k laden, prüfen und einbauen, was sich bewährt.

**Geladen** (alle von Comfy-Org auf Hugging Face, Größe und SHA-256 gegen die Angaben des Repos geprüft; Skript im
Scratchpad der Sitzung, nur Standardbibliothek; Ziel `…\Lokale-LLM\ComfyUI\models\<Ordner>`):

| Datei | Repo / Ordner | Größe | SHA-256 (Anfang) | genutzt |
|---|---|---|---|---|
| `birefnet.safetensors` | BiRefNet / `background_removal` | 0,44 GB | `9ab37426bf4d` | ja: schnelles Freistellen |
| `lucida.safetensors` | BiRefNet / `background_removal` | 0,88 GB | `a43e3dd84cbe` | nein (Reste) |
| `depth_anything_3_mono_large.safetensors` | Depth-Anything-3 / `geometry_estimation` | 1,34 GB | `9b44eda5bedb` | nein (kein Gewinn) |
| `sam3.1_multiplex_fp16.safetensors` | sam3.1 / `checkpoints` | 1,75 GB | `9ba99c92703c` | ja: Stelle per Wort |
| `sdpose_wholebody_fp16.safetensors` | SDPose / `checkpoints` | 1,92 GB | `63d01f9a7494` | ja: Pose-Skelett |
| `qwen_image_2.1_int8_convrot.safetensors` | Qwen-Image-2.1 / `diffusion_models` | 7,26 GB | `cb74113cb03f` | ja: neue Bildaufträge |
| `qwen3vl_8b_int8_convrot.safetensors` | Qwen-Image-2.1 / `text_encoders` | 9,35 GB | `8bfd0f6e12ab` | ja: neue Bildaufträge |
| `qwen3.5_9b_qwen_image_2.1_pe_t2i.int8_convrot.safetensors` | Qwen-Image-2.1 / `text_encoders` | 9,47 GB | `9182abae56fe` | ja: Wunsch ausformulieren |

Nicht geladen: der Prompt-Enhancer für Bearbeitungen (`…pe_i2i…`, 9,47 GB; Bearbeitungsprompts sind über die Rezepte
schon genau), RT-DETR und SAM-3D-Body (kein Einsatz im Studio).

**Versuche** (Vorschau direkt über ComfyUI mit den Abläufen der Werkstatt, feste Nummern 11 und 22, Turbo; Tafeln im
Scratchpad der Sitzung):

| Nr. | Was | Ergebnis | Entscheidung |
|---|---|---|---|
| B3 | INT8 statt BF16 (Bildmodell, dazu INT8-Text-Encoder) | gleiche Nummer, 1328²: mit schneller Aufmerksamkeit Turbo 12,3 → 7,1 s, Standard 34,6 → 16,5 s; ohne 4 MP Turbo 37,8 → 25,5 s, Hochskalieren 2 MP 30,6 → 22,4 s. 3090 9,1–10,4 statt 15,7–16,9 GiB (Hochskalieren 14,1 statt 20,5). Mittlere Abweichung zu BF16 0,9–4,1 von 255, Aufbau gleich; Gesicht, Hände, Schrift und 4 MP vergrößert verglichen: kein Unterschied in der Qualität zu sehen | übernommen für neue Aufträge (`int8`) |
| – | Freistellen mit BiRefNet bzw. Lucida (6 Bilder: Wiese, 2 Porträts, Hund, Praxis 4 MP, Behandlung) | BiRefNet je etwa 1 s, 6 von 6 sauber, feine Haare als weiche Kante (Qwen schneidet sie ab), auf dunklem Grund heller Saum an halbdurchsichtigen Kanten; ließ das Kissen unter dem Hund von selbst weg. Lucida 2 von 6 mit Resten (Kissen-Schleier, Stück Liege) | BiRefNet übernommen, wenn nichts beschrieben ist (`verfahren: schnell`) |
| B1 | Maske per Wort (SAM3.1, 15 Suchen in 5 Bildern) | je etwa 1 s; 14 von 15 richtig (Hände, Hund, Fahrrad, Gesicht, Haare, Frau, Baum, Liege englisch); ohne Anzahl nur der sicherste Treffer, „hand:4“ fand beide Hände; deutsch „Hund“, „Fahrrad“, „Hand“ richtig, „Liege“ fand die Therapeutin | übernommen als „Stelle per Wort“ beim Verbessern (`stelle`) |
| B2 | Pose-Skelett (SDPose) und damit Pose übernehmen (Winken, Arme zur Seite mit Band, Band über dem Kopf; deutsch und englisch, je 2 Nummern) | Skelett je 1–2 s; Haltung 12 von 12 wie vorgegeben, Person aus Bild 2 erkennbar. Das Band hing 3 von 4 wie ein Schal und lag 4 von 4 vor dem Gesicht, wo die Hände im Vorbild auf Augenhöhe waren. Gegenprobe nur mit Text (Arme weit zur Seite): 2 von 2 – einfache Haltungen gehen auch ohne | übernommen: Art „Pose“ und Vorschlag „Pose übernehmen“ |
| B2 | Mehrere Personen im Skelett (nachträglich, 10:55): SDPose nimmt ohne Rahmen das ganze Bild als eine Person (Behandlung: nur die Therapeutin). SAM3 („person:6“) liefert Personenrahmen für den Eingang `bboxes` | Behandlung beide Personen; Einzelpersonen (Wiese, Porträt, Band) gleich wie ohne; Raum ohne Person: leeres Skelett, kein Fehler; dicht überlappende Personen (Übung mit Band) weiter nur eine; ~1 s mehr. Zwei-Personen-Skelett als Bild 1 mit getauschten Rollen: Aufbau, Ausschnitt und Griffe 2 von 2 wie im Foto (nur Text: Handlung 2 von 2, aber anderer Aufbau) | übernommen als Feld `personen` für neue Pose-Aufträge (ohne Download, SAM3 ist schon da) |
| B2 | Tiefenkarte (Depth Anything 3) als Bild 1, Behandlungsraum → Wartezimmer | Aufbau blieb, die Liege aber auch; mit dem Foto selbst als Bild 1 gleich gut und detailreicher. Beim Eingang mit Schaufenster war die Tiefenkarte fast leer | nicht übernommen |
| – | Prompt-Enhancer (Qwen3.5 9B INT8, Systemtext der ComfyUI-Vorlage `image_qwen_image_2_1_t2i`), 4 kurze deutsche Wünsche × 2 Nummern | Schulterbehandlung direkt 0 von 2 passend, ausformuliert 2 von 2; Wartezimmer direkt wie ein Labor, ausformuliert stimmig; Hund und Dehnen schöner, aber beide Hunde Golden Retriever. Einmal ein erfundener Wandspruch mit Tippfehler. Auf der 3090 15–34 s statt 7 s (Spitze 18,7 GiB); auf der 3080 neben dem Text-Encoder 517 s | übernommen als Häkchen „Wunsch ausformulieren lassen“ (nur neues Bild, Enhancer fest auf gpu:0) |

Antwort auf die INT8-Frage: Das INT8-Modell ist dieselbe Qwen-Image-2.1 in 8-Bit-Ganzzahlen statt 16-Bit-Gleitkomma,
halb so groß. Die 3090 kann INT8 besonders schnell rechnen; deshalb brauchen Bilder etwa die Hälfte der Zeit und
6 GiB weniger Grafikspeicher, bei gleicher Qualität in unseren Vergleichen.

Umsetzung:
- `werkstatt\studio.py`: `qwen_dateien` (INT8 je Auftrag), `_mit_ausformulieren` + `ausformulieren_text`/
  `ausformulieren_wunsch`, `freistellen_schnell_graph`, `pose_graph`, `finden_graph`, `png_lesen` (PNG-Leser für
  8 Bit, alle Filter), `maske_hochrechnen`; neue Art `pose` (`HILFS_ARTEN`: ohne Qwen, keine Stufe, `anzahl` 1;
  mit `personen` SAM3-Personenrahmen für SDPose);
  `_pruefen` nimmt `int8`, `verfahren`, `ausformulieren` an, `_verbessern_pruefen` statt einer Maske auch `stelle`;
  `_stelle_finden` sucht vor dem Verbessern und speichert die Maske am Auftrag; `…_verfuegbar` je Modell in
  `einstellungen()`; Zeitschätzung mit eigenem INT8-Median; Grafikspeicher `bedarf_hilfe` bzw. mit Enhancer 20 + 4
  GiB; `einstellungen_aus_graph` erkennt INT8, Enhancer, Pose und BiRefNet im gespeicherten Ablauf; Begleitdaten
  `int8`, `verfahren`, `stelle`, `ausformulieren`, `prompt_ausformuliert`. Ohne die neuen Felder bleibt jeder Ablauf
  wie bisher.
- `werkstatt\ausformulieren_t2i.txt`: Systemtext des Enhancers aus der ComfyUI-Vorlage (unverändert übernommen).
- `werkstatt\config.json`: `modelle.unet_int8`/`clip_int8`, Abschnitte `int8`, `ausformulieren`, `pose` (mit
  `personen`), `freistellen.schnell_modell`, `verbessern.finden`, `bedarf_hilfe_mib` (6 GiB auf der 3090), jeweils mit
  `grund`.
- `studio.js`/`index.html`: Art „Pose“ (nur, wenn verfügbar), Feld „Oder Stelle per Wort finden“ beim Verbessern,
  „Was soll bleiben?“ leer = schnell (Qualität und Variation ausgeblendet), Häkchen „Wunsch ausformulieren lassen“,
  Vorschlag „Pose übernehmen“, Großansicht „Pose-Skelett“ bzw. beim Skelett „Als Pose-Vorlage“, Zeilen
  „Ausformuliert“, „Stelle per Wort“, „Verfahren“, „Personen“, Modell „· INT8“; neue Aufträge schicken `int8: true`
  bzw. beim Skelett `personen: true`, „Nochmal“ nur, wenn das Original es hatte. Beim Skelett und beim schnellen
  Freistellen ist „Variation“ aus (jede Nummer gibt dasselbe), beim Skelett auch „Prompt kopieren“. Der Hinweis bei
  mehreren Vorlagen nennt statt „Anzahl 4“ jetzt das Pose-Skelett. Quadrat-Moodboard mit neuer Texturzeile (unten).
  `messungen.py`: Pose-Skelett (· alle Personen), BiRefNet, Zusätze „· INT8“, „· ausformuliert“, „· Stelle per Wort“.
- Skill `bild-video-studio`: `status` meldet die neuen Möglichkeiten, `pose`, `verbessern --stelle`, `freistellen`
  ohne Motiv schnell (`--genau` für Qwen), `bild --ausformulieren`, INT8 automatisch; SKILL.md, `references\webseiten.md`.
  Moodboard-Skill: Ausformulieren nicht für Moodboards. STUDIO.md: Abschnitte 1, 3, 4, 6–12.
- Tests: Werkstatt 109 OK (neu: INT8-Dateiwahl, schneller Freistell-Ablauf, Pose mit und ohne Personenrahmen, Stelle
  per Wort mit PNG-Leser aller Filter und Hochrechnen, Ausformulieren samt Umkehrung, Prüfung der neuen Felder,
  Begleitdaten), Zentrale 11 OK, `node --check` OK.

Prüfung am echten System (27.09.2026, 10:20–10:29, Projekt „Werkstatt-Abnahme“; ComfyUI, Zentrale und Werkstatt
waren nach einem Neustart des PCs aus und wurden gestartet, die Werkstatt zuletzt 10:28 mit dem fertigen Stand):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | INT8 über die Oberfläche | `Bild_00080_` 8,0 s (Turbo, 1328²), pixelgleich zur Probe, Modell „· INT8“ |
| 2 | Alte Bilder unverändert | „Nochmal“ von `Bild_00076_` (BF16, Panorama) → `Bild_00083_` pixelgleich, weiter BF16 |
| 3 | Schnell freistellen | `Freigestellt_00011_` 1,5 s, `_00012_` 0,7 s; Qualität und Variation ausgeblendet |
| 4 | Pose-Skelett und Pose übernehmen | `Pose_00001_`–`_00003_` 1,2–1,9 s, pixelgleich zur Probe; „Als Pose-Vorlage“ setzt Skelett und Vorschlag; `Bearbeitet_00071_` 14,3 s mit Porträt `Bild_00027_`: Haltung und Gesicht stimmen |
| 5 | Stelle per Wort | `Verbessert_00010_` („hand:2“, Turbo, 17,9 s) und `_00011_` („hand“, 29,3 s): Masken genau auf den Händen; da die Hände schon gut waren, nur 0,01–0,24 % der Pixel geändert |
| 6 | Ausformulieren | `Bild_00081_` 20,1 s (erfand ein Poster „PHYSIOTHERAPY“), mit „ohne Schrift“ `Bild_00082_` 34,4 s ohne Schrift; „Nochmal“ `Bild_00081_` → `Bild_00084_` gleicher Text, gleiche Pixel |
| 7 | Oberfläche | Sichtbarkeit der neuen Felder je Art, Großansicht, Schätzungen; keine Fehler in der Konsole; Formular danach wiederhergestellt |
| 8 | Moodboard-Rezepte mit INT8 (über den Skill, gleiche Prompts und Nummern wie die Abnahme 3j, 10:35–10:45) | 17–22 s statt ~37 s. Quer 11, 22, 33 und Hoch 11 fehlerfrei (`Bild_00086_`, `_00093_`, `_00094_`, `_00087_`). Quadrat: Texturkachel 2 von 3 in zwei Kacheln zerfallen (`_00085_`, `_00089_`; `_00088_` fehlerfrei) – mit der Texturzeile des Hochformats 3 von 3 fehlerfrei (`_00090_`–`_00092_`). Quadrat-Rezept in `studio.js` und im Moodboard-Skill entsprechend geändert |
| 9 | Neue Skill-Befehle (10:49–10:50) | `pose` → `Pose_00004_` 1,5 s; `freistellen` ohne Motiv → `Freigestellt_00013_` 0,8 s (BiRefNet); `verbessern --stelle "raised hand"` → `Verbessert_00012_` 13,1 s, Maske genau auf der erhobenen Hand, neue Hand mit fünf Fingern; `bild --durchsichtig --ausformulieren` und `verbessern` ohne Stelle abgelehnt. Ein Aufruf ohne `--projekt` landete im Studio-Wurzelordner und wurde mit „Verschieben“ nach Werkstatt-Abnahme gelegt (`Freigestellt_00001_ (2)`) |
| 10 | Alle Personen im Skelett (Werkstatt neu gestartet 10:57) | `Pose_00005_` aus der Behandlung `Bild_00077_`: beide Personen (vorher `Pose_00004_` nur die Therapeutin), 1,4 s, `personen: true`; Großansicht zeigt „Personen: alle“, „Variation“ und „Prompt kopieren“ sind beim Skelett aus |

### Stufe 3m: Videos weiterführen (27.09.2026, fertig)

Auftrag Sascha: „Lösche was wir nicht mehr brauchen. Dann dieses Video mit Watch B anschauen, falls es für dich Sinn
macht“ (YouTube `kqP09NfJXaQ`, „Mini Video Editor Timeline Node for H3!“, ChanonDevs, mit eingefügtem Transkript) und
das Repo `chanon/comfyui-obvpm-timeline`: „Weitere Verbesserungen und neue Workflows planen und erstellen und
ergänzen. Wenn was unklar ist, frag Astra über den Codex-Skill.“

- **Aufräumen:** siehe „Offen“ (171 Testdateien und Probe-Uploads in den Papierkorb).
- **Video nicht mit watch angesehen:** Transkript und Beschreibung lagen vollständig vor, das Repo (GPL-3.0) ließ sich
  lesen. Es speichert je Clip die Latents (`.mctx`) und hält sie per Latent-Maske fest, dazu eine Zeitleiste als
  Oberfläche. Für das Studio zählte das Verfahren, nicht die Oberfläche; die Bilder des Videos hätten nichts gezeigt,
  was nicht im Code steht. Übernommen wurde die Idee, kein Code.
- **Plan:** mit Vorversuchen (unten) als `AI-Knowledge-System\Workspace\Handoffs\2026-09-27 Studio Video weiterführen
  Plan.md`; von Astra (Codex, schreibgeschützt) in fünf Runden geprüft und freigegeben (`… Astra-Review-Log.md`
  daneben). Astras wichtigste Punkte: Zeitgrenzen und Ton exakt an Bildgrenzen, Quellen per eigenem MP4-Leser und
  Prüfsumme prüfen, „keine Antwort“ nie als Stillstand werten, Nochmal ohne neue Rundung.

**Vorversuche** (ComfyUI 0.37, fl2va INT8, Turbo 8 Schritte, 960 × 544; Messgröße: mittlerer Betrag der
Bilddifferenz 0–255 in 240 × 136, „normal“ = Median von Bild zu Bild):

| Versuch | Ergebnis | Entscheidung |
|---|---|---|
| Vorn 39 Bilder (samt Ton) festhalten (`MiniMaxH3AddGuide`, 17k+5 Bilder, 65 Ton-Latents) | Stück getroffen 3,97; Nähte 12,3 / 11,3 bei normal 13,2–14,3, ohne Sprung | übernommen (Verlängern, Verbinden, Schleife) |
| Am Ende 39 Bilder festhalten | harter Schnitt direkt davor (39,2 bei normal 1,1), auch mit Prompt für dieselbe Einstellung (51,8); mit 5 Bildern Ruckeln | verworfen |
| Am Ende ein Endbild (`last_frame` von fl2va) | Naht 2,7 bei normal 1,3–1,6 | übernommen (Davor, Verbinden, Schleife) |
| Ton zusätzlich am Ende anheften | stört das Bild nicht, liegt aber zeitlich falsch | verworfen |
| Schleife mit zwei 39er-Stücken | zwei harte Schnitte (104 / 58) | verworfen; vorn Stück, hinten Endbild: Nähte 2,5 / 3,5 bzw. 3,5 / 6,5 |
| Zusammensetzen mit `ConcatenateVideo` | Bildspur ungeschnittener Datei-Stücke bitgleich (Remux); mit Zeitfenster alles neu kodiert (Abweichung 1,36) | übernommen |

**Abweichungen vom Plan** (bei der Umsetzung gemessen):
- Rollen `ausgang` (Clip davor) und `ziel` (Clip danach) statt `clip`/`clip_danach`: beim Davor-Setzen ist der einzige
  Clip der Clip danach.
- Zeitfenster per `Video Slice` 1 ms vor den Bildgrenzen statt `VideoTemporalCrop`: zusammengesetzte Videos (auch die
  eigenen Ergebnisse) haben ±0,5 ms Zittern in den Zeitstempeln; ein genaues Fenster verlor dann ein Bild.
- Ton nicht je Stück in `CreateVideo`, sondern als ganzer Ton (`complete_audio`), exakt aus `LoadAudio` bzw. dem neuen
  Clip geschnitten: Stücke aus `CreateVideo` laufen durch einen MKV-Puffer mit ms-Zeitstempeln (Zittern, am Ende
  1,3 ms zu kurz).
- H3 rundet die Tonlänge: Bei L mod 3 = 2 (158, 209, 260, 311, 362 Bilder) fehlen 8,3 ms. Solche Clip-Längen bietet
  das Studio nicht an; zu kurzer Quellton (Studio-Videos von 13 und 15 s) wird mit Stille aufgefüllt, auch im
  festgehaltenen Stück. `mp4_info` erlaubt deshalb 25 ms zu kurzen Ton und eine B-Bild-Verzögerung in der Edit-List.
- „Nochmal“ schickt zusätzlich die Prüfsummen der Clips mit (ComfyUI vergibt den Namen der jüngsten Datei nach dem
  Papierkorb neu).
- Warten mit einem Handle auf den ComfyUI-Prozess statt einer gemerkten PID (eine PID kann neu vergeben werden).

Umsetzung:
- `werkstatt\studio.py`: Art `video_weiter` (`VIDEO_ARTEN`), `WEITER_MODI`, `weiter_laenge`/`weiter_laenge_ok`
  (17k+5-Raster, 124–345, ohne L mod 3 = 2), `weiter_bereiche` (Führung, Endbild, neuer Teil, Stücke, Gesamtlänge; Schnitte
  mit Mindestlängen), `weiter_graph`, `datei_pruefsumme`, `mp4_info` (eigener MP4-Leser), `_weiter_quellen`/
  `_weiter_pruefen` (nur Bibliothek, gleiche Größe, bis 60 s, `clip_bilder` für „Nochmal“, `pruefsummen`), erneute
  Prüfung vor der Übergabe in `_rechnen`, Begleitdaten (`modus`, `clip_bilder`, `neu_bilder`, `neu_sekunden`,
  Schnitte, `quellen`), `einstellungen.arten`. Für alle Aufträge: `_comfy_rechnen` hält einen Prozess-Handle und
  wartet bei fehlender Antwort weiter, `_comfy_abbrechen` ohne Frist, `zentrale.halten` alle 20 s in beiden Schleifen.
- `gemeinsam\winapi.py`: `prozess_oeffnen`, `prozess_beendet` (True nur bei bestätigtem Ende), `handle_schliessen`.
- `studio.js`/`index.html`: Art „Weiterführen“ mit „Wie weiterführen?“, Clip-Feldern nur aus der Bibliothek,
  „Reihenfolge tauschen“, „Neues Stück“ (tatsächliche Sekunden je Modus), Kürzen in Sekunden (Rundung angezeigt),
  Schätzung mit neuer und gesamter Länge, Hinweise (zu kurz, ungleich groß, über 60 s), sichtbare Grenzen je Modus;
  Großansicht „Weiterführen:“ mit fünf Knöpfen; Kacheln, Großansicht, „Nochmal“ (mit `clip_bilder` und Prüfsummen),
  „Mit Änderungen“. `messungen.py`: Art „Video weiterführen“ (gezählt wird der gerechnete Clip).
- Skill `bild-video-studio`: `weiter <clip> ["<prompt>"] --modus … [--danach] [--neu] [--schnitt-ende]
  [--schnitt-anfang]`, `status` meldet `weiterfuehren`, `bibliothek` nennt Sekunden; SKILL.md, `references\webseiten.md`.
  STUDIO.md: Abschnitte 1, 3, 7–12. README, AGENTS.md.
- Tests: Werkstatt 131 OK (neu: Längen und Raster, Bereiche aller Modi mit Schnittgrenzen, Zeitfenster, Abläufe aller
  Modi samt Ton-Verkettung und Auffüllen, `mp4_info` an künstlichen MP4-Strukturen mit allen Ablehnungsgründen und an
  allen echten Studio-Videos, Prüfung im Dienst, Prüfsumme vor der Übergabe, Begleitdaten und „Nochmal“, Verlängern
  eines Ergebnisses, Warten und Abbrechen mit simulierter Uhr über 120 s, echtes Prozessende, Zeitschätzung), Zentrale
  11 OK, `node --check` OK.
- Zusätzlich (aus der Abnahme): **Zeitschätzung für Videos** neu. Die Zeit je Schritt wächst etwa mit dem Quadrat
  von Pixeln × Bildern, festgehaltene Bilder und Start-/Endbilder rechnen mit; die lineare Schätzung ergab für
  175 + 39 Bilder 197 statt 301 s. Jetzt `Grundzeit 30 s + Schritte × Sekunden je Schritt × (Pixel × wirksame
  Bilder / 960·544·124)²` (`video_zeit`, Konfiguration `video.zeit` mit 12,4 s, gelernt aus eigenen Läufen ohne
  Referenz-Clips), in Dienst und Formular gleich. Exponent aus sechs Messpunkten (13,8 s bis 93 s je Schritt): 2,0
  passt auf ±15 %, 1,7 wich beim größten Clip um −24 % ab.

Prüfung am echten System (27.09.2026, 12:57–14:17 mit Pause, Projekt „Werkstatt-Abnahme“, 8 Schritte, Nummer 11, 960 × 544;
gemessen mit eigenen Skripten: Bildzahl, Pakete und dekodierte Bilder gegen die Quelle, Ton-Versatz per
Kreuzkorrelation, Sprung an jeder Naht gegenüber dem Median der Nachbarbilder, Sichtprüfung der Standbilder). Parallel
arbeitete eine andere Sitzung mit dem Studio (Projekt „Haltungsanalyse Sichtprobe“); ihre Bilder wurden vorgelassen,
meine wartenden Testvideos dafür kurz zurückgestellt und danach unverändert wiederholt:

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Verlängern über den Skill (`Video_00007_` → `Video_00009_`, Prompt des Clips) | 260 Bilder wie geplant, 301 s; Original Paket für Paket bitgleich; Ton-Versatz 0,0 ms am Anfang und Ende des Originalteils, Ton 1,3 ms kürzer als das Bild; Naht 11,6 bei sonst 12,3 – nicht zu sehen |
| 2 | Kette: `Video_00009_` noch einmal verlängern (`Video_00014_`, neuer Prompt „setzt sich hin“) | 396 Bilder, 312 s; die 260 Bilder der Quelle (selbst zusammengesetzt, mit Zittern) bitgleich, die ersten 124 über beide Runden dieselben Pakete wie `Video_00007_`; Versatz 0,0 ms; Naht 13,1 bei sonst 10,2; der Hund wird langsamer und setzt sich wie beschrieben. Ton des Originals nach einer Runde 21,6 dB, nach zwei 18,7 dB Abstand zum Original |
| 3 | Davor setzen (`Video_00006_` → `Video_00010_`, eigener Prompt „aus der Tür in den Raum“) | 247 Bilder, 141 s; Clip danach bitgleich, Ton-Versatz 0,0 ms (belegt: das neue Stück hat genau so viel Ton wie Bild); Naht 3,8 bei sonst 1,9. Das Stück erfand einen warmen Sonnenstrahl, den der Clip am Anfang nicht hat: in den letzten 7 Bildern 20 % dunkler – als Hinweis in Formular, STUDIO.md und Skill |
| 4 | Verbinden mit Kürzen (`Video_00008_` Ende −0,5 s → `Video_00002_` Anfang −0,25 s, `Video_00011_`) | 365 Bilder, 319 s; Schnitte genau (112 + 135 + 118 Bilder), einmal neu kodiert (Abweichung 0,87), Ton gleich lang, Versatz 0,0 ms. **Zweiter Übergang ein harter Schnitt** (Sprung 60 bei sonst 2): Der Prompt beschrieb nur eine Fahrt im ersten Raum, das Stück blieb dort und sprang erst im letzten Bild zum ganz anderen Raum des zweiten Clips. Quelltext geprüft: `MiniMaxH3AddGuide` hängt an die Schlüsselbilder an, das Endbild ging nicht verloren. Die Vorversuche hatten Ziel und Anfang aus demselben Clip |
| 5 | Verbinden derselben Clips mit beschriebenem Weg („… durch die offene Glastür in den Nebenraum, einen kleineren, hellen Behandlungsraum mit … gepolsterter weißer Behandlungsliege, einem Vorhang …“), 9,9 s neu, ohne Kürzen (`Video_00015_`) | 485 Bilder, 705 s (neue Schätzung 675 s); beide Clips Paket für Paket bitgleich (umverpackt vor und hinter dem neuen Teil); Ton 1,7 ms kürzer als das Bild. Die Kamera fährt durch die Tür in den Nebenraum und kommt genau auf dem ersten Bild des zweiten Clips an: Sprung 3,0 bei sonst 1,0 (vorher 60). Geändert waren Prompt und Länge zugleich |
| 6 | Schleife über die Oberfläche (Großansicht „Schleife schließen …“, Erstellen; `Video_00013_`) | 259 Bilder, 327 s; `neu_sekunden` 5,625 und `clip_bilder` 175 kamen genau an; Original bitgleich; Wiederholstelle Sprung 5,3 bei sonst 2,8, letztes Bild steht fast wie Bild 0; die Kamera kehrt für den Rückweg sichtbar um |
| 7 | Verlängern eines Clips mit zu kurzem Ton (Probe `_versuche/schleife2`, 158 Bilder, Ton 8,3 ms kurz; `Video_00012_`) | 243 Bilder, 208 s; Auffüllen im festgehaltenen Stück und im Stück wirkt (Ton im Ergebnis nur 1,0 ms kürzer); Original bitgleich, Naht 4,9 bei sonst 3,1. Inhaltlich fuhr die Kamera weiter auf die dunkle Tür zu, mit der die Quelle endet, statt „an den Pflanzen vorbei“ – die Bewegung setzt sich stärker durch als der Prompt |
| 8 | Abbrechen während der Rechnung (R4b nach 83 s, damit vier wartende Bilder der anderen Sitzung nicht 10 min warten) | ComfyUI führte den Auftrag nach 1,6 s nicht mehr, die Werkstatt meldete „Abgebrochen.“ nach 2,0 s, die Anmeldung bei der Zentrale endete nach 2 s (Protokoll, ganze Sekunden) – Reihenfolge stimmt; dazwischen „Wird abgebrochen; ComfyUI beendet noch den laufenden Rechenschritt …“. Danach „Wiederholen“ |
| 9 | Abbrechen während des Dekodierens (eigener Auftrag, Abbruch 1 s nach Beginn des Video-Dekodierens, 170 s nach dem Anlegen) | ComfyUI meldete „Processing interrupted“ im Video-VAE und führte den Auftrag nach 1,8 s nicht mehr; die Werkstatt meldete „Abgebrochen.“ nach 2,2 s, die Anmeldung endete nach 2 s; keine halbe Datei. Der kurze Moment des Zusammensetzens danach (wenige Sekunden) ließ sich nicht gezielt treffen; er folgt derselben Warte-Logik (Unit-Tests) |
| 10 | „Nochmal“ ohne Neustart von ComfyUI (eine andere Sitzung arbeitete gerade mit dem Studio; ComfyUI hatte die Ergebnisse nach anderen Aufträgen nicht mehr im Speicher, die volle Rechenzeit belegt das Neurechnen) | über die Oberfläche: weitergeführt `Video_00010_` → `Video_00016_` (136 s) und altes Video aus Text `Video_00006_` → `Video_00017_` (125 s): Bild- und Tonspur jeweils Paket für Paket gleich, dekodierte Bilder und Ton gleich; nur Auftragsnummer, Quelle und beim Weiterführen `neu_sekunden` in den eingebetteten Daten neu. Ältere Videos bleiben also unverändert |
| 11 | Oberfläche (Browser) | Art „Weiterführen“ mit Modus, Clip-Feldern ohne „Aus Datei“, „Neues Stück“ je Modus (Davor 5,1–14,3 s, sonst 3,5–12,8 s), Kürzen nur für die passenden Clips, Warnung bei zu starkem Kürzen („bleiben vom Clip 0,2 s …“), „Reihenfolge tauschen“, Moduswechsel übernimmt den Clip in die richtige Rolle; Großansicht „Weiterführen:“ mit fünf Knöpfen; Kacheln „Video weitergeführt (verlängert) · … 10,8 s, davon 5,7 s neu“; Großansicht mit „Neues Stück“, „Gekürzt“ und Rollen der Clips; „Mit Änderungen …“ übernimmt Modus, beide Clips, Schnitte (0,5/0,25 s), Länge, Nummer und Qualität; „Nochmal“ schickt `clip_bilder` und Prüfsummen. Mit einem Dienst älteren Stands (ohne `zeit`) lässt das Formular die Zeitangabe weg, statt abzubrechen |
| 12 | Für die Homepage (Frage Sascha: „muss immer Ton erzeugt werden?“) | MiniMax-H3 rechnet Ton immer mit (Quelltext: Ton und Bild in einer Folge, kein Modus nur fürs Bild), bei 5 s etwa 400 Ton- gegen 18.900 Bild-Teile, rund 2 % der Rechenarbeit. `studio.py export Video_00013_ … .webm --poster` ergab nur eine VP9-Bildspur ohne Ton, 1,56 MB für 10,8 s, dazu das Posterbild |
| 13 | Werkstatt neu gestartet (14:13, in einem ruhigen Moment ohne Aufträge) | `einstellungen.video.zeit` mit Exponent 2,0; aus den eigenen Läufen gelernt 12,34 s je Schritt (Konfiguration 12,4 s). Formular: Video aus Text 5 s „etwa 2 min“ (gemessen 125–139 s), Verbinden mit 5,6 s neu „etwa 5 min“ (gemessen 319–327 s); vorher „etwa 3 min“ für 301–327 s |

### Bewertet 04.10.2026: „MiniMax H3 on Steroids: Hollywood Multi-Scene Long Videos“ (nur gelesen, nichts geändert)

Quelle: YouTube `TY8bAoM9jWc` (The AI Brief, 03.10.2026), Beschreibung und Transkript von Sascha eingefügt. Gelesen:
Repo `ethanfel/ComfyUI-MiniMaxH3-Contex-Loop`, `LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler` und die Modellseiten.
Video nicht mit watch angesehen (Code und Modellseiten sagen mehr, ein ausgesuchtes Beispiel belegt wenig). Kein
Download, keine Änderung. „Hollywood-Langvideo“ heißt im Video: drei Abschnitte à ~10 s, zwei Figuren reden weiter.

| Baustein | Bewertung |
|---|---|
| **Context Loop** (GPL-3.0) | Szenen nacheinander, Fortsetzung über denselben Kernknoten `MiniMaxH3AddGuide` wie Stufe 3m (setzt ihn voraus), reicht Latents statt dekodierter Bilder weiter; dazu Szenenplan, „Review Gate“ (je Szene annehmen, neu würfeln, abbrechen), Zwischenstände, Zusammensetzen mit ffmpeg. Die Mechanik hat das Studio seit 3m (bitgleich, Ton exakt); neu wäre nur der Ablauf |
| **Realism-People-LoRA** (`fal/MiniMax-H3-Realism-People-LoRA`, Auslöser `r34l1sm`, t2v/i2v/r2v, Rang 32, Stärke 1,0 bzw. 0,6–0,8, Lizenz wie H3) | gegen Plastikhaut, für Gesichter in Nahaufnahme; eine Datei, normaler LoRA-Lader. Aussichtsreichster Einzeltest |
| **DualPass mit Latent-Upscaler** (MIT, eigene Knoten) | erst ~0,7 MP, Latent ×1,5, zweiter Durchgang. Videos über 960 × 544 wären eine echte Lücke, aber nach `video_zeit` (über den Messbereich hinaus hochgerechnet) etwa 7 min je Schritt für 10 s bei ~1,6 MP; laut Autor „spart Zeit, nicht VRAM“. Nur für kurze Clips denkbar |
| **LMS-LoRA** (`Alissonerdx/Minimax-H3-ComfyUI`) | Schärfen anhand eines ausgerichteten Quellvideos über `MiniMaxH3AddGuide`; laut Autor Forschungsmodell, im Video „notfalls weglassen“. Nicht vorrangig |
| **Singularity-Modell** (`WarmBloodAban/Minimax-h3_Singularity`) | Community-Mischung aus ref/fl-Checkpoints, nur Werbeangaben, keine Messungen. Nicht übernehmen: ersetzt das offizielle Modell, „Nochmal“ alter Videos wäre nicht mehr gleich |
| KJNodes, VHS, rgthree, Easy-Use | nicht nötig, das Studio bleibt bei Kernknoten. Die Turbo-LoRA ref2v (4 Schritte) ist schon da |

- **Prompt-Regel** (übernehmenswert, noch nicht in STUDIO.md): gemeinsamer Teil (Figuren, Ort, Licht, Stil, ggf.
  Auslösewort) getrennt vom Szenenteil (Handlung, Kamera, Dialog); Dialog nie in den gemeinsamen Teil.
- **Lücke im Studio:** Weiterführen rechnet das neue Stück ohne Referenzbilder der Figuren (fl2va). In 3m waren nur
  Hund und Räume zu sehen; ob Gesichter über mehrere Abschnitte abweichen, ist ungeprüft. Der Workflow im Video gibt
  Referenzbilder (Ref2VA) und Fortsetzung zusammen in jede Szene.
- Auffällig: keine Rechenzeiten genannt; der Autor hat 16 GB Grafikspeicher und braucht 46 GB Arbeitsspeicher.

Mögliche nächste Schritte (nur auf Auftrag, in dieser Reihenfolge):
1. Realism-LoRA laden (Download-Ok nötig) und vergleichen: gleicher Prompt und Nummer, mit/ohne, Nahaufnahme, mit Turbo.
   **Erledigt 05.10.2026, Stufe 3o.**
2. Vorversuch Referenzbilder + Weiterführen mit Kernknoten (ref2va + `MiniMaxH3AddGuide`), ohne Download.
   **Erledigt 05.10.2026 (Stufe 3p): kein Gewinn, nicht eingebaut.**
3. Bei Erfolg Art „Szenenfolge“: gemeinsamer Teil + Szenen, Szene für Szene „Passt“/„Nochmal“, auch für `ki-werbevideo`.
   **Erledigt 05.10.2026, Stufe 3p (Entscheidung Sascha: bauen, ohne Referenzbilder).**
4. DualPass nur, wenn 960 × 544 zu weich ist; zuerst mit 5-s-Clips messen. Nicht beauftragt.

Offene Frage an Sascha: Sind längere Videos mit sprechenden Personen (YouTube, Werbung) gewollt? Davon hängt Schritt 3
ab; für Hintergrundvideos reicht 3m. Beantwortet mit dem Auftrag vom 05.10.2026 (Szenenfolge gebaut).

### Bewertet 04.10.2026: „I Tested MiniMax H3 for Static Images“ (nur gelesen, nichts geändert)

Quelle: YouTube `vy-oWQJwNgw` (CG Pixel, 04.10.2026), Beschreibung und Transkript von Sascha eingefügt. Gelesen: Repo
`shootthesound/ComfyUI-Fizgig-H3-Still` und `RealRebelAI/MiniMax-H3-LongVideos_OPTIMIZED`. Ergebnis: **nicht einbauen.**

- **Was es ist:** H3 als Bildmodell. „Fizgig H3 Still Latent“ erzeugt ein echtes Ein-Bild-Latent (sonst mindestens
  5 Bilder), „Fizgig H3 Still Decode“ dekodiert gekachelt, weil der normale VAE-Decode eines Einzelbilds Streifen gibt
  (MIT, keine Modelle oder Pakete). Laut Knoten-Autor gut erst ab ~3 MP, darunter „spürbar schwächer“; Bearbeiten über
  Referenz („<Picture 1>“) geht. Der Videoautor macht damit Charakterblätter aus einem Eingangsbild.
- **Gegen das Studio:** Im Video 8 Schritte ~3 min, 10 Schritte ~6 min (kleine Karte), dazu laut Autor doppelte Posen
  und einmal ein fehlender Arm (Abhilfe 16–25 Schritte). Das Qwen-Rezept „Charakterblatt“ liefert 1920 × 1088 in ~24 s
  (Turbo), in 3e mit vier Ansichten plus Porträt und gleichem Gesicht. Bei uns käme das Umladen Qwen ↔ H3 auf der 3090
  dazu. Die „bessere Prompttreue“ ist nicht belegt, ein Vergleich mit einem Bildmodell fehlt.
- **Einzige Idee:** Ein Charakterblatt aus H3 selbst könnte als Referenz für Videos (ref2va) die Figur besser halten –
  Vermutung, nicht gezeigt. Erst prüfen, wenn Vorversuch 2 oben zeigt, dass Gesichter mit Qwen-Blättern abweichen; dann
  Qwen-Blatt gegen H3-Blatt als Referenz.
- **Übrige Links:** LongVideos_OPTIMIZED (Abschnitte ~15 s mit Figurenblatt, wie Context Loop) hat eine Lizenz ohne
  Weitergabe und mit Inhaltsbeschränkungen – nein. „Fuse Delta“-Modell: Community-Mischung, Einwände wie bei
  Singularity. INT8-VAE (Kijai) und Tempo-Knoten (SLA-Attention u. a.): nicht nötig, INT8 und Turbo sind da.

### Bewertet 04.10.2026: „Qwen Image 2.1 … Any Angle, Head & Body Swap Loras“ (nur gelesen, nichts geändert)

Quelle: YouTube `i9A99RNOe4A` (Ok Todd AI, 04.10.2026), Beschreibung und Transkript von Sascha eingefügt. Gelesen: die
Modellseiten `lilylilith/QI_2.1_AnyAngle` und `Alissonerdx/BFS-Best-Face-Swap`. Ergebnis: **nicht einbauen.**

| LoRA | Bewertung |
|---|---|
| **AnyAngle** (Apache 2.0) | Braucht neben dem Original eine grobe Ansicht aus dem Zielwinkel aus einem Gaussian Splat oder 3D-Modell (Tripo Splat, Trellis2 o. Ä.), im 3D-Fenster gedreht und abfotografiert; Prompt „Change the camera angle from <image2> to <image1>.“, CFG 3, 20+ Schritte (ohne Turbo). Laut Autor verformte Gesichter bei ungenauem 3D-Modell. Nein: bräuchte ein weiteres Modell, eigene Knoten und eine 3D-Ansicht zum Drehen in der Werkstatt; der Vorschlag „Andere Perspektive“ (nur Text, 3f), „Pose übernehmen“ und „Charakterblatt“ decken den üblichen Bedarf |
| **BFS Head Swap v1.1** (MIT; Dateien `bfs_head_v1.1_qwen_2.1`, `…_alternative_…`, `bfs_head_v1_…`) | Zwei Bilder, Reihenfolge laut Anleitung oft erst Körper, dann Gesicht; normaler LoRA-Lader. Im Video 4–5 min, der Autor selbst: Ähnlichkeit „80–90 %“. Das Rezept „Kopf tauschen“ (Qwen ohne LoRA, ~15 s Turbo) hielt in der Probe Aufbau und Haltung. Höchstens Vergleich, falls Gesichter beim Tauschen nicht ähnlich genug werden (z. B. Praxis-OS-Figuren). Bedingung der LoRA: nur eigene oder erfundene Personen bzw. mit Einwilligung |
| **BFS Body Swap v1.0** | Pose bleibt, andere Person; im Video leichte Verschiebung am Rand, Schuhe übernommen, ~2 min. Nein: „Person einsetzen“ und „Pose übernehmen“ (12 von 12) decken das ab |

Möglicher nächster Schritt (nur auf Auftrag, Download-Ok nötig): „Kopf tauschen“ gegen BFS Head v1.1 an denselben
Bildern vergleichen, gewertet nach Ähnlichkeit des Gesichts.

### Stufe 3n: Vorbild für die Stelle (05.10.2026, fertig)

Frage Sascha: „Kann man aktuell NICHT, wenn man ein Bild verbessern will, ein anderes Bild als Referenz hinterlegen?“ –
richtig, Verbessern gab Qwen nur den Ausschnitt als Bild 1. Auftrag: „ja“, danach die sinnvollen Punkte aus den
Videos vom 04.10.2026, alles nacheinander mit Tests.

**Vorversuche** (ComfyUI 0.37, Turbo, INT8, direkt an ComfyUI mit `verbessern_graph` + Bild 2, nur Vorschau, nichts im
Studio; Ausgangsbilder aus „Werkstatt-Abnahme“):

| Fall | Ergebnis | Entscheidung |
|---|---|---|
| Kopf der Therapeutin (`Bild_00008_`) → Frau aus `Bild_00027_` | mit Vorbild 3 von 3 erkennbar die Frau aus Bild 2, ohne (nur beschrieben) 2 von 2 eine andere, jüngere; 2 von 3 lächelten wie im Porträt, obwohl „ernst“ verlangt | übernommen |
| Logo (`Vorlage_Logo-Test.png`) aufs grüne Oberteil von `Bild_00027_` | Symbol 4 von 4 richtig (ohne Vorbild ein anderes Symbol), Schriftzug 3 von 4 („LINDENHOE“), Unterzeile 0 von 4 lesbar | übernommen, Schrift siehe unten |
| Hund aus `Bild_00005_` auf den Boden von `Bild_00001_` | Fell und Zeichnung mittel ähnlich; 2 von 4 nur Kopf und Pfoten (so zeigt ihn Bild 2); ohne Vorbild einmal eine blaue Kreidelinie („An der markierten Stelle …“, 1 von 11 Läufen mit diesen Worten) | Hinweis: Bild 2 soll das Ganze zeigen; Vorschläge ohne „markierte Stelle“ |
| Zeit | +6 s (10 → 16 s bei 1 MP Arbeitsgröße, 20 → 26 s bei 1,8 MP) | Schätzung: 1 + 0,55 × Vorbild-MP / Arbeits-MP |
| Bild 2 in Originalgröße (`resolution` 0 gilt für alle Bilder) | nicht probiert: würde ein 2-MP-Porträt voll mitrechnen | Bild 2 per `ImageScaleToTotalPixels` auf 1 MP, Bild 1 bleibt in Arbeitsgröße (sonst verschiebt sich die Änderung) |

**Umsetzung:**
- `werkstatt\studio.py`: `verbessern_graph(…, vorlagen)` hängt das Vorbild als `images.image_2` an (Knoten 110/111);
  ohne Vorbild unverändert. Neue Rolle **`vorbild`** (nicht `vorlage`: sonst gingen Vorlagen vom Bearbeiten beim
  Wechsel der Art unbemerkt als Bild 2 mit), höchstens `verbessern.vorlage.max` (1). Mit Vorbild ist der Ausschnitt
  doppelt statt dreifach so groß wie die Markierung (`vorlage.ausschnitt_faktor` 2), auch bei „Stelle per Wort“.
  Zeitschätzung `_vorlage_faktor`; solche Läufe zählen nicht für die gelernten Sekunden je Schritt.
  `einstellungen.verbessern` meldet `max_vorlagen`, `vorlage_megapixel`, `vorlage_zeitfaktor`.
- `config.json`: `studio.verbessern.vorlage` (max 1, 1 MP, Zeitfaktor 0,55, Ausschnitt-Faktor 2, Grund).
- Oberfläche (`studio.js`): beim Verbessern unter der Markierung „Vorbild für die Stelle“ (Aus Datei …), in der
  Großansicht eines anderen Bildes „Für die Stelle“ (nur, wenn gerade eine Stelle verbessert wird), Chip „Bild 2: …“,
  Schätzung mit Vorbild, „Mit Änderungen“ übernimmt das Vorbild, „Stelle verbessern …“ aus der Bibliothek beginnt ohne
  altes Vorbild. Vorschläge „Kopf nach Vorbild“, „Logo nach Vorbild“, „Gegenstand nach Vorbild“.
- Skill `bild-video-studio`: `studio.py verbessern … --vorbild <Bild>`, `status` meldet `vorbild`. STUDIO.md
  (Abschnitte 1, 3, 6, 7, 10–12), SKILL.md, `references\webseiten.md`.
- Tests: Werkstatt 135 OK (neu: Ablauf mit Vorbild und ohne unverändert, Rollen und Höchstzahl, Begleitdaten,
  Schätzung, gelernte Zeit ohne Vorbild-Läufe, kleinerer Ausschnitt auch bei Stelle per Wort, Übergabe an ComfyUI
  direkt aus der Bibliothek), Zentrale 11 OK, `node --check` OK.

**Nachjustiert bei der Abnahme:** Mit dem dreifachen Ausschnitt war der Logo-Schriftzug über den Skill 0 von 4 richtig
(„LINDENHOE“; auch ausgeschrieben in Anführungszeichen 0 von 2) und der Gegenstand (Sitzpouf aus einem Produktfoto,
`Bild_00093_`) 2 von 6 vollständig, sonst am Rand der Markierung halbiert oder gar nicht da. Vergleich am selben Fall:
doppelter Ausschnitt (Arbeitsgröße 1120 × 960 statt 1088 × 960 für ein Drittel der Fläche) Schriftzug 2 von 2 richtig,
Pouf 3 von 3 vollständig, Kopf weiter erkennbar; größere Arbeitsfläche (1408 × 1280) 1 von 2 richtig samt Unterzeile,
einmal das „F“ am Rand abgeschnitten, 26 statt 16 s. Übernommen: doppelter Ausschnitt mit Vorbild.

Prüfung am echten System (05.10.2026, Projekt „Werkstatt-Abnahme“, Turbo, INT8):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Oberfläche: `Bild_00008_` „Stelle verbessern …“, Kopf gemalt (5,1 %), Porträt per Großansicht „Für die Stelle“, Vorschlag „Kopf nach Vorbild“, 2 Variationen (dreifacher Ausschnitt) | Feld, Chip „Bild 2: Bild_00027_.png“, Schätzung „mit dem Vorbild als Bild 2“; `Verbessert_00001_` ernst und erkennbar die Frau aus Bild 2, `_00002_` dieselbe Person, aber lächelnd. 22,7 s / 9,8 s (Schätzung 12 s). Geändert 5,5 % der Pixel, außerhalb des Ausschnitts kein einziges. 3090 Spitze 15,0 GiB (geplant 16) |
| 2 | Großansicht, „Vorher zeigen“, „Mit Änderungen“, „Nochmal“ | Vorlagen „Original: Bild_00008_.png, Vorbild für die Stelle: Bild_00027_.png“; Vorher zeigt das Original; „Mit Änderungen“ übernimmt Vorbild, Text, Turbo, Nummer und Markierung; „Nochmal“ (`Verbessert_00003_`) Pixel für Pixel gleich `_00001_` |
| 3 | Skill, Vorschlag „Logo nach Vorbild“, Rechteck, 2 Nummern (doppelter Ausschnitt) | `Verbessert_00014_`, `_00015_`: Symbol und „PHYSIO LINDENHOF“ richtig, Unterzeile weggelassen; 14,5 s / 5,7 s |
| 4 | Skill, „Gegenstand nach Vorbild“ (Sitzpouf `Bild_00093_`), kleines Rechteck neben der Liege | `Verbessert_00016_`, `_00017_`: vollständig, passende Größe und Schatten |
| 5 | Skill, „Kopf nach Vorbild“ als Rechteck | `Verbessert_00018_`, `_00019_`: erkennbar die Frau aus Bild 2, beide ernst wie verlangt; das Rechteck endete knapp über dem Kopf, das Haar ist oben flach – großzügig markieren |
| 6 | Ältere Aufträge ohne Vorbild | Ablauf unverändert (Unit-Test: Graph ohne Vorbild identisch); Rolle `vorlage` vom Bearbeiten geht nicht mit |

Testdateien: `Verbessert_00001_`–`_00019_` seit 05.10.2026 im Papierkorb (Auftrag Sascha, rückholbar); `Bild_00093_`
(Sitzpouf, Vorbild für Gegenstände) bleibt als Ausgangsbild.
`_00001_`–`_00013_` entstanden noch mit dreifachem Ausschnitt; „Nochmal“ rechnet sie jetzt mit dem doppelten.

### Stufe 3o: Realism-LoRA für Videos mit Personen (05.10.2026, fertig)

Auftrag Sascha 05.10.2026 (Punkt 1 der Bewertung vom 04.10.2026, Download 131 MB freigegeben): Die LoRA
`h3-realism-people-t2v-i2v-r2v.safetensors` von Hugging Face `fal/MiniMax-H3-Realism-People-LoRA` (Lizenz wie
MiniMax-H3) liegt in `ComfyUI\models\loras`, SHA-256 `acc529601d2da117fb81179e76c56e488a3beab1171659d305f04fa3655b787e`
gegen die Angabe von Hugging Face geprüft.

**Vergleich** (ComfyUI direkt, `video_graph` + LoRA hinter der Turbo-LoRA, Stärke 1,0, Auslösewort `r34l1sm` vor dem
Prompt; 960 × 544, 5 s, 8 Schritte, Nummern 11 und 22, gleicher Text; Probevideos in `Studio\_versuche\realism`):

| Fall | ohne LoRA | mit LoRA | Bewertung |
|---|---|---|---|
| Nahaufnahme aus Text (Therapeutin spricht) | Haut glänzt („Plastik“); einmal Fantasie-Schrift „Nahaefsbtod“ auf dem Oberteil und ein Ansteckmikro | 2 von 2 matte, natürliche Haut, keine Schrift | klarer Gewinn |
| Porträt `Bild_00027_` als Startbild | Person erhalten, Haut mit Poren | Person erhalten, Haut etwas glatter | kein Unterschied |
| Porträt als Referenzbild, Behandlungsszene mit Patient | Frau ähnlich; einmal eine Patientin in grüner Praxiskleidung statt des beschriebenen Mannes | 2 von 2 die Frau besser zu erkennen, einmal der Patient wie beschrieben | Gewinn; eine Nummer hatte in beiden Fassungen zeitweise abgeschnittene Köpfe |
| Leerer Raum, Kamerafahrt (Hintergrundvideo) | stimmig | 2 von 2 schlechter: Kabel von der Decke, Scherengestell unter der Liege, weißes Teil unter der Liege | nicht verwenden |
| Zeit | 126–139 s | 126–139 s | gleich |

**Entscheidung:** Häkchen „Realistische Personen“ (`realismus: true`) für alle Videoarten und das Weiterführen, nur auf
Wunsch (kein Standard: Räume ohne Personen litten; ältere Videos bleiben bei „Nochmal“ gleich).

**Umsetzung:** `werkstatt\studio.py` (`video_graph` Knoten 26 und Auslösewort, `realismus_prompt`/`realismus_weg`,
`einstellungen_aus_graph` erkennt die LoRA, `realismus_verfuegbar`, `_realismus` in beiden Prüfungen, Begleitdaten),
`config.json` (`studio.video.realismus`), Oberfläche (Häkchen bei Videos, Hinweis in der Schätzung, „Nochmal“ und „Mit
Änderungen“ übernehmen es, Großansicht „mit Realism-LoRA“), Skill (`video … --realismus`, `weiter … --realismus`,
`status` meldet `realismus`), STUDIO.md (Abschnitte 3, 4, 10–12), SKILL.md, `ki-werbevideo` (lokal-studio.md).
Tests: Werkstatt 137 OK (neu: Ablauf mit und ohne LoRA, mit Referenz ohne Turbo, Weiterführen, Zurücklesen ohne
Auslösewort, Prüfung und Begleitdaten), Zentrale 11 OK, `node --check` OK.

Prüfung am echten System (05.10.2026, „Werkstatt-Abnahme“):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Oberfläche: Häkchen nur bei Videos, Hinweis in der Schätzung | „Realistische Personen (nur für Videos mit Menschen)“, Schätzung „… mit Realism-LoRA: natürlichere Haut bei Personen; für Räume ohne Personen weglassen“ |
| 2 | Video aus Text mit Häkchen, Nummer 33, 8 Schritte | `Video_00016_` in 122 s (Schätzung 133 s), Haut mit Poren und Bartstoppeln; Begleitdaten `realismus: true`, Prompt ohne Auslösewort; Großansicht „8 Schritte, mit Turbo, mit Realism-LoRA“. Verlangt war „halbnah“, gekommen ist eine Nahaufnahme mit angeschnittenem Kopf (Bildgestaltung, nicht die LoRA) |
| 3 | „Nochmal“ | ComfyUI erkannte denselben Ablauf: „Genau dieses Video gibt es schon“ |
| 4 | Skill `weiter … --realismus` (verlängern 5 s) | `Video_00017_`, 260 Bilder, 293 s; dieselbe Person über die Naht, Handlung wie beschrieben |
| 5 | Ältere Videos | ohne das Feld unverändert (Unit-Test: Ablauf ohne Knoten 26, Prompt ohne Auslösewort) |

Nebenbei: Die Großansicht spielt Videos automatisch mit Ton in Schleife; beim Test lief `Video_00016_` hörbar weiter,
bis die Ansicht geschlossen wurde (Hinweis Sascha). Entscheidung Sascha 05.10.2026: bleibt so (nicht stumm). Agenten
schließen die Großansicht nach dem Prüfen.

### Vergleich Head-Swap-LoRA BFS v1.1 (05.10.2026, nicht übernommen)

Auftrag Sascha 05.10.2026 (Download 260 MB freigegeben; eingebaut nur, wenn die Gesichter deutlich ähnlicher werden).
`bfs_head_v1.1_qwen_2.1.safetensors` von Hugging Face `Alissonerdx/BFS-Best-Face-Swap` (MIT; SHA-256
`d1d748d5601077f3b6d05766f6823510e901970d916afa404a97e85dc92fa88e` geprüft) liegt in `ComfyUI\models\loras`.
Anleitung des Autors: Bild 1 = Zielbild (Körper, Haltung, Licht), Bild 2 = Kopf, Stärke 1,0, fester englischer Prompt
(„head_swap: start with <image1> as the base image … copy the direction of the eye, head rotation, micro expressions
from <image1> …“). Vergleich: Bearbeiten wie Vorlage 1 (≈1 MP), Turbo, INT8, gleiche Nummern 11 und 22; unser Vorschlag
„Kopf tauschen“ (deutscher Text, ohne LoRA) gegen BFS (sein Text, mit LoRA). Nur Vorschau, nichts im Studio.

| Bildpaar | „Kopf tauschen“ (Studio) | BFS v1.1 |
|---|---|---|
| Therapeutin in der Behandlungsszene (`Bild_00008_` ← `Bild_00027_`) | Gesicht wie Bild 2, aber 2 von 2 lächelt sie in die Kamera statt auf den Arm des Patienten zu schauen; **1 von 2 fehlte dem Patienten der Kopf** | 2 von 2 sauber: Blick nach unten wie im Original, Patient unverändert |
| Frau frontal (`ki-werbevideo Abnahme/Bearbeitet_00001_` ← ältere Frau `Bild_00009_`) | 2 von 2 dem Vorbild ähnlicher (rundes Gesicht, Lachfalten); 1 von 2 Polokragen verändert | 2 von 2 Gesicht schmaler, weniger ähnlich; Kleidung unverändert |
| Profil, Kopf im Nacken, Augen zu (`Haltungsanalyse Sichtprobe/Bild_00001_` ← `Bild_00027_`) | 2 von 2 breites Lächeln aus dem Porträt | 2 von 2 Ausdruck und Augen wie im Original |
| Zeit | 6–24 s | 6–16 s |

**Entscheidung:** nicht einbauen – die Gesichter werden nicht ähnlicher (frontal sogar weniger). BFS hält Blick,
Ausdruck und andere Personen besser fest; dafür gibt es seit Stufe 3n „Kopf nach Vorbild“ (Verbessern: nur die
markierte Stelle wird neu gerechnet, Blick und Ausdruck stehen im Text). Neuer Hinweis beim Vorschlag „Kopf tauschen“:
bei mehreren Personen „Kopf nach Vorbild“ nehmen. Die LoRA-Datei bleibt in `ComfyUI\models\loras` liegen
(Entscheidung Sascha 05.10.2026).

### Stufe 3p: Szenenfolge (05.10.2026, fertig)

Auftrag Sascha 05.10.2026 (Schritte 2 und 3 der Bewertung vom 04.10.2026); nach dem Vorversuch entschieden: „Szenenfolge
bauen“, ohne Referenzbilder.

**Vorversuch Referenzbilder beim Weiterführen** (ComfyUI direkt, `weiter_graph`; Startclip `_versuche/realism/
referenz_ohne_11_s8` mit der Frau aus `Bild_00027_`; je drei Verlängerungen à 5,7 s neu hintereinander, Nummer 41,
8 Schritte; Arm „mit“: ref2va mit dem Porträt als `ref_image_0` + `MiniMaxH3AddGuide` wie bisher, im Text „Die Frau aus
Bild 1 …, Gesicht und Haare bleiben wie in Bild 1“; Arm „ohne“: wie Stufe 3m, die Frau im Text beschrieben):

| Messung | ohne Referenz | mit Referenz |
|---|---|---|
| Gesicht nach 1, 2, 3 Runden | dieselbe Frau, in Runde 3 kaum anders | dieselbe Frau; kein sichtbarer Vorteil |
| Nähte 1 / 2 / 3 (Median im Video) | 4,9 / 6,8 / **57,7** (3,6) | 4,6 / 15,9 / **60,7** (7,2) |
| Zeit je Runde | 299–302 s | 312–314 s |

Die Naht 3 war in beiden Armen ein **harter Schnitt in eine neue Einstellung** (Totale statt Halbnah bzw. umgekehrt),
die Handlung („setzt sich auf die Liege“) stimmte. Runde 3 ohne Referenz noch einmal mit dem Zusatz „Eine durchgehende
Einstellung ohne Schnitt: Die Kamera bleibt in derselben Einstellung wie am Anfang, sie bewegt sich nur langsam mit.“:
Nummer 41 und 42 Naht 4,9 / 4,8 (Median 3,7 / 4,2), die Frau setzte sich 2 von 2 wie beschrieben. **Entscheidung:**
Referenzbilder beim Weiterführen nicht einbauen; der Zusatz kommt in jede Szene einer Szenenfolge und als Regel ins
Handbuch. Probevideos in `Studio\_versuche\weiter`.

**Umsetzung:**
- `werkstatt\studio.py`: Szenenfolgen (`self.folgen`, gespeichert in `studio.json`): `folge_neu` (Prüfung
  `_folge_pruefen`: gemeinsamer Teil, 1–8 Szenen mit Länge, zusammen höchstens 60 s, Szene 1 aus Text, mit Startbild oder
  mit Referenzbildern), `_szene_anlegen` (Szene 1 eigener Clip, jede weitere `video_weiter`/`verlaengern` an das
  freigegebene Video der Szene davor; Prompt = gemeinsamer Teil + Szene + Zusatz, `szenen_prompt`), `folge_aktion`
  (`passt`, `nochmal` mit neuer Nummer, `beenden`, `entfernen`), `_folgen_abgleichen` (Zustand immer aus dem echten
  Zustand des aktuellen Auftrags, auch nach „Wiederholen“ in der Auftragsliste, einem Neustart oder einem Fehler;
  ohne Prüfen startet die nächste Szene von selbst). `_anlegen` gemeinsam mit `erzeugen`. Begleitdaten `szenenfolge`
  (Folge, Szene, Szenen). `server.py`: Aktionen `folge_neu` und `folge`. `config.json`: `studio.video.szenen`
  (`max_szenen` 8, Zusatz, Grund).
- Oberfläche: Art „Szenenfolge“ (Startbild oder Referenzbilder, gemeinsamer Teil im Beschreibungsfeld, Szenen-Liste mit
  Länge je Szene, „Szene dazu“, Häkchen „Nach jeder Szene prüfen“, Realistische Personen), Schätzung (Rechenzeit aller
  Szenen, Länge des fertigen Videos, Warnung über 60 s), Karte über der Bibliothek je Folge („Szene ansehen“, „Passt –
  weiter mit Szene n“ bzw. „Passt – fertig“, „Nochmal“, „Beenden“, „Ansehen“, „Ausblenden“); Großansicht „Szenenfolge:
  Szene i von n“.
- Skill: `studio.py szenen "<gemeinsam>" --szene … --sekunden 5,5.7 [--pruefen] [--realismus] [--start|--bild]`,
  `studio.py szene <id> passt|nochmal|beenden|entfernen`. STUDIO.md (Abschnitte 1, 3, 7, 10–12), SKILL.md,
  `ki-werbevideo` (lokal-studio.md), README, AGENTS.md.
- Tests: Werkstatt 142 OK (neu: Prüfung aller Grenzen, Ablauf mit Prüfen inkl. Nochmal/Passt/Fehler/Wiederholen/
  Neustart/Entfernen, Durchlauf ohne Prüfen mit fester Nummer, Startbild und Beenden, fehlende Quelle vor Szene 2),
  Zentrale 11 OK, `node --check` OK.

Prüfung am echten System (05.10.2026, „Werkstatt-Abnahme“, 960 × 544, 8 Schritte):

| # | Kriterium | Ergebnis |
|---|---|---|
| 1 | Oberfläche: Art, Szenenliste, „Szene dazu“, Schätzung | 2 Szenen vorbelegt, „Szene dazu“ legt Szene 3 an und springt hinein; Schätzung „3 Szenen, zusammen etwa 12 min Rechenzeit · fertiges Video 16,5 s“; Knopf „Szenenfolge starten (3 Szenen)“ |
| 2 | Folge mit Prüfen und Realism-LoRA (Therapeutin, 5 + 5,7 + 5,7 s) | Karte „Szene 1 von 3 ist fertig …“ mit vier Knöpfen. Szene 1 (`Video_00018_`, 130 s): olivgrüne Bluse statt Praxiskleidung und eine nicht beschriebene zweite Frau auf der Liege → „Nochmal“: `Video_00019_` (120 s, neue Nummer) nur eine Person, grüner Pulli, eher Selfie-Ausschnitt → „Passt“ |
| 3 | Szene 2 verlängert genau die freigegebene Szene | `video_weiter` an `Video_00019_`; `Video_00020_` (298 s, Schätzung 311 s): dieselbe Frau, hebt den Arm seitlich; Naht 5,3 bei sonst 2,8 |
| 4 | Steuern über den Skill (`szene <id> passt`) | Szene 3 `Video_00021_` (in 5 min): setzt sich auf die Liege wie beschrieben; Nähte 5,3 / 3,8 bei sonst 3,1; 396 Bilder = 16,5 s wie geschätzt, Ton 16,499 s. Mängel: ab Szene 2 hängt ein durchsichtiger Streifen von der Decke (ähnlich den Kabeln der Realism-LoRA in leeren Räumen), in Szene 3 ist der Kopf oben angeschnitten |
| 5 | Abschluss in der Oberfläche („Passt – fertig“) | „Fertig: 3 Szenen, 16,5 s.“ mit „Ansehen“ und „Ausblenden“; freigegeben `Video_00019_`, `_00020_`, `_00021_` |
| 6 | Skill `szenen` ohne Prüfen, Hintergrundvideo (leerer Raum, 5 + 3,5 s, Nummer 55) | lief allein durch (`Video_00022_`, `_00023_`, zusammen 323 s): Kamerafahrt zum Fenster, dann Schwenk; Naht 3,9 bei sonst 1,5; Begleitdaten `szenenfolge: Szene 2 von 2`, Nummer 55 in beiden Szenen |

Befund für Prompts: Was Szene 1 zeigt (Kleidung, Ausschnitt, Selfie-Haltung), tragen alle weiteren Szenen weiter – Szene 1
deshalb streng prüfen und lieber „Nochmal“ als weiter; Kleidung und Kameraabstand im gemeinsamen Teil genau nennen
(„salbeigrüne Praxiskleidung“ allein reichte 2 von 2 nicht).

Testdateien: `Video_00018_`–`_00023_` und die Probevideos in `Studio\_versuche\realism` (16) und
`Studio\_versuche\weiter` (8) seit 05.10.2026 im Papierkorb (Auftrag Sascha, rückholbar); die beiden leeren Ordner sind
entfernt.

### Bewertet 05.10.2026: „LTX 2.5 Alpha Gen is Amazing!“ – Videos freistellen (zurückgestellt)

Quelle: YouTube `dKbT0x9Se-s` (Alex Villabon, 02.10.2026, Partnerschaft mit LTX, Dell und NVIDIA), Beschreibung und
Transkript von Sascha eingefügt. Gelesen: Modellkarte `Lightricks/LTX-2.5-22b-IC-LoRA-Alpha-Gen`, Dateiliste
`Lightricks/LTX-2.5`, ComfyUI-Quelltext. Kein Download, keine Änderung.

- **Was es ist:** IC-LoRA (1,31 GB) für LTX 2.5 22B (distilled), macht aus einem Video eine Graustufen-Maske (nur Alpha,
  ohne Prompt, keine Wahl, wer freigestellt wird). Im Video sehr stabil, auch bei Haaren, Fell, Rauch, Glas.
- **Aufwand für das Studio:** LTX 2.5 ist nicht installiert (Studio rechnet mit MiniMax-H3). INT8-Fassungen etwa 40 GB
  (Transformer 21,5 GB, Text-Encoder Gemma 15,4 GB, VAE 1,5 GB, LoRA); die Modellkarte nennt BF16 (Transformer 42 GB),
  INT8 mit der LoRA ungeprüft. Laut Modellkarte Full HD × 145 Bilder nur auf H100-Klasse – auf der 3090 nur kürzere oder
  kleinere Clips. Ab etwa 6 s (145 Bilder) „leakt“ Bildinhalt in die Maske; Löcher bei offenem Mund, glänzenden Teilen,
  Geisterbilder von Personen im Hintergrund. Eigene LTX-Community-Lizenz (vor Einsatz prüfen). LTX-Kernknoten
  (`LTXVAddGuide`, `LTXVCropGuides` …) sind in ComfyUI 0.37 vorhanden; ob der IC-LoRA-Ablauf damit ohne Zusatzknoten geht,
  ist ungeprüft (Modellkarte verweist auf die LTX-Knoten).
- **Wofür es gebraucht würde:** echte Aufnahmen (Sascha, Team) freistellen – Hintergrund tauschen, Person über eine
  Webseite legen, Text hinter die Person (`video-regie`), durchsichtige Videos für Webseiten. KI-Videos lassen sich
  meist gleich mit passendem Hintergrund rechnen.
- **Vorhanden ohne Download:** Kernknoten `SAM3_VideoTrack` (+ `SAM3_TrackToMask`) mit dem schon geladenen SAM3.1 –
  verfolgt etwa „person“ über ein ganzes Video mit stabiler, aber härterer Maske (feine Haare eher nicht). Ungeprüft.

**Entscheidung Sascha 05.10.2026: zurückgestellt.** Vorschlag für später (nur auf Auftrag): 1. Bedarf klären (Videos
freistellen?). 2. Wenn ja, zuerst `SAM3_VideoTrack` an einem echten bzw. Studio-Video mit Person testen (kein Download).
3. Nur wenn die Kanten nicht reichen, LTX 2.5 + Alpha Gen (Download etwa 40 GB nach Freigabe, Lizenz prüfen), zuerst
kurze Clips in 960 × 544.

### Bewertet 06.10.2026: „Highest quality workflow for minimax h3“ (nur gelesen, nichts geändert)

Quelle: YouTube `fptCq7s0ig0` (VYREKAI, 04.10.2026), Beschreibung und Transkript von Sascha eingefügt; die
Workflow-Datei liegt nur auf Google Drive und wurde nicht geladen. Ein Stapel aus mehreren LoRAs plus zweiter
Durchgang, ohne Vergleiche oder Messungen; die meisten LoRAs nennt das Video nicht beim Namen.

| Baustein | Bewertung |
|---|---|
| 8-Schritt-Turbo-LoRA mit 16 Schritten gerechnet („maximale Qualität“) | Studio nutzt Turbo nur bis 8 Schritte (`turbo_bis_schritte`). Ungeprüft; wäre ohne Download testbar (gleiche Nummer: Turbo 8 / Turbo 16 / ohne Turbo 20) |
| „HDR-Realism“-LoRA, Stärke 0,75 | gleicher Zweck wie die Realism-LoRA (Stufe 3o); welche LoRA, bleibt offen |
| „Motion Repair“- und Schärfe-LoRA | ohne Namen, für Kampf- und Laufszenen; für Praxis-Videos kaum nötig |
| 0,5 MP rechnen, dann hochskalieren (2. Durchgang, 3 Schritte) | entspricht dem DualPass (Bewertung 04.10.2026), nicht beauftragt |
| Start-/Endbild, Referenzbilder ein/aus | im Studio vorhanden |

**Entscheidung Sascha 06.10.2026:** festhalten, nicht testen. Nichts einbauen. Möglicher Test für später (nur auf
Auftrag): Turbo-LoRA bei 12/16 Schritten gegen 8 Schritte und gegen 20 Schritte ohne Turbo.

### Bewertet 06.10.2026: „Best MiniMax H3 Realistic Skin Workflow — No More Plastic Skin“ (nur gelesen, nichts geändert)

Quelle: YouTube `wtHrJ4qb_Wc` (Prompt Mastery, 05.10.2026), Beschreibung und Transkript von Sascha eingefügt; Workflow
und Anleitung nur über Gumroad bzw. einen Cloud-Dienst, nicht geladen. Laut Autor rund 200 Generierungen in einer Woche,
eigene Vergleiche ohne Zahlen.

| Aussage im Video | Bewertung für das Studio |
|---|---|
| Ein Durchgang mit 8 Schritten; Hochskalieren bzw. zweiter Durchgang macht die Haut öliger | stützt die Entscheidung gegen DualPass (Bewertung 04.10.2026) |
| Realism-LoRA von fal (`r34l1sm`) als wichtigster Baustein | haben wir seit Stufe 3o („Realistische Personen“) |
| Nur eine Turbo-/Speed-LoRA gleichzeitig | so rechnet das Studio ohnehin |
| Mehr Hautrealismus macht das Modell „dümmer“ (Hintergründe zerfallen, Text wird ignoriert) | passt zum Befund 3o (Kabel im leeren Raum) |
| Grundmodell Singularity, „EMA-600“-LoRA | Singularity abgelehnt (04.10.2026); EMA-600 nicht genau benannt |
| Ref2V-Turbo 4 Schritte v0.1 = „öligste“ Haut, eine 8-Schritt-Ref2V-Turbo deutlich besser | Studio nutzt für „Video mit Referenz“ die 4-Schritt-Turbo v0.1. Comfy-Org hat keine 8-Schritt-Ref2V-Fassung; gemeint ist vermutlich Kijais `MiniMax-H3-Ref2VA-Acc-8Step` (1,7 GB, `Kijai/MiniMax-H3-experimental`). Ungeprüft |
| Prompt-Regeln Haut: „matte skin, visible pores, peach fuzz, faint freckles, slight unevenness“, weiches gleichmäßiges Licht, Kamera näher; nie „flawless“, „glow“, „shimmer“, „highlighter“, „wet skin“; keine Verneinungen („keine ölige Haut“ bewirkt das Gegenteil) | ungeprüft; passt zur Erfahrung, dass Ausschlüsse im Prompt wenig taugen |

**Entscheidung Sascha 06.10.2026:** nur festhalten, nichts testen, nichts einbauen. Mögliche Tests für später (nur auf
Auftrag): Prompt-Regeln für Haut (gleiche Nummer, je 2 Videos, kein Download); Kijais Ref2VA-Acc-8Step gegen die
4-Schritt-Turbo v0.1 bei Referenz-Videos und beim Character Swap (Download 1,7 GB nach Freigabe).

### Bewertet 06.10.2026: „I Combined Qwen Image 2.1 with FLUX Klein …“ – Haut auffrischen mit FLUX.2 Klein (festgehalten)

Quelle: YouTube `KTuENenmdDY` (The Ai Blueprint, 03.10.2026), Beschreibung und Transkript von Sascha eingefügt
(„das sieht sehr gut aus“). Workflow nur über Patreon, nicht geladen. Gelesen: Modellseiten und Lizenz bei Hugging Face.

- **Ablauf im Video:** Qwen-Image 2.1 rechnet das Bild (2K, 30 Schritte, CFG 2 bzw. CFG 1 mit Turbo) → schärfen →
  FLUX.2 Klein **Base 9B fp8** auf 4 MP (`ImageScaleToTotalPixels`), nur **2 Schritte**, CFG 1, Euler, Prompt sinngemäß
  „hochauflösend, realistische Hauttextur, keine Plastikhaut, Bild sonst unverändert“ → Farbangleich → nochmals schärfen.
  3 Schritte veränderten laut Autor zu viel. Ergebnis im Video: mehr Poren, Fältchen, Stoffdetails; der Autor sagt selbst,
  das Gesicht habe sich „deutlich verändert“ (für wiederkehrende Figuren wie Praxis-OS heikel). „Detail Daemon“-Sampler
  ist ein Zusatzknoten; Schärfen und Farbangleich gibt es als Kernknoten (`ImageSharpen`, `ColorTransfer`).
- **9B (aus dem Video):** `black-forest-labs/FLUX.2-klein-base-9b-fp8`, Datei `flux-2-klein-base-9b-fp8.safetensors`
  9,57 GB. **Gesperrt** (Anmeldung bei Hugging Face und Zustimmung nötig) – kann der Agent nicht laden; Sascha müsste
  selbst laden und nach `ComfyUI\models\diffusion_models` legen. Dazu frei: Text-Encoder `qwen_3_8b_fp8mixed` (8,66 GB)
  und `flux2-vae` (0,34 GB) aus `Comfy-Org/vae-text-encorder-for-flux-klein-9b`.
  **Lizenz: FLUX Non-Commercial License.** Erlaubt ist Nutzung, die nicht „direkt oder indirekt“ mit geschäftlicher
  Tätigkeit verbunden ist; zu den Ergebnissen heißt es, Outputs dürften für jeden Zweck genutzt werden, auch gewerblich
  (soweit nicht ausdrücklich verboten). Das Modell für Praxis, Webseite oder YouTube zu betreiben, fällt nach dem
  Wortlaut eher unter geschäftlich; Black Forest Labs bietet dafür eine gewerbliche Lizenz an. Einschätzung bleibt bei
  Sascha.
- **4B (frei):** Apache-2.0, ohne Anmeldung, in ComfyUI-Form bei `Comfy-Org/vae-text-encorder-for-flux-klein-4b`
  (`flux-2-klein-4b` bzw. `flux-2-klein-base-4b` je 7,75 GB, Text-Encoder `qwen_3_4b` 8,04 GB oder fp4 3,85 GB, VAE
  0,34 GB). Ob 4B so gut auffrischt wie 9B, ist offen. ComfyUI 0.37 kann Klein (Stufe 3d).
- Vergleichsmaßstab im Studio: „Hochskalieren“ (Qwen selbst, 2/4 MP; zeichnet Gesichter leicht neu) und „Foto
  auffrischen“ (Detail-LoRA).

**Entscheidung Sascha 06.10.2026:** erst festhalten, nichts laden. Möglicher Test (nur auf Auftrag): an 3–4 Bildern mit
Personen (Porträt, Behandlungsszene 4 MP, Praxis-OS-Figur) Original, „Hochskalieren“ (Qwen 4 MP) und Klein 2 bzw. 3
Schritte vergleichen – Haut, gleiche Person, Details, Zeit; Varianten: nur 4B (16 GB Download), nur 9B (Sascha lädt
selbst, Agent holt Encoder/VAE 9 GB) oder beide. Einbau nur, wenn sichtbar besser und die Gesichter halten (etwa
Häkchen „Haut auffrischen“ beim Hochskalieren).

### Stufe 3q (Vorversuch, unterbrochen 06.10.2026): Person im Video tauschen (Character-Swap-LoRA)

Anlass: Video „MiniMax H3 Character Swap is NEXT LEVEL!“ (The Ai Blueprint, YouTube `_ofr6LWN5-8`, 06.10.2026).
Auftrag Sascha 06.10.2026 („go“): LoRA laden, vergleichen, bei Erfolg als Option bei „Video mit Referenz“ einbauen.

- **LoRA:** `h3_character_swap_pro4500_1000.safetensors` (Akatz Labs, Hugging Face `akatz-ai/MiniMax-H3-Character-Swap-LoRA`,
  155 MB, SHA-256 `4b2a3f420ae804c0aa3422761ff84dbd1bf52eef6900ffab6d2e66df63cb4e79` geprüft) in `ComfyUI\models\loras`.
  Trainiert genau auf `minimax_h3_ref2va_pruned_int8_convrot` (unser Referenz-Modell), Rang 16, 1.000 Schritte, Stärke 1,0,
  kein Auslösewort. Eingänge: Ausgangsvideo als „Video 1“ (`ref_video_0`), Figur als „Bild 1“ (`ref_image_0`). Prompt des
  Autors (englisch): „Replace only <wer> in <Video 1> with the character in <Picture 1>. Keep the replacement character's
  identity, outfit, and art style from <Picture 1>. Preserve the source video's camera, background, lighting, objects,
  and all other people. Match the target person's position, scale, pose, and movement. Do not show the reference sheet
  or its background.“ Laut Autor am besten kurze Clips (4–5 s) ohne Schnitt; Mimik, Timing und Schnitte unzuverlässig;
  mehrere Personen kaum geprüft. Lizenz wie MiniMax-H3 (siehe „Offen“, Befund zur H3-Lizenz).
- **Aufbau:** Ausgangsvideo `Werkstatt-Abnahme/Video_00016_.mp4` (Mann, graues T-Shirt, hebt die Arme seitlich; per Skill
  gerechnet, Nummer 7, 5 s). Figur: `Praxis-OS Design/Freigestellt_00005_.png` (Frau, dunkler Bob, dunkelblaue Strickjacke,
  helle Hose, freigestellt). `video_graph` (Art `video_referenz`, `referenz_genau` match, Ton des Clips behalten), 960 × 544,
  124 Bilder; LoRA als Knoten 27 hinter der Turbo-LoRA. Skript `versuch_tausch.py` (Sitzungs-Notizblock), Ergebnisse in
  `Studio\_versuche\tausch`.

| Lauf (8 Schritte, Turbo ref2v 4-Step) | Ergebnis | Hintergrund: Abweichung zum Original in den Randstreifen (Median) | Zeit |
|---|---|---|---|
| ohne LoRA, Nummer 11 / 22 | 2 von 2 sauber getauscht: die Figur mit Frisur, Strickjacke, Bluse, Gürtel, Hose; Raum, Kamera, Ausschnitt und Armbewegung Bild für Bild wie im Original | 14,8 / 14,3 | 434 / 443 s |
| mit LoRA, Nummer 11 / 22 | 2 von 2 sauber getauscht, mit bloßem Auge kaum von „ohne“ zu unterscheiden | **11,3 / 10,6** (rund ein Viertel näher am Original) | 479 / 437 s |
| mit LoRA, 20 Schritte ohne Turbo | abgebrochen (Sascha brauchte die Grafikkarte) | – | – |

**Zwischenstand:** Der Tausch gelingt im einfachen Fall (eine Person, frontal, ruhige Kamera) schon mit dem Grundmodell und
dem Prompt des Autors; die LoRA hält messbar den Hintergrund besser. Die Rechenzeit ist hoch (gut 7 min für 5 s), weil das
Ausgangsvideo mitgerechnet wird (Schätzung: Bilder des Clips als zusätzliche Bilder, `video_zeit` ergab 427 s).

**Fortgesetzt und abgeschlossen am 09.10.2026 in Stufe 3r** (unten). Ursprünglich geplant:
**Fortsetzung (geplant für 07.10.2026):** 1. Die beiden 20-Schritt-Läufe ohne Turbo. 2. Schwerer Fall: zwei Personen im
Ausgangsvideo, nur eine tauschen (laut Video der Fall, in dem das Grundmodell oft nur die Kleidung ändert), je ohne/mit LoRA.
3. Optional: sprechende Person (Selfie, `ki-werbevideo Abnahme/Video_00001_`) und ein echtes Handyvideo von Sascha, falls
er eines gibt. 4. Danach entscheiden und ggf. einbauen: Option „Person tauschen“ bei „Video mit Referenz“ (LoRA + Vorschlag
mit der Prompt-Vorlage, 1 Clip + 1 Bild Pflicht, Zeitschätzung mit den Clip-Bildern), Skill, STUDIO.md.
Abbruch am 06.10.2026 um etwa 20:35: Testschleife gestoppt, ComfyUI-Auftrag unterbrochen, danach „GPU freigeben“ in der
Zentrale (nur Modelle aus ComfyUI entladen, Dienst läuft weiter) – auf Saschas Wunsch, damit er spielen kann.

### Bewertet 08.10.2026: „One LoRA Can't Run a Whole Film (MiniMax H3 Workflow)“ (nur gelesen, nichts geändert)

Quelle: YouTube `tEWNWC0Sx-M` (Kanal @Viper_AI_Vaunt, 08.10.2026, 10:19 min, laut YouTube „mit KI erstellt“). Link von
Sascha; gelesen wurden Beschreibung und Kapitelliste im Browser (Video sofort angehalten), Transkript nicht. Im Kern
Werbung für ein eigenes Produkt („VIPER Producer“, kostenpflichtige Workflows und Auto-Installer über whop.com).

| Idee im Video | Stand im Studio |
|---|---|
| Gemeinsames Grundmodell (Singularity + Turbo), je Einstellung eine eigene Anweisung und Referenz | Szenenfolge (Stufe 3p): gemeinsamer Teil + Szene; Singularity abgelehnt (04.10.2026) |
| Nur eine Einstellung neu drehen | „Nochmal“ je Szene in der Szenenfolge |
| Zusammenhang zwischen Einstellungen, ohne Adapter zu teilen | jede Szene setzt die letzten 1,6 s fort, Zusatz „ohne Schnitt“ |
| Figur-Referenz für alle, Requisiten-Referenz je Einstellung | Referenzbilder nur für Szene 1; beim Weiterführen geprüft, ohne Gewinn (3p) |
| Eigene LoRA je Einstellung (Kampf, Waffen, Kamera) | diese LoRAs nicht nötig. Übertragbar: „Realistische Personen“ je Szene statt für die ganze Folge (leere Räume werden mit der Realism-LoRA schlechter, 3o) – kleine Änderung, kein Download |
| 16 Bilder/s rechnen + Zwischenbilder für ruhige Szenen, volle 24 für Action | könnte die Rechenzeit grob halbieren (Zeit wächst etwa mit dem Quadrat der Bilder); braucht aber ein Zwischenbild-Modell mit Zusatzknoten, H3 ist auf 24 Bilder/s trainiert, Ton und Bild könnten auseinanderlaufen. Ungeprüft |

**Entscheidung Sascha 08.10.2026:** festhalten, nichts einbauen. Mögliche Schritte für später (nur auf Auftrag):
„Realistische Personen“ je Szene schaltbar; 16-Bilder/s-Trick nur nach Test (Zusatzmodell nötig).

### Befund 08.10.2026: Aussehen von Personen („leicht asiatischer Touch“) – Prompt-Regel

Anlass: Sascha fiel auf, dass viele Bilder ohne klare Anweisung einen leicht asiatischen Einschlag haben. Auftrag
(„ja mach das mal“): Regel in Handbuch und Skill, Rezepte mit Personen ergänzen, kurzer Test; nichts automatisch in
Prompts einfügen.

- **Test** (Turbo, `hoch45`, Nummern 11/22/33/44, „Werkstatt-Abnahme“, `Bild_00094_`–`_00119_`): ausführliche deutsche
  Prompts mit Beruf und Kleidung ohne Aussehen 0 von 12 ostasiatisch; „Porträt einer jungen Frau“ 0 von 4; „portrait
  photo of a young woman“ 1 von 4; „Eine junge Frau in einem Café“ mit Ausformulieren 1 von 4 (der Enhancer schreibt
  nur „light-to-medium skin, dark brown hair“). Kontrolle mit denselben Nummern und „Central European“ bzw.
  „mitteleuropäisch“: 2 von 2 mitteleuropäisch; der Enhancer übernimmt die Angabe.
- **Regel** (STUDIO.md Abschnitt 7 mit Tabelle, „Wunsch ausformulieren im Detail“; Skill `bild-video-studio` SKILL.md
  „Prompts“ und „Figuren“, `references\webseiten.md` Team/Porträt und Behandlungsszene; `ki-werbevideo`
  `references\lokal-studio.md`): jede Person mit Alter, Herkunft bzw. Typ und Haaren beschreiben, für Saschas Mockups
  meist „mitteleuropäisch“, gemischte Teams bewusst so.
- **Rezept „Figur in neue Szene“** (`studio.js`): Patient jetzt „Mitte 50, mitteleuropäisch, …“, Hinweis nennt das
  Aussehen weiterer Personen. Geprüft mit `Bild_00094_` als Porträt, Nummern 11/22 (`Bearbeitet_00001_`–`_00002_`):
  Patient 2 von 2 wie beschrieben, Figur 2 von 2 dieselbe. Wie schon bekannt: in 1 von 2 blickt sie in die Kamera, die
  Liege wurde 2 von 2 eher ein Stuhl. Die übrigen Rezepte nehmen Personen aus Vorlagen und bleiben unverändert.
- Testdateien bleiben im Projekt, bis Sascha aufräumen lassen will.

### Stufe 3r: Festgehaltenes eingebaut (09.10.2026, fertig)

Auftrag Sascha 09.10.2026: „bau mal alles was wir festgehalten [haben] ein. außerdem wäre eine zusätzlich 4:3 (leichtes
Breitformat) sinnvoll.“ Downloads freigegeben (RIFE 4.25, Ref2VA-8-Schritt-LoRA, FLUX.2 Klein 4B) und „Videos
freistellen“ mit SAM3 ohne Download. Alle Dateien von Hugging Face, SHA-256 geprüft: `rife_v4.25.safetensors` (23 MB,
Comfy-Org/frame_interpolation), `MiniMax-H3-Ref2VA-Acc-8Step_pruned_comfy.safetensors` (1,7 GB, Kijai/MiniMax-H3-experimental,
Original alibaba-pai/MiniMax-H3-Acc-LoRAs), `flux-2-klein-base-4b.safetensors` (7,75 GB), `qwen_3_4b.safetensors`
(8,04 GB), `flux2-vae.safetensors` (0,34 GB; alle drei Comfy-Org/vae-text-encorder-for-flux-klein-4b, Apache-2.0).
DualPass nicht gebaut (fremde Knoten; zwei Videos: zweiter Durchgang macht die Haut öliger).

| Punkt | Ergebnis |
|---|---|
| Format 4:3 (`quer43`, 1472 × 1104) | eingebaut; 2 von 2 stimmig, 6–14 s (`Bild_00120_`, `_00121_`) |
| Realistische Personen je Szene | eingebaut (`szenen[i].realismus`, Skill `--realismus 2,3`); altes Häkchen gilt für alle Szenen ohne Angabe |
| „Ausformuliert übernehmen …“ | eingebaut (Großansicht): Einstellungen + ausformulierter Text als Prompt, Ausformulieren aus |
| Zeitschätzung | lernt je Gruppe aus den letzten 120 Bildaufträgen (Median gemessen/geschätzt); vorher 1,35- bis 3,8-fach zu niedrig, jetzt 0,74–1,0. Referenz-Videos zählen die Clip-Bilder mit |
| Person tauschen (Fortsetzung Stufe 3q) | eingebaut: Häkchen und Vorschlag bei „Video mit Referenz“, Skill `tauschen`. Mit Turbo 8 von 8 richtig (eine Person 4, zwei Personen 4); Character-Swap-LoRA hält den Rest 20–25 % näher am Clip (zwei Personen: 9,8–10,1 statt 12,3–12,5). 20 Schritte: 9,2, aber 17 statt 8 min |
| 8-Schritt-LoRA (Ref2VA, PDD) | eingebaut für neue Referenz-Videos mit 8 Schritten (`acc8`, Sampler Euler; ComfyUI 0.37 wertet die PDD-Köpfe selbst aus). Gegen Turbo: mattere Haut, natürlichere Farben, hält sich enger an das Referenzbild (2 von 2 mit dem Tablet aus dem Bild), gleiche Zeit (140–147 s). **Nicht beim Tauschen:** dort 2 von 5 die Figur zusätzlich ins Bild gesetzt (auch ohne Swap-LoRA), bei Erfolg Raum aber am nächsten am Clip (7,9–8,3). Abnahme über den Skill: `Video_00018_` |
| 16-Bilder/s-Trick | geht nicht mit H3 (fest 24 Bilder/s, Ton hängt daran); RIFE stattdessen als **Zeitlupe** eingebaut (Großansicht „Zeitlupe 1,5×/2×“, Skill `zeitlupe`, ohne Ton, 8–15 s). Zwischenbilder auch an bewegten Armen sauber (`Zeitlupe_00001_`) |
| Videos freistellen (am 05.10.2026 zurückgestellt) | eingebaut ohne LTX: SAM3-Videoverfolgung wählt aus, BiRefNet zieht die Kanten, WebM (VP9) mit Alpha. Drei Videos × drei Verfahren: kombi und BiRefNet weich und sauber, SAM3 allein harte Kante, Saum, Löcher am Rand. Großansicht „Person freistellen“, Skill `freistellen <video.mp4>`; 58–71 s. Abnahme `Freigestellt_00001_.webm` |
| FLUX.2 Klein 4B „Haut auffrischen“ | verglichen (3 Bilder, 2 bzw. 3 von 8 Schritten, 4 MP, 22–30 s) gegen bloßes Vergrößern und Qwen 4 MP (61 s): Gesichter bleiben gleich, aber nur beim scharfen Porträt sichtbar mehr Haut; sonst kaum Unterschied, 3 Schritte glatter. **Nicht eingebaut** (Plan: nur bei sichtbarem Gewinn). Die 16 GB liegen in `ComfyUI\models`; Entscheidung Sascha 09.10.2026: behalten |

Werkstatt-Tests 148 OK, Zentrale 45 OK; Werkstatt neu gestartet. Handbuch STUDIO.md (Abschnitte 3, 4, 5, 7, 8, 10, 11 und
„… im Detail“), Skill `bild-video-studio` (SKILL.md, `scripts\studio.py`: `tauschen`, `zeitlupe`, `freistellen` für
Videos, `szenen --realismus 2,3`, `acc8` automatisch, `--format quer43`), README und AGENTS.md nachgezogen. Versuche in
`Studio\_versuche\tausch`, `…\zeitlupe`, `…\freistellen`, `…\klein`; Skripte im Sitzungs-Notizblock.

### Bewertet 10.10.2026: „MiniMax H3 Character Swap vs the Base Model“ (festgehalten, nichts geändert)

Quelle: YouTube `AKFhMSJ3Lro` (Viper AI Vaunt, 10.10.2026), Beschreibung und Transkript von Sascha eingefügt. Vergleich
Character-Swap-LoRA Stärke 0 gegen 1, gleicher Clip, Bild, Prompt und Seed, ohne Turbo, 20 Schritte; Kampf, Laufen,
Schwert. Ergebnis im Video: Das Grundmodell tauscht schon; die LoRA brachte keinen durchgehenden, sichtbaren Gewinn,
nur einzelne Unterschiede (etwa die Blickrichtung). Ganzer Clip zu prüfen, nicht das erste Bild.

- **Passt zu Stufe 3q/3r:** auch bei uns 8 von 8 ohne LoRA richtig getauscht und mit bloßem Auge kaum Unterschied.
  Gemessen hält die LoRA den Rest des Bildes aber in allen 4 Vergleichspaaren rund 20 % näher am Clip, ohne Mehrzeit.
- Unterschied: wir mit Turbo 8 Schritte, das Video ohne Turbo 20 Schritte (dort ungeprüft, ob der kleine Vorteil hält);
  schnelle Kampf- und Laufszenen und der Ton sind bei uns ungeprüft.
- **Entscheidung:** nichts ändern; die LoRA bleibt beim Häkchen „Person tauschen“.

### Bewertet 10.10.2026: „I Tested the BEST MiniMax H3 Turbo LoRAs So You Don't Have To“ (festgehalten, Test beauftragt)

Quelle: YouTube `RSeMMqJg_DY` (Viper AI Vaunt, 09.10.2026), Beschreibung und Transkript von Sascha eingefügt. Vergleich
an einem Seed, Bild zu Video, 1344 × 768, 124 Bilder: LightX2V 4 und 8 Schritte, DMAD „lora critic“ und „full critic“
(4 und 8 Schritte), Grundmodell 50 bzw. 20 Schritte. Aussagen: 4 Schritte reichen für Porträt, Laufen, Kampf, Schwert und
Dialog; 8 Schritte kein automatischer Gewinn (eher zurückhaltendere Mimik); RTX 3090: 4 Schritte ~4 min, 8 ~7 min,
Grundmodell 20 Schritte ~16 min. Favoriten: DMAD lora critic (Dialog), DMAD full critic (Bewegung), LightX2V 4 Schritte.

- **Stand im Studio:** Text und Bild zu Video rechnen mit `minimax_h3_fl2v_turbo_8step_v1.0` (LightX2V, auf 544p
  trainiert, Verschiebung 12/3). Laut LightX2V für 8 **und 4** Schritte empfohlen – „Schnell“ (4) ist also vorgesehen.
  Die 768p-Fassungen und DMAD sind auf 1344 × 768 trainiert (bei uns „breit nativ“); das Studio rechnet standardmäßig
  960 × 544.
- **Einstellungen laut Modellkarten:** DMAD: `LoraLoaderModelOnly` 1,0, CFG 1, `ModelSamplingMiniMaxH3` 12/2, Sampler
  `lcm`, Planer `simple` (Euler nicht ihr Arbeitspunkt); Lizenz MiniMax-H3-Community (wie das Modell). LightX2V 768p:
  Verschiebung 6/3, Sampler Euler; Apache-2.0.
- **Richtigstellung zu „Bewertet 06.10.2026 … Realistic Skin“:** Eine 8-Schritt-Ref2V-Turbo gibt es auch von LightX2V
  (`minimax_h3_ref2v_turbo_8step_v1.0_768p`); vermutlich war die gemeint, nicht die PDD-LoRA von alibaba-pai/Kijai.
  Die PDD-LoRA ist seit Stufe 3r für Referenz-Videos im Einsatz und hat sich dort bewährt.
- **Auftrag Sascha 10.10.2026:** testen. Geladen (SHA-256 geprüft): `dmad_minimax_h3_4step_full_critic_comfyui`,
  `dmad_minimax_h3_4step_lora_critic_comfyui` (ZhengmingYu/DMAD), `minimax_h3_fl2v_turbo_4step_v1.2_768p_comfyui_bf16`
  (lightx2v), je 1,96 GB. Ergebnis: Stufe 3s.

### Bewertet 11.10.2026: „Qwen-Image 2.1 Turbo – fastest model yet?“ (festgehalten, Test beauftragt)

Quelle: YouTube `QiSVLf-CGDI` (Loop Forge, 10.10.2026), Beschreibung und Transkript von Sascha eingefügt, dazu die Seite
loopforge.cc/projects/qwen-image-2-1-turbo (gelesen). Qwen hat am 09.10.2026 ein **eigenes 8-Schritt-Modell** von
Qwen-Image 2.1 veröffentlicht; Comfy-Org: `qwen_image_2.1_turbo_int8_convrot.safetensors` (7,26 GB; auch BF16 14,2 GB und
eine LoRA-Fassung 0,9 GB). Text-Encoder und VAE wie bei 2.1. Einstellungen: 8 Schritte, CFG 1, Euler, trainierte Sigmas
per ManualSigmas `1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0.0`.

- **Im Video** (RTX 3060, 27 Tests nach Augenmaß, 2 Seeds): Schrift, Hände, Prompt-Treue, dieselbe Person, Bearbeiten
  mit Referenzen, Durchsichtiges und Freistellen gleichwertig zum Grundmodell; bei 2K im Augen-Ausschnitt kein
  Unterschied; über Seeds etwas weniger Abwechslung. 1024² 15 s statt 35 s (Grundmodell 25 Schritte); Bearbeiten 24 statt
  63 s.
- **Stand im Studio:** Stufe „Turbo“ = Viggle-Turbo-LoRA v0.2.1 (6 Schritte, eigener Sigma-Plan) auf dem INT8-Modell,
  1328² ≈ 7 s. Auf der 3090 vermutlich kein Tempogewinn (LoRA-Aufschlag ~1,4 je Schritt gegen 2 Schritte mehr); die
  Frage ist die Qualität.
- **Auftrag Sascha 11.10.2026:** laden und vergleichen – offizielles Turbo (8) gegen Viggle-Turbo (6) und Standard, gleiche
  Nummern; Porträt, Hände, Schrift, Bearbeiten mit Vorlage, durchsichtiger Hintergrund, Moodboard. Bei Gewinn rechnet
  „Turbo“ neue Bilder mit dem offiziellen Modell (alte bleiben bei „Nochmal“ gleich). Ergebnis: Stufe 3s.

### Stufe 3s: Offizielles Bild-Turbo und DMAD für Videos (11.10.2026, fertig)

Auftrag Sascha 10./11.10.2026 („beides festhalten und testen“, „Download und go“, „wenn alles fertig ist einbauen und in
die Tagesnotiz schreiben“). Geladen (SHA-256 geprüft): DMAD full/lora critic (ZhengmingYu/DMAD), LightX2V fl2v 4-step
v1.2 768p, je 1,96 GB; `qwen_image_2.1_turbo_int8_convrot` (Comfy-Org, 7,26 GB). Tests direkt an ComfyUI mit Graphen
wie die Werkstatt, gesperrt über ein Platz-Tor (wartet auf ruhige Karten: am 11.10. liefen Whisper und ein
OCR-`llama-server` aus `C:\LLM` nebenher; meldet den Zusatzbedarf an wie die Werkstatt).

**Bilder:** offizielles Turbo (8 Schritte, trainierte Sigmas, Euler) gegen Viggle-LoRA (6) und Standard (20), 6 Motive ×
2 Nummern: gleichwertig in 12 von 12 (Porträt, Hände, Schrift „Mo–Fr 8–19 Uhr“ richtig – Standard schrieb 2× eine Tilde,
Raum mit Sprossenwand, durchsichtig, Bearbeiten mit Vorlage); 1 MP 5–8 s wie die LoRA, Bearbeiten 9 statt 13 s.
**Eingebaut:** Stufe „Turbo“ rechnet neue Aufträge mit dem Modell (`turbo_modell`); ältere Turbo-Bilder bleiben bei
„Nochmal“ gleich. Abnahme über die Werkstatt: 4 MP `Bild_00122_` (32 s, stimmig) und Verbessern per Wort
`Verbessert_00001_` (Hand, 20 s, sauber).

**Videos aus Text/Bild:** Studio-LoRA (LightX2V 8-step v1.0) bei 8 und 4 Schritten gegen DMAD full critic, DMAD lora critic
und LightX2V 4-step v1.2 768p (je 4 Schritte), drei Szenen (Therapeutin spricht, Jogger, Kamerafahrt aus Praxisbild),
960 × 544 und 1344 × 768, Nummer 11:

| Variante | Haut / Bild | Bewegung | Sprache (Whisper) | Zeit 5 s (544p / 768p) |
|---|---|---|---|---|
| Studio 8 Schritte | glänzend, starkes Grinsen | in 768p schiebt sich ein Tor vor den Läufer | 2/2 richtig | 131–144 / 366–398 s |
| Studio 4 Schritte | am stärksten glänzend, orange | wie 8 | in 544p fehlt „Guten Morgen“ | 72–81 / ~200 s |
| **DMAD full critic** | **natürlichste, matte Haut** | **sauber** | **2/2 richtig** | 75–83 / ~200 s |
| DMAD lora critic | sauber, leicht glatt | in 768p taucht eine Bank auf | 2/2 richtig | 75–81 / ~200 s |
| LightX2V 4 v1.2 768p | ordentlich, ein Mikrofon im Bild | schliert in 544p, sauber in 768p | „Lacken“ statt „Nacken“ (768p) | 75–84 / ~200 s |

Kamerafahrt: alle gleich gut. **Eingebaut:** „Schnell“ (4 Schritte) bei Video aus Text/Bild rechnet neue Aufträge mit DMAD
(`dmad`, lcm, Verschiebung 12/2, Kernknoten `MiniMaxH3SigmaShift`); Skill-Standard aus Text/Bild jetzt „schnell“. Abnahme
über den Skill: `Video_00019_` bitgleich mit dem Testlauf, 76 s. Haut-Prompt-Test (`Video_00020_`): mehr Sommersprossen,
nicht matter. Lippen nicht geprüft.

**Detail-LoRA mit dem neuen Turbo** (Hinweis einer anderen Sitzung, Auftrag Sascha 11.10.2026): „Foto auffrischen“ an einem
künstlich verschlechterten Porträt (512 px, überbelichtet, JPEG), dem Praxisraum `Bild_00011_` und dem Porträt `Bild_00027_`,
je Viggle-Turbo + 1,0, Turbo-Modell + 1,0 und + 0,68: Mit dem offiziellen Turbo-Modell (11.10.2026, Hinweis aus dem Video „Is Qwen Image 2.1 Turbo Actually Good?“: ältere LoRAs übersättigen, Stärke ~0,68): keine Übersättigung – mittlere Sättigung höchstens ~1 Punkt vom Original (wie mit der Viggle-Turbo), schwaches Porträt sauber aufgefrischt, Raum sauberer als mit Viggle (die malte Kritzel auf die Wand); 0,68 am nächsten am Original, 1,0 etwas mehr Detail. Stärke bleibt 1,0; 13 statt 20–29 s. Die offizielle Turbo-LoRA von Comfy-Org
(0,9 GB) nicht geladen: das Vollmodell genügt.

Werkstatt-Tests 152 OK. Doku: STUDIO.md (Qualitätsstufen, LoRAs, Modelle, Abschnitt 8, Schnittstelle, Zeiten), Skill
`bild-video-studio` (SKILL.md, `scripts\studio.py`: `turbo_modell`, `dmad`, Standard „schnell“, Startfehler-Text).

Einstieg für einen neuen Chat: in `C:\Workstation\Werkzeuge\KI-Zentrale` starten, AGENTS.md und diese
Datei lesen. 2Wild nie verändern.

### Bewertet 11.10.2026: „I Fixed Pixal3D's Biggest Weakness (Free Local 3D AI)“ (festgehalten, Vorschlag; nichts geladen)

Quelle: YouTube `PpuNKVoSYB4` (PixelArtistry, 07.10.2026), Beschreibung und Transkript von Sascha eingefügt; dazu gelesen:
GitHub `pixelartistry/PixelArtistry-Pixal3D-MultiView` (MIT), `TencentARC/Pixal3D` (SIGGRAPH 2026, MIT; Multiview-Code
seit Sept. 2026), HF `Comfy-Org/Pixal3D` (MIT), comfyui-wiki zum Multiview-Knoten. Kern des Videos: Qwen-Image 2.1 macht
aus einer Figur (Text zu Bild, dann Bearbeiten) ein **Drehblatt** mit vier Ansichten (vorn, links 90°, hinten, rechts 90°,
schwarzer Hintergrund, 4096 × 1024), das wird in vier Felder geschnitten, freigestellt, und **Pixal3D Multiview** rechnet
daraus ein texturiertes 3D-Modell (GLB, PBR). Funktioniert für Figuren und Requisiten; ~12 GB VRAM beim Autor, 3D-Schritt
300 s auf einer RTX 5080. Kein Blick von oben/unten (höchstens 4 Ansichten).

- **Stand bei uns:** ComfyUI 0.37.0 (21.09.2026) enthält die Pixal3D-Knoten schon (`Pixal3DMultiViewConditioning`,
  `Pixal3DConditioning`, Trellis-2-Stufen, Mesh-Nachbearbeitung, `RenderMesh`, `Save3DAdvanced`; PR #16048 vom 08.09.);
  die Vorlagen `3d_pixal3d_multi_views.json` und `3d_pixal3d_trellis2_image_to_model.json` liegen im ComfyUI-venv. Nötige
  Pakete (scipy, kornia, PIL) sind da – **kein Update, keine Pakete, keine eigenen Knoten nötig.** Qwen-Image 2.1 INT8,
  Text-Encoder, VAE und BiRefNet haben wir. **Es fehlen nur Modelle:** `pixal3d_multiview_int8_convrot` (5,2 GB),
  `trellis_2_shape_vae_bf16` (1,02 GB), `trellis_2_texture_vae_bf16` (0,9 GB), `dino_v3_L_naf_fp32` (1,13 GB) – zusammen
  ≈ 8,3 GB (Comfy-Org/Pixal3D). Für **Einzelbild → 3D** (ein Foto, ohne Drehblatt) zusätzlich `pixal3d_int8_convrot`,
  `trellis_2_int8_convrot` und `moge_2_vitl_normal_fp16` (≈ 10 GB). Platz: C: 2,7 TB frei. Lizenz: Pixal3D und die
  Comfy-Org-Dateien MIT; Drittkomponenten (DINOv3 von Meta) behalten ihre eigene Lizenz – vor gewerblicher Nutzung prüfen.
  Auf dem PC gibt es keinen GLB-Betrachter (kein 3D-Viewer, kein Blender); ComfyUIs eigener Load-3D-Knoten zeigt GLB an.
- **Test Drehblatt (nur Qwen, Turbo, Format Panorama 4:1, Studio-Projekt „Garten-OS Design“):** Anna (Gemüsegärtnerin,
  `Freigestellt_00001_` als Vorlage, Prompt des Videos auf „gleiche Haltung mit Gießkanne“ angepasst) → `Bearbeitet_00003_`
  (36 s) und `_00004_` (26 s): beide mit echten 90°-Profilen (ein Auge), schwarzem Hintergrund, vier gleich großen Feldern,
  Stil erhalten; `_00003_` zieht hinten die Schürze über den ganzen Rücken (Fehler), `_00004_` ist sauber → wie im Video
  zwei Nummern rechnen und wählen. Requisit Hochbeet (`Bild_00015_`, 9 s) → `Bearbeitet_00005_` (31 s): **gescheitert**,
  alle vier Felder zeigen die Längsseite von vorn, nur die Gießkanne wandert – bei langen Kästen dreht Qwen nicht, trotz
  Beschreibung der Schmalseite. Für solche Gegenstände wäre der Einzelbild-Weg (symmetrisch, Rückseite egal) sinnvoller.
- **Vorschlag Studio (Stufe 3t, nur auf Auftrag):** (1) Vorschlag „Drehblatt (4 Ansichten)“ beim Bearbeiten (Panorama 4:1,
  Turbo, Prompt-Vorlage für Figur und Gegenstand) plus Skill-Befehl `drehblatt` – geht heute ohne Download.
  (2) Neue Art „3D-Modell“ (`modell3d`): Vorlage = Drehblatt aus der Bibliothek (Viertel schneiden, BiRefNet, auf
  1024² mit Rand 1,1 auf Schwarz) oder bis zu vier Einzelbilder oder ein Bild (Einzelbild-Modell); Graph nach der
  Comfy-Org-Vorlage (Struktur 20 Schritte, Form 12, Textur 12, Upsample 1536, Remesh 768, 700k Dreiecke, UV 2048,
  Textur 2048); Ausgabe `<Projekt>\Modell_00001_.glb` plus Vorschaubilder über `RenderMesh` (vier Ansichten) für die
  Bibliothek; GPU-Sperre und `/api/platz` wie Videos (Bedarf schätzen, dann messen; VRAM auf der 3090 unbekannt, laut
  Quellen 12–15 GB). Danach STUDIO.md, Skill (`modell3d`), Messung Zeit je Modell.
- **Vorschlag Garten-OS:** DESIGN.md sagt für den Figurenstil bindend „kein 3D“ – Sascha entscheidet, ob 3D als
  **Zusatz** erlaubt ist. Sinnvolle Einsätze: (a) **Requisiten als 3D** (Hochbeet, Kübel, Tunnel, Gießkanne, Werkzeuge)
  für E6 Beetplan/Beetraster – einmal gebaut, aus jedem Winkel gleich; als isometrische Renderings (RenderMesh) oder später
  echter 3D-Planer; (b) **gleiche Gegenstände in allen Illustrationen** (E5): 3D-Rendering im gewünschten Winkel als
  Vorlage für „Bearbeiten“ im Stilblatt-Stil; (c) **Anna und Team drehbar** auf der Teamseite (Web-Betrachter in der App,
  nicht in der Werkstatt) – Pixal3D-Meshes sind starr (keine Posen/Animation), Nutzen eher Schauwert. Pflanzen mit feinen
  Blättern sind für 3D-Generatoren schwer – niedrige Erwartung.

### Stufe 3t: 3D-Modelle mit Pixal3D (11.10.2026)

**Auftrag Sascha 11.10.2026** („ja überrasch mich mal was geht“) zu den drei Fragen aus „Bewertet … Pixal3D“: Modelle
laden, Art „3D-Modell“ bauen, Drehblatt-Vorschlag einbauen, 3D im Garten-OS als Zusatz. Geladen von Comfy-Org (SHA-256
geprüft, `laden_pixal3d.log`): `pixal3d_multiview_int8_convrot` (5,58 GB), `trellis_2_shape_vae_bf16` (1,10 GB),
`trellis_2_texture_vae_bf16` (0,95 GB), `dino_v3_L_naf_fp32` (1,22 GB), `pixal3d_int8_convrot` (5,58 GB, Einzelbild),
`moge_2_vitl_normal_fp16` (0,66 GB, Blickwinkel) – zusammen 15,1 GB. `trellis_2_int8_convrot` (5,25 GB) **nicht** geladen:
die Comfy-Org-Vorlage nutzt es nur im TRELLIS.2-Modus, Pixal3D braucht es nicht.

**Gebaut (Werkstatt, Kernknoten, keine neuen Pakete):**
- Art `modell3d` (`werkstatt\studio.py`: `modell3d_graph`, `_modell3d_pruefen`, `_modell3d_ablegen`; Einstellung
  `studio.modell3d` in `config.json`). Vorlage = ein Drehblatt (Rolle `vorlage`, erkannt an Breite ≥ 3 × Höhe), ein Bild
  (Modus `bild`: Pixal3D-Einzelbildmodell, Blickwinkel über MoGe) oder Einzelansichten (Rollen `vorn`/`links`/`hinten`/
  `rechts`, mindestens `vorn`). Graph nach den Comfy-Org-Vorlagen: je Ansicht BiRefNet-Maske + `ImageCropToMask` 1024²
  (Rand 1,1, Schwarz) → `Pixal3DMultiViewConditioning` (FOV 20) bzw. `Pixal3DConditioning` → Struktur (12 Schritte,
  CFG 7,5 mit Override ab 66,7 %, Rescale 0,7, Shift 5) → Form (20) → feine Form (12, `target_resolution` 1536/1024) →
  Textur (12, CFG 1) → `RemeshMesh` 768 (udf) → `DecimateMesh` → `UnwrapMesh` → `BakeTextureFromVoxel` (+ Normalen und
  Verschattung bei „fein“) → `ApplyTextureToMesh` → `SaveGLB`. Dazu ein Drehteller als Vorschau: 24 × `RotateMesh`
  (15°-Schritte um die Hochachse) + `RenderMesh` 768² auf Weiß → `CreateVideo` 12 Bilder/s (2 s Schleife) → `SaveVideo`.
  Die GLB bekommt danach den Stamm des Videos (`Modell_00001_.glb` neben `Modell_00001_.mp4`); Begleitdaten des Videos
  nennen sie (`modell_3d`, `modell_3d_bytes`); Verschieben und Papierkorb nehmen sie mit; `/studio/datei` liefert sie
  (`model/gltf-binary`). Variationsnummer = Seeds der vier Sampler (gleiche Nummer, gleiches Modell); Detailstufen `fein`
  (1536, 700.000 Dreiecke, 2K-Texturen mit Normalen) und `leicht` (1024, 150.000, 1K). Bedarf 16 GiB auf der 3090
  (Schätzung), Zeit nachgelernt je Stufe (Median der eigenen Läufe).
- Oberfläche: Art-Gruppe „3D“ (nur sichtbar, wenn die Dateien da sind), Feld „Detailstufe“, Kachel-Marke „3D-Modell ·
  Vorschau“, Großansicht mit „GLB speichern …“, „Im Ordner zeigen“ und „In ComfyUI ansehen“ (dort zeigt der Load-3D-Knoten
  die Datei drehbar; einen GLB-Betrachter hat Windows hier nicht), Knopf „3D-Modell“ in der Großansicht jedes Bildes,
  Vorschläge „Drehblatt (Figur)“ und „Drehblatt (Gegenstand)“ beim Bearbeiten (Panorama 4:1, Turbo).
- Skill `bild-video-studio`: `drehblatt <bild> [--gegenstand] [--haltung …]`, `modell3d <drehblatt|bild> [--stufe] [--modus]`
  bzw. `--vorn/--links/--hinten/--rechts`; `status` meldet `modell3d`, `modell3d_bild`.
- Tests: `werkstatt\tests\test_modell3d.py` (Prüfung, Graphen, Ablage, Verschieben/Papierkorb, Bildmaße aus PNG/JPEG/WebP).
  Werkstatt-Tests 171 OK.

**Abnahme am echten System (11.10.2026, RTX 3090, über Werkstatt und Skill, Projekt „Garten-OS Design“):**

| Lauf | Vorlage | Stufe | Zeit | GLB | Befund |
|---|---|---|---|---|---|
| `Modell_00002_` | Drehblatt `Bearbeitet_00004_` (Anna mit Gießkanne) | fein | 191 s | 39,8 MB | von allen Seiten stimmig (Hut, Schürzenbänder, Hose); Hände und Kanne matschig, dunkler Fleck auf der Schürze |
| `Modell_00004_` | Drehblatt `Bearbeitet_00007_` (A-Haltung, leere Hände; Skill `drehblatt --haltung …`, 2 Variationen 38/26 s, beide sauber) | fein | 201 s | 39,7 MB | Hände mit Fingern, Seiten und Rücken sauber; gebackene Schatten machen die Schürze fleckig, Gesicht weicher |
| `Modell_00006_` | dieselbe | leicht | **52 s** | **6,3 MB** | gleiche Form, flächiger und im Illustrationsstil stimmiger – erste Wahl für Figuren und Web |

Spitze 12.810 MiB auf der 3090 (ComfyUI hielt davor 9.443 MiB mit Qwen) → Bedarf 13.312 MiB in der Einstellung;
Zeitschätzung lernt aus den Läufen (fein 201, leicht 52). Vorschau-Video 24 Bilder 768², 12 Bilder/s, ~180 KB; die
GLB erscheint in der Großansicht mit „GLB speichern …“. Die Zählung von ComfyUI springt (GLB und Video zählen getrennt
hoch, die GLB wird auf den Stamm des Videos umbenannt): `Modell_00002_`, `_00004_`, `_00006_`.
**Regel aus dem Test:** Figuren für das Drehblatt in A-Haltung mit leeren Händen; Dinge als eigenes Modell. Drehblatt mit
Gegenstand (Hochbeet) scheiterte an Qwen (dreht nicht) – dafür der Einzelbild-Weg:

| Lauf | Vorlage | Stufe | Zeit | GLB | Befund |
|---|---|---|---|---|---|
| `Modell_00008_` | `Bild_00015_` (Hochbeet mit Tomaten und Gießkanne, ein Bild; Pixal3D Einzelbild + MoGe) | leicht | 114 s | 7,0 MB | von vorn sehr gut (Kasten, Erde, Stäbe, Kanne); Rückseite plausibel erfunden; Pflanzen werden flache Kulissen (dünne Blätter) – für Beetplan-Ansichten von vorn/schräg oben brauchbar, nicht für Nahaufnahmen von hinten |

Spitze dabei 13.689 MiB (ComfyUI startete leer mit 2.783 MiB) → Bedarf auf 14.336 MiB gesetzt.
**Stand:** Stufe 3t fertig und abgenommen; Werkstatt-Tests 171 OK. Garten-OS: Vorschlag als Nachtrag N4
(`Workspace\Missions\2026-10-11 Garten-OS N4 3D-Figuren Sol.md`), wartet auf Saschas Go. Testdateien bleiben im Projekt
„Garten-OS Design“ (Modelle `Modell_00002_`, `_00004_`, `_00006_`, `_00008_`; Drehblätter `Bearbeitet_00003_`–`_00007_`;
Hochbeet `Bild_00015_`) als Belege und Material für N4.

### Bewertet 11.10.2026: „QWEN IMAGE 2.1 EDIT LORA TRAINING! LESS THAN 10GB VRAM!“ (festgehalten, nichts geändert)

Quelle: YouTube `_YF8GC6Qd2I` (Aitrepreneur, 11.10.2026), Beschreibung und Transkript von Sascha eingefügt. Inhalt: eigene
**Edit-LoRAs** für Qwen-Image 2.1 mit **AI Toolkit** (Ostris) trainieren – lokal ab ~10 GB VRAM oder auf RunPod. Datensatz
= zwei Ordner mit gleichnamigen Bildern: „control“ (Ausgangsbilder) und „target“ (gewünschte Bearbeitung), dazu je
Zielbild dieselbe kurze Anweisung als Caption („transform the image into …“); ~20 Paare reichen, Rang 64 statt 32,
Standardmodell 2.1 (nicht Turbo), Text-Embeddings zwischenspeichern, 512 px genügt, ~1.000 Schritte, Zwischenstände
250/500/750/1.000 in ComfyUI nebeneinander vergleichen. FluxGym-Alternative laut Autor schlechter.

- **Was uns das bringen könnte:** (a) **Garten-OS-Stil als Edit-LoRA** – Paare „Foto → Illustration im Stilblatt S2-a“
  (die Zielbilder kann das Studio heute schon per Bearbeiten erzeugen), danach jede Illustration mit einem festen Satz
  statt langem Stil-Prompt und mit gleichmäßigerem Strich; (b) ein **Drehblatt-LoRA** (Stufe 3t), falls Qwen bei
  Gegenständen weiter nicht dreht; (c) Praxis-Bildstil. Nutzen erst bei vielen Bildern derselben Art; heute reicht meist
  das Stilblatt als Vorlage.
- **Was es braucht:** AI Toolkit ist eine eigene Python-Umgebung (PyTorch, Diffusers, mehrere GB) – fällt unter „keine neuen
  Umgebungen ohne Auftrag“. Training lokal auf der 3090 (24 GB) möglich, dabei kein Studio/Whisper daneben (GPU-Sperre).
  RunPod wäre Cloud mit Konto – macht Sascha.
- **Auftrag Sascha 11.10.2026 (abends): Umsetzung am 12.10.2026** („merk dir das 2. Video für morgen zur Umsetzung“).
  Vorher klären: lokal (AI Toolkit als eigene Umgebung auf der 3090) oder RunPod; welches LoRA zuerst (Vorschlag:
  Garten-OS-Stil, Zielbilder aus dem Studio); Training nie neben Studio/Whisper.

## Stufe 5: Eigene Edit-LoRAs für Qwen-Image 2.1 mit AI Toolkit (12.10.2026; v1 geprüft, nicht übernommen)

**Auftrag Sascha 12.10.2026** (Umsetzung des Videos „QWEN IMAGE 2.1 EDIT LORA TRAINING“, s. o.); Entscheidungen: lokal auf der
Workstation, erstes LoRA „Garten-OS-Stil“ (Foto → Illustration im Stilblatt S2-a), Garten-OS-Nachtrag N4 läuft parallel bei Sol.

**Eingerichtet (eigene Umgebung, außerhalb von KI-Zentrale und ComfyUI):** AI Toolkit (Ostris, MIT, Stand `f7a1fb9` vom
09.10.2026) unter `C:\LLM\runtimes\ai-toolkit` mit eigenem venv (Python 3.12.14 aus uv, torch 2.13.0 cu130; Treiber 616.92,
CUDA 13.4). Befund aus dem Quelltext (`extensions_built_in/diffusion_models/qwen_image_2`): Qwen-Image 2.1 ist eine
Architektur für Text-zu-Bild **und** Bearbeiten (mit `control_path` im Datensatz wird es ein Edit-LoRA); der Transformer
wird **aus der Comfy-Org-Datei** geladen – wir nehmen unsere vorhandene `qwen_image_2.1_int8_convrot.safetensors`
(vorquantisiert, kein Quantisierungslauf). Text-Encoder und VAE: geplant aus `Qwen/Qwen-Image-2.1` (Hugging Face,
`HF_HOME=C:\LLM\hf-cache`, ohne den 14-GB-Transformer, 18 GB geladen). **Korrektur beim ersten Lauf:** Für `qwen_image_2`
lädt AI Toolkit Text-Encoder und VAE im ComfyUI-Aufbau aus `MODELS_PATH` (Comfy-Org-Repack) und begann, den 16-GB-Text-
Encoder ein zweites Mal herunterzuladen; Lauf beendet, Teildatei entfernt, `MODELS_PATH` auf ComfyUIs Modellordner gesetzt –
seitdem nimmt es unsere vorhandenen Dateien an Ort und Stelle. Der HF-Cache (18 GB) wird dafür nicht gebraucht
(Löschen entscheidet Sascha). Die Oberfläche von AI Toolkit
(Node, Port 8675) wurde nicht gebaut; gesteuert wird über YAML und `run.py`.

**Datensatz `C:\Workstation\Arbeitsmaterial\LoRA-Training\garten-stil-v1`** (20 Paare, alle aus dem Studio, Projekt
„Garten-OS Design“, `paare.json` = Herkunft): `control\gNN.png` = fotorealistisches Gartenfoto (12 Szenen: Hochbeete,
Kompost, Anzucht, Folientunnel, Permakultur, Schädlinge, Hydroponik, Schubkarre, Ernte, Kartoffelfeld, Apfelbaum,
Frühbeet; 8 mit Personen), `target\gNN.png` = dieselbe Szene als Illustration (Bearbeiten, 1 MP, Turbo), `target\gNN.txt`
= feste Anweisung „Zeichne das Bild als Garten-Illustration: klare dunkle Konturen, flächige kräftige Farben, weiche
Schatten; kein Foto, kein 3D.“ Befund beim Erzeugen: mit dem **Stilblatt** als Bild 2 setzte Qwen bei Szenen ohne
Personen die Gemüsegärtnerin ins Bild (2 von 2); mit der illustrierten Gartenszene `Bild_00013_` als Stilvorlage blieb
die Szene unverändert. Deshalb Szenen mit `Bild_00013_`, Personenfotos mit dem Stilblatt; je zwei Variationen, Wahl per
Kontaktbogen (`auswahl.json`). Zwei Fotos außerhalb des Datensatzes für den Vergleich: `Bild_00038_` (Gartenhaus),
`Bild_00039_` (Frau pflückt Äpfel).

**Konfiguration** `C:\LLM\runtimes\ai-toolkit\config\garten_stil_v1.yaml` (nach dem Video): LoRA Rang 64, 512 px, Batch 1,
1.000 Schritte, adamw8bit, lr 1e-4, Text-Embeddings zwischengespeichert, Zwischenstände alle 250 Schritte (behalten),
kein Sampling (Vergleich in ComfyUI: `lora_vergleich.py`, derselbe Graph wie die Werkstatt mit dem trainierten LoRA im
Knoten 25). **Training auf der RTX 3080** (gpu:1): ComfyUI behält seine Modelle auf der 3090 (Entladen bleibt der Zentrale
mit Bestätigung vorbehalten); Start nur über das Platz-Tor (`training_lauf.py`: keine Werkstatt-Aufträge, Bedarf 14 GiB
auf Karte 1 angemeldet und gehalten).

**Lauf (12.10.2026, 11:05–11:59):** 54 min für 1.000 Schritte (2,2–3,3 s je Schritt, Eimer 576×448 und 480×544),
16,3 GB auf der 3080, 192 LoRA-Module, Zwischenstände 250/500/750/1.000 (je 319 MB). ComfyUI lädt das LoRA ohne
Warnung („192 patches attached“).

**Ergebnis: kein Gewinn, nicht übernommen.** Vergleich mit `lora_vergleich.py` (gleiche Nummer, Anweisung wie im
Training) an zwei Fotos außerhalb des Datensatzes (`Bild_00038_` Gartenhaus, `Bild_00039_` Frau mit Äpfeln), je ohne LoRA
und mit allen vier Ständen, mit Turbo-Modell und mit 20 Schritten; dazu als Referenz das Rezept der Trainingsziele
(Foto + Stilvorlage) und zwei Trainingspaare (`g07`, `g13`):
- Die **Anweisung allein** liefert schon denselben Stil wie die Trainingsziele (klare Konturen, flächige Farben). Auch
  bei den Trainingspaaren sind Ziel, „ohne LoRA“ und LoRA 1.000 praktisch gleich. Das LoRA hatte also nichts zu lernen,
  was Qwen nicht schon aus dem Text kann; die Stilvorlage als Bild 2 trug beim Erzeugen der Ziele kaum etwas bei.
- **Mit LoRA** (alle Stände, Turbo und 20 Schritte gleich): Bilder eher weicher und gemalter, Konturen schwächer,
  Farben etwas näher am Foto (Holz der Hütte heller). Für den Garten-OS-Stil eher ein Rückschritt.
- **Übernommen:** Vorschlag „Als Garten-Illustration“ (Bearbeiten, wie Vorlage 1, nur die Anweisung) in der Oberfläche
  und als Skill-Befehl `garten`; am echten System geprüft (Skill → Werkstatt, Turbo, 1184×896; Vorschlag setzt in der
  Oberfläche Anweisung und Größe). Grenze: graues, verwittertes Holz wird honiggelb.
- Eine Anbindung eigener Stil-LoRAs (Auswahl „Stil“, Knoten 29 nach der Detail-LoRA, wie `details`) war gebaut und
  getestet, wurde mangels tauglichem LoRA wieder entfernt – nachbauen, wenn ein LoRA den Test besteht.

**Lehre für das nächste Edit-LoRA:** Die Zielbilder müssen etwas zeigen, das Qwen aus Anweisung und Vorlage **nicht**
schon kann – etwa Annas Figurenstil S2-a genau (Gesichter, Proportionen; das gelang mit dem Stilblatt als Bild 2 nicht),
eine feste Umwandlung wie „Foto → Beetplan von oben“ oder ein Stil aus von Hand ausgewählten Zielen. Vorher prüfen:
Zielrezept gegen „nur Anweisung“; sind sie gleich, lohnt kein Training. Training mit 1.024 statt 512 px erwägen.
Werkzeuge im Scratchpad dieser Sitzung (`training_lauf.py`, `lora_vergleich.py`, `stil_referenz.py`); AI Toolkit und
venv bleiben eingerichtet (4,4 GB).

**Aufgeräumt (12.10.2026, Auftrag Sascha „aufräumen und Toolkit behalten“):** in den Papierkorb – Trainingsordner
`Arbeitsmaterial\LoRA-Training` (1,6 GB, Datensatz und Stände), vier Kopien der Stände in ComfyUIs LoRA-Ordner
(`garten_stil_v1_*`), Vergleichsbilder `Studio\_versuche\lora`, HF-Cache `C:\LLM\hf-cache` (17,6 GB); das Testbild
`Bearbeitet_00002_` hat Sascha selbst entfernt. **Behalten:** AI Toolkit mit venv (`C:\LLM\runtimes\ai-toolkit`, 4,4 GB)
samt Konfiguration `config\garten_stil_v1.yaml` als Vorlage für das nächste LoRA. Die Bilder des Datensatzes im Studio-
Projekt „Garten-OS Design“ (Fotos und Stilfassungen) bleiben dort.

## Stufe 4: Texterkennung mit LightOnOCR-3 (11.10.2026, fertig)

**Anlass und Auftrag:** Test der Sitzung „Tesla V100“ (Nachweis
`C:\Workstation\Projekte\Lokale-Wissensextraktion\nachweise\LightOnOCR-3-Test-2026-10-11\Auswertung.md`):
LightOnOCR-3-4B liest PDFs, Scans und Tabellen deutlich besser als die Windows-OCR (Zeichen 99,5 % statt 92–96 %,
alle Zahlen in Tabellen und Bögen, Scans praktisch wie saubere Seiten), Q4_K_M so gut wie Q8_0 und schneller.
Sascha hat Ja zum Einbau in Modellzentrale und Werkstatt gesagt (über die Sitzung „Tesla V100“ und hier).
Entscheidungen Sascha 11.10.2026: Seitenbilder über das **vorhandene PDF-Werkzeug** (PyMuPDF in
`Werkzeuge\PDF\venv`, externer Aufruf wie watch); Ablage **`Arbeitsmaterial\Texterkennung\<Name>\`**, Markdown je
Seite plus Volltext, Quelle unverändert. Keine Downloads: Modell und llama.cpp lagen schon von dem Test vor.

**Modellzentrale:** neue Art `llamacpp` (allgemein für llama.cpp-Server), Eintrag `lightonocr` in eigener Gruppe
„Texterkennung“: `llama-server.exe` (b10754) mit `-m …Q4_K_M.gguf --mmproj …mmproj-f16.gguf --host 127.0.0.1
--port 8096 --alias lightonocr-3-4b -ngl 99 -c 16384 -np 1 --jinja --chat-template-kwargs {"enable_thinking":false}
--image-max-tokens 4096 --no-webui`, nur `CUDA_VISIBLE_DEVICES=1` mit `CUDA_DEVICE_ORDER=PCI_BUS_ID` (RTX 3080),
Bedarf 4.700 MiB. Bereit über `/health` (503 beim Laden). Erkennung und Beenden nur bei passendem Programmpfad,
`--port 8096` und Modelldatei in der Kommandozeile; Protokoll `logs\lightonocr.*.log`. Die Belegung erscheint jetzt
als „LightOnOCR-3 · Texterkennung“ statt unter „Windows & Programme“, mit Schritt „beenden“ für Planung und
„GPU freigeben“.

**Werkstatt:** Reiter „Texterkennung“ („PDF/Scan lesen“), `werkstatt\texterkennung.py`, `werkstatt\pdf_seiten.py`
(läuft im PDF-venv, liest nur, liefert die Seiten als Base64 über die Standardausgabe – keine Zwischendateien),
`web\texterkennung.js`. Anfrage wie Modellkarte und Test: nur das Bild (leerer Prompt = Transkription),
Temperatur 0,2, top_p 0,9, höchstens 4.096 Token, Seed 1, Thinking aus; PDF-Seiten mit längster Kante 2.048 px,
Bilder nur verkleinert. Je 4 Seiten gerendert, dann unter der GPU-Sperre gelesen; vorher `/api/platz` ohne
Anmeldung (das Modell belegt seinen Speicher schon beim Start), bei Gründen der Zentrale wird gewartet. Nutzt
LightOnOCR nur, wenn die Zentrale es gestartet hat (`/v1/models` mit `lightonocr-3-4b`). Abbrechen/Fehler behalten
fertige Seiten, „Fortsetzen“ macht im selben Ordner weiter (gleiche Prüfsumme und Seitenwahl). Abgeschnittene Seiten
(Längengrenze) werden gemeldet und im Volltext markiert.

**Abnahme 11.10.2026 (Claude):** 54 Zentrale-Tests (9 neu) und 165 Werkstatt-Tests (13 neu) grün. Live:
- Zentrale: „Starten“ → bereit nach 4 s, 4.311 MiB auf der RTX 3080, richtig benannt; „Port 8096 · RTX 3080“.
- Planung: Strata-Start schlägt „LightOnOCR-3 · Texterkennung beenden“ vor; „GPU freigeben“ bietet es an (4.535 MiB).
- Werkstatt: `druck-lernen.pdf` (Sehnen-Lernfassung), Seiten 2–4 und 8 (Grafik, Fließtext, Tabellen) in 28 s
  (4,7–8,6 s je Seite), simulierter Scan `knie-s01-scan.jpg` in 9 s. **Alle fünf Seiten byte-gleich** mit der
  ausgewerteten Q4_K_M-Ausgabe des Tests (Seed 1) – die Werkstatt liefert genau die gemessene Qualität.
  Die Testergebnisse (`druck-lernen`, `knie-s01-scan`, `Ruecken-Routinen fuer den Bueroalltag`) liegen seit
  11.10.2026 auf Saschas Wunsch im Papierkorb (rückholbar); die Vergleichstexte bleiben im Testordner der anderen Sitzung.
- „Beenden“ in der Zentrale: Speicher frei, Werkstatt zeigt „läuft nicht“ mit Knopf zur Zentrale.

**Grenzen (aus dem Test, gelten weiter):** wenige, aber echt aussehende Fehlwörter (über Seeds und Q8/Q4 gleich) –
Hinweis im Reiter und Status „nicht geprüft“ im Volltext; Abbildungen nur als Platzhalter `![image](image_N.png)`;
bei Bildschirmfotos schwanken Randbereiche, kleine Monospace-Schrift teils falsch. Nicht gleichzeitig mit Strata
(Planung lässt LightOnOCR weichen).

**Skill `texterkennung` (Auftrag Sascha „ja skill bauen“, 11.10.2026):** `C:\Workstation\Skills\aktiv\texterkennung`
(SKILL.md, `scripts\ocr.py`, `agents\openai.yaml`), verknüpft für Claude, Codex und Hermes; Eintrag in
`Skills\BETRIEB.md`, Verweis in `wissens-notebook`. `ocr.py lesen` startet Zentrale, Werkstatt und LightOnOCR bei
Bedarf – LightOnOCR nur, wenn der Plan der Zentrale keine Schritte braucht (sonst Exit 3, „Sascha fragen“) – wartet
und beendet ein selbst gestartetes Modell danach wieder, wenn keine anderen Aufträge offen sind. Dafür liefert
`hinzufuegen` jetzt die Auftrags-IDs (`auftraege`, auch für schon offene Doppel). Abnahme: aus dem Zustand „aus“
Rücken-Ratgeber S. 5 (Plan-Tabelle) in 10,8 s gesamt (Start, 4 s Lesen, Beenden), Seite byte-gleich mit dem Test,
LightOnOCR danach wieder aus; „kein Platz“, „Port fremd“ und „andere Aufträge offen“ gestellt geprüft.

**Nicht gemacht (nur auf Auftrag):** Grounding-Modus (Blöcke mit Koordinaten), Seitenbild und Text nebeneinander
zum Stichproben-Prüfen. Im Modellordner
`C:\LLM\models\LightOnOCR-3-4B` liegen nur noch Q4_K_M und mmproj (Q8_0 war bei Baubeginn schon nicht mehr da).

**Kartenliste statt fester Karte (13.10.2026, Auftrag Sascha):** Wegen des GPU-Umbaus können sich die Kartennummern
verschieben; die Übergangslösung `karte: 0` ist im Code und in der Konfiguration abgelöst. Während des Umbaus war
nur eine RTX 3090 sichtbar (Index 0); der erste McRae-Lauf mit 273 Buchseiten lief auf ihr (Modell „bereit“, ~7 GiB).
`lightonocr` hat jetzt `karten: ["RTX 3080", "RTX 3090"]` und `bedarf_je_karte_mib: 4700`. Zuordnung nach dem
gemessenen Namen aus nvidia-smi, je Wunschname aufsteigend nach Index: Die erste Wunschkarte mit genug freiem
Speicher einschließlich Reserve und Anmeldungen wird ohne Beenden/Entladen gewählt. Passt keine, plant die Zentrale
Schritte für die erste vorhandene Wunschkarte; fehlt jede Wunschkarte, wird der Start mit Grund abgelehnt.
Startumgebung und Platzprüfung bekommen die gewählte Karte. Zentrale, Werkstatt und Skill zeigen die wirklich
genutzte Karte aus dem gemessenen llama.cpp-Verbraucher (größter Anteil ab 256 MiB), sonst keinen Kartennamen.
Allgemeine Kartenbeschriftungen stammen ebenfalls aus der Messung; die Konfiguration ist nur Rückfall bei fehlendem
Namen, gleiche Namen werden mit „· Nr. <index>“ unterschieden. Die Werkstatt liest GET `/api/status` ohne Autostart,
höchstens alle 5 s. Der OCR-Skill startet nur ohne Freigabeschritte; sonst Exit 3 mit Kartenwunsch, Hinweisen und
Gründen. Gebaut von Codex Sol 6.1 (high) nach Claudes Vorgabe; Claude hat den Unterschied gelesen und nachgebessert
(Werkstatt fragt die Karte ohne die Auftragssperre ab). Beide Testsuiten grün (76 Zentrale-Tests, 180 Werkstatt-Tests).
Hinweis: Nach dem Umbau müssen die **festen Kartennummern der übrigen Einträge** (Ninfer `karte`/`bedarf_mib`, Ornith,
Strata, bild-video, Werkstatt-Transkription) geprüft werden – nicht Teil dieses Auftrags.

**Abnahme 13.10.2026 (Claude), Umbau noch nicht fertig (nvidia-smi: nur RTX 3090, Index 0, Bus 02):** Zentrale und
Werkstatt nach der Regel neu gestartet (keine Aufträge offen). Das schon laufende LightOnOCR zeigten Zentrale
(„Port 8096 · RTX 3090“, Belegungsleiste RTX 3090 mit 4,5 GiB), Werkstatt (`modell.karte` „RTX 3090“) und
`ocr.py status` (`karte`) richtig an. Dann über die Zentrale beendet; `/api/plan` wählte Karte 0 „RTX 3090“ ohne
Schritte (3080 fehlt → Ausweichkarte). `ocr.py lesen ruecken-s05.png --laufen-lassen` (Plan-Tabelle aus dem Test vom
11.10.) startete LightOnOCR („gestartet auf Karte 0, PID 18000“, nvidia-smi: llama-server auf der RTX 3090), las die
Seite in 4 s, Exit 0; Text inhaltsgleich mit `Q4_K_M-seed1` des Tests. LightOnOCR läuft danach weiter (lief vorher).
Ergebnisordner `Arbeitsmaterial\Texterkennung\ruecken-s05` liegt noch dort. **Offen nach dem Umbau:** einmal prüfen,
dass bei freier 3080 die 3080 gewählt wird und die Beschriftung der drei Karten stimmt.

## Bewertet 13.10.2026: „ClickDesigns X“ – 3D-Mockups nachbauen (Plan mit Astra xhigh, nichts geändert)

Auftrag Sascha: Produkt https://clickdesignsx.com/brand-new/ analysieren (Seite, Bilder, Videos) und klären, was wir lokal
nachbauen können. Am öffentlichen Betrachter (`create.clickdesigns.com/mockup_preview/628`) beobachtet: three.js r165,
Buchmodell als Blender-GLB mit Teil `Replacer-Cover`, das Design-PNG wird als Textur getauscht, HDR-Licht – keine KI.
Ergebnis: Hauptweg **eigene 3D-Modelle (Code, später Blender) + Design als Textur + three.js 0.186.1** (liegt lokal, MIT),
KI nur für Szenen-Hintergründe und Sonderformen; nicht: Editor, Vorlagen-/Stockbestand, KI-3D mit lesbarem Etikett.
Optional später als Browser-Baustein in Praxis-OS (S4). Plan und Review-Log (4 Runden, APPROVED):
`AI-Knowledge-System\Workspace\Handoffs\2026-10-13 Mockup-Studio nach ClickDesigns X Plan.md` und `… Astra-Review-Log.md`.
Nächster Schritt nur auf Auftrag: Vorversuch M0a/M0b; Blender 5.2.2 LTS portabel (386 MB) nur nach Saschas Ja.
**14.10.2026 (Auftrag Sascha „M0a starten, Blender laden“):** Blender 5.2.2 LTS portabel unter `C:\LLM\runtimes\blender-5.2.2`
(Zip von blender.org, SHA-256 geprüft, Ordner `portable` → keine Einstellungen in AppData; Zip gelöscht). **M0a bestanden**
(nur Software-WebGL in Edge, keine GPU, KI-Zentrale unverändert): Geometrie max. 0,17 px, unbeleuchtete Farben exakt,
Schrift ab 10 px lesbar, pixelgleich auch nach Neustart, Standbild 2048 px in 0,14–1,3 s, Speicherspitze 1,95 GB (SSAA 2×).
Beleuchtete Cover-Farben brauchen kalibriertes Licht ohne Tonemapping. Messakte
`AI-Knowledge-System\Workspace\Experimente\2026-10-14 Mockup M0a\Bericht.md`.

## Stufe 6: Zwei RTX 3090, freie Kartenwahl (14.10.2026, fertig)

Auftrag Sascha: „Zwei RTX 3090 (FE und Suprim, je 24 GB), die 3080 ist erstmal raus. Alle Einträge ändern, Zentrale und
Werkstatt für beide Karten umbauen. Verschiedene Modelle können auf einer Karte laufen, wenn genug Platz ist; die feste
Zuordnung 3080/3090 ist nicht mehr nötig.“

**Hardware (gemessen):** Karte 0 = Steckplatz 02 = RTX 3090 **FE** (Teilenummer 900-1G136-2510-000, 350 W, kein Monitor);
Karte 1 = Steckplatz 04 = RTX 3090 **Suprim** (420 W, Monitor, Windows belegt 0,6–0,9 GiB). CUDA zählt in beiden
Reihenfolgen (FASTEST_FIRST und PCI_BUS_ID) gleich. Im Task-Manager: GPU 0 Intel, GPU 1 = FE, GPU 2 = Suprim.

**Umbau:**
- Kartennamen nach Steckplatz (`zentrale\config.json` `karten` mit `bus` und `name`, `gemeinsam\gpu.kurznamen`): „RTX 3090
  FE“ und „RTX 3090 Suprim“; passt Steckplatz oder Kartenmodell nicht, gilt der gemessene Name. nvidia-smi liefert jetzt auch
  `display_attached` (Feld `monitor`).
- Zentrale, drei Bedarfsarten (README „Kartenwahl“): `karten` + `bedarf_je_karte_mib` (NInfer, LightOnOCR, ComfyUI) – engste
  passende Karte, Monitorkarte nur bis 2 GiB Rest (`monitor_puffer_mib`), sonst wenigstes Freigeben; `bedarf_gesamt_mib`
  (Ornith Q5/Q4, Ollama verteilt selbst) – freier Platz aller Karten zusammen, kleinstes einzelnes passendes Modell zuerst;
  `bedarf_mib` fest (Strata, beide Karten). NInfer startet mit `CUDA_VISIBLE_DEVICES=<Karte>` und `--device 0`.
- Studio (`karten_waehlen`, Bedarf je Rolle `eine`/`haupt`/`neben`/`fest`): Bild ganz auf einer Karte (wo ComfyUI schon
  Speicher hält, sonst die engste), sonst Modell auf der einen, Text-Encoder und VAE auf der anderen; Videos geteilt, das
  Videomodell nicht auf der Monitorkarte; Abläufe ohne Kartenwahl auf ComfyUIs Standardkarte 0; „Stelle per Wort“ plant
  2 GiB für SAM3 auf Karte 0 dazu. Die gewählten Geräte gehen in `SelectModelDevice`/`SelectCLIPDevice`/`SelectVAEDevice`
  und den Prompt-Enhancer. Die Ein-Karten-Einstellung vom Vormittag ist damit abgelöst.
- Texte: LightOnOCR „eine RTX 3090“, Messläufe speichern die Kartennamen (ältere Läufe: Karte 1 = 3080), Skill
  `texterkennung` angepasst. Tests: Zentrale 95, Werkstatt 195 (neu: Kartenwahl, Gesamtbedarf, Monitorpuffer, Geräte im Ablauf).

**Abnahme am echten System (Claude, 14.10.2026):**

| Prüfung | Ergebnis |
|---|---|
| LightOnOCR starten (beide Karten leer) | Suprim (engste), 4.350 MiB, bereit nach 4 s |
| NInfer starten (LightOnOCR auf der Suprim) | FE, 22.286 MiB, bereit nach 5 s; Antwort „OK“ in 0,8 s |
| Bild neben NInfer (INT8, Turbo, 1328²) | ganz auf der Suprim, Spitze 8,0 GiB, 9,4 s; FE unberührt |
| Video 960×544, 5 s, Schnell (DMAD), geteilt | Modell FE (Spitze 23,3 GiB), Text-Encoder/VAE Suprim; 76 s (vorher 74 s mit Modell auf der Suprim, dort Spitze 23,7 GiB → Regel „Videomodell nicht auf die Monitorkarte“) |
| Ornith Q4 laden | Ollama verteilt 14.051 + 12.411 MiB, **Kontext 262.144** (siehe Befund) |
| Ornith Q5 laden | 14.633 + 12.787 MiB, Kontext 131.072, nach dem Aufwärmen 95–158 Token/s |
| Oberfläche | Namen, „Monitor“, Bedarfstexte und Strata-Zeile mit Kartennamen richtig |
| Strata (nach Schließen der Ollama-App 47,5 GiB Arbeitsspeicher frei) | bereit nach 32 s, Kontext 131.072; 23.380 MiB (FE) + 23.422 MiB (Suprim), auf der Suprim mit Windows nur 0,4 GiB frei; 21.245 Experten auf den Karten (86 %, vorher 18.962), Trefferquote 98,6–99,4 %, 92–95 Token/s; Bild richtig beschrieben (2,9 s). Bedarf auf 23.400 + 22.000 MiB |

**Befunde:**
- Erster Bildversuch lief trotz Wahl „Suprim“ auf der FE neben NInfer: `_rechnen` hatte die Geräte nicht an die Abläufe
  gegeben (behoben, Test `test_gewaehlte_karten_kommen_in_den_ablauf`). Dabei lief die FE auf 24,2 von 24,6 GiB, und der
  Treiber lagerte in den Arbeitsspeicher aus (CUDA-Sysmem-Fallback): kein Absturz, NInfer verlor 0,7 GiB Grafikspeicher
  (danach neu gestartet). Lehre: Überbelegung fällt unter Windows nicht als Fehler auf – das Platz-Tor bleibt nötig.
- ComfyUI wächst in den freien Platz: bei Videos 23,3 GiB auf der Modellkarte und bis 20,8 GiB auf der anderen (geplant
  20 + 7). Die Bedarfswerte sind Mindestwerte für den Start.
- Ornith Q4 hat kein `num_ctx` im Modelfile: Ollama 0.40.4 wählt den Kontext nach dem Grafikspeicher (mit 3090 + 3080
  32K/23,0 GiB, mit 2 × 24 GiB 256K/26,5 GiB). Sascha: „256K ist ja nicht schlecht, wenn der Platz nicht anderweitig
  benötigt wird“ → Kontextauswahl statt fester Einstellung (unten).

**Kontextauswahl (14.10.2026, Auftrag Sascha „Ja Kontextauswahl“, Strata nicht weiter testen):** Einträge können
`varianten` haben (Felder, die den Eintrag überschreiben: `bedarf_gesamt_mib`, `ollama_optionen`, `konfig` …;
`planung.variante`). Oberfläche: Auswahl „Laden mit“/„Starten mit“ unter dem Eintrag, nur solange er aus ist, Bedarf
wechselt mit; `/api/plan` und `/api/starten` nehmen `variante`. Ornith Q4: 256K (Standard, `num_ctx 262144`) oder 32K
(`num_ctx 32768`); Strata: 128K mit Bildern (Standard) oder 256K ohne Bilder (`strata-iq3_xxs-2gpu-256k.json`). Q5
bleibt fest bei 128K (Hermes fragt ohne Optionen an). Die Werkstatt schickt bei jeder Ollama-Anfrage den Kontext, mit
dem das Modell laut `/api/ps` geladen ist (`Lokal.ollama_optionen`, auch im Messlauf); ihr Katalog nennt diesen Kontext,
damit zu lange Transkripte richtig abgelehnt werden. UD-IQ4_XS für Strata nicht angeboten (nur eine Karte, 28–60 Token/s,
Qualität im Test 04.10. nicht besser). Geprüft: Q4 mit 32K über die Zentrale 22,5 GiB (11.944 + ~10.540 MiB), Kontext
32.768; Anfrage wie die Werkstatt ohne Neuladen (Ladezeit 0,0 s), Anfrage ohne `num_ctx` lud in 6,3 s auf 256K neu;
Auswahl und Bedarfstext in der Oberfläche. Strata-256K auf zwei 3090 nicht live geprüft (Wunsch Sascha). Tests:
Zentrale 102, Werkstatt 198.

**Strata-Update 0.1.39 → 0.1.44.1 (14.10.2026, Auftrag Sascha „Mach das Update und teste nochmal“):** Das Strata-Repo
(github.com/Niko1221/Strata) hat seine Versionsgeschichte neu geschrieben (kein gemeinsamer Ursprung mehr, `git pull
--ff-only` scheitert); unser alter Stand `6f32ec0` ist Datei für Datei gleich dem Commit `a1641e9f` der neuen Geschichte.
Deshalb `git reset --hard v0.1.44.1` (Rückweg: `6f32ec0`), dann `setup.py --update` (keine Fragen, Modelldateien
unberührt, nichts außerhalb des Strata-Ordners): neue Engine 0.16 GB, SHA-256 gegen GitHub geprüft, alte Engine in
`engine\.previous` (`setup.py --rollback-engine`). Unsere Einstellungsdateien blieben unverändert.
**Befund:** Die neue Engine meldete „CUDA1: 0 MiB of VRAM free – LOW … under WDDM a full card pages“ – die Suprim
trägt den Monitor. Gemessen ohne Abhilfe 16–19 Token/s und 477 Token/s beim Einlesen (Windows lagert aus). Abhilfe nach
Strata-Anleitung (docs/MULTI_GPU.md): `--vram-reserve-later-mib 1800` in `strata-iq3_xxs-2gpu-128k.json` und
`…-256k.json`. Danach 128K: 1 GiB frei auf der Suprim, 84 % der Experten auf den Karten, **112–113 Token/s** Text,
**145–162 Token/s** Code, 70.093 Token Prompt in 19 s (**3.675 Token/s**), Bild 2,1 s; 256K: bereit nach 24 s, 79 %,
95–106 Token/s. Damit schneller als am 05.10. mit RTX 3090 + 3080 (damals hing der Monitor an der Intel-Grafik).

**Strata Q4 als Variante (16.10.2026, Wunsch Sascha: „auf Knopfdruck starten“).** Unsloth UD-IQ4_XS (93,7 GB, seit
17.09. vorhanden) läuft seit Engine 0.1.40 mit RAM-Rahmen auch auf zwei Karten. Erster Test ohne Rahmen: Windows zählt
den Grafikspeicher beider Karten zur Speicherzusage (Grenze 80,5 GiB, 2 GiB frei), Strata las die übrigen Experten
von der SSD (49–72 Token/s). Sascha stellte die Auslagerungsdatei auf C: fest auf 64 GB (Grenze 127,5 GiB); danach
mit 32 GiB Rahmen: 89–98 Token/s Text, 108–116 Code, 70.595 Token in 26 s (2.681 Token/s), RAM frei ~8 GiB.
Laut Strata-Doku 88,9 statt 84,5 % gleiches Wort wie Q8_0 (KL 0,10 statt 0,20); im Schulter-Test kein Unterschied.
Umsetzung: Variante `q4` im Strata-Eintrag (`konfig` `strata-unsloth-ud-iq4_xs-2gpu-128k.json`, `ram_bedarf_gib` 40,
`modell`), Erfassung liest den Modellnamen aus `/health`, die Zeile nennt die laufende Variante. Tests: Zentrale 103,
Werkstatt 198 grün. Live über die Zentrale gestartet (bereit nach 40 s) und beendet. **Befund dabei:** Nach Saschas
Neustart ist die Anzeige wieder auf der FE (Karte 0, `display_active`, ~0,9 GiB Programme); dann bleiben auf der FE
nur 694 MiB frei und Q4 schrieb 46 / 78 Token/s statt 89 / 108. Die Reserven der Strata-Einstellungen (700 MiB
erste Karte, 1.800 MiB spätere Karte) passen zur Monitorkarte Suprim bzw. zur Intel-Grafik, nicht zur FE.

**Monitor an der FE (16.10.2026, Sascha: Kabel steckt an der FE).** Nach Strata-Anleitung (docs/MULTI_GPU.md: die Karte
mit dem Monitor braucht mehr Luft) in allen drei Einstellungen (`strata-iq3_xxs-2gpu-128k.json`, `…-256k.json`,
`strata-unsloth-ud-iq4_xs-2gpu-128k.json`) `--vram-reserve-mib 1800` (FE, erste Karte) und `--vram-reserve-later-mib
1000` (Suprim); vorher 700 / 1800 (256K ohne eigene Erst-Reserve). Bedarf in der Zentrale von 23.400 + 22.000 auf
**22.000 (FE) + 23.200 (Suprim)** MiB, sonst meldete der Plan wegen ~0,9 GiB Windows & Programme auf der FE immer
~450–600 MiB zu wenig. Gemessen über die Zentrale: **128K** bereit nach 29 s, 92–97 Token/s Text, 122–147 Code,
70.595 Token in 19,6 s (3.609 Token/s), Bild 1,8 s (3 Pflanzen, richtig); **Q4** bereit nach 38 s, 89–93 / 97–103,
2.591 Token/s. Gegenüber dem Monitor an der Suprim (14.10.: 112–113 / 145–162) beim Text etwa 15 % weniger, weil auf
der FE weniger Experten Platz haben. Zurück, falls der Monitor wieder an die Suprim oder die Intel-Grafik kommt:
Reserven 700 / 1800 und Bedarf 23.400 + 22.000.

**Q4 mit Bildern (16.10.2026, Sascha: „ich bräuchte auch ein Bildmodell bei Q4“).** `--vision` und derselbe
`vision`-Abschnitt wie bei 128K (Encoder `mmproj-Qwen3.8-Flash-Next-BF16.gguf` auf der GPU, `model` = Q4-Teil 1).
Über die Zentrale gemessen (Monitor an der FE): 83–96 Token/s Text, 99–115 Code, 70.595 Token in 28 s
(2.541 Token/s), Bild 3,8 s, 3 Pflanzen richtig; Karten 22.709 + 23.251 MiB, RAM frei 7,0–8,0 GiB. Gegenüber Q4 ohne
Bilder kaum langsamer. Variante heißt jetzt „Q4 · genauer, etwas langsamer · 128K · mit Bildern“.

**Hermes nutzt Strata (16.10.2026, Sascha: „in Hermes anbinden“).** In `%LOCALAPPDATA%\hermes\config.yaml` gab es den
Anbieter `strata-local` (Port 8095) schon mit IQ3_XXS. Ergänzt: Modell `qwen3.8-flash-next-unsloth-ud-iq4_xs`, bei
beiden `supports_vision: true` (Hermes hängt Bilder dann direkt an, statt sie vorher beschreiben zu lassen), Name
„Strata Flash-Next (vorher in der Zentrale starten)“. Standard bleibt Ornith Q5. Ablauf: Fassung in der Zentrale
starten, in Hermes `/model strata-local:qwen3.8-flash-next-unsloth-ud-iq4_xs` (bzw. `…-iq3_xxs`). Strata beantwortet
jede Anfrage mit der gerade gestarteten Fassung; der Name in Hermes ist nur die Beschriftung. Geprüft: Q4 über die
Zentrale, Hermes-Einzelanfrage mit Bild (`hermes chat --oneshot --provider strata-local --image …`): richtig
beschrieben, 3 Pflanzen, 22 s. **Achtung:** Solange Strata läuft, nicht auf Ornith zurückschalten – Ollama würde
Ornith Q5 neben Strata laden (beide Karten voll). Erst Strata in der Zentrale beenden.

**Strata-Update 0.1.44.1 → 0.1.45 (18.10.2026, Sascha: „Strata würde ich auf jeden Fall mal updaten“).** Nach dem
IQ3_S-Download einer anderen Sitzung `git pull --ff-only` (v0.1.45 = `477ac13c`), dann `setup.py --update`: neue Engine
0,17 GB, SHA-256 gegen GitHub geprüft, alte in `engine\.previous` (`setup.py --rollback-engine`); Pakete und
CUDA-Bibliotheken unverändert. Alle 13 `strata-*.json`, `packs\iq3_s` und `models\IQ3_S` vorher/nachher verglichen:
unverändert. **Flash-Next IQ3_XXS 128K (Zentrale-Einstellung, Monitor an der FE):** Text 106–116, Code 142–158 Token/s,
70.595 Token mit 3.863 Token/s, Bild 1,8 s richtig – gleich oder besser als vorher (92–97 / 122–147 / 3.609).
**Ornith Q5 über den `qwen35moe`-Weg** liest jetzt Bilder (Ollama-Projektor, 1,9 s richtig), schreibt bei fester
Wortwahl aber langsamer als mit 0.1.44.1 (113–129 statt 123–164 Token/s), mit Temperatur etwas schneller (Schulter-Test
105–109 statt 95–100). Q4 geht dort weiter nicht. Vergleich mit PolyStrata und llama.cpp:
`Projekte\Lokale-Wissensextraktion\auswertungen\2026-10-18-polystrata.md`.

## Ornith über PolyStrata in der Zentrale (18.10.2026)

Auftrag Sascha: „bau PolyStrata mit Ornith Q4 (Ollama-Datei, eine Karte, 128K, Bilder) als zusätzliche Variante in
die Zentrale ein; Ollama-Ornith bleibt daneben.“ Anlass: Messung desselben Tages (PolyStrata auf einer 3090 182 Token/s
Text, 200–211 Code, auch mit Temperatur; Bild 1,1 s; llama.cpp auf zwei Karten 138–172; Ollama Q5 116–154).

- **Eigener Eintrag statt Variante von „Ornith 1.5 · Q4“:** Varianten teilen in der Zentrale die Art (Ollama-Optionen
  bzw. Strata-Einstellung); PolyStrata ist ein eigener Server. Neuer Eintrag `ornith-polystrata`, Art `polystrata`.
- **Kartenwahl wie LightOnOCR** (`karten` + `bedarf_je_karte_mib` 23.000): die engste passende Karte, die Monitorkarte
  nur mit 2 GiB Rest – praktisch die Suprim. Die Karte geht als `--gpu <n>` an PolyStratas Server (nvidia-smi-Zählung).
- **Start wie Strata:** `python server.py --engine strata --config strata-ornith-q4-ollama-1gpu.json --port 8097 --gpu n`
  mit Strata's venv (gleiche Pakete und CUDA-13-Bibliotheken, nur gelesen), RAM-Prüfung 24 GiB, bereit bei `/health`
  `loaded`. Beenden: erst `strata-poly.exe`, dann `strata-vision.exe`, dann Python – nur Prozesse mit PolyStrata-Pfad
  bzw. Server-Skript und Port 8097 (`erfassung.ist_polystrata`); Strata wird davon nicht berührt (Test).
- Anzeige: „Kontext 131.072 · Port 8097 · RTX 3090“, Link „Chat öffnen“, „GPU freigeben“ bietet „beenden“ an.
- Tests: Zentrale 127 (11 neu in `tests/test_polystrata.py`), Werkstatt 214 grün. Die Werkstatt bietet PolyStrata
  nicht an (sie nutzt für Zusammenfassungen nur Ollama und NInfer).
- **Live geprüft (18.10.2026, 14:56):** Zentrale neu gestartet (nur der Prozess auf 3894 mit `zentrale\server.py`),
  Plan wählt „RTX 3090 Suprim“ ohne Freigabe-Schritte; bereit nach 26 s, Anzeige „Kontext 131.072 · Port 8097 ·
  RTX 3090 Suprim“, Belegungsleiste ordnet 23,3 GiB „Ornith 1.5 · PolyStrata“ zu. Probe über Port 8097: Text
  178–180 Token/s, Code 199–200, Bild 0,6 s (3 Pflanzen, richtig). Beenden über die Zentrale: Port frei, keine
  PolyStrata-Prozesse mehr. (Ein gleichzeitiger ComfyUI-Start aus der Werkstatt ließ „Beenden“ kurz warten – die
  Zentrale nimmt immer nur eine Aktion an.)

## Strata mit `--fit-max-tokens` (18.10.2026)

Auftrag Sascha nach dem Pac-Man-Test über DSH („Antwortgrenze 65536 … Zentrale mit --fit-max-tokens“). Anlass: DSH schickt
bei jeder Anfrage die volle Antwortgrenze als `max_tokens` und kürzt sie nicht selbst; Strata lehnt dann mit 400 ab, sobald
Verlauf + `max_tokens` über den Kontext gehen (Q4 brach bei 66.103 + 65.536 > 131.072 ab). Akte:
`Projekte\Lokale-Wissensextraktion\README.md` (Nächste Versuche, 18.10.).

- Eintrag `flash-next-strata`: `"fit_max_tokens": true` (mit `fit_max_tokens_grund`); die Zentrale hängt dann beim Start
  `--fit-max-tokens` an (alle drei Varianten 128K, 256K, Q4). Strata kürzt `max_tokens` auf den Restplatz statt 400.
  Gilt für DSH, Hermes und Werkstatt gleich. Stratas Einstellungsdateien bleiben unverändert.
- Tests: Zentrale 128 grün (Startbefehl mit Schalter; neu: ohne Eintrag kein Schalter).
- **Live geprüft (18.10.2026):** Zentrale neu gestartet, Strata über die Zentrale gestartet – Kommandozeile endet auf
  `--port 8095 --fit-max-tokens`; Anfrage mit `max_tokens` 140.000 (mehr als der Kontext) → HTTP 200 statt 400. Danach
  über die Zentrale gestoppt.
- Daneben in DSH Desktop (`~\.dsh\settings.yaml`, nicht Teil der Zentrale): Antwortgrenze für „Strata – Flash-Next lokal“
  8.192 → 65.536. Verdichtung ab 50 % war gewünscht, geht in DSH Desktop 0.1.5 aber nicht sauber (steckt in den
  mitgelieferten Agent-Voreinstellungen; eigene Überschreibung ersetzt deren ganze Liste und zöge Updates nicht mit) –
  bleibt bei 80 % (~104.900 Token); danach kürzt Strata lange Antworten auf den Rest.

## Ornith Q6 mit 256K auf beiden Karten; DSH über Ornith (19.10.2026)

Auftrag Sascha: „in der Modellzentrale die Möglichkeit einrichten, Ornith auf 1 Karte zu starten als auch mit Q6 auf
beiden Karten, Kontextfenster bei Q6 auf 256K“ und „DSH über Ornith steuern können, Einstellungen wie für Strata“.

- **Eine Karte** gab es schon: „Ornith 1.5 · PolyStrata“ (Q4, 128K, Bilder, Kartenwahl). Dazu startet PolyStrata jetzt
  wie Strata mit `--fit-max-tokens` (`fit_max_tokens` im Eintrag; derselbe Schalter im Startcode der Art `polystrata`).
- **Neuer Eintrag „Ornith 1.5 · Q6“** (`ornith-q6`, Art `ollama`): Ollama-Fassung `ornith-q6-256k:latest`, angelegt mit
  `ollama create` (über `/api/create`) aus den vorhandenen Q6_K-Gewichten `hf.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF:Q6_K`
  (30,1 GB, gleiche Datei, nichts kopiert) mit `num_ctx 262144` und `num_batch 256` im Modelfile – wie bei
  `ornith-q5-128k`, damit DSH und Hermes über `/v1` (ohne Optionen) nicht mit anderem Kontext neu laden. Bedarf 33.500 MiB
  gesamt, Ollama verteilt auf beide Karten. Für den Webdesign-Test entstand außerdem `ornith-q6-128k:latest` (128K,
  gleiche Gewichte); bleibt vorerst, kann bei Bedarf weg (nur die Fassung, die Gewichte bleiben).
- Tests: Zentrale 128 grün (PolyStrata-Startbefehl mit Schalter).
- **Live geprüft (19.10.2026):** Zentrale neu gestartet; Q6 über die Zentrale geladen: bereit nach 9 s, `/api/ps` zeigt
  Kontext 262.144, 31,2 GiB ganz im Grafikspeicher (18.742 MiB FE inkl. ~1,1 GiB Windows, 15.644 MiB Suprim). Eine
  `/v1`-Anfrage wie von DSH lädt nicht neu (gleiche Kennung, Kontext unverändert, bleibt dauerhaft geladen), 121 Token/s.
  Entladen über die Zentrale: Karten frei. PolyStrata über die Zentrale gestartet: Kommandozeile endet auf
  `--gpu 1 --fit-max-tokens`, Anfrage mit `max_tokens` 200.000 → 200 statt 400; gestoppt.
- **DSH Desktop** (`~\.dsh\settings.yaml`, nicht Teil der Zentrale): neue Anbieter „Ornith – Ollama lokal“
  (`ornith-q6-256k:latest`, Kontext 262.144, Antwortgrenze 49.152 – Ollama kürzt nicht selbst, DSH Desktop fasst bei 80 %
  ≈ 209.700 zusammen) und „Ornith – PolyStrata (eine Karte)“ (Port 8097, 131.072, Antwortgrenze 65.536 dank
  `--fit-max-tokens`). Q4 über Ollama bewusst nicht: Dessen Kontext legt erst die Zentrale beim Laden fest, eine
  DSH-Anfrage würde neu laden. Als Schlüssel nutzen beide den vorhandenen Platzhalter `STRATA_LOCAL_API_KEY`
  (Ollama/PolyStrata prüfen keinen); die Zugangsdatei von DSH blieb unberührt.
- Befund aus dem Webdesign-Test: Ornith arbeitet über DSH als Agent schlecht (viele fehlgeschlagene Werkzeugaufrufe,
  keine fertige Seite) – für Agentenarbeit Flash-Next nehmen (Akte Lokale-Wissensextraktion, 19.10.).

## Strata 0.2.0-beta, dann v0.2.1.3 mit Engine 0.1.45.3; Monitor wieder an der Suprim (20.10.2026)

Auftrag Sascha: Release v0.2.0-beta (19.10.2026) lesen und als Update der vorhandenen Installation
`C:\LLM\runtimes\Strata` einspielen. Dabei fiel auf, dass der Monitor wieder an der **Suprim** hängt
(`display_active` Bus 04); Sascha bestätigte: „das muss geändert werden“.

- **Was 0.2.0 ist:** vor allem eine neue Verpackung – Desktop-App (Installer mit eigener Engine und Modellverwaltung),
  „Terminal“ (`strata launch/monitor/connect/update`) und die Engine als eigenes, signiertes Paket (Ed25519-Feed, Update
  mit Probestart). Für uns relevant ist die Engine 0.1.45.3: **RTX 30 (sm_86) bekommt neun bitgleiche Tempo-Schalter
  standardmäßig** (`STRATA_SM86_PERF=0` schaltet ab; Protokoll: „sm_86 (Ampere): 9 exact speed switches on by default“).
  Server: `--fit-max-tokens` ist jetzt Standard (unser Schalter bleibt gültig), neue Optionen `--parallel`, `--max-queue`
  u. a., keine entfernt; die Engine hängt in einem Windows-Job am Server (stirbt mit ihm). `/health` unverändert.
  „Bilder standardmäßig an“ betrifft nur neue Einrichtungen: die 256K-Einstellung ohne `vision`-Abschnitt bleibt ohne Bilder.
  Kein neues Paket im venv (cmake/ninja nur aus der Laufzeitliste genommen), kein neues Pack, kein Requantisieren.
- **Wichtig für künftige Updates:** Bei unserer Quellcode-Installation holt `UPDATE.bat` (`setup.py --update`) seit 0.2.0
  **keine neue Engine** mehr (`MIN_ENGINE` bleibt 0.1.45, und die Releases haben kein `strata-windows-x64.zip` mehr). Die
  Engine kommt aus dem Release-Paket `strata-engine-<ver>-windows-x86_64-cuda-cuda13.tar.gz`.
- **Ablauf:** `git merge --ff-only v0.2.0-beta` (Rückweg: `477ac13c` = v0.1.45), `setup.py --update` (keine Fragen;
  Pakete, alle 13 `strata-*.json` vorher/nachher gleich). Engine-Paket 580 MB geladen: SHA-256 = GitHub-Angabe =
  `SHA256SUMS.txt` = signierter Feed; Feed- und Manifest-Signatur mit Stratas `strata_control/signing.py` und
  `update_keys.json` geprüft, jede Datei gegen das Manifest. Übernommen nur `strata.exe`, `strata-vision.exe`,
  `strata_kq.dll`, `BUILD.json`; die mitgelieferten cuBLAS-DLLs sind bitgleich mit denen im venv (`lib_dirs`). Alte
  Engine 0.1.45 in `engine\.previous` (`setup.py --rollback-engine`, hin und zurück geprüft), die dort liegende 0.1.44.1
  im Papierkorb. PolyStrata (eigener Server, nutzt das venv nur lesend) ist davon unberührt.
- **Monitor an der Suprim:** wie bis 16.10. `--vram-reserve-mib 700` (FE) und `--vram-reserve-later-mib 1800` (Suprim)
  in allen drei Einstellungen (128K, 256K, Q4; 256K hatte bis 16.10. keine eigene Erst-Reserve, jetzt 700), Bedarf
  in der Zentrale 23.400 + 22.000 MiB. PolyStrata wählt dadurch jetzt die FE. Der neue Server warnt, auf der FE seien
  beim Start nur ~450 MiB frei, und empfiehlt `--vram-reserve-mib 1280`; gemessen kein Auslagern (FE ohne Monitor),
  daher nicht geändert.
- **Gemessen über die Zentrale** (`/api/plan` + `/api/starten`, Kommandozeile endet auf `--fit-max-tokens`, `max_tokens`
  140.000 → 200), gleiche Proben wie 16./18.10., je Lauf frisch gestartet, RAM vor dem Start 50–52 GiB frei; Skript und
  Rohwerte: `Projekte\Lokale-Wissensextraktion\nachweise\2026-10-20-strata-020\`:

| Lauf (Monitor an der Suprim) | Text (Token/s) | Code | 70K-Prompt | Bild | bereit |
|---|---|---|---|---|---|
| 128K, Engine 0.1.45 (Code 0.2.0) | 104–105 | 133–151 | 3.858 | 2,3 s, 3 Pflanzen | 32 s |
| **128K, Engine 0.1.45.3**, zwei Läufe | **109–115** | 131–175 (175 bei kürzerer Antwort) | 3.846–3.877 | 2,0–2,1 s, 3 Pflanzen | 32 s |
| Q4, Engine 0.1.45 | 72–81 | 83–98 | 2.531 | 3,2 s, 3 Pflanzen | 42 s |
| **Q4, Engine 0.1.45.3** | **77–91** | 94–99 | 2.512 | 3,0 s, 3 Pflanzen | 45 s |

  Ergebnis: Schreiben rund 5–12 % schneller, Einlesen gleich; 84 % der Experten auf den Karten, 23.361 + 23.397 MiB.
  Gegenüber 18.10. (Monitor an der FE, 106–116 / 142–158 / 3.863) etwa gleich. Ein erster Lauf mit der alten Engine bei
  nur 44 GiB freiem RAM (geladen 0,6 GiB frei) schrieb 91 / 133 – knapper Arbeitsspeicher kostet spürbar.
  PolyStrata kurz über die Zentrale: auf der FE bereit nach 30 s, 172 Token/s, sauber beendet.
- **Neue Oberflächen:** Stratas Webseite liegt wie bisher unter `http://127.0.0.1:8095/`, solange Strata läuft. Der
  Terminal-Monitor (`strata.py monitor --url http://127.0.0.1:8095`) braucht das Paket `rich` (nicht im venv, nicht
  installiert). Die Desktop-App ist ein eigener Installer neben der Zentrale – nicht installiert.
- Zentrale-Tests: 128 grün (kein Code geändert, nur `config.json`).

**Nachtrag am selben Abend: Code v0.2.1.3, Engine bleibt 0.1.45.3** (Sascha: „Warum nicht die neueste?“ – „go“).
v0.2.1 (Engine 0.1.46) kam am 20.10. um 09:47, v0.2.1.1–0.2.1.3 sind nur Tags (Control/Terminal 0.1.46.1–0.1.46.2, deren
Dateien hängen am Release 0.2.1); die neueste Windows-CUDA-13-Engine ist 0.1.46. Für uns in 0.2.1 nur: mehrere Anfragen
auf zwei NVIDIA-Karten in einer Gruppe (nur mit `--batch`), kleinere Standard-Reserve auf Karten ohne Monitor (wir setzen
eigene Werte, die gelten weiter), eigene Optionen bleiben bei App/Setup erhalten (`user_args`, nur bei Einrichtungsläufen).
- `git merge --ff-only v0.2.1.3` (`cbfd5b92`), `setup.py --update`: Einstellungen und venv gleich, Engine unverändert.
  Engine 0.1.46 geladen und geprüft wie oben (SHA-256 = GitHub = `SHA256SUMS.txt` = Feed Nr. 105; Feed- und
  Manifest-Signatur gültig; cuBLAS bitgleich mit dem venv), eingesetzt, 0.1.45 in den Papierkorb.
- Gemessen wie oben (Monitor an der Suprim, RAM vor dem Start 50–51 GiB frei):

| Lauf | Text (Token/s) | Code | 70K-Prompt | Bild |
|---|---|---|---|---|
| 128K, Engine 0.1.46, zwei Läufe | 106–116 | 134–160 (177 kurz) | 3.745–3.752 | 1,9–2,0 s, 3 Pflanzen |
| **128K, Engine 0.1.45.3, Code 0.2.1.3** | **115–117** | **159–179** | **3.895** | 1,6 s, 3 Pflanzen |
| Q4, Engine 0.1.46 | 82–85 | 89–112 | 2.570 | 3,3 s, 3 Pflanzen |
| **Q4, Engine 0.1.45.3, Code 0.2.1.3** | **86–93** | **100–117** | **2.673** | 3,0 s, 3 Pflanzen |

  Die 0.1.46 liest in allen Läufen 3–4 % langsamer ein und schreibt nicht schneller. **Entschieden: neuester Code
  v0.2.1.3 mit Engine 0.1.45.3** (aktiv); 0.1.46 liegt in `engine\.previous` – `setup.py --rollback-engine` schaltet um.
  PolyStrata danach kurz: FE, 172 Token/s, sauber beendet. Bei der nächsten Engine (> 0.1.46) wieder beide vergleichen.

## RTX 3080 über USB4 als dritte Karte für Strata – getestet, nicht lohnend (22.10.2026)

Anlass: Sascha wollte die RTX 3080 (20 GB) für größere Modelle nutzen und hat sie über ein Thunderbolt-Gehäuse (AG02)
angeschlossen; Go für den Strata-Test („Go für den 1. Strata Test würde ich sagen“). Die Karte ist **Index 2, Bus 07**,
Verbindung x4; Stratas eigene Messung: **3,1 GB/s** zur 3080 statt 12,9 GB/s zu den 3090 (USB4 1.0 ≈ PCIe 3.0 x4). Nach dem
Neustart von Windows war die Zentrale aus (kein Autostart) und wurde mit `start.py --ohne-fenster` gestartet; sie erkennt die
dritte Karte richtig als „RTX 3080“ (20.480 MiB).

Test ohne Änderung an der Zentrale: eigene Einstellungen `strata-iq3_s-3gpu-128k-test.json` und
`strata-unsloth-ud-iq4_xs-3gpu-128k-test.json` (Port 8099), Skript `Projekte\Lokale-Wissensextraktion\nachweise\
2026-10-21-strata-rtx3080\strata_test.py` (Anmeldung über `/api/platz`, gleiche Proben wie am 20.10., nur eigene Prozesse
beendet). `strata-iq3_s-2gpu-128k.json` hat dafür die Reserven 700 / 1.800 bekommen (Monitor an der Suprim). Engine 0.1.45.3.

| Lauf (RAM vor dem Start 49–55 GiB frei) | Text (Token/s) | Code | 70K-Prompt | RAM frei geladen |
|---|---|---|---|---|
| IQ3_S, zwei 3090 | 113–114 | 149–175 | 3.158 | 0,5 GiB |
| IQ3_S, drei Karten, Reihenfolge von Strata (3080 zuerst) | 26–39 | 37–43 | 3.380 | 0,9 GiB |
| IQ3_S, drei Karten, FE → 3080 → Suprim (`"gpu_order": "as_given"`) | 37–68 | 33–44 | 3.647 | 0,7 GiB |
| Q4, zwei 3090 (20.10.) | 86–93 | 100–117 | 2.673 | 10–12 GiB |
| Q4, drei Karten, FE → 3080 → Suprim | 44–60 | 42–44 | 3.036 | 21,5 GiB |

- **Schreiben halbiert bis gedrittelt**, auch wenn Strata nur 5 Schichten auf die 3080 legt und deren Experten ganz in ihren
  Speicher passen: Jeder Schreibschritt muss über die langsame Leitung. Einlesen 10–15 % schneller.
- **RAM:** IQ3_S braucht mit drei Karten gleich viel (Strata hält alle Experten im RAM, 40.290 MiB gesperrt; die Karten sind
  nur Zwischenspeicher). Nur Q4 (RAM-Rahmen) gewinnt ~10 GiB freien RAM.
- Strata ordnet Karten von sich aus nach Rechenleistung, die langsamste zuerst – dann wird die 3080 die erste Stufe; mit
  `"gpu_order": "as_given"` lässt sich das festlegen, hilft aber nicht genug.
- Bilder lesen alle Läufe richtig (3 Pflanzen). **Entscheidung offen bei Sascha**; Empfehlung: Strata bleibt auf den zwei 3090.
  Die 3080 käme höchstens als Nebenkarte für Whisper oder Bilder in Frage (eigener Umbau, ungetestet).
- **Achtung, solange die 3080 dranhängt:** Zentrale und Studio kennen keine Regel „langsame Karte zuletzt“ – die Kartenwahl
  („engste passende Karte“) kann LightOnOCR, NInfer oder Bilder auf die 3080 legen, und Ollama verteilt Modelle selbst auch
  auf sie. Strata und PolyStrata nutzen sie nicht (feste Kartenliste bzw. `--gpu`). → Erledigt mit dem nächsten Abschnitt.

## RTX 3080 als Nebenkarte für Whisper und LightOnOCR (22.10.2026)

Auftrag Sascha: Die 3080 (USB4, AG02) dient als Nebenkarte für Arbeiten, die ganz auf sie passen; Ornith und die großen
Modelle bleiben auf den 3090. Bau: DeepSeek V4.1 Flash (DSH, 4 min, 0,06 USD), Abnahme und Nacharbeit Claude.

- **Zentrale:** `karten."2"` = „RTX 3080“, Bus 7, `nebenkarte: true` (gilt nur bei passendem Steckplatz und Modell,
  `gpu.nebenkarten`); die Erfassung markiert sie, `/api/platz` meldet `nebenkarte` je Karte. Kartenwahl: Unter den Karten,
  die ohne Freigabe passen, hat die Nebenkarte Vorrang; passt nichts, gilt die bisherige Logik. Nur Einträge, die „RTX 3080“
  in `karten` nennen, kommen dorthin: **LightOnOCR** (`["RTX 3080", "RTX 3090"]`). NInfer, PolyStrata, Fibo und Bild & Video
  bleiben bei „RTX 3090“, Strata bei den festen Karten 0/1.
- **Ollama:** `gesamt_karten: ["RTX 3090"]` bei Ornith Q4/Q5/Q6 – Planung und Warten zählen nur den Platz der 3090.
  Gemessen vorher: Ollama (`OLLAMA_SCHED_SPREAD=1`) legte Ornith Q4 32K auf alle drei Karten (6,9 / 9,8 / 6,7 GiB), **37 Token/s**.
  Saschas Ja („ja dann auf 2 karten beschränken“): Benutzervariable `CUDA_VISIBLE_DEVICES` =
  `GPU-70c82ca0-8776-0b32-5800-59c65fde88d3,GPU-dee760fc-3741-1029-39ad-e562aada83f5` (FE, Suprim; UUIDs aus `nvidia-smi -L`)
  und Ollama über die App neu gestartet. Danach sah Ollama die 3080 noch über **Vulkan** (in Ollama 0.40.8 ab Werk an) und lud
  Ornith ganz dorthin (18,7 GiB) – deshalb zusätzlich Benutzervariable `OLLAMA_VULKAN=0`, erneut neu gestartet. Ergebnis:
  Ollama meldet nur die zwei 3090 (CUDA), Ornith Q4 32K 11,9 + 11,6 GiB, **154–156 Token/s**, 3080 0 MiB.
  **Rückweg:** beide Benutzervariablen löschen (Systemsteuerung → Umgebungsvariablen oder
  `[Environment]::SetEnvironmentVariable('CUDA_VISIBLE_DEVICES',$null,'User')`, ebenso `OLLAMA_VULKAN`), Ollama über die App
  beenden und neu starten. Nach einem Kartentausch die UUIDs neu eintragen.
- **Wirkung der Variable auf alles andere:** Programme, die keine Karte vorgeben, sehen nur die 3090. Die Zentrale setzt für
  NInfer, LightOnOCR (llama.cpp) und Fibo `CUDA_VISIBLE_DEVICES=<karte>` mit `CUDA_DEVICE_ORDER=PCI_BUS_ID` selbst (überschreibt
  die Variable); ComfyUI setzt sie über `--cuda-device` selbst; Strata/PolyStrata sehen die zwei 3090 in derselben Reihenfolge
  (FE = 0, Suprim = 1). Die Werkstatt gibt watch jetzt `CUDA_VISIBLE_DEVICES=0,…,höchste gewählte Karte` mit, damit `--gpu 2` stimmt.
  Andere Agenten, die watch direkt aufrufen, sehen nur die 3090 (`--gpu 0/1`).
- **Whisper (Werkstatt):** `platz.verteilen` nimmt die Nebenkarte, wenn sie alle Worker trägt (zwei Worker = 5,6 GiB),
  sonst wie bisher nach freiem Speicher. `watch.py` unverändert.
- **Studio:** ComfyUI 1 sieht nur `comfy_karten` (`[0, 1]`, auch für `--cuda-device`); `Instanz.sichtbar` begrenzt die
  Kartenwahl darauf. Vorher hätte das Studio bei leerer 3080 ein Bild als „engste Karte“ auf `gpu:2` gelegt, das ComfyUI 1 gar
  nicht kennt (mit dem echten `/api/platz`-Stand nachgestellt). Dritter ComfyUI-Prozess: nächster Abschnitt.
- **Tests:** Zentrale 161, Werkstatt 220, alle grün (neu: drei Karten, Nebenkarte, Ollama nur 3090, `/api/platz`, Whisper-Vorrang,
  watch-Umgebung, Studio nur sichtbare Karten).

**Am echten System (22.10.2026, Zentrale und Werkstatt mit gesetzter Benutzervariable neu gestartet):**
- Zentrale zeigt drei Karten („RTX 3080 · 20 GiB · Steckplatz 7“); Plan LightOnOCR → Karte 2 „RTX 3080“.
- LightOnOCR über `ocr.py lesen` (Skill texterkennung): llama-server auf Bus 07; `ruecken-s05.png` in 4,3 s (13.10. auf der 3090
  3,8 s), **byte-gleich** mit dem Ergebnis vom 13.10.; Sehnen-`druck-lernen.pdf` Seiten 2–4 und 8 in 29 s (11.10. mit der 3080
  im PCIe-Steckplatz 28 s). Danach wieder beendet.
- Whisper über die Werkstatt (Studio-Testclip, 5 s Ton): „RTX 3080, ein Worker“, `run.json` gpu 2, 4 s.
- Whisper-Vergleich direkt (watch, angemeldet über `/api/platz`), 984 s Ton, zwei Worker: **3080 78–79 s, 3090 FE 53 s**;
  3080 zweimal byte-gleich, gegenüber der 3090 wenige Wortunterschiede (z. B. „19%“ statt „19 Prozent“).
- Testordner: `Arbeitsmaterial\watch\Video-2-EineKarte_00003_ [datei-b662d1204b51]`, `Arbeitsmaterial\Texterkennung\ruecken-s05 (2)`
  und `…\druck-lernen` (können in den Papierkorb, wenn Sascha will).

## Stufe 8b – dritter ComfyUI-Prozess auf der RTX 3080 (22.10.2026)

Auftrag Sascha („ja auf jeden fall“, nach der Frage, was ein dritter Prozess bringt): erst messen, dann bauen.

**Messung vorab** (eigener ComfyUI-Testprozess auf Port 8190 mit `--cuda-device 2` bzw. `0`, Platz angemeldet, Ablauf
`bild_graph` mit den Einstellungen von `Nachbau Osteokinetics\Bild_00006_` – Turbo, INT8, schnell, 1584×1056):

| | RTX 3080 (USB4) | RTX 3090 FE |
|---|---|---|
| erstes Bild (mit Laden) | 13,6 s | 8,9 s |
| weitere Bilder | 7,6–7,7 s | 6,6–6,7 s |
| Spitze Grafikspeicher | 17,4 GiB | 17,3 GiB |
| 2048×1152 (2,4 MP) | 11,7 s, 17,9 GiB | – |

Neben laufendem Strata (beide 3090 voll, 2,4 GiB RAM frei): 3080 gleich schnell (7,8 s), RAM blieb stabil; Strata dabei
118 und 100 statt 131 und 87 Token/s (je eine Probe, Einlesen eingerechnet – kein messbarer Verlust). Bildqualität angesehen: sauber.

**Bau** (DeepSeek V4.1 Flash, 9 min, 0,11 USD; Abnahme und Nacharbeit Claude):
- `comfy_weitere` im Eintrag `bild-video` ersetzt `comfy_port_2`/`comfy_karte_2`/`comfy_name_2`: Prozess 2 (8189, Suprim) wie bisher,
  **Prozess 3 „ComfyUI 3 (RTX 3080)“** (8190, `--cuda-device 2`, `temp-3`/`user-3`, Log `comfyui-3`, Schlüssel `bild-video-3`,
  Dateien `-3`, `videos: false`). Zentrale erfasst, startet, beendet und entlädt alle Prozesse aus der Liste; Zustand „Drei
  Prozesse bereit …“. Werkstatt-Status liefert `weitere` (alte Felder `comfy2…` bleiben).
- Studio: `Instanz.kann` lehnt für Prozess 3 Videos ab und alles, dessen Ein-Karten-Bedarf nicht in die Karte passt
  (`kapazitaet` = Gesamt − Reserve laut `/api/platz`, 19.712 MiB): Bild 18.432 ja, groß 22.016 und „Ausformulieren“ 20.480 nein,
  Hilfsabläufe (`fest` 4–14 GiB) ja. `_wer_zuerst` fragt Nebenkarten zuerst – ein Bild, das jetzt auf die 3080 passt, rechnet
  Prozess 3; rechnet er schon, der nächste freie.
- **Nacharbeit nach dem Echttest:** Mit belegten 3090 nahm Prozess 3 das erste Bild, die beiden anderen griffen sich Prozess 1
  und 2 und warteten dort 10 min auf Platz („wer zuerst kommt“). Neu `_darf_nehmen`: Passt ein Auftrag gerade nirgends, bleibt er
  in der Schlange, solange ein anderer geeigneter Prozess nur rechnet; rechnet keiner, gilt wie bisher „wer zuerst kommt“
  (mit Begründung im Auftrag).
- Tests: Zentrale 168, Werkstatt 225, grün.

**Echttest (22.10.2026):** Zentrale startet drei Prozesse („Drei Prozesse bereit“), ComfyUI 3 meldet nur die RTX 3080.
Vier Bilder über den Skill (`studio.py bild … --anzahl 4`): erstes an Prozess 3 (3080), die nächsten parallel an Prozess 1 (FE) und
2 (Suprim) – drei Bilder gleichzeitig. Beide 3090 über `/api/platz` belegt (ComfyUI 1/2 entladen, 21,5 + 20,5 GiB angemeldet),
drei Bilder bestellt: alle drei nacheinander auf der 3080, je 7,5–7,7 s, keiner blieb hängen. „GPU freigeben“ bietet „Modelle aus
ComfyUI 3 (RTX 3080) entladen“ an; die Belegungsleiste zeigt „ComfyUI 3 (RTX 3080) 15,9 GiB“.

**Grenze Arbeitsspeicher:** Drei leere ComfyUI-Prozesse halten zusammen ~6 GiB (≈ 2 GiB je Prozess; gemessen 35,8 → 42,1 GiB
verfügbar nach „Beenden“). Strata prüft beim Start 42 GiB verfügbar; an diesem Tag reichte es auch ohne ComfyUI knapp nicht
(41,8 GiB – ein fremder Dienst `praxis_kb`, Port 3897, hielt 8,5 GiB). Reihenfolge deshalb: erst Strata, dann Bild & Video (so
gemessen: Bilder auf der 3080 neben Strata ohne Auslagern). Den Strata-Start mit laufenden drei Prozessen nicht mehr
nachgeprüft.
Testbilder: `Studio\Werkstatt-Abnahme\Test3080-k*` (ohne Begleitdatei, aus dem Messskript), `Bild-3_0000*`, `Bild_0013*`,
`Bild-2_0000*` (können in den Papierkorb, wenn Sascha will).

## Werkstatt: Zusammenfassungen mit lokalen Modellen (23.10.2026, Zweig abgenommen, noch nicht in main)

Anlass: Modellvergleich Flint / Qwen3.8 27B / Flash-Next an einem Video-Transkript (Projekt Lokale-Wissensextraktion,
README 23.10.2026). Konzept von Claude, gegengelesen von Fable 5.1 (xhigh), Auftrag Sascha „Schritte 1 bis 4, Bau durch
DeepSeek, Abnahme durch dich“.
- **Bau:** DeepSeek V4.1 Flash über DSH (59 Aufrufe, 0,09 USD, 0 Werkzeugfehler), Zweig `werkstatt/zusammenfassung-20261023`
  im Worktree `C:\Worktrees\ki-zentrale-werkstatt-zf`, Basis `5ea8f2b`, Commits `a41c6d9` (Antwortgrenze 32.768, offener
  Denkteil/abgeschnittene leere Antwort als Fehler statt Ablage, Kontextreserve min(32.768, Kontext/4)), `0d683df` (Strata
  und PolyStrata als lokale Auswerter, gesendet wird die laut `/v1/models` geladene Kennung, `modell_tatsaechlich` im
  Dateikopf; Messlauf bleibt bei Ollama/NInfer), `061916e` (Platzhalter `[Zielumfang]` = min(2.500, 200 + Wörter/4) samt
  Stichpunktzahl; Anweisung „Gegliederte Zusammenfassung“ in `STANDARD`), `ea16bb3` (Nachprüfung `werkstatt\pruefung.py`:
  Zeitmarken ±5 s gegen das Transkript, 5-Minuten-Abdeckung ab 60 Wörtern, CJK-Zeichen; Block unter dem Ergebnis, Feld
  `pruefung`), `8cafe28` (Baustand), Abnahme-Korrektur `40f44a6` (leerer Text ohne Abschneiden: „keinen Text geliefert“).
  Tests im Zweig: Werkstatt 262 OK (vorher 225); Zentrale 166/168 (die zwei Steckplatz-Tests, im Hauptcheckout korrigiert).
- **Echttest** (Werkstatt aus dem Zweig, eigener Datenordner; Flash Q4): englischer Podcast 27 min (5.353 Wörter) →
  Vorgabe 1.500 Wörter, Ergebnis 1.147 Wörter, 52 Stichpunkte, 530 s, 52 Zeitmarken echt, gemeldete Lücke Minute 25–30 =
  Werbeteil (richtig weggelassen); deutsches Gartenvideo 18 min (2.759 Wörter) → 850 / 699 Wörter, 34 Stichpunkte, 272 s,
  „in Ordnung“. Kopf zeigt `modell_tatsaechlich: qwen3.8-flash-next-unsloth-ud-iq4_xs`. **Offen:** beim englischen
  Podcast viel Denglisch (Fachjargon bleibt englisch) und Überschriften in Anführungszeichen → Sprachregel verschärfen,
  danach erneut testen, dann Zweig in main zusammenführen und Haupt-Werkstatt neu starten.
- Die Anweisung „Gegliederte Zusammenfassung“ steht schon in der Promptsammlung (über `/api/anweisung`), die Einleitung
  nennt `[Zielumfang]`. Die Haupt-Werkstatt (alter Code) läuft wieder und kennt den Platzhalter noch nicht.

## Weitere Änderungen am 23.10.2026 (nicht committet, außer wo genannt)
- **Chat-Reiter:** zweiter Flash-Eintrag „Qwen3.8 Flash-Next Q4 · Strata“ (Kennung `qwen3.8-flash-next-unsloth-ud-iq4_xs`),
  der alte heißt „… IQ3_XXS · Strata“ (`Strata-App\daten\data\model-providers.json`; Strata antwortet immer mit der
  gestarteten Fassung). Kopierknöpfe: `allow="clipboard-read; clipboard-write"` an den Rahmen von Chat und Monitor
  (`zentrale\web\index.html`), live noch nicht bestätigt.
- **Zentrale-Tests:** `test_karten.py` auf Steckplatz 135 der 3080 nachgezogen (nach dem Umstecken übersehen; seit
  `5ea8f2b` rot gewesen), Zentrale 168 OK.
- **Open WebUI 0.12.3** (Auftrag Sascha) in eigener Umgebung `C:\LLM\runtimes\open-webui` (uv, Python 3.12), Start/Stopp
  `starten.py [--stopp]`, nur 127.0.0.1:8792, ohne Anmeldung, OFFLINE_MODE, ohne Telemetrie/Update-Prüfung/Websuche,
  Verbindungen Strata 8095, PolyStrata 8097, NInfer 8080, Testplatz 8101; **Ollama bewusst aus** (würde Ornith ohne
  `num_batch 256` laden). Nicht in der Zentrale. Angeboten, nicht umgesetzt: Code-Ausführung/Tools ganz abschalten.
- **Flash-Standard:** Zentrale-Standard bleibt IQ3_XXS; Sascha nutzt für Recherche und Zusammenfassungen Q4 (Variante
  `q4`, `recherche-lokal` fest Q4). Ob Q4 Standard wird, ist offen.
- **RTX 3090 FE zu heiß:** allein unter Last 88–89 °C bei 336 W, Takt gedrosselt auf ~1.500 MHz; auch bei 200 W 89 °C mit
  100 % Lüfter. Über beide Karten verteilt (Strata) 77–78 °C. Befund: Wärmeleitpaste (ggf. Pads) erneuern – Saschas Umbau.
- PandaCode (Desktop-Hülle um Claude Code/Codex, kennt OpenCode/GLM/MiMo) gefunden; lokale Modelle nur indirekt (OpenCode
  nicht installiert, Claude Code gegen Strata ungeprüft). Nichts geändert.

## NInfer (Qwen3.8 27B): Antwortgrenze 32.768 statt 8.192 Token (23.10.2026)

Saschas Chat-Test (Strata-Oberfläche, Reiter „Chat“) mit einem Transkript (6.407 Token Prompt): Qwen brach zweimal nach genau 8.192 Token ab (`finish=output_limit`), alles Denkteil, die Oberfläche meldete „The model returned no text“. Die Oberfläche schickt keine Längenvorgabe mit, deshalb greift NInfers `--default-max-tokens`. Im Eintrag `ninfer` jetzt `32768` (Zentrale und NInfer neu gestartet, Kommandozeile geprüft); in der Chat-Verbindung `model-providers.json` (Strata-App) `maxOutput` ebenfalls 32.768. Clients mit eigener Vorgabe (DSH, Hermes) betrifft das nicht.

## RTX 3080 am M.2-Steckplatz statt USB4; Bilder und Strata neu gemessen (23.10.2026)

Sascha hat die 3080 vom eGPU-Dock (USB4) an einen M.2-Steckplatz umgesteckt. Geprüft: Windows und Treiber sehen sie als
Karte 2 (gleiche UUID, Bus 0x87 statt 07, PCIe 4.0 ×4); die Reihenfolge nach Busnummer bleibt FE 0, Suprim 1, 3080 2.
`karten."2".bus` in `zentrale\config.json` musste von 7 auf 135 (= 0x87): Name und `nebenkarte` gelten nur bei passendem
Steckplatz – sonst meldete `/api/platz` die 3080 nicht mehr als Nebenkarte (beim ersten Start nach dem Umstecken gesehen). Kopiergeschwindigkeit (PyTorch, 1 GiB gepinnt, je
5 Läufe): **3080 6,6 GB/s** hin und zurück (USB4 vorher 3,1), die 3090 je 12,9–13,2 GB/s (PCIe 4.0 ×8). Die Messungen
„lohnt nicht für Strata/verteilte Modelle“ vom 22.10. galten für USB4.

**Bilder auf der 3080 am M.2** (Studio, ComfyUI 3 frisch gestartet, je ein Auftrag allein): erstes Bild 1584×1056 Turbo mit
Laden **11,1 s** (USB4 13,6, FE 8,9), Folgebild **7,4 s** (USB4 7,6, FE 6,6), Bearbeiten 2752×1536, 40 Schritte, Details
**129,9 s** (USB4 133,2, FE 113,9, Suprim 109,6). Nur wenig Gewinn: Den Abstand zur 3090 macht die Rechenleistung der 3080,
nicht die Leitung. Testbilder `Werkstatt-Abnahme\Bild-3_00007_`, `Bild-3_00008_`, `Bearbeitet-3_00002_`.

**Strata auf drei Karten am M.2** (Auftrag Sascha „dann Strata auf drei Karten“; gleiches Skript und gleiche Proben wie am
22.10., `nachweise\2026-10-21-strata-rtx3080`, Läufe `*-m2` in `ergebnisse.jsonl`; Bild & Video vorher beendet, für den Test
`CUDA_VISIBLE_DEVICES=0,1,2`, weil die Benutzervariable die 3080 sonst ausblendet). Strata misst selbst 6,7 GB/s zur 3080.
Schreiben laut Server in Token/s:

| Lauf | Text | Code | 70K-Prompt | RAM frei geladen |
|---|---|---|---|---|
| IQ3_S, zwei 3090 | 102–108 | 136–158 | 3.067 | 0,3 GiB |
| IQ3_S, FE → 3080 → Suprim (M.2) | 37–39 | 60–63 | 3.547 | 1,2 GiB |
| – dasselbe über USB4 (22.10.) | 37–68 | 33–44 | 3.647 | 0,7 GiB |
| Q4, zwei 3090 | 86–97 | 108–119 | 2.578 | 15,4 GiB |
| Q4, FE → 3080 → Suprim (M.2) | 48–62 | 46–49 | 3.289 | 21,6 GiB |
| – dasselbe über USB4 (22.10.) | 44–60 | 42–44 | 3.036 | 21,5 GiB |

Ergebnis: Die doppelte Übertragungsrate ändert am Schreiben fast nichts – mit der 3080 bleibt es bei der Hälfte bis einem
Drittel. Pro Token wandern nur wenige Daten zwischen den Karten; es bremsen die zusätzliche Stufe in der Kette und die
langsamere 3080. Einlesen langer Prompts 16–28 % schneller, Bilder lesen alle Läufe richtig (3 Pflanzen). **Strata bleibt auf
den zwei 3090.** Ornith 122B über drei Karten (gleiche Kette, 22.10. Schreiben langsamer) daraufhin nicht neu gemessen.

## Werkstatt: Formular unter der Taskleiste, Kartenband mit drei Karten, große Bilder auf jeder Karte (23.10.2026)

Saschas Meldung: „Erstellen“ liegt oft unter der Windows-Taskleiste, der Scrollbalken klappt nicht immer; ein zweites
bearbeitetes Bild wartet auf die FE, statt die nächste freie Karte zu nehmen.

- **Formular:** Im breiten Fenster steht das Studio-Formular ab `--oben` (210 px), durfte aber `100vh − 134 px` hoch sein –
  es ragte 76 px unter den Fensterrand, samt Ende des Scrollbalkens und „Erstellen“. Jetzt `100vh − --oben − 16 px` (ebenso die
  Transkriptliste der Zusammenfassung, dort 70 px), und „Erstellen“ bleibt unten im Formular stehen (`sticky`), auch wenn
  darüber gescrollt wird. Geprüft bei 1600×860 und 1200×760: Formular endet 16 px über dem Rand.
- **Kartenband:** Seit der RTX 3080 rutschte ihre Kachel in eine zweite Zeile und verdeckte den Kopf des Inhalts. Jetzt eine
  Spalte je Karte (`--karten`), Text „Alle Karten sind frei“ / „n Karten rechnen parallel“.
- **Große Bilder:** Im Protokoll vom 23.10.2026 12:32 lief Bearbeiten 2752×1536 auf der FE, das zweite wartete 87 s, obwohl
  die Suprim frei war. Ursache: Bilder über 2 MP planten auf einer Karte 22.016 MiB (Messung 24.09.2026, BF16); die Suprim hat mit
  Monitor ~21,6 GiB frei (Windows & Programme ~2,4 GiB), die 3080 fasst 19,7 GiB – also passte das Bild nirgends sonst, und
  `_darf_nehmen` ließ es in der Schlange auf Prozess 1 warten (richtig nach der Regel). **Messung** mit `eine` 19.456 MiB: drei
  INT8-Bearbeitungen 2752×1536, 40 Schritte, Details, gleichzeitig (`--anzahl 3`) – Prozess 3 (3080) 133,2 s, Prozess 1 (FE)
  113,9 s, Prozess 2 (Suprim, Monitor) 109,6 s; Spitzen 18,6 GiB (3080), 23,1 GiB belegt auf der Suprim samt Windows; Bilder
  angesehen, sauber (keine Kachelnähte). **Übernommen:** `bedarf_gross_mib.eine` 19.456 (geteilt bleibt 18 + 6 GiB). Große Bilder
  gehen damit wie kleine zuerst an die 3080 (gut 15 % langsamer als eine 3090, aber parallel statt nacheinander).
  Testbilder: `Studio\Werkstatt-Abnahme\Bearbeitet_00006_`, `Bearbeitet-2_00001_`, `Bearbeitet-3_00001_`.
- Nebenbefund: ComfyUI 3 beendete sich am 23.10.2026 12:30 beim Start („No CUDA GPUs are available“) – die 3080 war da noch
  nicht bereit; später lief er. Bei fehlender 3080 rechnen die 3090 wie vorher.
- Tests: Zentrale 168, Werkstatt 225, grün (Werkstatt neu gestartet).

## Regel „nur Standardbibliothek, keine Pakete/Downloads“ gestrichen (21.10.2026)

Sascha: „Das kam aus einem Video, nicht von mir“ – die feste Grenze „Python nur mit Standardbibliothek. Keine neuen
Pakete, Umgebungen, Downloads oder Modelle“ ist aus AGENTS.md entfernt. Bestehender Code bleibt, wie er ist; neue
Pakete, Umgebungen, Downloads oder Modelle sind möglich, wenn Sascha sie beauftragt (globale Regel: nichts ungefragt).
Ältere Einträge hier und in den SPEC-Dateien, die „nur Standardbibliothek“ nennen, beschreiben den damaligen Stand.

## Reiter „Chat“ mit der Strata-Oberfläche (21.10.2026)

Auftrag Sascha: „Prüf zuerst die Strata-App aus apps\host: was sie beim Start tut, Updater/Tunnel abschalten, dann als
Reiter in die Zentrale einbetten“, danach „Node 24 portabel nach C:\LLM\runtimes, npm-Pakete holen, UI bauen“.

- **Geprüft (Strata v0.2.1.3, `apps\host\server\index.mjs`):** Beim Start lauscht die App nur auf `STRATA_BIND`
  (127.0.0.1) und `STRATA_PORT`. Cloudflare-Tunnel und Freigabe nach außen starten nur über `/api/serving/tunnel` bzw.
  `/api/serving/share` (Klick). Die Update-Prüfung liest nur die Release-Liste von GitHub, wenn man sie in den
  Einstellungen anstößt. Downloads/Installationen sperrt `STRATA_NO_ACQUIRE=1`; `STRATA_NO_BUNDLED_ENGINE=1` verhindert
  das Auspacken einer mitgelieferten Engine (im Quellordner gibt es ohnehin keine). `/api/*` weist fremde Herkunft
  (Origin nicht localhost) mit 403 ab; `/v1/*` ist offen (CORS `*`), wie Stratas eigene Schnittstelle. Ohne
  `STRATA_REAL_ENGINE=1` liefe die Modellbibliothek als Vorführung (vorgetäuschte Antworten), deshalb gesetzt.
- **Eingerichtet:** Node v24.22.0 portabel (`C:\LLM\runtimes\node-v24.22.0-win-x64`, SHA-256 aus `SHASUMS256.txt`
  geprüft; Node 22 auf dem PC reicht nicht, die App will ≥ 24.12). In `apps\host`: `npm ci --ignore-scripts`
  (80 Pakete), `npm run build` → `dist`. Daten `C:\LLM\runtimes\Strata-App\daten`, Modellordner (leer)
  `…\modelle`, Arbeitsordner `C:\Workstation\Arbeitsmaterial\Strata-Chat`.
- **Zentrale:** `zentrale\chat_app.py` (Status, Starten losgelöst, Beenden nur bei passendem Port, `node.exe` und Skript),
  Eintrag `chat_app` in `config.json`, `GET /api/chat-app`, `POST /api/chat-app/starten|beenden`, Reiter „Modelle | Chat“
  im Kopf, eingebettet per iframe (die App setzt kein `X-Frame-Options`). Tests `test_chat_app.py`; Zentrale 132 OK.
- **Verbindungen in der App** (über `/api/model-providers`): Flash-Next (8095), Ornith Q4 PolyStrata (8097),
  Qwen3.8-27B NInfer (8080), Ornith Q6 Ollama (11434), Test Ornith 122B llama.cpp (8098).
- **Am echten System geprüft:** Start über den Reiter, App eingebettet und bedienbar, Verbindungen gespeichert.
  Noch offen: ein Chat mit geladenem Modell durch die App.
- **Grenze:** Ein Ollama-Modell, das nicht geladen ist, lädt Ollama auf Anfrage der App selbst (an der Zentrale
  vorbei) – in README.md als Hinweis.

## Reiter „Monitor“ mit Stratas Monitor-Seite (21.10.2026)

Sascha: Gemeint war eigentlich Stratas Anzeige mit Token/s, Vorgängen und Temperaturen – „Bau einen Reiter Monitor,
der Stratas eigene Monitor-Seite zeigt (Strata 8095 oder PolyStrata 8097, je nachdem was läuft)“. Nur Oberfläche
(`web\index.html`, `app.js`, `style.css`): Der Reiter nimmt die laufenden Einträge der Arten `strata`/`polystrata` aus
dem Status und bettet `http://127.0.0.1:<port>/#monitor` ein (Strata setzt keine Rahmen-Sperre); laufen beide, Auswahl
per Knopf; beim Verlassen wird die Seite entladen (sie fragt sonst `/metrics` weiter ab). Den API-Monitor mit
gespeicherten Prompts (`--api-monitor`) nicht eingeschaltet. Geprüft am echten System: ohne Strata Hinweistext; mit
Flash-Next (Zentrale gestartet) Anzeige live – Testanfrage 114,8 Token/s, 56 °C, 527 W.

## Ornith 1.5 122B getestet (21.10.2026, nicht in der Zentrale)

Auftrag Sascha nach dem Video von Fahd Mirza: „lad mal runter wir testen“. AtomicChat `AD-Q5_K-IQ4_XS` (70,8 GiB,
KL 0,023, Top-1 94 %), SHA-256 = Hugging Face, in `C:\LLM\models\Ornith-1.5-122B\` (zwei Teile und zusammengefügt eine
Datei für PolyStrata, `llama-gguf-split --merge`). Bauart Qwen3.5-MoE: 48 Schichten, 256 Experten, 8 je Token
(~10 Mrd. aktiv). Gleiche drei Messungen (Text 570, Code ~1.000 Antworttoken, PLAN.md als langer Text 39.198 Token):

| Weg | Text | Code | lang: lesen / schreiben | im VRAM |
|---|---:|---:|---:|---|
| llama.cpp b10754, `--fit`, MTP | 9,7 | 19,1 | 125 / 20,3 Token/s | 43 GiB, ~28 GiB Experten rechnet die CPU |
| PolyStrata 0.1.45-poly.1, Expert-Cache | 13,2 | 27,8 | **808** / 16,7 Token/s | 6.147 von 12.544 Experten (31,6 GiB) |

- PolyStrata liest 6,5-mal schneller ein, schreibt aber kaum schneller: Die Hälfte der Experten bleibt auf der CPU.
  Nach dem Laden waren nur noch 0,3 GiB RAM frei. Zum Vergleich Flash-Next über Strata: 115–117 / 159–179 / 3.895.
- Lehre: Der Q5-Fassung fehlt VRAM, nicht RAM. Schneller würde eine kleinere Fassung, die fast ganz in 2 × 24 GiB
  passt (etwa `AD-IQ3_XXS-IQ2_S`, 44 GiB, Top-1 86 %) – dann aber ungenauer. Agententest über DSH ausgelassen (zu
  langsam). Einstellungen: `C:\LLM\runtimes\PolyStrata\strata-ornith-122b-2gpu.json`, Tokenizer `packs\ornith-122b`;
  Skripte und `ergebnisse.jsonl` in `Projekte\Lokale-Wissensextraktion\nachweise\2026-10-18-strata-webdesign\`
  (`ornith122_test.py`, `ornith122_poly.py`).
- **22.10.2026, dazu die RTX 3080 20 GiB am AG02 über USB4** (Auftrag Sascha „miss Ornith 122B Q5 mit llama.cpp auf allen
  drei Karten“; `ornith122_test.py --ncmoe 0 --drei tempo`, Port 8100, `--fit` mit Rand 1024/1800/1024 MiB): belegt
  22,6 + 21,6 + 17,4 GiB, nur noch ~10 GiB Experten auf der CPU (vorher ~28). Ergebnis: Text 9,0, Code 12,9, lang
  **190** / 20,1 Token/s – Einlesen 50 % schneller, **Schreiben nicht** (Code sogar langsamer, 19,1 → 12,9). Jedes
  Token läuft nacheinander durch alle drei Karten und zweimal über die USB4-Leitung; die bremst stärker, als die
  eingesparten CPU-Experten bringen. Wie bei Strata (Abschnitt vom 22.10.): die 3080 über USB4 lohnt sich nicht für ein
  Modell, das über mehrere Karten verteilt wird. Nach dem Laden nur 1,7 GiB RAM frei (mmap).

## Messungen lokaler Sprachmodelle am 16.10.2026 (Übersicht)

Alle Läufe mit denselben Proben (`llm_test.py`: kurz, 2× Text à 400, 2× Code à 600 Token, langer Prompt ≈ 70.600 Token);
Werte = Schreiben laut Server in Token/s. Vollständige Liste aller 23 Läufe mit Uhrzeit:
`Projekte\Lokale-Wissensextraktion\auswertungen\2026-10-16-tagesuebersicht-messungen.md`, Rohdaten
`nachweise\2026-10-16-llamacpp-strata-vergleich\ergebnisse.jsonl`. In die Zentrale eingebaut wurde davon nur Strata Q4
(Stufe 6 oben); alles andere sind Prüfungen.

| Modell / Weg | Text | Code | Einlesen | Ergebnis | Akte |
|---|---|---|---|---|---|
| **Strata IQ3_XXS 128K** (Zentrale), Monitor Intel / FE | 110 / 92–97 | 139–166 / 122–147 | 3.611 / 3.609 | bleibt Standard | `2026-10-16-llamacpp-…-vs-strata.md` |
| Strata Q4 (UD-IQ4_XS), 64-GB-Auslagerung, mit Bildern | 83–93 | 97–115 | 2.541–2.591 | Variante „Q4 · genauer“ | `2026-10-16-strata-udiq4xs-2x3090.md` |
| Flash-Next IQ3_XXS in llama.cpp b11669 (`--fit`) | 51–55 | 55–56 | 675–701 | Strata 2× schneller | `2026-10-16-llamacpp-…-vs-strata.md` |
| dto. mit MoE-Expertencache 8 GB | 25–51 | 34–50 | 269–303 | langsamer, verworfen | dto. |
| Qwen3.8 27B Q8, llama.cpp `-sm tensor` / `layer` | 43 / 28 | 43 / 26–27 | 1.354 / 1.849 | tensor schneller, NInfer besser | dto. |
| NInfer 27B (eine Karte) | 55–57 | 57–62 | 733 | bleibt | dto. |
| Nemotron 3.5 Super VL UD-Q3_K_XL (llama.cpp) | 34 (18–23 mit wenig Kernen) | 34 | 225 | zu langsam, Bild falsch; Dateien in `D:\LLM-lokal\Testmodelle` | `2026-10-16-nemotron35-super-vl-udq3kxl.md` |
| Ornith 1.5 Q5 mit Strata, eine Karte (Temp. 0 / 0,2) | 123–141 / 95–100 | 151–164 | 1.600 | ≈ Ollama auf zwei Karten; nicht eingebaut | `2026-10-16-ornith-mit-strata.md` |
| Ornith 1.5 Q6 mit Strata, eine Karte | 101–108 | 127–136 | – | RAM zu knapp (1,6 GiB frei) | dto. |
| Ornith 1.5 Q5 über Ollama (Zentrale), beide Karten | 116–150 | 154 | – | bleibt Standard (Hermes) | dto. |

Ornith Q4_K_M startet in Strata nicht (Experten-„down“ in Q4_K). **Entschieden (Sascha 16.10.2026, „alles erstmal da
lassen“):** die drei für Strata umgewandelten Ornith-Dateien (72 GB, `C:\LLM\models\Ornith-1.5-Strata\`) bleiben vorerst
liegen; ebenso die Testdateien des Tages im Studio-Projekt „Werkstatt-Abnahme“ (`Video-2-EineKarte_00001_`–`00003_`,
Testbilder und -videos). Später klären: behalten, nach `D:\LLM-lokal\Testmodelle` verschieben oder nur Q5 behalten.

## Stufe 7 – ohne gemeinsame GPU-Sperre (16.10.2026)

Auftrag Sascha: „Ja, Sperre raus … beide Karten gleichzeitig“, „warum sollen nicht zwei Arbeiter parallel auf die eine
Grafikkarte zugreifen?“ Die Werkstatt hatte seit September eine gemeinsame Sperre (`threading.Lock` in `server.py`,
weitergereicht an Transkription, lokale Zusammenfassung, Messlauf, Studio, Texterkennung): immer nur ein GPU-Auftrag.
Grund damals: 3090 + 3080, fast jeder Auftrag brauchte beide Karten.

**Umbau:** Sperre an allen fünf Stellen entfernt; Schutz ist allein der Speicher laut Zentrale.
- Zentrale `/api/platz`: Anmeldung trägt `schluessel` (welcher Verbraucher belegen wird) und `basis` (seine Belegung
  bei der Anmeldung); `planung.angemeldet_rest` zieht je Schlüssel nur den Zuwachs seit der Anmeldung ab (vorher nur
  für die Transkription, Studio-Anmeldungen zählten doppelt). „In ComfyUI läuft gerade ein Auftrag“ ist nur noch ein
  Grund, wenn kein Studio-Auftrag angemeldet ist (fremder Auftrag, Bedarf unbekannt). Studio darf ohne Zusatzbedarf
  anmelden (leerer Bedarf als Kennzeichen).
- Studio meldet immer an (`schluessel` „bild-video“) und hält die Anmeldung bis zum Ende (wie bisher alle 20 s).
- Texterkennung wartet nicht mehr auf ComfyUI (LightOnOCR ist geladen, braucht keinen neuen Platz).
- Lokale Zusammenfassung und Messlauf ohne Sperre (Modell geladen); Messlauf daher nur mit Ruhe aussagekräftig.

**Geprüft (16.10.2026):** Tests Zentrale 104, Werkstatt 199 grün. Live: 8 Seiten Texterkennung (LightOnOCR auf der FE)
und 2 Studio-Bilder (Suprim) gleichzeitig – beide Karten 16:22:46–16:23:25 bei 90–100 % Last, OCR 45 s, Bilder fertig.
Danach 2 Bilder (Suprim) und eine Whisper-Transkription (FE, 2,7 GiB angemeldet, 4 s) gleichzeitig, beide fertig.
Grenze: ComfyUI rechnet je Prozess einen Auftrag nach dem anderen; zwei Studio-Aufträge parallel brauchen einen
zweiten ComfyUI-Prozess (Stufe 8, geplant).

**Design der Werkstatt (16.10.2026, Sascha: „Design modifizieren, moderner gestalten“).** App-Stil „Petrol klar“ wie
Praxis-OS (Saschas Designsystem): helle Flächen, 1-px-Linien, Radien 8/12 px, Petrol `#0B6478` für Hauptaktionen und
Fokus, Windows-11-Schrift (Segoe UI Variable), Großbuchstaben-Beschriftungen; ab 1.280 px Breite eine dunkle
Petrol-Leiste links (Navigation), darunter die alte Kopfleiste in Petrol. Signatur: **Kartenbahnen** unten in der
Leiste – je 3090 die Belegung nach Verbraucher in dessen Zentrale-Farbe (Zentrale gibt `farbe` in `/api/platz` mit,
Werkstatt reicht `verbraucher` weiter) und wer wie viel hält. Seitentitel je Bereich. Dunkelmodus angepasst. Nur
`web\style.css`, `web\app.js` (Kartenbahnen), ein Satz in `index.html`; keine Abläufe geändert. Geprüft im Browser
(alle fünf Bereiche, hell/dunkel, 1.120/1.440 px). Die Zentrale hat das alte Design (offen: angleichen).

**Stufe 8 – Gutachten Astra (gpt-6-astra xhigh, nur lesend), Urteil CHANGES REQUESTED** (Wortlaut: `SPEC-studio-parallel-ASTRA-frage.md` und `-antwort.md`):
Speicherrechnung je ComfyUI-Prozess statt Gesamtverbraucher „bild-video“ (sonst landet der zweite Auftrag auf
derselben Karte, und `angemeldet_rest` rechnet überlappende Studio-Anmeldungen falsch – für einen Prozess ohne
Überlappung heute korrekt); Anmeldung über den ganzen Lebenszyklus (auch verlorene `/prompt`-Antwort, Uploads);
Dateischutz (Präfix je Prozess für alle Ausgaben, Uploads/Masken und Begleitdateien exklusiv); vollständiger
Instanzkontext im Studio (Port, Zustand, Abbruch, `_letzte_rechenzeit`); Erkennung/Stopp/`/free` je Prozess;
Empfehlung: je Prozess **eine** sichtbare Karte, Zweikarten-Videos nur mit koordiniertem Moduswechsel; H3 auf einer
3090 erst messen. Stand: nicht gebaut, überarbeiteter Plan bei Sascha.

## Stufe 8 – zwei Studio-Aufträge gleichzeitig (16.10.2026)

Auftrag Sascha: „zwei Aufträge direkt nebeneinander … Bilder parallel auf beiden Karten oder Video auf der einen, Bild
auf der anderen“. ComfyUI rechnet je Prozess einen Auftrag, daher **zwei ComfyUI-Prozesse** aus derselben Installation.
Plan von Astra (gpt-6-astra xhigh) gegengelesen: CHANGES REQUESTED, alle Punkte eingebaut (Wortlaut
`SPEC-studio-parallel-ASTRA-frage.md`/`-antwort.md`). Eine zweite Astra-Runde war nicht mehr möglich (Codex-Abo abgelaufen).

- **Zentrale:** Eintrag `bild-video` mit `comfy_port_2` 8189, `comfy_karte_2` 1, `comfy_name_2`. Starten startet beide
  (Prozess 2: `--cuda-device 1`, eigene `temp-2`/`user-2`, gleiche Ausgabe), Beenden beide, Entladen je Prozess
  (`freigeben:bild-video-2`). Erfassung: Prozess 2 an `--port 8189` erkannt, Verbraucher `bild-video-2` („ComfyUI 2
  (Suprim)“). `/api/platz`: Anmeldung mit `schluessel` (`bild-video` bzw. `bild-video-2`) und `basis`;
  `planung.angemeldet_rest` rechnet je Schlüssel ab der ältesten Basis und verteilt den Zuwachs der Reihe nach (Astras
  Gegenbeispiele als Tests); „In ComfyUI läuft gerade ein Auftrag“ nur für einen Prozess ohne Studio-Anmeldung.
- **Studio:** `Instanz` je Prozess, zwei Arbeiter (`_schleife(inst)`). Prozess 1 sieht beide Karten und rechnet alles
  (Videos über zwei Karten nur hier); Prozess 2 sieht nur die Suprim (dort „gpu:0“, `mit_geraeten(..., lokal)`) und nimmt
  nur Aufträge mit Ein-Karten-Möglichkeit, und nur wenn er läuft. Solange Prozess 2 läuft, nimmt Prozess 1 für
  Ein-Karten-Aufträge die Suprim nicht (gemessen: sonst legte er ein Bild dorthin und Prozess 2 stand). Kartenwahl rechnet
  nur den eigenen Cache an (`platz_fehlt(..., schluessel)`). Ausgaben von Prozess 2 heißen **`…-2_00001_.png`** (ComfyUI
  zählt nicht prozessübergreifend). Anmeldung immer (auch ohne Zusatzbedarf) und von einem eigenen Faden alle 20 s
  verlängert; Übergabe mit eigener `prompt_id` (verlorene Antwort gibt nicht frei); Hochladen unter einem Lock, bytegleiche
  Markierungen nicht neu geschrieben; Begleitdateien mit eigenem tmp-Namen, die Bibliothek legt nur exklusiv neu an.
- **Geprüft:** Tests Zentrale 116, Werkstatt 209 grün (`zentrale\tests\test_comfy2.py`, `werkstatt\tests\test_parallel.py`).
  Live: Prozess 2 sieht nur die Suprim (nvidia-smi Bus 04). Zwei Entwurfsbilder (2752×1536, 30 Schritte) **gleichzeitig**:
  17:07:09–17:08:20 beide Karten 100 %, Prozess 1 auf der FE, Prozess 2 auf der Suprim. Zwei Fehler beim echten Lauf
  gefunden und behoben (Prozess 2 nahm wegen der geteilten Bild-Variante keine Bilder; Prozess 1 belegte die Suprim).
- **FE gegen Suprim** (gleiches Bild): Suprim 70,6/72,4 s bei ~398 W (Grenze 420 W), FE 82,0 s bei ~324 W (Grenze
  350 W, Monitor) – Suprim ~12 % schneller für ~23 % mehr Leistung. Leistungsgrenze senken nur durch Sascha (Systemeinstellung).
- **MiniMax-H3 auf einer RTX 3090** (Auftrag Sascha „mach die Messung mit dem Videomodell“): Video-Ablauf des Studios
  mit allen Geräten auf der einzigen Karte von ComfyUI 2 (Suprim), Platz vorher angemeldet, Text aus Physio-Szene,
  Turbo, 8 Schritte (Skript `h3_eine_karte.py` in `Lokale-Wissensextraktion\nachweise\2026-10-16-llamacpp-strata-vergleich`).
  ComfyUI 0.37 lädt dynamisch („prepared for dynamic VRAM loading … Staged“) und braucht keine zweite Karte:

  | Video | eine Karte (Suprim) | über zwei Karten | VRAM-Spitze | RAM frei min |
  |---|---|---|---|---|
  | 960×544, 5 s (124 Bilder) | **118,7 s** (`Video-2-EineKarte_00001_`) | 119,5 s (heute, `Video_00023_`) | 23,8 GiB | 35,9 GiB |
  | 1344×768, 5 s (124 Bilder) | **327,8 s** (`…_00003_`, 36 s je Schritt) | 366–398 s (11.10., 3090 + 3080) | 23,9 GiB | 26,7 GiB |
  | 1344×768, 10 s (243 Bilder) | **1058 s** (`…_00002_`, 123 s je Schritt) | – | 23,8 GiB | 26,2 GiB |

  Eine Karte ist also nicht langsamer. **Eingebaut:** Video-Bedarf `eine_ohne_monitor` 22.528 MiB (neue Rolle: ganz
  auf einer Karte, nie auf der Monitorkarte – die FE hat mit Monitor ~21,3 GiB frei). Prozess 2 kann damit Videos
  (`Instanz.kann`, nicht wenn der Monitor an seiner Karte hängt) und nimmt sie zuerst (`bevorzugt`); Prozess 1 lässt
  sie ihm, solange er läuft; läuft er nicht, rechnet Prozess 1 das Video allein auf der Suprim (FE bleibt frei).
  **Befund beim echten Lauf:** Bild zuerst bestellt → Prozess 2 nahm es sofort, das Video wartete danach auf ihn.
  Deshalb `_wer_zuerst`: Aufträge ohne Video gehen an den ersten freien Prozess, der sie jetzt ganz auf eine eigene
  Karte legen kann (Prozess 1 zuerst, die Suprim bleibt für ein Video frei; ein großes Bild, das nicht auf die FE
  passt, nimmt Prozess 2). Grundlage ist der Stand der Zentrale, den die Arbeiter höchstens alle 3 s außerhalb der
  Sperre holen (`_lage_auffrischen`, `platz.stand_ohne_start` – startet die Zentrale nicht); älter als 15 s oder
  nichts passt allein: wer zuerst kommt (wie vorher). Tests Werkstatt 211 grün. **Live 18:02–18:03:** Bild (1664×928)
  in Prozess 1 auf der FE, Video in Prozess 2 auf der Suprim; ein zweites Bild (1584×1056) während des Videos:
  18:02:58–18:03:02 **beide Karten 100 %**, Bild 6,9 s; das Video (960×544, 5 s, „Schnell“) war nach 71,0 s fertig
  (allein sonst 72–83 s) – die beiden stören sich nicht.
- **Nach einem Video hält ComfyUI 2 ~20 GiB auf der Suprim** (sein Zwischenspeicher, wie ComfyUI 1 bisher). Bilder
  daneben stört das nicht (FE); wer sonst die Suprim braucht (Strata, ein großes Modell), gibt in der Zentrale frei
  (`freigeben:bild-video-2`, mit Bestätigung). Gemessen vorher: Ein Video von Prozess 1 über beide Karten wartete
  deshalb, bis ich `bild-video-2` in der Zentrale freigab – mit der neuen Verteilung kommt das nur noch vor, wenn
  Prozess 2 aus ist.

**Design „Bernstein-Kommandozentrale“ (16.10.2026, Saschas Wahl).** Das Petrol-Design gefiel Sascha nicht („hättest mich
fragen können“). Codex erzeugte einen Entwurf (Bernstein, angelehnt an die Whisper Workbench RTX), das lokale Studio drei
weitere (Signalstudio, Nachtstrom, Studio Volt); Ablage `C:\Workstation\Arbeitsmaterial\Werkstatt-Design\` bzw. Studio-Projekt
`Werkstatt-Design`. Umgesetzt: fast schwarzer Grund `#050606`, Flächen `#0B0F0F`/`#131716`, warme Linien
`#3A2410`/`#9A5208`, Text `#F5F1E8`/`#BDB4A5`, Akzent `#FF8A00`/`#F59E0B` (dunkler Text auf Orange), Status Lime/Gelb/Rosa,
Consolas für Messwerte; immer dunkel. Leiste links ab 1.280 px mit orange markiertem Bereich; **Kartenband oben** (fest)
mit beiden 3090: Belegung/Gesamt, Verbraucher, Auslastung als 24er-Segmentleiste und Verlaufskurve (aus `/api/platz`,
letzte 72 Werte), Zeile „Beide Karten rechnen parallel“. Nur `web\style.css`, `web\app.js`; ersetzt das Petrol-Design.

## Stufe 3u – schnellere Aufmerksamkeit für Videos (17.10.2026)

Anlass: GitHub-Recherche vom 16.10.2026 (`Projekte\Lokale-Wissensextraktion\auswertungen\2026-10-16-github-recherche-2x3090.md`,
Vorschlag 1) und Video „MiniMax H3 Just Got 2.6x Faster (New Veda Attention)“ (The AI Brief, 17.10.2026: Sage ~2,3×
schneller, fast bildgleich). Auftrag Sascha: „ok dann go für das was Sinn macht. Achtung beide Karten können jetzt
gleichzeitig angesprochen werden.“ Gewählt: der Kernknoten `ModelAttentionBackend` („comfy kitchen attention“, INT8), den
Bilder seit Stufe 3k nutzen – ohne neue Pakete, Custom Nodes oder Downloads. Veda (Custom Node, ComfyUI ≥ 0.38, nur
Ref2VA, sichtbar weicher) und das SageAttention-Paket nicht.

**Messung** (Skript `h3_aufmerksamkeit.py`, Ergebnisse `ergebnisse.jsonl`, Transkripte unter
`Lokale-Wissensextraktion\nachweise\2026-10-17-h3-schnelle-aufmerksamkeit\`): Studio-Ablauf `video_graph`, alles auf
ComfyUI 2 (Suprim), Platz angemeldet, 960×544, 5 s (124 Bilder), Sprech-Prompt einer Physiotherapeutin; je Fall A1 (lädt),
B (mit Knoten), A2; dann zweite Nummer A/B.

| Fall | ohne (A2) | mit (B) | zweite Nummer ohne/mit | je Schritt ohne Grundzeit |
|---|---|---|---|---|
| Schnell, DMAD, 4 Schritte, aus Text | 64,6 s | 49,0 s | 66,7*/49,0 s | ×0,55 |
| Schnell beste, acc8, 8 Schritte, Referenz (`Bild_00027_`) | 117,8 s | 83,6 s | 125,9*/83,2 s | ×0,61 |
| Beste, 20 Schritte, aus Text | 245,1 s | 167,0 s | 251,3*/167,3 s | ×0,64 |

\* mit Laden der Modelle. VRAM-Spitze gleich (23,8–24,0 GiB). A1 und A2 bitgleich (SSIM 1,0): ohne Knoten bleibt alles
wie bisher. A2 gegen B SSIM 0,81–0,85: eine leicht andere Fassung derselben Szene.

**Ehrlich angesehen** (Einzelbilder, Ausschnitte von Gesicht und Hand, Ton): gleiche Person, auch aus dem
Referenzporträt; gleicher Raum, gleiche Kamera, Gesicht und Haut gleich scharf. Ton: Lautstärkeverlauf bei Nummer 7
0,96–0,99, bei Nummer 8 0,72–1,0 gleich; Whisper Medium hört in 5 von 6 Paaren wortgleich „Willkommen! Heute zeige ich
Ihnen eine einfache Übung für die Schulter.“ (im sechsten, Referenz Nummer 7, haben beide je einen kleinen Versprecher:
ohne „Kjell … Shooter“, mit „heute, heute“). Unterschiede nur, wo der Prompt offenlässt: 20 Schritte Nummer 7 – ohne
eine saubere Faust, mit eine ungeschickt abgeknickte flache Hand; Nummer 8 aus Text 4 Schritte genau umgekehrt (Zufall
der Fassung, kein Muster); Nummer 8 bei 20 Schritten der nicht beschriebene Pullover beige statt grau. Urteil:
gleichwertig, ein Viertel bis ein Drittel kürzer.

**Eingebaut** (nur neue Aufträge, Feld `schnell`, wie bei Bildern; „Nochmal“ älterer Videos bleibt ohne):
- `video_graph`: Knoten 29 `ModelAttentionBackend` hinter allen LoRAs und `MiniMaxH3SigmaShift`, vor Scheduler/Guider;
  `weiter_graph` übernimmt ihn. Rücklesen (`einstellungen_aus_graph`) und Bibliothek (`info.schnell`) auch für Videos.
- `werkstatt\config.json` `studio.video.schnelle_aufmerksamkeit` (`aktiv`, `backend`, `zeitfaktor` 0,6);
  `video_schnell_verfuegbar` in den Einstellungen. Text, Bild, Referenz, Weiterführen; Szenenfolge merkt es sich für alle
  Szenen (`f.schnell`). Nicht Zeitlupe und Video freistellen.
- Zeitschätzung: Sekunden je Schritt mit schneller Aufmerksamkeit getrennt gelernt, ohne eigene Läufe ×0,6;
  `video.zeit.je_schritt_schnell_s` für die Oberfläche.
- Oberfläche (`studio.js`): neue Videos und Szenenfolgen senden `schnell: true`, „Nochmal“ nur, wenn das Original es
  hatte; Zeitanzeige mit dem schnellen Wert. Skill `bild-video-studio`: `video_schnell` in `status`,
  `video_schnell_wunsch` für Video, Weiterführen und Szenenfolge.

**Geprüft:** Tests Werkstatt 214 (3 neu: Ablauf, Auftrag/Zeitschätzung, Szenenfolge), Zentrale 116 grün. Live über den
Skill: Video aus Text „schnell“ (`Video-2_00003_`, Nummer 11) in Prozess 2 auf der Suprim, **geschätzt 56 s, gerechnet
56,3 s**, gleichzeitig ein Bild in Prozess 1 auf der FE; Begleitdatei und Bibliothek `schnell: true`, im Video Knoten 29
hinter Knoten 28. Oberfläche: „Beste“ zeigt „etwa 3 min je Video“, das Formular schickt `schnell: true` und `dmad: true`
(Anfrage abgefangen, nichts erzeugt). Abschalten: `studio.video.schnelle_aufmerksamkeit.aktiv` auf `false`.

## Fibo 2.0 in der Zentrale und das Atelier (22.10.2026, fertig)

Auftrag Sascha: Fibo 2.0 (Bria, 8B, Dev + Edit Turbo) testen, „nach erfolgreichem Test in die Modellzentrale einbauen
oder standalone, was sinnvoller ist“, dazu ein Programm, in dem man Bilder und Objekte etwa auf einem YouTube-Thumbnail
oder Flyer verschiebt; das Destillat (Edit Turbo) nutzen. Entscheidung: Modell als Dienst in der Zentrale (Art
`python_dienst`), Editor als eigene App „Atelier“. Spec, Gegenprüfung (Codex nicht nutzbar: `gpt-6-astra` mit
ChatGPT-Konto abgelehnt) und Messwerte: [SPEC-atelier.md](SPEC-atelier.md), [SPEC-atelier-REVIEW-LOG.md](SPEC-atelier-REVIEW-LOG.md).

- **Tests (FE):** Dev 30 Schritte = 50 Schritte in der Qualität (98 statt 160 s); Guidance 3,5/5/7 gleichwertig. Gedruckte
  Schrift korrekt („Backstube Müller“), Kreide-Handschrift 1 von 3 richtig. Beschreiber: Claude ≥ DeepSeek Flash > V4 Pro.
  Edit Turbo 20–35 s, gleich gut oder besser als Dev (≈6 min); Zusammenführen einer Collage mit Turbo stimmig, mit Dev
  kaum verändert. Mehrere Referenzen: gescheitert; Aquarell schwach.
- **Bau:** DeepSeek V4.1 Flash über DSH in vier Läufen (Dienst + Zentrale-Art; Editor; KI-Aktionen; Platzreserve), je eigener
  Worktree, Abnahme durch Claude gegen den Verifikationsplan.
- **Korrekturen bei der Abnahme:** Transformer beim Wechsel Dev/Turbo wirklich freigeben (`gc.collect()`; vorher 78,9 GB
  zugesagt, danach 36,4 GB stabil); Bedarf 19.500 MiB / 36 GiB RAM gemessen; Platzreserve für den im Leerlauf fast leeren
  Dienst; Zusammenführen nur mit Bild-Ebenen (Fibo malte ein Rechteck weg); „Beschreibung ändern“ nur für echte
  VGL-Beschreibungen; Freistellen ohne Fibo möglich.
- **Abnahme 22.10.2026:** alle Tests grün (Zentrale 153, Werkstatt 214, Fibo 23, Atelier 24). Echt: Start über die Zentrale
  (Kartenwahl Suprim, bereit nach ≈10 s, Reserve sichtbar, Ornith-Plan weicht auf die FE aus); API-Fälle Bild mit DeepSeek,
  direkt, Turbo, Maske, Abbruch; im Atelier Projekt, Text mit Kontur, Verschieben, Export 1280×720 + Quellen-JSON,
  Hintergrund erzeugen, Ebene bearbeiten, Zusammenführen, Objekt erzeugen + Freistellen (BiRefNet, saubere Kante),
  Bereich ändern (Tasse → Saftglas), Beschreibung ändern (gleicher Seed, anderes Licht).
- **Offen/später:** LoRA-Feintuning auf Fibo Dev (Hausstil), Bria-LoRAs „Multi-Turn Local Editing“/„Product Shot“, sobald
  veröffentlicht; Scene Analyzer (`C:\LLM\models\fibo-scene-analyzer-gguf`, geladen, nicht eingebunden) für Ebenen-Zerlegung;
  ein lokaler Beschreiber statt DeepSeek.

## Bewertet 24.10.2026: PTD-Beschleuniger für Referenz-Videos (nur geklärt, nichts geladen)

Anlass: Video „RefMods Replace LoRAs?“ (Winnougan). RefMods selbst (vorab durch den VAE kodierte Referenzen als kleine
safetensors) bringen dem Studio nichts Neues – es nimmt Referenzbilder direkt. Auftrag Sascha: nur klären, ob Taobaos
PTD-Beschleuniger mit Kernknoten und unserem MiniMax-Modell gehen.

- **Quelle:** `taobao-content-ai/MiniMax-H3-PTD-LoRAs` (Ref2VA, 8 und 4 Schritte, Rang 128, BF16; 11,1 bzw. 5,58 GB),
  dazu `…-PTD-RefAsymOPD-LoRAs` (8 Schritte, laut Autor schärfer und glaubwürdigerer Hintergrund, keine Messzahlen;
  4 Schritte „coming soon“). Verfahren: Parametric Trajectory Distillation (arXiv 2610.11498, Code vita-epfl/PTD-inference).
  Verkleinert: nynxz (INT8, 4 Schritte 2,86 GB, 8 Schritte 5,68 GB), Winnougan (Rang 64/32, nur Rang gekürzt; sein Adapter
  für gekürzte Modelle nur als RAR mit `.bat` über Patreon).
- **Lizenz:** Gewichte MiniMax H3 Community License (wie das Videomodell, Gebietsbefund 06.10.2026); Knoten-Code Apache 2.0.
- **Kernknoten:** nein. ComfyUI hat kein PTD im Kern (anders als PDD seit 0.37). Nötig wären ComfyUI-PTD (EPFL, eigener
  Sampler und eigene Sigmas; Taobaos Knoten verlangt `pip install -e` in der ComfyUI-Umgebung) und für unser Modell
  zusätzlich `Nynxz/ComfyUI-PTD-Compact` (eine Person, 4 Sterne). Kein KSampler, keine Verschiebung, kein CFG.
- **Unser Modell** `minimax_h3_ref2va_pruned_int8_convrot`: Taobao und Winnougan nennen gekürzte, quantisierte und
  PDD-Basen „not valid“; nynxz' Lader nimmt sie, warnt aber, dass der Quantisierungsfehler der Basis größer ist als der
  Beitrag von PTD. Geprüft jeweils nur in 1344 × 768 (Studio-Standard 960 × 544).
- **Entscheidung:** nicht einbauen. Für 8 Schritte bleibt die PDD-LoRA (laut Video kein Zeitgewinn durch PTD); neu wäre nur
  die 4-Schritt-Fassung für Referenz-Videos. Wieder ansehen, wenn PTD in den ComfyUI-Kern kommt – dann INT8 4 Schritte
  gegen die Turbo-LoRA v0.1 vergleichen.

## Bewertet 27.10.2026: „Generate 4K AI Videos on a 6GB GPU? MiniMax H3 in ComfyUI“ (nur gelesen, nichts geändert)

Quelle: YouTube `sJbhZjAzkE0` (CG Pixel, 25.10.2026), Beschreibung und Transkript von Sascha eingefügt. Nur das
Transkript gelesen, nicht das SelfLit-Repo; kein Download. Ergebnis: **nicht einbauen.**

| Baustein | Bewertung |
|---|---|
| **SelfLit Progressive Sampler** (erste Schritte klein, Latent hochskaliert, letzte Schritte in voller Größe; 0,4–0,6 MP) | dasselbe Prinzip wie DualPass mit Latent-Upscaler (Bewertung 04.10.2026). Zielt auf 6-GB-Karten; die 3090 rechnen „nativ“ 1344 × 768 direkt. Unverändert: nur prüfen, wenn größere Videos gebraucht werden |
| Die „neue Aufmerksamkeit“ (nur unausgewogene Köpfe korrigieren) | Das Studio hat seit Stufe 3u die schnellere Aufmerksamkeit (Kernknoten, 24–32 % kürzer, gleichwertig), Veda Sparse ist verworfen. Im Transkript sind Auflösungsstufe und Aufmerksamkeit als Ursache vermischt; welche wirkt, bleibt offen |
| **DLSS-5-Knoten** (fertiges Video auf 2K/4K) | Video-Hochskalieren fehlt dem Studio (Bilder ja, mit Qwen). Die DLLs kommen aber von einem privaten Google-Drive-Link statt von NVIDIA: nicht laden |
| „Fuse Delta“-Turbomodell | Community-Mischung, abgelehnt wie am 04.10.2026 („Nochmal“ alter Videos wäre nicht mehr gleich) |
| Anti-Burn-LoRA (Stärke 0,5, gegen verbrannte Haut bei wenigen Schritten) | gelöst durch DMAD (4 Schritte), die PDD-LoRA (8 Schritte) und die Realism-LoRA; höchstens kleiner Gewinn |

- Auffällig: Zeitangaben widersprechen sich („rund 13 Minuten“ am Anfang, „rund 38 Minuten je Video“ bei den
  Ergebnissen); kein Vergleich mit einem Video, das gleich in voller Größe gerechnet wurde. Der Autor zeigt selbst
  Gesichtsverformungen bei 0,4–0,5 MP.
- Wieder ansehen, wenn Sascha Videos in 2K/4K will: dann „klein → groß“ (SelfLit oder DualPass) gegen „nativ“ mit
  5-s-Clips messen und einen Video-Hochskalierer aus vertrauenswürdiger Quelle suchen.

## Bewertet 27.10.2026: „MiniMax H3 Ref2VA vs FL2VA … and What's a Hybrid?“ (nur gelesen, nichts geändert)

Quelle: YouTube `NZsupp9RAlc` (Beyond Frame AI, 26.10.2026), Beschreibung und Transkript von Sascha eingefügt. Nur das
Transkript gelesen, weder Workflow (`faridtgv/Hybrid_workflow`) noch Loader-Repo oder Hybrid-Dateien
(`smhfacct/Minimax-H3-fl2va-ref2va-hybrid-models`); kein Download.

- **Aussage:** Laut MiniMax haben die beiden H3-Modelle verschiedenes Nachtraining, Ref2VA hat die schwächere Bildqualität
  (abgesoffene Schatten, harter Kontrast, übersättigte Haut). Ein Nutzer verglich beide Modelle tensorweise: über 97 %
  gleich oder fast gleich, verschieden ist vor allem die AdaLN-Projektion in jedem der 50 Blöcke. Hybrid = FL2VA als
  Grundlage, AdaLN von Ref2VA nur in einem Blockbereich (Knoten „MiniMax H3 Hybrid Loader“ oder fertig gemischte
  Dateien für den normalen Modell-Lader). Im Video (gleiche Nummer, Waveform) war 45–49 am saubersten; 5–49 und 30–49
  schnitten mehr ab. Danach je Bild im Bildraum nachbearbeitet (Kontrast leicht negativ, filmische Lichterkurve von
  Orion4D, fremde Knoten); laut Video lässt sich Abgeschnittenes nicht zurückholen.

| Baustein | Bewertung |
|---|---|
| **Hybrid FL2VA + Ref2VA-AdaLN** | Echter neuer Hebel für „Video mit Referenz“ und „Person tauschen“ (rechnen mit `minimax_h3_ref2va_pruned_int8_convrot`); kein Training. Beide Dateien liegen schon da |
| Fertige Hybrid-Dateien | neue Modelldateien (Download-Freigabe, vermutlich BF16); wie bei INT8 nur für neue Aufträge, „Nochmal“ alter Videos bliebe beim alten Modell |
| Nachbearbeitung je Bild | nicht im Studio (nur Kernknoten); niedrige Priorität, Abgeschnittenes kommt dadurch nicht zurück |
| FastH3-Omni 8 Schritte (FastVideo) | „manche finden es weniger kontrastreich“, unbelegt; für 8 Schritte rechnet die PDD-LoRA |
| Startbild + Referenz in einem Durchgang | Szenenfolge nimmt Startbild **oder** Referenzbilder; kleine Lücke, für Praxis-Videos selten nötig |

- **Haken:** (1) PDD-LoRA (eigene Ausgabeköpfe) und Character-Swap-LoRA sind auf Ref2VA trainiert; ob sie auf einem Hybrid
  gleich wirken, ist offen. (2) Unsere Dateien sind INT8 (convrot); ob der Loader sie nimmt oder ob die AdaLN-Schichten
  darin unquantisiert liegen (dann ließe sich das Hybrid aus den vorhandenen Dateien selbst bauen), ist ungeprüft.
  (3) Ob unsere Referenz-Videos überhaupt härter sind, ist ungemessen; notiert ist bisher nur „Turbo glänzt orange“.
- **Entscheidung Sascha 27.10.2026:** nur festhalten, nichts messen. Möglicher Weg später (nur auf Auftrag): erst an
  vorhandenen Studio-Videos den Anteil fast schwarzer/fast weißer Pixel bei Referenz- gegen Text-/Bild-Videos messen (kein
  Download); nur wenn Referenz-Videos härter sind, Hybrid 45–49 bei gleicher Nummer mit und ohne PDD-LoRA vergleichen.

## Bewertet 27.10.2026: „Baidu Unlimited OCR 2 Tested Locally!“ – Texterkennung ganzer Dokumente (nur gelesen, nichts geändert)

Quelle: YouTube `SEY5sRYlG3s` (AI WITH Rithesh, 27.10.2026), Beschreibung und Transkript von Sascha eingefügt. Nur das
Transkript gelesen, weder Modellkarte (`baidu/Unlimited-OCR-2`) noch Code oder Bericht; kein Download.

- **Was es ist:** OCR-Modell von Baidu, MIT, am 27.10.2026 erschienen. 3,3 Mrd. Parameter (Mixture of Experts, ~0,5 Mrd.
  aktiv), Bild-Encoder wie DeepSeek-OCR. Liest ein ganzes Dokument in einem Durchgang: spärliche Aufmerksamkeit (SR-SWA)
  mit Seitentor (aktuelle Seite und Nachbarn) und wenigen fernen Blöcken, fest ~512 Bezugs-Token. Ausgabe je Block mit
  Art (Titel, Text, Tabelle, Fußzeile), Überschriftenebene und Koordinaten; fortgesetzte Tabellen als „append table“.
- **Zahlen:** von Baidu MPDocBench 84,6 (bis 30 Seiten), MarathonDocBench 77,1 (100–300 Seiten, eigener Benchmark),
  Einzelseiten OmniDocBench 94,0 (andere fast 97). Test im Video (MacBook Air M5, PyTorch, BF16, ~8 GB): Tabelle mit
  52 Zeilen über 3 Seiten fehlerfrei; Vertrag mit 30 Seiten alle Seiten erhalten, 5 von 6 Angaben richtig (Buchstabe O
  als Null gelesen), 29 min für ~10.000 Token; 9 von 18 Überschriftenebenen richtig; verrauschte Einzelseite fast
  fehlerfrei (nur Englisch und Chinesisch getestet). Gleichbleibende Zeit je Schritt nur mit Baidus NVIDIA-Kernels.

| Punkt | Werkstatt (LightOnOCR-3, Stufe 4) | Unlimited OCR 2 |
|---|---|---|
| Einzelseiten, Scans, Bögen | 99,5 % der Zeichen, alle Zahlen in Tabellen, 4–9 s je Seite auf der 3080; an deutschen Unterlagen gemessen | laut Baidu bei Einzelseiten nicht vorn; Deutsch ungeprüft |
| Tabellen über Seitenwechsel | jede Seite für sich, auf Folgeseiten fehlt der Bezug zum Tabellenkopf | **Stärke:** Fortsetzung erkannt, Seiten bleiben zusammen |
| Seitenbezug (wissens-notebook) | Markdown je Seite, wie gebraucht | Seiten mit Blockart und Koordinaten; kein Vorteil für uns |
| Überschriftenebenen | kein bekanntes Problem | benannte Schwäche (9 von 18) |
| Laufzeit | llama.cpp, GGUF, über die Zentrale angebunden | PyTorch mit eigenem Code und Kernels; neue Umgebung und Zentrale-Eintrag (Art `python_dienst`) nötig; ob die Kernels auf Ampere laufen, ist offen |

- **Entscheidung:** nicht einbauen. Unsere Fälle (Bücher mit Seitenbezug, Befund- und Fragebögen, Scans) deckt
  LightOnOCR auf Deutsch gemessen ab; ein Gewinn wäre nur bei Tabellen über mehrere Seiten (Rechnungslisten,
  Kontoauszüge). Wieder ansehen, wenn solche Dokumente bei LightOnOCR den Zusammenhang verlieren oder eine schlankere
  Laufzeit (etwa llama.cpp) kommt; dann mit einem deutschen Dokument testen, nicht nach dem Benchmark.
- **Nachtrag 28.10.2026** (YouTube `OneYJJWDnNA`, 1littlecoder, nur Transkript): gemietete RTX 4090 (24 GB als
  Mindestmaß genannt), englisches Fachpaper mit 13 Seiten in einem Durchgang, Stichproben an zwei Tabellenwerten und
  einer Formel richtig; keine Rechenzeiten, kein Deutsch. Neu sind nur Betriebsdetails: zwei Lesearten (`infer_multi`
  für mehrere Seiten in einer Anfrage, `infer` für eine Seite mit Kachelung, „Gundam mode“, weniger Speicher);
  Transformers zum Ausprobieren, SGLang für Dauerbetrieb – beides eine neue Umgebung, kein llama.cpp. 24 GB würde
  eine 3090 tragen, nicht die 3080 (20 GB); ob Baidus Kernels auf Ampere laufen, bleibt offen (gezeigt nur Ada/4090).
  Seiten zerlegt er mit PyMuPDF wie wir. Urteil unverändert: nicht einbauen.

## Bewertet 27.10.2026: „MOSS-Image in ComfyUI“ – neues Bildmodell (nur gelesen, nichts geändert)

Quelle: YouTube `JQf72yS8vWI` (The Ai Blueprint, 27.10.2026), Beschreibung und Transkript von Sascha eingefügt. Nur das
Transkript gelesen, weder Modellseite (`Comfy-Org/Moss-Image`) noch Repo oder Workflow (Patreon); kein Download.
Ergebnis: **nicht einbauen.**

- **Was es ist:** Bildmodell mit 5 Mrd. Parametern, Fassungen Base und SFT (nachtrainiert für Schrift und Layout), BF16
  und quantisiert, von Comfy-Org verpackt. Besonderheit „Layout to Image“: Objekte und Textstellen als JSON mit Position;
  dazu ein Prompt-Enhancer. Im Video: SFT BF16, 2K, 50 Schritte, CFG 2,8 (oder 3), Shift 5 (für Porträts/Blätter 3),
  Euler; 8-Schritt-DMD-LoRA mit CFG 1 sichtbar schwächer bei Gesichtern. Der Autor zieht für Fotorealismus Krea 2 vor
  und sagt, MOSS schlage die führenden Modelle nicht; ein Vergleich mit Qwen fehlt. Lizenz nennt das Video nicht.

| Baustein | Bewertung |
|---|---|
| Fotorealismus, Charakterblätter | Qwen-Image 2.1 mit INT8 und offiziellem Turbo (1 MP 5–8 s, 4 MP 32 s) und Rezept „Charakterblatt“; kein Gewinn |
| Schrift im Bild | Qwen kann Schrift; was exakt stimmen muss, setzen Atelier (Textebene) und Moodboard-Skill (HTML); kein Gewinn |
| **Objekte und Text per JSON platzieren** | Atelier legt Ebenen zum Verschieben an; Fibo 2.0 arbeitet dort schon mit strukturiertem JSON, ist aber **nur nicht-kommerziell**. Einziger interessanter Punkt, falls MOSS offen lizenziert ist |
| 8-Schritt-DMD-LoRA | verliert Qualität; das Studio-Turbo ist gleichwertig zum Standard |
| Upscaler im Workflow | laut Autor wechselhaft; Hochskalieren und Auffrischen mit Qwen sind da |

- **Wieder ansehen**, wenn die Modellseite eine offene Lizenz (etwa Apache oder MIT) nennt: dann kleiner Vergleich
  JSON-Layout von MOSS gegen Qwen plus Atelier, für Fälle, in denen Fibo wegen der Lizenz ausscheidet.

## Qwen3.8 27B IQ3_S auf der RTX 3080, in DSH als Anbieter (29.10.2026, angelegt, noch nicht gestartet)

Auftrag Sascha: „kannst du mir das mal mit dem deepseek harness verbinden?“ → „Ja, anlegen“ (mit Ausweichen auf eine 3090).
Anlass: Video DeepWakeLabs (Nemotron Bolt gegen Qwen 27B) und der Hinweis auf ISTA-DASLabs GSQ-RCO IQ3_S („task-lossless“).

- **Modell:** `C:\LLM\models\Qwen3.8-27B-GSQ-RCO\Qwen3.8-27B-GSQ-RCO-IQ3_S.gguf` (11.771.546.784 Bytes) und
  `mmproj-Qwen3.8-27B-BF16.gguf` (931.146.528 Bytes), am 29.10.2026 auf Auftrag geladen, SHA-256 geprüft (`sha256.txt`
  daneben). Befunde und Vorgeschichte (IQ3_XXS 19.10.): `Projekte\Lokale-Wissensextraktion\README.md`, Eintrag 29.10.2026.
- **Zentrale:** Eintrag `qwen27-iq3s` (Art `llamacpp`, Gruppe Sprachmodelle), llama-server b11838, Port **8103**, Alias
  `qwen3.8-27b-gsq-iq3s`, `karten` RTX 3080 vor RTX 3090 (Nebenkarte hat Vorrang wie bei LightOnOCR), 128K Kontext,
  `-fa on`, q8-Cache, `-np 1`, Bilder über `--mmproj`. Bedarf **17.500 MiB geschätzt** (`bedarf_hinweis`) – beim ersten Start
  messen und nachtragen. Tests: 168 OK. Die Zentrale lief nach Saschas Neustart nicht und wurde neu gestartet; `/api/konfig`
  zeigt den Eintrag.
- **DSH Desktop:** Anbieter `qwen27-3080` („Qwen 27B – RTX 3080 lokal“, `http://127.0.0.1:8103/v1`, 128K, maxTokens
  32.768, Text und Bild) in `~\.dsh\profiles\desktop\cordis.patch.yml` neben Strata. DSH Desktop lief nicht; der Anbieter
  erscheint beim nächsten Start.
- **Erster Start (Sascha, 29.10.2026 ~14:50):** „Bereit“ auf der RTX 3080, **17.444 MiB** belegt (Schätzung 17.500 passt,
  bleibt), 3 GiB frei; `/v1/models` meldet `qwen3.8-27b-gsq-iq3s`; DSH Desktop zeigt den Anbieter in der Modellwahl.
- **Schritt 1 Tempo (29.10.2026, sichtbar im Terminal, Skript und JSON in
  `Projekte\Lokale-Wissensextraktion\nachweise\2026-10-29-qwen27-iq3s\`):** ohne Denken, RTX 3080 allein:
  Schreiben **40,6 Token/s** (573 Token), bei 8K Kontext 37,8, bei 34K 32,3; Einlesen **1.264 Token/s** (8,3K) und
  **1.128** (34K). Speicher danach 17.660 MiB → Bedarf auf **18.000 MiB** gesetzt. Karte unter Last 318 W (am Limit 320 W),
  57 °C. Zum Vergleich: Flash-Next über Strata auf beiden 3090 115 Token/s, Einlesen 3.895.
- **Schritt 2 Fachtext (29.10.2026, gegen NInfer):** NInfer etwas sauberer und fachlich genauer; IQ3_S ohne Denken mit
  Sachfehler beim Reithosen-Warnzeichen (einmal Blase/Darm ganz vergessen), mit Denken fachlich vollständig, aber
  Nicht-Wörter („Säulenbruch“). Denken kostet beide 11–13K Token fast nur fürs Wörterzählen. NInfer kennt
  `chat_template_kwargs` nicht (400) – Denken über `enable_thinking` direkt. Auswertung:
  `nachweise\2026-10-29-qwen27-iq3s\schritt2_auswertung.md`.
- **DSH-Fehler „CONTEXT_WINDOW_EXCEEDED“ bei „Hi“ (262.252 Token > 131.072):** Ursache nicht das Modell, sondern REA. Seit
  22.10.2026 hängte `~\.dsh\cordis.patch.yml` (gilt für alle DSH-Profile) den MCP-Server REA (`npx rea-agents@6.7.0 mcp`)
  ein: 245 Werkzeuge, ~807.000 Zeichen ≈ 220.000 Token Beschreibung in jeder Anfrage (größtes Werkzeug
  `compare_web_captures` allein ~166.000 Zeichen); DSH-Sitzungsdaten zeigen `toolsTokens` 201.894 in allen Sitzungen.
  Mit der DeepSeek-API (1M) unauffällig, lokale 128K-Modelle (IQ3_S, NInfer, Ornith, Strata) scheitern. **Sascha: „Ja, ganz
  abschalten“** → Eintrag auskommentiert (Datei jetzt `[]`, Block zum Wiedereinschalten darunter). REA bleibt in Claude.
  DSH Desktop muss neu starten. Werkzeug zum Nachzählen: Node 24 `zlib.zstdDecompressSync` auf
  `~\.dsh\sessions\…\session.v4.jsonl.zstd`.
- **Test beendet nach Schritt 2 (Sascha: „Du kannst den Test hier beenden“).** Bild, Spiel und Kundenbox nicht gelaufen.
  Eintrag und DSH-Anbieter bleiben; Einsatz für Entwürfe und Nebenaufgaben neben Strata, Fachtexte nur geprüft.

## Befund 29.10.2026: ComfyUI lässt sich neben Strata nicht starten

Test „Flash-Next steuert das Studio“ (Projekt Lokale-Wissensextraktion, README 29.10.2026): Läuft Strata auf beiden
3090, lehnt die Zentrale den Start von ComfyUI ab („RTX 3090 FE: es fehlen 19,2 GiB, belegt von Windows & Programme“),
obwohl Bilder auf Prozess 3 (RTX 3080) rechnen könnten. Zwei Punkte: (1) Der Start-Plan für `bild-video` verlangt
Platz für Prozess 1 auf der FE, statt im Leerlauf nur die ~0,2–0,4 GB von ComfyUI zu prüfen bzw. dann nur Prozess 3 zu
starten; (2) Strata, über `/api/starten` gestartet, erschien in der Begründung als „Windows & Programme“. Behelf: ComfyUI
vor Strata starten (gemessen: FE 224 MiB, danach Strata 23,3 / 23,7 GB, Bild auf der 3080 in 11,6 s).

**Behoben am 29.10.2026 (Sascha: „Ja, beheben“):**
- (1) Neue Felder im Eintrag `bild-video`: `start_karten` ["RTX 3080", "RTX 3090"] und `start_bedarf_je_karte_mib` 1024
  (mit `start_grund`). `planung.startbedarf(e)` setzt sie beim Starten an die Stelle von `karten` / `bedarf_je_karte_mib`
  (`server.plan` bei Aktion „starten“ und `server.starten`, auch für `warten_auf_platz`). Der Auftragswert 20.000 MiB
  bleibt (Werkstatt nutzt ihn als Rückfall); jeder Auftrag meldet seinen Platz weiter über `/api/platz` an.
- (2) `erfassung.ist_strata`: Liefert Windows für `strata.exe` / `strata-vision.exe` keinen Pfad (gemessen: leer, auch
  bei `Get-Process`), zählen sie zu Strata, wenn ihr Elternprozess der eigene Strata-Server (server.py mit Port) ist.
- Tests: Zentrale 171 (neu: ComfyUI neben Strata, Startbedarf ohne Felder unverändert, Engine ohne Pfad), Werkstatt 225.
- **Live geprüft:** Zentrale neu gestartet, Strata über die Zentrale gestartet → Belegung zeigt „Qwen3.8 Flash-Next ·
  Strata“ 23.382 / 22.324 MiB statt „Windows & Programme“; Plan für ComfyUI: genug Platz, Karte RTX 3080, 1.024 MiB;
  `studio.py start` neben Strata → bereit, alle drei Prozesse (8188/8189/8190), ComfyUI je 224 MiB auf den 3090. Danach
  ComfyUI und Strata über die Zentrale gestoppt, Karten leer. Skill `bild-video-studio` ergänzt.

## Zwei NInfer-Instanzen, jede fest auf ihrer Karte (29.10.2026, gebaut, noch nicht live gestartet)

Auftrag Sascha („Ja, anlegen“): NInfer zweimal, Instanz 1 fest auf der FE mit 128K, Instanz 2 fest auf der Suprim
(Monitorkarte) mit 96K, beide in DSH wählbar. Gebaut von DeepSeek V4.1 Flash (Builder, DSH headless, 7 min, 85
Werkzeugaufrufe, 0,09 USD; Branch `ki-zentrale/ninfer2-20261029`, Commits `b18f5e2` + `963f02c` mit `Baustand-ninfer2.md`),
abgenommen von Claude (Diff gelesen, Tests selbst gefahren), per Fast-Forward in `main`, **nicht gepusht**.
- Art `ninfer` mehrfach (Muster llama.cpp): Erkennung je Eintrag an Programmpfad + `--port`; der Eintrag `ninfer` behält
  Schlüssel `ninfer` und `beenden:ninfer`, weitere heißen `ninfer:<id>` / `beenden:<id>`; Start, Stopp, Log
  (`logs\ninfer-2.*`) und Zustand je Eintrag.
- Neues Feld `feste_karte` (nvidia-smi-Index): `planung.karte_waehlen` nimmt dann nur diese Karte und plant Freigaben dort.
  `ninfer` → 0 (FE), `ninfer-2` → 1 (Suprim). Folge: NInfer 1 weicht nicht mehr auf die Suprim aus (Test angepasst).
- Eintrag `ninfer-2`: Port 8081, `modell_id` `qwen3.8-27b-ninfer-2`, 98.304 Kontext/KV, sonst wie `ninfer`; Bedarf
  21.000 MiB geschätzt (beim ersten Start messen).
- DSH Desktop (`~\.dsh\profiles\desktop\cordis.patch.yml`): „NInfer 1 – FE (128K)“ (Antwortgrenze 8.192 → 16.384) und neu
  „NInfer 2 – Suprim (96K)“ (16.384); dazu IQ3_S-Anbieter 32.768 → 16.384, weil DSH die volle Grenze schickt und
  Verlauf (Verdichtung ab ~80 %) + Grenze sonst über den Kontext gingen.
- Tests: Zentrale 185 (14 neu), Werkstatt 225 grün.
- **Live geprüft (29.10.2026, nach dem Videoauftrag):** Zentrale neu gestartet; Pläne: `ninfer` → FE, `ninfer-2` →
  Suprim, beide ohne Freigaben. Beide über die Zentrale gestartet und bereit (8080/8081). Belegung: FE 22.286 MiB
  (NInfer 1, frei 2,3 GiB), Suprim 23.042 MiB = NInfer 2 **21.164 MiB** + Windows 1.878 MiB (frei 1,5 GiB, knapp unter dem
  Monitorpuffer von 2 GiB) → Bedarf auf 21.200 MiB gesetzt. Gleichzeitige Anfrage an beide (~380 Token ohne Denken):
  NInfer 1 43,6 tok/s, NInfer 2 50,4 tok/s (Wanduhr, inkl. Einlesen). Zuordnung in der Zentrale korrekt.
- **Video-Nebenbefund:** Flash-Next (Strata) bestellte selbst ein Video; der Auftrag wartete korrekt auf eine freie 3090,
  Flash-Next bot von sich aus Strata-Freigabe (mit Hinweis auf eigenes Sitzungsende) / Warten / Abbrechen an. Nach
  Saschas Freigabe rechnete der Clip auf der FE (`KI-Zentrale Titelbild\Video_00001_.mp4`, 5,2 s, 61,8 s). Lehre: Videos
  nicht von Strata-Agenten steuern lassen, sondern von DeepSeek (API) oder einem Modell, das die FE frei lässt.
- **Offen:** Push nach Saschas Go.

## Qwen3.8 27B unzensiert (abliterated, IQ4_XS) auf der RTX 3080 (29.10.2026, getestet)

Auftrag Sascha: „lad mal die unzensierte Fassung runter und installiere diese und teste auf der RTX 3080“ (gedacht als
Video-Steuerer, der die FE frei lässt). Datei `huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF`:
`Huihui-Qwen3.8-27B-abliterated-UD-IQ4_XS.gguf` (14.403.496.864 Bytes) + `mmproj-model-bf16.gguf` (931.145.888 Bytes), SHA-256
gegen die Hub-Angaben geprüft, `C:\LLM\models\Qwen3.8-27B-abliterated\`.
- Zentrale-Eintrag `qwen27-abl` (llamacpp, Port 8105, 3080 vor 3090, 96K, q8-Cache, Bildteil). Gemessen **18.240 MiB** nach
  dem Start, 18.525 nach Test → Bedarf 18.600 MiB, 2 GiB frei. DSH-Anbieter „Qwen 27B unzensiert – RTX 3080“ (96K, 16.384).
- Test live (`Projekte\Lokale-Wissensextraktion\nachweise\2026-10-29-qwen27-abliterated\`, gleiche Bausteine wie IQ3_S):
  Schreiben 38,7 tok/s, Einlesen 1.298 (8K) / 1.151 (34K) – gleich schnell wie IQ3_S, Karte 319 W/60 °C.
  Patiententext **besser als IQ3_S**: Warnzeichen richtig (Neurologie, Blase/Darm, Fieber/Gewicht; „Verstopfung“ als
  Darmzeichen unscharf), kein Sachfehler wie beim IQ3_S, ein Grammatikfehler in Lauf A („Das konzentrierte Starens“).
  Bild: Lesezimmer treffend beschrieben, Schwäche „Blätter kleben an der Scheibe“ selbst erkannt.
- Ablehnungsverhalten nicht eigens geprüft. Einordnung: als Video-Steuerer mit Bildern auf der 3080 geeignet;
  Fachtexte weiter nur geprüft.
- **Denkbudget** (Sascha: DSH dachte bis 5 min fürs Beurteilen eines Bildes): `--reasoning-budget 2048` im Eintrag.
- **MTP** (Sascha: „MTP würde ich trotzdem mal versuchen“): Die UD-IQ4_XS enthält den MTP-Kopf (`blk.64.nextn`,
  `qwen35.nextn_predict_layers` 1; die GSQ-RCO-IQ3_S nicht) → `--spec-type draft-mtp --spec-draft-n-max 3`. Gleicher
  Test, ohne Denken: Schreiben **+26 bis +57 %** (kurz 38,7 → 51,3; nach 8K 36,8 → 57,8; nach 34K 31,4 → 44,9;
  Patiententext 38,6 → 48,7; Bild 38,4 → 48,7 tok/s), Einlesen ~6 % langsamer (1.298 → 1.215). Speicher 19.560 →
  19.684 MiB (frei ~0,8 GiB, 34K-Lauf ohne Fehler) → Bedarf 19.700 MiB. Bleibt eingeschaltet. Belege
  `test_3080_ohne_mtp.json` / `test_3080_mit_mtp.json`.
- **Denkstufe „low“ als Standard** (Video IchBinFabian: Qwen 3.8 denkt ab Werk auf „high“, Sonnensystem 42 → 4 min;
  Sascha „1 und 2“): `--chat-template-kwargs {"reasoning_effort":"low"}`, Budget auf 4.096 als Notbremse. Prompt-Aufgabe
  (Joggerin im Regen, Denken an): low 25,7 s / 686 Denk-Wörter, high 29,3 s / 982 – bei kurzen Aufgaben kleiner
  Unterschied; beim Denken schreibt das Modell mit MTP 77–90 tok/s. **MTP mit 4 Vorschlägen** geprüft: kein Gewinn gegen
  3 (A 46,9 statt 51,3, nach 34K 47,4 statt 44,9), Speicher 19.836 statt 19.684 MiB → zurück auf 3. `denken.json`,
  `test_3080_mtp4.json`.
- **30.10.2026: Denkstufe beim Starten wählbar, kein Budget, 120K** (Sascha: „Schalter … ob ich low oder high verwende.
  Das Denkkontingent sollte nicht eingeschränkt werden … max. Kontextstufe für die 3080“). Eintrag mit `varianten`
  „Denkstufe niedrig (schneller)“ (Standard) und „Denkstufe hoch (gründlicher)“ – Auswahl „Starten mit“ in der Zentrale;
  `--reasoning-budget` entfernt. Die laufende Stufe liest die Zentrale aus der Kommandozeile (neues Variantenfeld
  `kennung`, z. B. `reasoning_effort:high`; `erfassung.py`, Anzeige im Detail), Test `test_denkstufe_waehlbar_und_erkannt`.
  **Größter Kontext** (`kontext_max.py`, Kontext je zu 90 % mit PLAN.md+STUDIO.md gefüllt, Windows-Zähler je Prozess
  „eigener“ und „ausgelagerter“ Grafikspeicher):

  | Kontext | Bildteil | Speicher nach Füllen | ausgelagert | Schreiben am Ende | Bild |
  |---|---|---|---|---|---|
  | 96K | Karte | 19.664 MiB | – (Grundwert ~380) | 31–36 tok/s | 2,8 s |
  | 112K | Karte | 20.234 MiB (Karte voll) | ja | – | – |
  | 128K | Karte | 20.238 MiB (Karte voll) | +840 MiB | 24–29 tok/s | – |
  | 112K | Prozessor | 19.172 MiB | – | 28,8 tok/s | 7,2 s |
  | 120K | Prozessor | 19.526 MiB | – | 30,0 tok/s | 6,7 s |

  → **120K mit `--no-mmproj-offload`** (Bildteil im Arbeitsspeicher, ~4 s mehr je Bild, Schreiben unverändert); 128K
  passt auch so nicht. Bedarf bleibt 19.700 MiB. DSH-Anbieter auf 120K / 24.576 Antwort-Token (Verdichtung bei ~80 %).
  Live über die Zentrale mit „hoch“ gestartet: Anzeige „Denkstufe hoch (gründlicher) · Port 8105 · RTX 3080“, 19.478 MiB;
  Prompt-Aufgabe 35 s, 1.030 Denk-Wörter, bis zum Ende gedacht (`stop`), 75,5 tok/s. Belege `kontext_max_*.json`.
- **30.10.2026: auf der RTX 3090 FE gegen NInfer gemessen** (Sascha: „Ja, messen“; Frage nach etwas Schnellerem als
  NInfer auf einer 3090). Dasselbe IQ4_XS mit MTP 3, 128K, Bildteil auf der Karte, von Hand auf Port 8199 (Platz
  angemeldet); NInfer 1 über die Zentrale, danach gestoppt. Gleiche Proben (`vergleich_3090.py`), Token/s:

  | Probe | Einlesen llama.cpp / NInfer | Schreiben llama.cpp / NInfer |
  |---|---|---|
  | kurz, 500 Token | – | 56,4 / 52,8 |
  | Zusammenfassung nach 8K | 1.383 / 907 | 61,5 / 55,8 |
  | nach 34K | 1.238 / 824 | 55,3 / 52,3 |
  | nach 72K (gesamt 82 / 112 s) | 1.018 / 706 | 44,0 / 46,0 |
  | Patiententext | – | 56,9 / 50,4 |
  | Denken high / low | – | 79,6 / 79,7 · low nur llama.cpp 94,5 |

  Speicher 21.052 MiB (samt Bildteil) gegen 22.286 MiB. FE bis 343 W / 80 °C bzw. 345 W / 86 °C (Gehäuselüfter von Hand
  voll). Qualität je eine Probe: beide brauchbar, beide mit Sprachfehlern, nicht belastbar. **Ergebnis:** llama.cpp liest
  45–50 % schneller ein, schreibt 5–13 % schneller, nach 72K und beim Denken gleich; dazu Denkstufe, Bilder bei 128K,
  weniger Speicher. NInfer kann Bilder nur mit `--vision` (im Eintrag aus; getestetes 3090-Profil laut
  `run-qwen38-vision.bat` nur 32K). Noch nicht in die Zentrale übernommen (Saschas Entscheidung).
- **Dazu Unsloth UD-Q4_K_XL** (nicht unzensiert; Sascha: „Erst Unsloth-Q4 testen“): auf Auftrag geladen nach
  `C:\LLM\models\Qwen3.8-27B\` (17,56 GB, SHA-256 = Hub, MTP-Kopf in der Datei). 128K auf der FE nur mit Bildteil im
  Arbeitsspeicher: 22.760 MiB. Schreiben 54,6 / 54,6 / 53,5 / 41,9 Token/s (kurz / nach 8K / 34K / 72K), Patiententext
  53,0, Denken high 77,9; Einlesen 1.356 / 1.210 / 994 – also 3–11 % langsamer beim Schreiben als das IQ4_XS, so schnell
  wie NInfer, Einlesen wie IQ4_XS. Bild 9,6 s bis zur ersten Antwort. Patiententext in der einen Probe der beste
  (Warnzeichen vollständig); Bild bis auf „offenes Fenster“ richtig. Lauf überschnitt sich mit der FanControl-Kalibrierung
  der Lüfter-Session (Temperaturen nicht vergleichbar). Details im Nachtrag der `auswertung.md`.
- **Eintrag `qwen27-unsloth` gebaut** (Sascha: „Ja, bauen lassen“). Spec von Claude, gebaut von Codex Terra (max) im
  Worktree `C:\Worktrees\ki-zentrale-qwen27-unsloth` (Branch `ki-zentrale/qwen27-unsloth-20261030`, nicht committet),
  2,5 min, keine Nachbesserung, keine Abweichung: nur `config.json` (Port 8106, `feste_karte` 0, 128K,
  `--no-mmproj-offload`, MTP 3, Varianten low/high mit `kennung`, Bedarf 23.000 MiB) und Test
  `test_unsloth_q4_fest_auf_der_fe` + `test_ports_der_eintraege_sind_eindeutig`; kein Python-Modul geändert. Diff von
  Claude gelesen, Tests selbst gefahren (Zentrale 188 OK), per `git apply` in `main` übernommen. **Live:** Zentrale neu
  gestartet; Plan „RTX 3090 FE, 23.000 MiB, genug Platz“; bereit nach ~12 s, 22.716 MiB, Anzeige „Denkstufe niedrig
  (schneller) · Port 8106 · RTX 3090 FE“; Text „OK“ in 0,5 s, Bild 11,2 s (erstes Bild, richtig: Leseplatz, Tee, Laub vor
  dem Fenster), danach 22.756 MiB; über die Zentrale beendet, Port frei. DSH-Anbieter „Qwen 27B Q4 – FE (128K)“
  (`qwen27-unsloth-fe`, 128K, Antwort 26.214) in `~\.dsh\profiles\desktop\cordis.patch.yml`. Belege
  `Projekte\Lokale-Wissensextraktion\nachweise\2026-10-30-qwen27-3090-vergleich\` (`auswertung.md`).

## Test 29.10.2026: H3-„Realismus-Rezept“ aus einem YouTube-Kommentar (abgebrochen; Befund: DMAD nicht für Sprache)

Anlass: Kommentar unter „MiniMax H3 Singularity V2 vs V1.3“ (The AI Brief): Startbild aus Krea2 mit Haut-LoRA, H3 ohne
Turbo, 1,5 MP, Euler, Planer beta, 25 Schritte, Realism-LoRA. Krea2 (Lizenz offen) und Singularity (abgelehnt 04.10.)
nicht geprüft. Auftrag Sascha „Ja, testen“. Skript im Sitzungsordner (nicht im Repo): Studio-Ablauf `video_graph`, direkt an
ComfyUI 1, Platz angemeldet, Modell FE / Text-Encoder+VAE Suprim, Startbild `Werkstatt-Abnahme/Bild_00136_.png` (Qwen
Turbo, `video169`), Sprech-Prompt Therapeutin, Realism-LoRA und schnelle Aufmerksamkeit an, 960×544, 5 s, Nummern 11/12.

| Variante | Rechenzeit (n11 / n12) | Dateien |
|---|---|---|
| A DMAD 4 Schritte (Studio „Schnell“) | 71,7 / 53,7 s | `Video-Real-A-n11_00001_`, `…-n12_…` |
| B 20 Schritte, res_multistep/simple („Beste“) | 202,8 / 237,6 s | `Video-Real-B-…` |
| E 25 Schritte, Euler/beta (Rezept) | 313,7 / 288,6 s | `Video-Real-E-…` |

- **Abgebrochen** nach E (Sascha: keine Stunde Grafikkarte): C (1344×768) lief an und wurde unterbrochen, D (1632×928 ≈
  1,5 MP) nie gerechnet. Lehre: Läufe über ~15 min nur mit ausdrücklich bestätigter Dauer, teure Varianten erst nach einem
  Vorergebnis. ComfyUI gestoppt (/interrupt, gewartet bis die Warteschlange leer war), abgemeldet, Speicher freigegeben.
- **Standbilder** (Gesicht bei 0,2 / 2,5 / 4,8 s, gleiche Anzeigegröße, plus Vollbild): A, B und E praktisch gleichwertig –
  matte Haut, kein Plastikglanz, Gesicht erkennbar; bei allen dieselben sehr weißen, gleichmäßigen Zähne. E zeigt keinen
  sichtbaren Vorteil gegenüber B oder A, kostet aber das 4- bis 6-Fache von A. Die Grenze ist die Auflösung: Das Startbild
  hat deutlich mehr Poren und feine Falten als jedes Videobild bei 960×544 (dort weicher, auf der Stirn Farbstufen).
- **Hörprobe Sascha:** „Bei A ist der Sound voller Hall wie in der Toilette, und auch der Mund ist falsch von innen.“
  B und E klingen messbar gleich (−13,4/−12,3 LUFS, gleiche Helligkeit), A ist rund 4 dB leiser. Meine erste Deutung der
  Messung („A trockener“) war falsch: Hall zeigt die spektrale Flachheit nicht. Lehre: Sprechszenen mit dem Ohr abnehmen;
  der DMAD-Test vom 11.10. (Stufe 3s) hatte nur Haut, Bewegung und mit Whisper die Wörter geprüft, „Lippen nicht geprüft“.
- **Umgestellt (Auftrag Sascha „Ja, umstellen“):** Skill `bild-video-studio`, `scripts\studio.py`: neue Funktion
  `video_standard` – Videos aus Text/Bild mit `<d>` im Prompt standardmäßig `beste` (20 Schritte), ohne Sprache weiter
  `schnell` (DMAD), mit Referenz `schnell_beste`; bei ausdrücklich `--qualitaet schnell` und Sprache ein Hinweis. Gebaut von
  DeepSeek V4.1 Flash (DSH-Lauf `videostandard-sprache-20261029`, 74 s, 0,01 USD, nur der Python-Aufruf außerhalb des
  Ordners); abgenommen: Diff gelesen, `py_compile`, `video --help`, `cmd_video` mit Attrappe statt Werkstatt in fünf Fällen
  (Sprache Text/Bild → 20, ohne Sprache → 4 + DMAD, Referenz → 8 + acc8, `schnell` + Sprache → Hinweis). Oberfläche
  (`werkstatt\config.json`): „Schnell“ – „nicht für Sprache (Stimme hallt, Mund innen falsch)“, „Beste“ – „für Personen,
  die sprechen“ (Standard der Oberfläche war schon „Beste“); Werkstatt-Tests 225 OK, Werkstatt neu gestartet, Texte live.
  STUDIO.md (Qualitätsstufen, LoRA-Tabelle, „Videos im Detail“, Abschnitt 8) und SKILL.md nachgezogen.
- Ungeprüft: höhere Auflösung, Whisper, Szenenfolge/Weiterführen mit Sprache (rechnen mit Turbo-LoRA bzw. 8 Schritten,
  nicht DMAD). Suprim-Videotest (Video ganz auf der Suprim trotz Ultrawide-Monitor) vorbereitet, nicht gerechnet.

## Vorgemerkt für 31.10.2026: zwei Studio-Tests (Dateien geladen, nichts gerechnet)

Auftrag Sascha 30.10.2026: „Downloaden aber nicht starten. Dieses Test und das Video vorher beide festhalten. Machen
wir morgen.“ Vor dem Rechnen: FanControl erreicht die Grafikkarten seit dem Abschalten der 3080 nicht mehr (Notreserve
über die Fühler der Hauptplatine) – erst PC neu starten oder Gehäuselüfter von Hand hoch. Dauer vorher bestätigen
lassen (Läufe über ~15 min), erst ein Clip, dann fragen.

Dateien (Download 30.10.2026, je SHA-256 gegen Hugging Face geprüft, erst danach umbenannt; Ordner `ComfyUI\models`):

| Datei | Ordner | Größe | Test |
|---|---|---|---|
| `open_h3_regenerate_2k_lora.safetensors` | `loras` | 12,45 GB | A |
| `minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors` | `latent_upscale_models` | 0,69 GB | A |
| `sharp_curve_branches.safetensors`, `lora_config.json`, `module_ranks.json`, `MERGE_VERIFY.json`, README, NOTICE, Lizenzen | `open_h3_regenerate` (eigener Ordner, ComfyUI liest ihn nicht) | 1,24 GB | A |
| `Minimax-h3_Singularity_ref2va_v2_pruned_int8.safetensors` | `diffusion_models` | 20,97 GB | B |

### Test A: Open-H3-Regenerate-2K – Videos hochskalieren

Quelle: YouTube `T98RBlMNwhY` (AIQUEST, 30.10.2026), Modellseite `Efficient-Large-Model/Open-H3-Regenerate-2K`,
Projektseite `nvlabs.github.io/Sana/Open-H3-Regenerate-2K`. Schließt die Lücke „Video-Hochskalieren fehlt dem Studio“
(Bewertung 27.10.2026, „Generate 4K AI Videos on a 6GB GPU?“), diesmal aus vertrauenswürdiger Quelle (NVIDIA).

- **Was es ist:** eine Refiner-LoRA (auf scharfen Clips und verschlechterten Kopien trainiert, H3 bleibt eingefroren),
  zusammengeführt mit LightX2V FL2VA Turbo v1.2 und LMS Sharp (Rang 576, 312 Schichten, FP32). Dazu 50 „Sharp“-Zweige
  (AdaLN), die eine 8-D-Zeitkurve aus `adaln_t_table` lesen – laut `lora_config.json` aus genau unserem
  `minimax_h3_ref2va_pruned_int8_convrot` (Comfy-Org). Ablauf: Entwurf kodieren → Latent mit dem 3D-Conv-Hochskalierer
  auf die Zielgröße → auf σ 0,909 neu verrauschen → 3 Euler-Schritte (0,909 → 0,857 → 0,667 → 0), CFG 1 → dekodieren.
  Ziel 768p, 1080p, 2K oder 4K; 5–15 s in einem Durchgang. Lizenz wie H3.
- **Angaben:** 5 s auf 2K in 22 s (B200, optimiert) bzw. 87 s (Standard); Blindtest 87 % für die offene Fassung gegen
  die MiniMax-API. Im Video (2 × T4, 2 Schritte „Fast“): 720p 5–7 min, 1080p 13–20 min, 2K über 30 min. H3-Entwürfe
  deutlich sauberer (Gesichter, Fernaufnahme), echtes unscharfes Video nur mäßig; erfindet Details (Flecken im Fell).
- **Nicht geladen:** `vae_fast` (6,5 GB, schneller Decoder aus StreamRender-H3, vermutlich nicht mit Kernknoten) und
  `base_model/` (haben wir in Comfy-Form).
- **Vor dem Rechnen klären:** Lädt ComfyUI 0.37 die LoRA (Schlüsselformat) auf unserem INT8-FL2VA-Modell? Lassen sich
  die Sharp-Zweige mit Kernknoten nutzen, oder fehlen sie? Latent-Hochskalierer über `LatentUpscaleModelLoader` (den
  Ordner kennt 0.37) oder Bildweg (fertiges Video vergrößern und neu kodieren – für Studio-Videos naheliegend)? Was
  passiert mit dem Ton? Passt 1080p auf eine 3090?
- **Testplan:** zwei vorhandene Studio-Videos 960 × 544 auf 1080p, 3 Schritte – eine Sprechszene in der Halbtotale
  (etwa `Video-Real-B-…` vom 29.10. in „Werkstatt-Abnahme“) und ein Raum ohne Personen. Prüfen: Gesicht wie im
  Original, Lippen synchron, erfundene Details, Zeit und Speicher auf der Suprim.
- **Erster Clip gerechnet (05.11.2026, Auftrag Sascha „Ok dann starten“):** Sprechszene `Video-Real-B-n11_00001_`
  (960 × 544, 124 Bilder) auf 1920 × 1088, Ergebnis `Hochskalieren-Test/Real-B-n11-1080p_00001_.mp4` (ohne Begleitdatei,
  direkt an ComfyUI mit Anmeldung `bild-video`).
  - **Weg mit Kernknoten:** Die LoRA (Diffusers-Aufbau) lädt ComfyUI nicht direkt; umgerechnet nach
    `models\loras\open_h3_regenerate_2k_comfy_bf16.safetensors` (9,4 GB): q/k/v als Blockdiagonale auf `qkv_proj`,
    `fc1`-Hälften getauscht ([gate; value], belegt in diffusers `convert_minimax_h3_gated_ff`), Sharp-Zweige als LoRA auf
    `adaln_proj.linear` (Eingang ist dort die 8-D-Kurve); Delta-Fehler bf16 0,05–0,07 %. Der H3-Latent-Hochskalierer hat
    in 0.37 keinen Lader – stattdessen Bildweg: Bilder lanczos ×2 → H3-VAE kodieren (`LTXVConcatAVLatent`) → σ 0,909375
    verrauschen → 3 Euler-Schritte (ManualSigmas), CFG 1, ref2va INT8 + LoRA; Ton als Führung (`MiniMaxH3AddGuide`).
    Skripte im Scratchpad (`lora_umrechnen.py`, `hochskalieren.py`).
  - **Zeit/Speicher:** 373 s mit Laden (Prozess 1: Modell FE, VAE/Text-Encoder Suprim); FE-Spitze 23,8 GiB, dabei rund
    7 GiB in den gemeinsamen Speicher ausgelagert; Suprim 7,3 GiB.
  - **Bild:** deutlich schärfer (Haare, Haut, Augen), Bildaufbau, Bewegung und Mundformen wie im Original. Aber das
    Gesicht ändert sich: glatter und jünger, Falten fast weg – eher „dieselbe Frau zehn Jahre jünger“ als nur schärfer.
  - **Ton:** Original bleibt erhalten (Korrelation 0,98, 4,5 ms Versatz durch die Ton-VAE, etwas lauter).
- **Zweiter Clip (05.11.2026, „Ja, Raum rechnen“):** Kamerafahrt `Video_00022_` (Behandlungsraum ohne Personen) →
  `Hochskalieren-Test/Raum-22-1080p_00001_.mp4`, 369 s mit Laden, FE 23,8 GiB (8,6 GiB ausgelagert), Suprim 7,4 GiB.
  Viel schärfer (Fensterkreuze, Bäume, Kissen, Dielen), aber Inhalt geändert: Monstera wird Palme, auf dem Tisch eine
  Pflanze statt Kerze, Beistelltisch anders bestückt, Kamerafahrt gegen Ende leicht anders.
- **Zwischenbefund:** Schärfe wie versprochen, aber bei σ 0,909 ist es ein Neurechnen nach Vorlage, kein treues
  Hochskalieren – Gesichter jünger, Gegenstände getauscht. Fürs Studio so nicht einbauen; offen wäre ein Versuch mit
  niedrigerem Start-σ (näher am Original, weniger scharf). Entscheidung Sascha.

### Test B: Singularity V2 gegen unser H3

Quelle: YouTube `MeedlTF1S4c` (Viper AI Vault, 30.10.2026): Singularity V2 und H3, beide gekürzt in 8 Bit (21 GB), auf
einer 3090; 5 Szenen mit gleichem Startbild, Prompt und Nummer, 12 s, 1376 × 768, 8 Schritte mit der 4-Schritt-Turbo-LoRA.
Ergebnis nach erfüllten Prompt-Aktionen: Singularity 4, H3 2 (Stockduell, Samurai, Pantomime gewonnen, Feuerdrache
verloren, Rennen gleich). Tempo gleich (Median 21:27 / 21:09 min je Clip), Spitze ~24 GB; W4A8 (11,8 GB) spart nur
Download. Kauderwelsch in Sprechpausen (Hugging-Face-Diskussion 38: ohne Turbo, ungekürzt, mehr Schritte) nicht
nachgestellt. Je ein Lauf, laut Autor kein Benchmark.

- **Am 04.10.2026 abgelehnt** (Community-Mischung, nur Werbeangaben; „Nochmal“ alter Videos wäre nicht mehr gleich). Neu
  ist ein unabhängiger Vergleich. Eine Übernahme ginge nur für neue Aufträge (wie bei INT8); alte Videos rechnen
  „Nochmal“ weiter mit dem bisherigen Modell.
- **Modellkarte:** Fusion aus ref, fl und „b25-49“, für Text, Bild, Referenz und Video zu Video; weniger Hautglanz,
  Gesichter in der Totale, Action, Kamera, Prompttreue (Werbeangaben). Lizenzangabe Apache-2.0; als H3-Ableger gilt
  die H3-Lizenz.
- **Testplan** (960 × 544, 5 s, gleiche Nummer, Singularity statt `fl2va` bzw. `ref2va`), etwa 20 min GPU:
  1. Sprechszene mit „Beste“ (20 Schritte ohne Turbo – genau die Lage aus Diskussion 38): Pausen anhören, Whisper.
  2. Hintergrund ohne Sprache mit DMAD: wirkt DMAD auf dem Finetune noch?
  3. Referenz-Video mit 8 Schritten und PDD-LoRA.

## Qwen3.5-4B-3D-Coder in der Zentrale, getestet und mit dem 27B verglichen (01.11.2026)

Auftrag Sascha 01.11.2026: „Such mal das Modell und lad es runter.“ Anlass: YouTube `7u129MEZ6-0` (Ray Codes, 29.10.2026)
und `1J9vV8QY8WM` (Shaown Ships AI, 01.11.2026).

- **Was es ist:** unabhängiges Finetune von Qwen3.5-4B durch CCORE (`ccore/Qwen3.5-4B-3D-Coder`, keine offizielle
  Qwen-Fassung, „early preview“, Training läuft weiter). Schreibt interaktive Three.js-Szenen als eine HTML-Datei, laut
  Autor auch allgemein brauchbar für Code. Apache 2.0; Trainingsdaten `ccore/ThreeJS-3D-Scenes` (MIT, 4.146 Beispiele
  mit Denkspuren). Stand der Gewichte: Checkpoint 27.10.2026, Repo-Commit `196c03f` (30.10.2026).
- **Dateien** in `C:\LLM\models\Qwen3.5-4B-3D-Coder\` (SHA-256 gegen Hugging Face geprüft):

  | Datei | Größe | SHA-256 (Anfang) |
  |---|---|---|
  | `Qwen3.5-4B-3D-Coder-Q8_0.gguf` | 4,48 GB | `c30b0262…` |
  | `mmproj-Qwen3.5-4B-BF16.gguf` (Bildteil, unverändert aus `lmstudio-community/Qwen3.5-4B-GGUF`) | 0,68 GB | `ae08d9d7…` |
  | `Qwen3.5-4B-3D-Coder_Technical_Report.pdf` | 1,3 MB | `49758364…` |

  Dazu README, LICENSE, `chat_template.jinja`. Nicht geladen: Q4_K_M (2,7 GB; bei 20/24 GB je Karte kein Grund für die
  gröbere Fassung) und die FP16-Safetensors (9 GB).
- **Download-Befund:** Hauptchat und ein Seiten-Chat haben gleichzeitig in dieselbe Q8_0-Datei geladen → 9,7 MB zu groß,
  Prüfsumme falsch. Beide neu geladen (einmal als `.part`), beide Ergebnisse richtig, das doppelte gelöscht. Lehre: vor
  einem Download prüfen, ob schon einer in den Ordner läuft; immer erst `.part`, prüfen, dann umbenennen.
- **Einstellungen laut Modellkarte:** Temperatur 0,6–0,8, Top-P 0,90–0,95, Top-K 20–40, Wiederholungsstrafe 1,0; MTP aus
  (in LM Studio sonst Endlosschleife). Systemprompt: nur das Three.js-Kernmodul 0.160.0 von cdnjs, keine Addons,
  Kamerasteuerung selbst schreiben. Getestet mit llama.cpp b11889, 64K Kontext, q8-Cache, `--parallel 1` (hier liegt
  b11838). Bekannter Fehler: doppelt deklarierte Variablen (JS-Fehler; ein Durchgang mit Suchen/Ersetzen hilft).
  Keine Denkstufen: die Vorlage kennt nur `enable_thinking` an/aus (an = Standard).
- **Angaben aus den Videos (ungeprüft):** 95 % „strukturelle Genauigkeit“, ganze Szene in 8–30 s. In deren Test: Straße
  endet im Nichts, Asteroid nur ein Kristall, Unterwasserlicht zu hell – sonst stimmige, bedienbare Szenen.
- **Herkunft laut technischem Bericht:** Trainingsszenen von MiniMax M3.1 Flash erzeugt (DeepSeek-Daten früh verworfen).
  Stil wie OpenAI (Saschas Eindruck „sieht aus wie Sol“); in einer Denkspur steht wörtlich „Desired oververbosity 5“ –
  vermutlich über MiniMax geerbt, nicht belegt.
- **Zentrale-Eintrag** `qwen35-3d-coder` (Sascha: „Ja, Eintrag + Test“): Art `llamacpp`, llama.cpp b11838, Port 8107,
  `karten` RTX 3080 vor RTX 3090, Bildteil auf der Karte, q8-Cache, Sampling der Modellkarte als Servervorgabe
  (0,7 / 0,95 / 20 / 1,0), kein MTP. Kontext erst 64K, dann 128K (Sascha: „ist doch genug Platz da“). Test in
  `zentrale\tests\test_llamacpp.py`; 189 + 225 Tests grün.
- **Gemessen auf der Suprim** (RTX 3080 war aus, FE unberührt): bereit nach 4–5 s; 64K ~7.060 MiB nach dem Start, Spitze
  ~7.400; 128K ~8.340, Spitze ~8.700 → Bedarf 9.000 MiB. Schreiben 103–121 Token/s, Einlesen kurzer Prompts
  550–1.780 Token/s. Auf der 3080 noch nicht gemessen (erwartet etwas langsamer, passt mit viel Luft).
- **Testszenen** (Systemprompt der Modellkarte; `C:\Workstation\Arbeitsmaterial\3D-Coder-Test\`, je `.html`, `.json`,
  `.antwort.md` mit Denken):

  | Lauf | Zeit / Token | Ergebnis |
  |---|---|---|
  | Turm (Beispiel des Autors) | 186 s / 22.453 | läuft fehlerfrei, Radar und Leuchtfeuer drehen; Glaskabine steht auf Stelzen neben dem Turm statt darauf |
  | Hochstraße | 237 s / 27.823 | läuft, Doppeldeck mit Schild; Startansicht steckt in einem Hochhaus, Autos laufen ohne Rücksprung (nach ~10 s alle unsichtbar), je zwei Spuren liegen übereinander |
  | Praxisraum (Voxel) 1 | 284 s / 32.768 | **kein HTML**: Endlosschleife im Denken (eine Zeile 1.207-mal) |
  | Praxisraum 2 | 158 s / 18.317 | stimmiger Raum (Liege, Lampe, Fenster mit Pflanzen, Hanteln); Spiegel außen an der Wand, Gymnastikball ein Würfel |
  | Praxisraum 3, `presence_penalty` 1,5 | 299 s / 32.768 | **kein HTML**: keine Schleife, aber Code im Denken ausgeschrieben, Grenze kurz vor der Antwort |
  | Praxisraum 4, 128K, 65K Antwortgrenze | 634 s / 65.536 | **kein HTML**: Endlosschleife (Zeilenblock 76-mal) |

  Ergebnis: 3 von 6 Läufen liefern eine Szene, alle drei ohne JS-Fehler und bedienbar, jede mit sichtbaren Logikfehlern.
  Mehr Platz hilft gegen die Schleifen nicht; die Wiederholungsstrafe auch nicht erkennbar. Brauchbar für schnelle
  Entwürfe mit 1–2 Wiederholungen, nicht verlässlich.
- **Vergleich mit Qwen3.8 27B** (NInfer 2 auf der Suprim, Sascha: „lass mal die FE in Ruhe“; Unsloth Q4 ist fest auf der
  FE und passt mit 128K nicht neben den Monitor), Hochstraße mit identischem Prompt: 785 s / 55.394 Token (127.000 Zeichen
  Denken), 71 Token/s, Spitze 23.680 MiB, nur das Kernmodul, keine JS-Fehler. Gute Startansicht über den ganzen
  Straßenzug, zwei Decks auf Pfeilern, Autos auf beiden Decks auch nach 25 s, Dachgärten und Balkone; einziger Fehler:
  ferne Skyline-Blöcke wirken schwebend (Boden endet vorher). **Das 27B löst die Aufgabe deutlich sauberer, braucht aber
  gut dreimal so lang und fast dreimal so viel Grafikspeicher.** Nur eine Szene verglichen.
- **Vergleich mit Flash-Next** (Strata, beide 3090, Sascha: „starte mal und mache den gleichen prompt“), Hochstraße mit
  identischem Prompt, 65.536 Token Antwortgrenze:
  - **IQ3_XXS** (128K, Standard): bereit nach 34 s, 447 s / 57.688 Token (163.000 Zeichen Denken), 130 Token/s, keine
    JS-Fehler. Der dichteste Straßenzug: zwei echte Decks (10 und 20 m) mit eigenen Pfeilern, viele Autos auf mehreren
    Spuren, die richtig im Kreis fahren, Gehwegbäume, Dachgärten, Tunnelmund im Gebäude an beiden Enden. Schwächen:
    Startansicht zwischen den Türmen, Stadt auf einer schwebenden Platte, keine Ansichtsknöpfe.
  - **Q4** (UD-IQ4_XS, 128K): bereit nach 43 s, RAM frei 9,9 GB. 713 s / 65.536 Token, 92 Token/s, **kein fertiges
    HTML**: keine Schleife (1.024 von 1.038 Denkzeilen verschieden), aber erst ein ganzer Entwurf im Denken (158.000
    Zeichen), dann eine aufwendigere Szene (Schilderbrücken „EXPWY E1“), abgeschnitten nach 39.000 Zeichen Code.
  - Last dabei (Q4-Lauf): FE 83 °C / 187 W / 56 %, Suprim 63 °C / 271 W / 45 % – deutlich ruhiger als ein dichtes 27B
    allein auf einer Karte (Saschas Beobachtung). Die FE ist bei 187 W auffällig warm (FanControl ohne GPU-Werte seit
    dem Abschalten der 3080?).
  - Rangfolge bei dieser Szene: Flash-Next IQ3_XXS ≈ 27B > 4B; Flash-Next ist dabei am schnellsten fertig (7,5 min).

## Arbeitsspeicher von Strata nachgemessen (01.11.2026)

Anlass: Sascha hat nach dem Schließen anderer Programme oft nur ~45 GiB frei und fragte, ob die RAM-Prüfung (IQ3 42,
Q4 40 GiB) 1–2 GiB zu streng ist. Gemessen über die Zentrale (verfügbar = `ullAvailPhys`):

| Fassung | verfügbar vorher | verfügbar geladen | strata.exe Arbeitssatz | Prüfung |
|---|---|---|---|---|
| Q4 (`--resident-budget-gib 32`) | 48,5 GiB | 8,7–9,9 GiB | 35,8 GiB | 40 GiB |
| IQ3_XXS 128K (ohne Rahmen) | 48,0 GiB | 3,7 GiB | 44,9 GiB | 42 GiB |

Befund: IQ3 lädt ohne Rahmen alle Experten fest in den RAM („pinned arena“, Strata-Bench
`bench\results\2026-10-01-iq4xs-64gb`), obwohl 84 % davon auf den Karten liegen; die Prüfung mit 42 GiB liegt schon unter
dem echten Bedarf. Senken wäre falsch. Hebel stattdessen: ein Rahmen wie bei Q4 (Engine kann ihn seit 0.1.40 auch mit zwei
Karten). Ungetestet für IQ3: RAM-Bedarf und Tempo mit Rahmen.

**Entscheidung (Sascha: „ja mach das bitte, dann könnte ich es auf jeden Fall häufiger nutzen“): Q4 ist Standard.**
- `config.json`: `standard` von `128k` zu `q4`; IQ3-Varianten heißen jetzt „IQ3_XXS · schneller · 128K · mit Bildern“ und
  „IQ3_XXS · 256K · ohne Bilder“ (vorher „128K Kontext · …“, das passte auch auf Q4). Untertitel und `varianten_grund`
  nachgezogen. Tests angepasst (Standard, RAM-Meldung 40,0 GiB, IQ3-Starttests mit `variante='128k'`): 189 + 225 grün.
- Vorher geprüft: DSH Desktop und Headless (`.dsh\profiles\*\cordis.patch.yml`) und Hermes (`config.yaml`) schicken
  `qwen3.8-flash-next-iq3_xxs`, 128K, Bilder; Chat-App kennt beide Namen; `recherche-lokal` startet schon mit
  `variante: 'q4'` und Namen `qwen3.8-flash-next`; `watch`-Rohfassung nutzt den Q4-Namen. Keine Änderung dort nötig.
- Live: Zentrale neu gestartet, Start ohne Variante → Q4 (bereit nach 45 s, verfügbar 48,7 → 8,2 GiB). Anfrage mit dem
  DSH-Namen `…iq3_xxs` und mit dem Q4-Namen: beide beantwortet von Q4, richtig.
- Die 128K sind eine Einstellung (`--max-context 131072` in `strata-unsloth-ud-iq4_xs-2gpu-128k.json`), keine Grenze des
  Modells (256K gibt es mit IQ3). Q4 mit 256K ist nicht eingerichtet und nicht gemessen (Sascha hätte gern 128K/256K
  zur Wahl).

**Startoption „Q4 · 256K · mit Bildern“ (Sascha: „Ja, einrichten“).** Neue Strata-Einstellung
`C:\LLM\runtimes\Strata\strata-unsloth-ud-iq4_xs-2gpu-256k.json` = Kopie der Q4-128K-Datei mit `--max-context 262144`
und eigener Logdatei. Laut Strata-Doku (`docs\BATCHING.md`) hält `--kv-resident 32768` nur ein 32K-Fenster des
Kontextspeichers auf der Karte, der ganze Kontextspeicher liegt im RAM (~1,6 GB je 128K) – Grafikspeicher gleich,
Bilder bleiben. Variante `q4-256k` in `config.json` (`ram_bedarf_gib` 42), Test in `test_varianten.py`; 189 Tests grün.
Gemessen: bereit, `max_context` 262.144, Bilder an; strata.exe 35,5 GiB; Grafikspeicher 23,4 + 23,5–23,9 GiB; RAM
verfügbar während langer Läufe mindestens 5,8–6,9 GiB (einmal 3,6 GiB, während 3D-Seiten im Browser liefen);
96–119 Token/s. Eine Hochstraßen-Szene mit 90.546 Ausgabe-Token lief durch (mit 128K vorher abgeschnitten).

## Prompt-Iteration: Flash-Next Q4 · 256K repariert und verbessert seine Szene selbst (01.11.2026)

Auftrag Sascha: Hochstraße mit Q4 256K neu bauen; Fehler soll das Modell selbst finden (Hinweise nur bei Bedarf),
dann bis zu 5 Durchgänge, die die Optik nur per Prompt verbessern; Prompt und Ergebnis jeweils festhalten (als Ziel
gesetzt: fertig nach 5 Durchgängen oder wenn nur Unbrauchbares kommt). Vollständiger Verlauf mit allen Prompts im
Wortlaut, Messwerten und Bildern: `C:\Workstation\Arbeitsmaterial\3D-Coder-Test\VERLAUF.md` (Prompts in `prompts\`,
Bilder in `bilder\`, Endstand `hochstrasse-q4_endstand.html`). Skripte nur im Sitzungs-Scratchpad.

- Erstfassung (909 s, 90.546 Token) startete nicht: drei Fehler (Name aus anderer Funktion, Schleifenvariable =
  Liste, Objekt ohne Material). **Selbstkorrektur nur mit dem Symptom** „hängt im Ladebildschirm“: läuft (771 s).
- 5 Verbesserungen (337–613 s je Runde): heller Tag, Startansicht, kompakter Text; Stein- und Glasfassaden, Läden mit
  Markisen, Fußgänger; Umgebung, Straßenkamera, Höhenanzeige, Laternen; Straßenraster, Schatten unter den Decks,
  Ampeln, Ladenschilder, Kontaktschatten; freie Straßenkamera, Bildrate zurück auf 60 (Luft), Cinema Tour.
- Hilfe gebraucht: einmal eine Fehlermeldung im Wortlaut (NaN), einmal Ursache + Fundstelle (Nebel/Bodenfläche,
  Kamera `VIEWS.floor` – allgemein formuliert scheiterte das zweimal), einmal nur die selbst angezeigte Fehlermeldung
  nach einem Absturz in V4. Rechenzeit gesamt ≈ 69 min.
- Lehren: Selbstreparatur funktioniert gut, wenn das Modell sein eigenes Ergebnis zurückbekommt (nur letzte Fassung
  mitschicken, Kontext 24–28K). Konkrete Fundstellen wirken sofort, allgemeine Wünsche bei Kamera/Licht nicht. Beim
  Prüfen die Kamerafahrt abwarten (Vorschaufenster im Hintergrund ist gedrosselt, ~20 s) – zwei meiner Befunde waren
  sonst falsch.

## Prompt-Iteration 2: Arche-Noah-Simulation mit Flash-Next Q4 · 256K (01.11.2026)

Auftrag Sascha (als Ziel): nach der Hochstraße neuer Prompt „Arche Noah Simulation“, wieder 5 Durchgänge, gleicher
Ablauf. Verlauf mit allen Prompts, Messwerten und Bildern: `C:\Workstation\Arbeitsmaterial\3D-Coder-Test\arche-noah\
VERLAUF.md` (Prompts `prompts\`, Bilder `bilder\`, Endstand `arche_endstand.html`).

- Erstfassung (668 s, 66.315 Token): schwarzer Bildschirm. Lauffähig erst nach drei Reparaturen: ohne Hinweis
  (Oberfläche erschien), mit Fehlermeldung (doppelte Variable), mit Shader-Meldung + Symptom (Wasser unsichtbar,
  Bord-Zähler 0).
- 5 Verbesserungen (506–655 s): Plankendach, größere Tiere, Pfützen; Regenbogen und Kamera (nach Ursache + Werten),
  Arche auf Gestell, Noahs Familie; helles Holz, Wellen mit Schaum, Laternenlicht, gefleckte Giraffen; Land ganz unter
  Wasser, Rampe eingezogen, Tiere ziehen aus (nach Absturz in V4 mit Fehlermeldungen selbst repariert); Blitzstrahl,
  grasende Tiere, Sonnenstrahlen, Schlussvers „I do set my bow in the cloud – Genesis 9:13“ (in V5 brach ab „The
  Covenant“ jedes Bild an den Sonnenstrahlen ab – abgefangen, nur in Echtzeit sichtbar –, mit der Meldung selbst
  repariert; danach ganze Simulation in Echtzeit fehlerfrei, Schlussvers erscheint). Endstand von Sascha abgenommen
  (01.11.2026).
- Rechenzeit ≈ 92 min. Lehren wie bei der Hochstraße; dazu: Fehler, die erst zu einem bestimmten Zeitpunkt auftreten
  (Blitz, Sonnenstrahlen), und in `try/catch` abgefangene Fehler sieht man nur, wenn man die Stelle wirklich laufen
  lässt. Verlässliche Prüfung: Edge headless mit eigenem Profil über die DevTools-Schnittstelle (Node aus
  `C:\LLM\runtimes\node-v24.22.0-win-x64`), ganze Simulation bei 4×, alle Konsolenmeldungen mitschreiben – das
  Vorschaufenster im Hintergrund zeichnet kaum.
- RAM: Während Flash-Next rechnet und 3D-Seiten im Browser offen sind, fiel der verfügbare Arbeitsspeicher bis auf
  2,7 GiB und die Suprim auf 24,2 GiB – Vorschau-Tab während der Rechnung auf eine leere Seite stellen.
- **Ideen für die Praxis** (an Sascha, nicht gebaut): Heimübung als drehbare 3D-Animation zum Mitgeben, vereinfachtes
  Erklärmodell (LWS, Knie) fürs Tablet, Praxis-/Trainingsfläche als Voxel-Rundgang. Bei Bewegung und Anatomie ist der 4B
  am schwächsten; schematisch bleiben und prüfen.

## Unzensiert-LoRA als weiterer Weg für neue Bilder (03.11.2026)

Auftrag Sascha („als weiteren Pfad für die Image-Generierung einbauen“) nach dem Hugging-Face-Repo
`abenzerps/Qwen-Image-2.1-Uncensored-Quantized`. Das Repo bietet Qwen-Image 2.1 als GGUF/FP8/INT8/NVFP4/MLX; Text-Encoder
und VAE darin sind byte-gleich mit unseren Comfy-Org-Dateien. Statt 7,3 GB Modell nur die beiliegende LoRA geladen
(`qwen-image-2.1-uncensored-lora.safetensors`, 33.586.704 Bytes, SHA-256 00ee2cb7…4ca1 gegen den Hub geprüft, Rang 16,
PEFT-Schlüssel `lora_A/B.default`, von ComfyUI ohne verworfene Schlüssel geladen) in `ComfyUI\models\loras`.
- **Gebaut** (Codex Terra max, 7 min, eine Runde, keine Nachbesserung; Abnahme Claude): Feld `unzensiert` nur für Art
  `bild`, Knoten 32 (`LoraLoaderModelOnly`, 31 ist beim Verbessern belegt) nach Turbo, vor durchsichtig/ausformulieren/
  schnell; Einstellung `studio.unzensiert`, `unzensiert_verfuegbar`, Häkchen „Unzensiert-LoRA“, Begleitdaten, „Nochmal“,
  Wiedererkennung aus dem Graphen über den LoRA-Namen. Tests 266/189 grün. Skill-Skript: `bild … --unzensiert`.
- **Vergleich** (Projekt Agent-Test, Nr. 4711, 1024 × 1280): Porträt in der Praxis Turbo ohne/mit (Bild 1/2), Aktaufnahme
  am Strand Turbo (3/4) und Standard (5/6). Qwen-Image 2.1 zeigt die Aktaufnahme schon **ohne** LoRA; mit LoRA jeweils
  nahezu dasselbe Bild (Porträt: langer statt kurzer Ärmel; Akt: Hand minimal anders). Zeit gleich (5,5–5,7 s Turbo,
  12 s Standard). Ursache: die LoRA ändert nur Aufmerksamkeit in Block 0–31 und sehr schwach (Norm der Änderung ~0,05).
- **Ergebnis:** eingebaut wie gewünscht, aber praktisch ohne Wirkung; das Grundmodell hat keinen Inhaltsfilter. Höhere
  Stärke wäre der nächste Test, nur auf Wunsch.
- **Als Standard** (Sascha: „neue Version als Standard“): Gegencheck Turbo, Nr. 4711, 1584 × 1056 – Türschild mit
  „Physiotherapie Hauser – Termine nach Vereinbarung“ in beiden fehlerfrei, Hände an der Wade in beiden sauber, leerer
  Behandlungsraum nahezu gleich. Häkchen seit 03.11.2026 vorbelegt (abwählbar, Vorschläge setzen es mit, außer
  `unzensiert: false`); Skill-Skript sendet es immer, außer `--ohne-unzensiert`. „Nochmal“ alter Bilder bleibt gleich.

## Freier Prompt-Enhancer (Heretic) für „Wunsch ausformulieren“ (03.11.2026)

Auftrag Sascha („bei bestimmten Posen werden immer andere gezeigt – unzensiertes Modell suchen und umbauen“).
Befund vorab: im ganzen Studio nur 5 Bilder mit Ausformulieren (Abnahme September) – die abweichenden Posen kamen also
meist **ohne** Enhancer zustande (vom Bildmodell bzw. von Prompts, die Agenten oder Skills geschrieben haben).
- Geladen: `qwen3.5_9b_qwen_image_2.1_pe_t2i_heretic.int8_convrot.safetensors` (Hugging Face
  Adahm/PE-Heretic-INT8-ConvRot-for-Qwen-Image-2.1, Heretic-Fassung von pottokao/Qwen-Image-2.1-PE-T2I-Heretic,
  9.471.072.252 Bytes, SHA-256 91b9ba42…d8f3 geprüft, Lizenz wie der offizielle Enhancer) nach `models\text_encoders`.
- Gebaut (Codex Terra max, eine Runde; Abnahme Claude): Feld `ausformulieren_frei`, `modell_frei` in
  `studio.ausformulieren`; neue Aufträge mit Ausformulieren nehmen ihn automatisch, ältere bleiben bei „Nochmal“ beim
  offiziellen; Großansicht „Ausformuliert (freier Enhancer)“. Tests 269/189 grün.
- Vergleich (gleiche Nummer 4711, Turbo, mit Unzensiert-LoRA, alt/frei): „Oberkörper frei“ bei der Rückenmassage –
  alt schrieb „upper body covered by a towel“, frei „upper body is uncovered“; Haltungsanalyse in Unterwäsche – alt ließ
  die Unterwäsche im Text weg, frei übernahm sie (Bilder beide passend); „Aktmodell, Beine angewinkelt, Arme hinter dem
  Kopf“ – **beide** machten ein Modefoto mit Kleidung („Akt“ als „akt model archetype“ missverstanden), frei aber mit
  der gewünschten Pose (am Boden, Beine angewinkelt), alt auf einem Hocker mit überschlagenen Beinen. Zeit 3–4 s länger
  (19–34 s). Folgerung: freier Enhancer folgt dem Wunsch genauer; Nacktheit auf Englisch („nude“) ausdrücklich schreiben.
- **Offen (vorhanden seit Stufe 3l, beide Enhancer):** bei manchen Wünschen schreibt der Enhancer seine Überlegungen
  („Step 1: … For the canvas …“) vor die Beschreibung, und alles (5–6.400 Zeichen) geht in den Text-Encoder. Bilder
  trotzdem passend; sauber wäre, nur den Schlussabsatz bzw. `rewritten_prompt` zu nehmen.

## Zwei Videos gleichzeitig, wenn keine 3090 den Monitor trägt (04.11.2026)

Anlass (Sascha): Monitor umgesteckt, trotzdem rechnete die Werkstatt keine zwei Videos gleichzeitig. Befund: Der
Monitor hängt jetzt an der Intel-Grafik (nvidia-smi: `display_attached` No an FE und Suprim; die RTX 3080 meldet
nvidia-smi an diesem Tag gar nicht). `_wer_zuerst` gab jedes Ein-Karten-Video dem Video-Prozess 2, solange er lief –
auch während er schon ein Video rechnete; Prozess 1 durfte so nie ein zweites Video nehmen.
- Geändert (`werkstatt\studio.py`, `_wer_zuerst`): Rechnen alle Video-Prozesse schon, nimmt ein freier anderer
  video-fähiger Prozess (Prozess 1) das nächste Video, wenn es jetzt ganz auf eine eigene Karte ohne Monitor passt
  (FE, Suprim meidet er, solange Prozess 2 läuft). Hängt der Monitor an der FE oder ist sie belegt, wartet das Video
  wie bisher auf Prozess 2. Test `test_zweites_video_auf_die_fe_wenn_kein_monitor_an_den_3090`; Werkstatt-Tests 270 grün.
- Werkstatt nach dem laufenden Video neu gestartet. Entscheidung mit dem echten Stand der Zentrale durchgespielt (beide
  3090 je 23.808 MiB frei, kein Monitor): Prozess 2 rechnet → zweites Video an Prozess 1, ganz auf die FE (alle Teile
  `gpu:0`); Prozess 2 frei → Video an Prozess 2.
- Live (Saschas Videos am Morgen, nachgetragen aus `werkstatt\daten\studio.json`): 07:31–07:51 acht Videos aus Bild
  (Schnell, 8 Schritte, 124 Bilder, 768×1344 bzw. 1344×768), je zwei gleichzeitig – Prozess 2 auf der Suprim 222–241 s,
  Prozess 1 auf der FE 245–251 s; vorher allein auf der Suprim 222–224 s. Acht Videos in gut 20 Minuten statt rund 30
  hintereinander; die FE ist dabei etwa 10 % langsamer.

## RTX 3080 ausgebaut: ComfyUI 3 startet nur mit seiner Karte (04.11.2026)

Anlass (Sascha): „die 3080 ist nicht mehr installiert wegen der fehler“ (korrigierte PCIe-Fehler am M.2-Steckplatz).
nvidia-smi meldet nur noch FE (Bus 2) und Suprim (Bus 4). ComfyUI 3 startete fest mit `--cuda-device 2`; ohne die
Karte hätte er sich beim Start beendet, und `_comfy_starten` hätte den Start von Bild & Video mit Fehler abgebrochen
(Prozess 1 und 2 liefen dann schon).
- Geändert: `gemeinsam\gpu.py` `karte_fehlt` (gleiche Regel wie `nebenkarten`: Index, Steckplatz und Modell aus
  `karten` müssen zur Messung passen; ohne Messung gilt die Karte als da). `zentrale\aktionen.py` `_comfy_starten`:
  ein weiterer Prozess ohne seine Karte wird übersprungen (Protokoll; Meldung „ComfyUI 3 (RTX 3080) läuft nicht mit:
  Die Karte ist nicht eingebaut.“). `zentrale\server.py`: Die Zeile von Bild & Video zählt ihn nicht mit („Zwei Prozesse
  bereit (je ein Auftrag gleichzeitig). ComfyUI 3 (RTX 3080) aus: Die Karte ist nicht eingebaut.“) statt „Nur zwei von
  drei … „Starten“ startet die fehlenden nach“. Werkstatt unverändert: Sie gibt weiteren Prozessen nur Aufträge, wenn
  sie laufen. Steckt die 3080 wieder am selben Steckplatz, startet ComfyUI 3 wie vorher mit; Eintrag „2“ in `karten` bleibt.
- Tests: 4 neue in `zentrale\tests\test_comfy2.py` (ohne 3080, mit 3080, andere Karte an ihrer Stelle, Zeile); Zentrale
  193, Werkstatt 270 grün.
- Live: Zentrale gestartet, Bild & Video über `/api/starten` → bereit nach 37 s, 8188 und 8189 antworten, 8190 nicht
  gestartet, Meldung und Zeile wie oben; danach über die Zentrale beendet.
- Nicht einzeln live geprüft: LightOnOCR, Qwen 27B IQ3_S, 3D-Coder und Whisper bevorzugen die 3080 nur und weichen über
  die Kartenwahl (aus der Messung) auf eine 3090 aus.
- Nebenbefund am Abend: nvidia-smi meldet den Monitor wieder an der Suprim (`display_attached` Yes an Karte 1), anders
  als am Morgen (Abschnitt „Zwei Videos gleichzeitig, wenn keine 3090 den Monitor trägt“).

## INT8-Video-VAE für neue Videos, Monitorkarte erlaubt (05.11.2026, Stufe 3v)

Anlass: Video „MiniMax H3 Just Got WAY FASTER!“ (Ok Todd AI, 04.11.2026). Die dort genannte Sol-H3-VAE braucht
ComfyUI 0.44 (wir 0.37); beim Gegenlesen (Astra xhigh, drei Runden, `SPEC-comfyui-044-REVIEW-LOG.md`) kam die
einfachere Alternative ohne Update: die klassische H3-Video-VAE als INT8-ConvRot von Comfy-Org. Plan:
[SPEC-comfyui-044.md](SPEC-comfyui-044.md), Phase A. Gebaut von Codex Sol medium (Worktree), abgenommen von Claude.

- **Datei:** `minimax_h3_video_vae_int8_convrot.safetensors` (Comfy-Org/MiniMax-H3, 2,81 GB statt 5,2 GB, auf Saschas
  Auftrag geladen, SHA-256 52a2c8c7…8e60c0e geprüft) in `ComfyUI\models\vae`.
- **Auftragsfeld `vae_dekoder`** = {kennung, datei, sha256} aus `studio.video.dekoder` (Kennung `int8_v1`, Rolle `ganz`:
  ersetzt nur `vae_name` von Knoten 3, also auch das Kodieren von Start-/Referenzbildern). Unveränderlich: neue
  Fassung = neue Kennung. Formular und Skill setzen `dekoder_standard` nur bei neuen Videos/Szenenfolgen; „Nochmal“ und
  „Mit Änderungen“ behalten den Wert des Originals, die Werkstatt ergänzt nie selbst. Ohne Feld ist der Graph
  JSON-gleich zu vorher (9 eingefrorene Altgraphen, gegen den unveränderten Code geprüft). Rolle `dekodieren`
  (eigener Decoder nur für `VAEDecode`, z. B. Sol) ist vorbereitet, aber ungenutzt.
- **Gemessen** (gleiche Latents: ein Sampling, dann zwei Dekodierungen, Sampler laut ComfyUI aus dem Zwischenspeicher):

  | Lauf | Dekodieren + Speichern bisher → INT8 | Abweichung INT8 ↔ bisher |
  |---|---|---|
  | 960×544, 5 s, Turbo, geteilt | 31,7 → 19,5 s | PSNR 57,4–57,9 dB, max. 18/255 |
  | dasselbe ganz FE (Reihenfolge vertauscht) | 27,4 → 17,1 s | gleich |
  | „Beste“ 20 Schritte, 960×544, 5 s | 25,8 → 16,4 s | 57,5–57,9 dB |
  | 1344×768, 10 s, Turbo, ganz FE | 90,7 → 54,8 s, Spitze 23,0 → 18,3 GiB | 57,9–58,3 dB |
  | Bild → Video (Porträt, 544×960) gesamt | 114,4 → 100,4 s | 56,2–57,9 dB, Startbild gleich gut |
  | zwei Videos gleichzeitig (FE + Suprim mit Monitor), beide fertig | 111,9 → 94,7 s | – |

  Sichtprüfung je Fall (Gesicht, Hände, Schrift, Anfang/Ende): kein Unterschied, verstärktes Differenzbild nur Rauschen.
- **Monitorkarte:** Ein INT8-Video ganz auf der Suprim mit Monitor (Anmeldung ~19,9 GiB) war nicht langsamer als auf
  der FE (5 s: 82,7 statt 88,2 s; 1344×768 10 s: 594 statt ~626 s), ohne Fehler, kein Ruckeln (Sascha). Der
  Windows-Zähler „gemeinsamer GPU-Speicher“ steigt beim großen Clip auf beiden Karten (FE +6, Suprim +8 GiB) – ComfyUIs
  Nachladen, ohne Zeitverlust. Deshalb dürfen Videos mit `int8_v1` (`monitorkarte_mib` 19.456) ganz auf die
  Monitorkarte, eine Karte ohne Monitor bleibt erste Wahl; so rechnen zwei Videos gleichzeitig auch mit Monitor an der
  Suprim. Ältere Videos ohne Feld bleiben bei der alten Regel.
- **Kartenwahl:** neue Bedarfsrolle `monitorkarte` (aus `monitorkarte_mib` des Dekoders), Variante `nur_monitor` nur
  auf der Monitorkarte und nach einer Karte ohne Monitor gewertet; `Instanz.kann`/`bevorzugt` mit `auf_monitor`;
  Prozesse ohne Videos nehmen sie nie. Tests: Werkstatt 283, Zentrale 193 grün.
- **Live abgenommen** (05.11.2026, Monitor an der Suprim): Video über den Skill (`schnell`, Text) → Auftrag mit
  `vae_dekoder` `int8_v1`, gerechnet von Prozess 2 ganz auf der Suprim in 73,7 s, Begleit-JSON mit Kennung, Datei und
  SHA-256 (`VAE-Messung/Video-2_00001_`). Vorher hätte dieses Video mit Monitor an der Suprim auf Prozess 1 gewartet.
- Testdateien in `Arbeitsmaterial\Studio\VAE-Messung` (Löschen nur auf Wunsch). Sol/ComfyUI 0.44 bleibt Phase B
  (nur Skizze, eigene Planung). Molmo2-Encoder, Motion Dials und D-RoPE aus dem Video bewusst nicht übernommen
  (fremde Knoten, D-RoPE verändert Gesichter).

## Video hochrechnen (05.11.2026, Stufe 3w)

Auftrag Sascha nach Test A: „als zusätzlichen Knopf integrieren … hochwertiges Bild, aber nicht 100 % originalgetreu –
das ist ok.“ Spec [SPEC-video-hochrechnen.md](SPEC-video-hochrechnen.md), drei Runden Codex Astra xhigh
([Log](SPEC-video-hochrechnen-REVIEW-LOG.md)), Bau Codex Sol medium im Worktree, Abnahme Claude.

- **Was:** Art `video_hochrechnen` – Knopf „Hochrechnen 1080p“ in der Großansicht eines MP4 (Skill
  `studio.py hochrechnen <video>`). Studio-Videos mit Ton bis 124 Bilder (5 s), Länge 17k+5, Zielgröße unter
  1920 × 1088 Pixeln im 32er-Raster (960 × 544 → 1920 × 1088). Graph wie Test A (Bildweg, ref2va INT8 + umgerechnete
  Regenerate-LoRA, σ 0,909375 → 3 Euler-Schritte, INT8-VAE beim Dekodieren); der **Originalton** wird bildgenau
  gekürzt/aufgefüllt und geht direkt ins Video (kein `VAEDecodeAudio`).
- **Eingefroren:** Feld `hochrechnen` (LoRA + SHA-256, Sigmas, Modell, Text-Encoder, Kodier-/Dekodier-VAE mit SHA-256,
  Ton-VAE, fps, Zielgröße, Aufmerksamkeit) und `quell_sha256`; vor jedem Rechnen erneut gegen die Dateien geprüft
  (Prüfsummen großer Dateien je Größe/Änderungszeit zwischengespeichert). „Mit Änderungen“ ist für diese Art aus.
- **Karten/Speicher:** nur Prozess 1, geteilt (`haupt` 22.528 / `neben` 9.216 MiB), Modell **nie** auf der
  Monitorkarte (hart ausgeschlossen); wartet sonst. Vor dem Senden Commit-Spielraum ≥ 36.864 MiB, sonst „Wartet auf
  Arbeitsspeicher“.
- **Umrechnung:** `werkstatt\regenerate_lora.py` (ComfyUI-venv, prüft alle 258 Module, Formen und Delta-Fehler; max.
  0,11 %). Neu erzeugt ergab sie eine andere Datei-Prüfsumme (`107c1930…`), aber **gleiche Schlüssel, Kopfdaten und
  Tensoren** (alle 516 bitgleich) – nur die Reihenfolge im Dateikopf; die vorhandene Datei (`0291f981…`) bleibt.
- **Tests:** Werkstatt 303 (1 übersprungen: Tensor-Test ohne torch), Zentrale 193 grün.
- **Live abgenommen (05.11.2026):** Knopf an `Video-Real-B-n11_00001_` → `Werkstatt-Abnahme/Hochgerechnet_00001_.mp4`,
  1920 × 1088, 124 Bilder, 361,8 s; Ton: Versatz 0, Korrelation 0,9997 zum Original; Begleit-JSON vollständig.
  Daneben ein Bild auf Prozess 2 (12,3 s). „Nochmal“ nach `/free` (ComfyUI ohne Zwischenspeicher, 360,4 s) →
  `Hochgerechnet_00002_`: **fast gleich, nicht bitgleich** (PSNR 35,6 dB; gleiche Person und Bewegung, feine Unterschiede
  etwa an Augenfarbe und Hautdetails) – vermutlich Auslagerung/INT8-Aufmerksamkeit. Diese Fassung behielt mehr Falten
  als Test A (andere Nummer): Wie stark das Gesicht jünger wird, schwankt mit der Variationsnummer.
- **Offen:** längere Clips (10 s) erst nach Messung; Variation bei schwankendem Gesicht nutzen.

## DeepSeek V4.1 Flash über Strata-DeepSeek: 2,25 bpw (29.10.2026) und ISTA-DAS Coder (05.11.2026)

Auftrag Sascha. Eigene Strata-Installation `C:\LLM\runtimes\Strata-DeepSeek` (Daten `…\Strata-DeepSeek-data`), Port 8104,
**nicht** in der Zentrale eingetragen (kein Platz-Tor: belegt beide 3090 und fast den ganzen RAM – vorher nichts anderes
starten). Das Qwen-Strata (8095) ist davon unberührt.
- **29.10.2026, volles Modell ISTA-DAS 2,25 bpw** (IQ2_XS, 384 Experten, `C:\LLM\models\DeepSeek-V4.1-Flash-ISTA`, 145 GB +
  Engram 110,6 GB + Drafter + Bildteil), Strata 0.2.7.1, Engine 0.1.52: Schreiben 13,5 (kalt) bis 21 Token/s, Einlesen
  ~450–500 Token/s (50K Prompt in 113 s). Messdateien `Projekte\Lokale-Wissensextraktion\nachweise\2026-10-29-deepseek`.
- **05.11.2026, ISTA-DAS Coder** (192 von 384 Experten, auf Code/Agenten beschnitten, `ISTA-DASLab/…-Coder-GGUF` @ `0b1d5da5`):
  nur die 5 IQ2_XXS-Dateien geladen (72,1 GB, SHA-256 geprüft) nach `C:\LLM\models\DeepSeek-V4.1-Flash-ISTA-Coder\IQ2_XXS`;
  Engram, Drafter und `mmproj-BF16.gguf` als **Hardlinks** auf die 2,25-Dateien (Strata akzeptiert das alte Engram
  `eb19f30d…` neben dem umgeschriebenen `3dac4c54…`, `setup.py` `DSV41_SHA_ALSO`). Code per `git checkout v0.2.11`,
  `setup.py --family deepseek41 --model ISTA-DAS-Coder --gguf-dir … --gpus 0,1 --vision yes --port 8104 --yes --no-start`;
  das Setup behielt die vorhandene Engine 0.1.52 – Engine 0.1.57 (Release-Paket, SHA-256 + Manifest geprüft) von Hand in
  `engine-dsv41\0.1.57-windows-x86_64-cuda-cuda13` und in `strata-deepseek-v4.1-flash-ista-das-coder.json` eingetragen
  (Vorlage vorher gesichert). 128K Kontext, `--tp 2`, Bilder an. Start: `run-deepseek-v4.1-flash-ista-das-coder.bat`.
- **Gemessen (05.11.2026):** bereit nach 24 s; Engine 46,7 GB RAM (frei danach 0,2 GiB), Karten 22,7/23,9 GB, 3.536 Experten
  auf den Karten, 4.528 auf dem Prozessor. Kurze Antworten 20–23 Token/s. Langer Code-Auftrag (Hühnerhof, Three.js):
  32.768 Token in 18,7 min (29,3 Token/s, an der Antwortgrenze der Chat-Oberfläche abgeschnitten), Fortsetzung 11.771 Token
  mit 38,4 Token/s, Einlesen 33K Token mit 619 Token/s; Spitzen ~57 Token/s; Drafter 88 % angenommen. Engpass ist der
  Prozessor (97 %, Karten 36 %, SSD 1,9 MB/s) – mehr RAM brächte kaum etwas, nur mehr Grafikspeicher.
- **Qualität:** Antwortet auf Deutsch teils englisch und nennt sich „ChatGPT“ (Beschneidung trifft Mehrsprachigkeit am
  stärksten). Der Hühnerhof (`Arbeitsmaterial\3D-Coder-Test\chicken-farm\`) lief nicht: `0fff2d9` statt `0xfff2d9`
  (Syntaxfehler, leere Seite) und die Hühner nie mit `scene.add` in die Szene gesetzt. Mit dem ersten Fehler behoben
  (`_korrigiert.html`) stimmige Szene mit Tag/Nacht und Eiern, aber ohne Hühner. Selbstkorrektur noch nicht getestet.
- **Offen:** Coder seine Fehler selbst finden lassen; ggf. als DSH-Anbieter (Agent mit Werkzeugen) testen. Der alte
  2,25-Start `run-deepseek-v4.1-flash-ist-das-2.25bpw.bat` steht noch auf drei Karten (3080) und Engine 0.1.52.

## Flash-Next Q4 v3.1 (Unsloth Dynamic v3.1) als Testvariante (06.11.2026)

Anlass: Unsloth hat am 04.11.2026 die Quants neu gebaut („Dynamic v3.1“) und das Engram (n-gram-Tabelle, 51B) als eigene
Dateien zum Mischen veröffentlicht. Auftrag Sascha: „starte mal den download“, dann „ok dann q8“, „ja bauen“, „Jetzt testen“.
- **Dateien:** UD-IQ4_XS v3.1 (4 Teile, 93,7 GB, SHA-256 aller Teile geprüft) in
  `C:\LLM\models\Qwen3.8-Flash-Next\UD-IQ4_XS-v3.1\UD-IQ4_XS`; das alte UD-IQ4_XS (3 Teile) bleibt unverändert. Engram Q8_0
  (54,4 GB) lädt nach `…\Qwen3.8-Flash-Next\engram` (curl, nacheinander; Prüfung offen). Strata liest die Tabelle per
  Direct IO von der SSD (kein RAM, kein Grafikspeicher); Q8_0 kann Strata seit 0.1.38 selbst (`--ple-gguf`).
- **Pack** `Strata-data\packs\unsloth-ud-iq4_xs-v31` (`tools/iq_pack.py --compat-bf16`, 30 s): 1079 Tensoren, 303 nativ,
  460 umgerechnet (max. Fehler 0,029), 195 BF16-Tensoren (1,20 GiB). Experten jetzt gemischt: gate/up IQ3_XXS (28 Schichten),
  IQ4_XS (17), IQ2_S (3), down IQ4_NL bzw. Q5_0 (alt: gate/up fast überall IQ3_S, down IQ4_NL); Experten 60,4 statt 59,5 GB.
- **Einstellungen** `strata-unsloth-ud-iq4_xs-v31-2gpu-128k.json` (mitgeliefertes IQ4_NL-Engram) und
  `…-v31-q8engram-2gpu-128k.json` (`--ple-gguf` aufs Q8_0-Engram), sonst wie Q4 128K. Eigener Modellname
  `…-iq4_xs-v31` (die Anzeige erkennt die Variante an Modell + Kontext), alter Name als Alias – DSH/Hermes unverändert.
  Zentrale: Variante `q4-v31` „Q4 v3.1 (neu, im Test) · 128K · mit Bildern“ (Test `test_varianten` ergänzt); Q4 bleibt
  Standard. Die Q8-Variante kommt erst nach geprüftem Engram dazu.
- **Gemessen** (`tools/strata_bench.py --long`, je 3 Läufe, Median, direkt nacheinander, Monitor an der Suprim; Ergebnisse
  `C:\LLM\runtimes\Strata\bench\eigene\v31` und `…\alt`): beide bereit nach ~50 s.

  | | Q4 alt | Q4 v3.1 |
  |---|---|---|
  | Schreiben Chat (Token/s) | 83,4 | 85,6 |
  | Einlesen 4K / 16K / 32K (Token/s) | 1.098 / 1.939 / 2.272 | 875 / 1.708 / 2.066 |
  | Agent: erstes Token je Runde / Schreiben | 3,3 s / 83,8 | 4,3 s / 72,8 |
  | Bild (1.006 Token, Beschreibung richtig) | 4,4 s | 4,9 s |

  Schreiben gleich schnell, Einlesen 9–20 % langsamer (andere Expertenformate), Agentenrunden ~1 s später dran.
- **DSH verdichtet bei Strata nicht (06.11.2026, Bagger-Auftrag mit v3.1 128K):** Anfragen wuchsen in einem Durchgang
  (34 Schritte) von 117K auf 131.168 Token, dann 400 „request exceeds the context window“ – auch nach „weiter“ (131.174).
  Gerettet durch Umschalten auf Q4 · 256K; dort kürzte DSH (rechnet mit 128K) jede Antwort auf 57–246 Token
  („Output token limit reached“). Daher in DSH Desktop (`~\.dsh\profiles\desktop\cordis.patch.yml`, Anbieter
  `strata-local`) zweiter Eintrag „Qwen3.8-Flash-Next · Strata 256K“ (contextWindow 262144, maxTokens 65536) – nur
  mit einer 256K-Variante in der Zentrale wählen. Warum DSH nicht verdichtet, ist offen (PLAN 18.10.2026 ging von ~80 % aus).
- **Engram Q8 nachgemessen (07.11.2026, Sascha: „Vergleichslauf von gestern Abend nachholen Q8“):** SHA-256 der
  Q8_0-Tabelle stimmt (`e3d76a27…`). Strata lud sie erst nicht: als Teil 1 von 1 gestempelt („additional shard must match
  … split metadata“), mit Unsloths `set_split.py … 4 4` gestempelt dann „duplicate split shard number“ – Strata liest die
  übrigen Teile aus dem Ordner von Teil 1, das mitgelieferte IQ4_NL-Engram (Teil 4) kam doppelt. Lösung wie in Unsloths
  README: Ordner `C:\LLM\models\Qwen3.8-Flash-Next\UD-IQ4_XS-v3.1-Q8engram` mit Hardlinks (Teile 1–3 von v3.1, Teil 4 =
  Q8-Engram; kein Zusatzplatz, Originale unverändert, nur der Kopf der Engram-Datei auf 4/4 gestempelt, Rückweg
  `set_split.py … 1 1`, vermerkt in `engram\download.log`). `strata-unsloth-ud-iq4_xs-v31-q8engram-2gpu-128k.json` zeigt
  mit `--native` und `--ple-gguf` dorthin (Sicherung `….json.vor-hardlink.bak`). Bereit nach 42 s, Log „PLE on, table …
  00004-of-00004“ aus dem neuen Ordner; Karten 23,4 / 23,4 GB, RAM frei 11,2 GiB.

  | | Q4 v3.1 (06.11.) | Q4 v3.1 + Engram Q8 |
  |---|---|---|
  | Schreiben Chat (Token/s) | 85,6 | 88,7 |
  | Einlesen 4K / 16K / 32K (Token/s) | 875 / 1.708 / 2.066 | 957 / 1.679 / 2.014 |
  | Agent: erstes Token je Runde / Schreiben | 4,3 s / 72,8 | 4,2 s / 78,9 |

  Tempo gleich (Abweichungen −3 bis +9 %, Messstreuung; Chat-Schreiben streut 75–111). Die Tabelle liegt auf der SSD
  (Direct IO), darum kostet Q8 weder RAM noch Grafikspeicher. Ergebnis `C:\LLM\runtimes\Strata\bench\eigene\v31-q8`.
  Der Gewinn von Q8 wäre Genauigkeit (Fehler der Tabelle 0,0053 statt 0,0757 laut Unsloth) – nicht gemessen.
- **Offen:** Genauigkeit nicht gemessen – Stratas Maß „gleiches Wort wie Q8_0“ braucht eine Q8_0-Referenz, die wir nicht
  haben; möglich wäre die Perplexität auf Stratas Textsatz (`tools/quant_quality.py`), alt / v3.1 / v3.1 + Q8.
- **Standard v3.1 + Engram Q8 (07.11.2026, Sascha: „generell die Q8-Engram nutzen“, kostet nichts):** Variante
  `q4-v31-q8` ist Standard („Q4 v3.1 + Engram Q8 · genauer, etwas langsamer · 128K · mit Bildern“), die alte heißt
  „Q4 alt · 128K“ und bleibt als Rückweg, ebenso `q4-v31` („Engram alt“) und das alte Q4 256K. Neu `q4-v31-q8-256k`
  (`strata-unsloth-ud-iq4_xs-v31-q8engram-2gpu-256k.json`, Kopie der 128K-Datei mit `--max-context 262144` und eigenem
  Log; RAM-Prüfung 42 GiB) – über die Zentrale gestartet: bereit, `/health` 262.144 Kontext mit Bildern, Anzeige
  „Q4 v3.1 + Engram Q8 · 256K · mit Bildern“, Karten 23,4 / 23,8 GB, RAM frei 8,4 GiB. Für DSH dazu den Eintrag
  „Qwen3.8-Flash-Next · Strata 256K“ wählen. Tests `test_varianten`, `test_strata` angepasst, 194 OK. Genauigkeit
  weiter ungemessen (s. o.).

## Qwen3.5-4B-GLB-3D-Coder: geladen, getestet, Zentrale-Eintrag (07.11.2026)

Anlass: YouTube `kMtNagTG0do` (Shaown Ships AI, 07.11.2026). Auftrag Sascha: „Ja laden und testen, nimm die Suprim zum
Testen“, danach „Es lohnt auf jeden Fall ein Eintrag … Den kannst Du schonmal bauen“.

- **Was es ist:** eigenes CCORE-Repo `ccore/Qwen3.5-4B-GLB-3D-Coder` (Commit `8f32a19`, 06.11.2026, Apache 2.0, Basis
  Qwen3.5-4B), nicht die neue Fassung des 3D-Coders vom 01.11. (dessen Q8_0 `c30b0262…` ist bei Hugging Face unverändert).
  Auf Low-Poly-Spiel-Assets trainiert (`ccore/ThreeJS-3D-GLB-Assets`, 3.918 Beispiele, 40 Bereiche): schreibt eine
  Three.js-Seite mit Knopf „Export GLB“, Animation nur auf Wunsch. Ein größeres Modell dieser Art gibt es nicht; der
  Autor plant weitere kleine Modelle mit Werkzeugen und Selbsttest.
- **Dateien** in `C:\LLM\models\Qwen3.5-4B-GLB-3D-Coder\`: `Qwen3.5-4B-GLB-3D-Coder-Q8_0.gguf` 4.482.402.848 Byte,
  SHA-256 `68a66e25…2a20` gegen Hugging Face geprüft (als `.part` geladen, dann umbenannt), dazu README, LICENSE,
  `chat_template.jinja`, `generation_config.json`. Bildteil nicht neu geladen: identisch mit dem des 3D-Coders
  (`ae08d9d7…`), der Eintrag nutzt die Datei dort mit.
- **Zentrale-Eintrag** `qwen35-glb-coder` (Art `llamacpp`, llama.cpp b11838, Port 8108, 128K, q8-Cache, Bildteil, kein
  MTP, Sampling der Modellkarte 0,8 / 0,95 / 40 / Min-P 0 / 1,0). Zum Test fest auf der Suprim, danach freie Kartenwahl
  wie beim 3D-Coder (RTX 3080 vor RTX 3090). Gemessen auf der Suprim: bereit in wenigen Sekunden, 1.213 → 9.483 MiB,
  Spitze 9.548 MiB bei 36K Token Antwort (also ~8.340 MiB), Bedarf bleibt 9.000. Test in `zentrale\tests\test_llamacpp.py`;
  194 Tests grün. Zentrale neu gestartet, Karte erscheint und erkennt das laufende Modell.
- **Testläufe** (Systemprompt der Modellkarte, englische Prompts, Antwortgrenze 90.000; Ablage
  `C:\Workstation\Arbeitsmaterial\3D-Coder-Test\glb-coder\` mit `.html`, `.json`, `.antwort.md`, Prompts in `prompts\`;
  Prüfung im Browser, GLB über den abgefangenen Download gelesen):

  | Lauf | Zeit / Token | Ergebnis |
  |---|---|---|
  | Leuchtturmwärter (Prompt aus dem Video) | 178 s / 21.535 | startet nicht: `leftArm.pivot` gibt es nicht, `appendChild` (DOM) statt `add`. **Selbstkorrektur mit nur der Fehlermeldung:** 168 s, läuft ohne Fehler, Figur mit Laterne und Stand-Animation; Rüstung wirr zusammengesetzt |
  | Goblin-Lager (Prompt aus dem Video) | 150 s / 18.490 | läuft; Hütte auf Pfählen, zwei Goblins, Eiszapfen, Eisscholle; die zwei Dachhälften klaffen auseinander. GLB 2.0, 431 KB, 189 Meshes |
  | Praxisliege (eigener Prompt) | 191 s / 23.239 | läuft; gepolsterte Platte, Handrolle, Bedienteil, Fußpedal; Platte steht auf nur einer Säule, Gestell nicht verbunden, Gesichtsloch nur als Rahmen. GLB 2,1 MB mit Animation „ElectricHeightAdjust“ |
  | Hantelbank (eigener Prompt) | 145 s / 17.837 | läuft, aber eine Parkbank mit Lehne; Langhantel als Messingteil auf der Sitzfläche, Kurzhanteln am Boden. GLB 400 KB, 127 Meshes |
  | Hühnerfarm (eigener Szenen-Prompt: Stall, Gehege, Scheune, Trog, 8 Hühner + Hahn, Animation) | 338 s / 35.681 | hängt im Ladebildschirm. Korrektur 1 (242 s) bringt einen Syntaxfehler, Korrektur 2 mit Zeile und Wortlaut (183 s) lässt ihn stehen; von Hand behoben (`_fix-claude.html`) folgt der nächste Fehler (`random` nicht definiert). Abgebrochen. **Code-Durchsicht:** Das Original hatte im Szenenteil nur zwei falsche Zeilen; die Korrekturen machten es schlimmer (Hilfsfunktion `random` gestrichen, Fassung 2 rund 500 Zeilen kürzer, `group` undefiniert). Der Animationsteil (~440 Zeilen) ist durchweg falsch: Variable `index` fehlt, Hühner mit vier Beinen, Keyframe-Werte verschachtelt statt flach, nur ein Huhn bewegt. Ohne Animation (`5-huehnerfarm_ohne-animation.html`) läuft die Szene: Stall, rote Scheune, Zaun, Heuballen, Gemüse; Hühner nur eiförmige Klumpen, alles gedrängt |

  Schreiben 106–123 Token/s, keine Denkschleife in 8 Läufen (Denkzeilen fast alle verschieden).
- **Befund:** Einzelne Assets klappen in 2,5–3 min mit gültiger GLB (3 von 4 auf Anhieb, der vierte nach einer
  Korrektur) – deutlich verlässlicher als der 3D-Coder vom 01.11. (3 von 6, Denkschleifen). Schwach ist die Logik: Teile
  schweben oder sind falsch verbunden, Gegenstände werden umgedeutet (Hantelbank → Parkbank). Szenen mit vielen Teilen und
  Animation schafft es nicht verlässlich; dafür eher Flash-Next (beide 3090) oder Pixal3D im Studio (Bild → GLB mit
  Texturen). Brauchbar für schnelle Requisiten-Entwürfe, die in Blender nachgearbeitet werden.
- **Aufgeteilt statt als Ganzes (07.11.2026, Sascha: „ja“, dann „nimm beide karten“):** zweite Instanz
  `qwen35-glb-coder-2` fest auf der FE (Port 8109), Huhn, Hahn und Hof einzeln, parallel auf beiden Karten. Danach auf
  Saschas „Wieder entfernen“ gestoppt und aus `config.json` gestrichen.
  - Huhn (256 s / 30.766 Token): Flügel nie abgelegt (`wing.left` undefiniert) – eine Zeile von Hand ergänzt; dann rundes
    Low-Poly-Huhn mit Kamm, Schnabel, Federn, GLB 89 KB mit „Walk“ (12 Spuren) und „Peck“ (8).
  - Hahn: 1. Lauf Denkschleife (90.000 Token, 34 verschiedene Zeilen, kein HTML); 2. Lauf (230 s) mit falschen
    Klassennamen (`THREE.QuaternionTrack`), von Hand behoben: grüner Klumpen mit Kamm, NaN-Teile, Export blockiert die Seite.
  - Hof: 1. Lauf in die 90.000-Grenze, 2. Lauf (217 s) läuft: Stall auf Stelzen, Zaun, offenes Tor, Trog, Futtersack,
    Gemüsebeet; zwei NaN-Teile. GLB 448 KB.
  - Zusammengesetzt in `9-huehnerhof-zusammengesetzt.html` (GLTFLoader, SkeletonUtils, je Huhn eigener Mixer, NaN-Teile
    entfernt): Hof + 8 Hühner, ohne Hahn. GLB-Ablage über einen kleinen Testdienst (127.0.0.1:8766, Scratchpad).
  - Lehre: Denkschleifen kommen bei längeren Aufträgen wieder (2 von 5); Grenze 50.000 Token statt 90.000 spart Zeit.
    Fast jedes Asset braucht eine kleine Korrektur – für Bastler brauchbar, nicht als fertige Pipeline.
- **Vergleich mit Flash-Next: Raumschiff Enterprise (07.11.2026, Sascha: „Lass uns mal Raumschiff Enterprise bauen“):**
  gleicher Prompt (`prompts\10-enterprise.txt`, Teile und Proportionen genannt, statisch) und Systemprompt, Grenze 60.000.
  - GLB-Coder (Suprim): 213 s, 25.537 Token, 120 Token/s, läuft, Export-Knopf. Alle Teile da (Untertasse, Gondeln mit
    roten Kappen, Deflektor, Sterne), aber falsch angeordnet: Rumpf steht senkrecht unter der Untertasse, Gondeln liegen
    auf ihr, Deflektor als Halbkuppel in der Untertasse; ein Teil NaN. Nicht als Enterprise erkennbar.
  - Flash-Next v3.1 + Engram Q8 (256K): 601 s, alle 60.000 Token im Denken (104 Token/s), kein HTML. Das Denken rechnet
    die Geometrie sorgfältig nach (Pylon erreicht Gondel, Gondel ≈ Untertassendurchmesser, Untertasse am breitesten) und
    endet mit „time to give my answer“ – zu knappe Grenze, keine Schleife (770 von 876 Zeilen verschieden). Die Grenze
    60.000 war vom GLB-Coder übernommen; für Flash-Next offen lassen (Strata kürzt auf den Restplatz).
  - Flash-Next fortgesetzt (Sascha: „Plan weiterführen“): neue Anfrage mit Auftrag + rohem Denkteil als eigene vorige
    Antwort, Denken aus (`chat_template_kwargs.enable_thinking: false`), Grenze 120.000: 141 s (23 s Einlesen von
    45.407 Token, 14.916 Token Code, 126 Token/s), `stop`. **Läuft ohne einen Konsolenfehler und ist als Enterprise
    erkennbar:** Untertasse vorn mit Brückenkuppel, waagerechter Rumpf darunter, Deflektor vorn am Rumpf, Gondeln oben
    auf Pylonen, rote Kappen, Hangar hinten; Rumpf eher zu dick, Pylonen flache Platten. Dazu Bedienfeld (Ansichten,
    Drahtgitter, Detailstufe, Maße). GLB 508 KB, glTF 2.0, 63 Meshes, 80 benannte Knoten, 7 Materialien, nur das Schiff
    (keine Sterne/Lichter). Datei `10-enterprise-flashnext-weiter.html`.
  - Lehre: Für Szenen und Formen mit vielen Teilen plant Flash-Next richtig, der GLB-Coder nicht. Gesamt Flash-Next
    ~12,5 min (10 min Planen + 2,3 min Bauen) gegen 3,5 min. Idee Sascha: zwei Schritte – Planen mit eigenem Fenster,
    Ausführen in neuer Unterhaltung nur mit verdichtetem Plan; auch „Flash-Next plant, GLB-Coder baut“ (offen).
  - **Zwei Schritte: Flash-Next plant, GLB-Coder baut (07.11.2026, Sascha: „Ja, testen“)**, Skript
    `zwei_schritte.py planen|bauen` (Scratchpad). (1) Flash-Next v3.1 + Q8 (256K) mit eigenem Planer-Systemprompt
    („keinen Code, jedes Teil mit Three.js-Form, Maßen, Position, Drehung samt Begründung, Material; Berührungen
    prüfen“): 530 s, 50.523 Token (fast alles Denken), `stop`, Plan 1.957 Wörter ohne Code (`11-enterprise-plan.plan.md`).
    (2) Umschalten über die Zentrale (Strata aus, GLB-Coder an: Sekunden), neue Unterhaltung mit Auftrag + Plan
    (5.691 Token Eingabe), normales Denken: 136 s, 15.712 Token, 116 Token/s, `stop`. **Kein Konsolenfehler, als
    Enterprise erkennbar:** Untertasse mit Brücke, waagerechter Rumpf mit Deflektor vorn und Hangar hinten, schräge
    Pylonen, Gondeln oben mit roten Kappen. GLB 160 KB, glTF 2.0, 33 Meshes, 39 benannte Knoten, die 5 Materialien
    aus dem Plan, nur das Schiff. Lila Stich nur durch farbige Bühnenlichter (nicht im GLB). Gesamt ~11 min.
  - Arena-Vergleich von Sascha (gleiches Motiv): Gemini 4 Argon high am feinsten (aber Hals als Plattentreppe, Export
    OBJ), Claude Haiku 5.5 max mit falsch sitzenden Gondeln. Flash-Next liegt dazwischen.
  - **QoDuck (vermutlich Qwen 4, Cloud-Test in Alibabas Qoder, 09.11.2026, von Sascha ausgeführt):** gleicher Prompt
    und Systemprompt in einer Nachricht. Die Seite lädt ohne einen Konsolenfehler; der Export im Browser liefert eine
    gültige GLB (glTF 2.0, 674 KB, 57 Knoten, 54 Meshes, 10 Materialien, kein NaN, auf den Ursprung gesetzt,
    12 × 8,5 × 26,5 Einheiten, nur das Schiff). Die Bedienung ist die beste der Reihe (Ansichten, Drahtgitter, Licht-
    und Leucht-Regler, Dreieckszahl). Die Form ist als Enterprise erkennbar (Untertasse mit Kuppeln, Hals nach vorn
    geneigt, Gondeln so lang wie die Untertasse, rote Kappen). In neutralen Ansichten aus der GLB zeigen sich aber
    Fehler: Hals und beide Pylone berühren den Rumpf nicht (Spalt 0,25–0,45 Einheiten); die Pylone neigen sich nach
    vorn statt nach hinten. Der Rumpf ist zu dick und zu lang, hinten breiter statt schmaler und reicht fast bis
    unter die Mitte der Untertasse. Gelb wirkt er nur durch das gelbe Hauptlicht der Seite; das Material ist
    hellgrau. Dateien liegen bei Sascha (`Documents\Qoder\2026-11-09\…`, GLB in „Downloads“).
  - Lehre: Der kleine Coder kann bauen, wenn jemand anderes die Raumaufteilung vorgibt – Planen ist der teure Teil
    (9 von 11 min). Bild als Vorlage für den Planer (Strata kann Bilder) wäre der nächste Versuch.
- **Offen:** GLB in Blender/Godot importieren (nur im Browser geprüft); Bild als Vorlage beim Planen.

## Reiter Prompts: neue Oberfläche nach Vorlage, Zielmodelle, Abo (08.11.2026)

Auftrag Sascha (08.11.2026): Reiter „Prompts“ nach Bildschirmfotos eines Prompt-Verbesserers (Composer mittig,
Prompt-Typ, Modellwahl, Prompt|Vorlage, Entdecken-Karten), Häkchen für Qwen 27B, Flash-Next und Claude mit je
angepasstem Prompt, Claude und OpenAI über Abo. Plan von Astra (xhigh): [SPEC-prompts-oberflaeche.md](SPEC-prompts-oberflaeche.md);
Entscheidungen „Dunkel lassen“, „Diktat später“, Bau-Go „Ja, bauen“. Bau Codex Sol xhigh in drei Läufen (Scheiben 1–3,
4–6, eine Fixrunde), Abnahme Claude; Log [SPEC-prompts-oberflaeche-REVIEW-LOG.md](SPEC-prompts-oberflaeche-REVIEW-LOG.md).
- **Composer:** Rohprompt, vier Textziele als Häkchen (Qwen 27B lokal, Flash-Next lokal, Claude, OpenAI/Codex), bei
  Bild/Video Qwen-Image 2.1 bzw. MiniMax-H3 (nur Prompt, keine Erzeugung); je Ziel ein Schärfen-Lauf mit eigenen
  Zielregeln, ein gemeinsames Schreibmodell. Prompt-Typen (Auto + 10), Modus Prompt/Vorlage, Kontextbausteine
  (`Prompts\_Kontext\<Kennung>.md`), bis fünf Textmaterialien. Entdecken nach Sammlungsabschnitten und eigenen Typen.
- **Regeldatei** `C:\Workstation\Skills\aktiv\prompt-schaerfen\references\werkstatt-profile.json` (Schema 1, frisch je
  Auftrag gelesen); Bild-/Videoregeln nach STUDIO.md §7. Testkopie `werkstatt\tests\werkstatt-profile.json`.
- **Abo:** `zugang` abo/api/unklar/keiner je Claude-/Codex-Profil; neue Läufe nur mit Abo, Prüfung direkt vor dem Aufruf,
  Codex ohne `OPENAI_*`/`CODEX_API_*`; Qwen 27B (`llamacpp`) als lokales Profil, wenn die Zentrale es geladen hat.
- **Senden** idempotent über `anfrage_id` (`Prompts\_Auftraege\<id>.json`), verlorene Bestätigung → „Status prüfen“;
  Schärfen-Bauversion 2 getrennt vom alten Aufbau (alte Belege bleiben reproduzierbar).
- **Alle Reiter:** `api()` meldet „Die Werkstatt antwortet gerade nicht …“ statt „Failed to fetch“.
- **Geprüft:** Werkstatt-Suite 471 OK (vorher 403); Browser am Abnahme-Harness (127.0.0.1:3897, Fake-Anbieter) bei
  1366/1920/390 px; Sicherheitsprüfung des Diffs (Ergebnis im Log).
- **Offen:** echte Abo- und lokale Läufe mit kurzen Testtexten nach dem Neustart von 3895; A/B, ob die Zielregeln die
  Antworten der Zielmodelle wirklich verbessern; Diktat (später).
- **Zusammengeführt (08.11.2026, Sascha: „Ja, alles“):** Commit bf4d471 auf `bau/prompts-oberflaeche`, Merge b244ff8
  in main, Suite in main grün. Werkstatt 3895 neu gestartet (nichts lief): neuer Reiter da, Claude (Sonnet 5) und
  Codex (GPT-6-Sol, mittel) als Abo erkannt, Konsole ohne Fehler. Für Qwen 27B und Flash-Next fehlt noch je ein
  Testprofil („Testprofil anlegen …“). Die alte ungetrackte Spec-Kopie im Hauptordner liegt im Scratchpad der Sitzung.
- **Echter Lauf über Abo (08.11.2026, Sascha: „Ja, testen“):** Rohprompt „Python-Funktion, die prüft, ob ein Wort ein
  Palindrom ist“, Ziele Claude und OpenAI/Codex, Schreibmodell Claude Sonnet 5 (Abo). Zwei `claude -p` parallel, fertig
  nach 48 s bzw. 36 s. Die Fassungen unterscheiden sich wie gewollt: für Codex „Codeblock in der Antwort, keine Dateien
  anlegen oder ändern“ (nur lesende Sandbox), für Claude feste Signatur `ist_palindrom(wort: str) -> bool` und
  Selbstprüfung an drei Wörtern. Test der Codex-Fassung mit Codex GPT-6-Sol (Abo, Sandbox nur lesend): 5 s, 15.900 Token
  (inkl. globaler AGENTS.md), richtige Funktion als Codeblock mit zwei Beispielaufrufen. Belege unter
  `Arbeitsmaterial\Prompts\<Eintrag>\schaerfen\` und `…\tests\`, Auftrag in `_Auftraege\<uuid>.json`; kein Prompttext in
  `logs\`. Lokale Ziele noch nicht getestet (Testprofile fehlen, kein Modell geladen).
- **Belegname mit Ziel (08.11.2026, Sascha: „Ja, anpassen“):** Der Schärfen-Beleg hieß nur nach dem Schreibmodell
  („Schärfen – Claude · Sonnet 5 (2)“ für das Ziel Codex). `beleg_anlegen` setzt bei Belegen mit `zielmodell` jetzt
  `Schärfen für <Zielmodell> – <Schreibmodell>` (Ziel auf 40 Zeichen gekürzt); Testbelege bleiben wie bisher, alte
  Belege behalten ihren Namen (gefunden werden sie über den Kopf). Test `test_belegname_nennt_ziel_und_schreibmodell`,
  Suite 472 OK.
- **Mehrere Schreibmodelle (09.11.2026, Sascha: „gleichzeitig 2 Fassungen mit Claude und OpenAI“, „Ja, so bauen“):**
  Spec [SPEC-prompts-mehrere-schreibmodelle.md](SPEC-prompts-mehrere-schreibmodelle.md), Astra xhigh nach 3 Runden
  APPROVED, Entscheidungen E1–E4 von Sascha bestätigt. Im Composer 1–3 Schreibmodelle (Menü mit Kontrollkästchen, letzte
  Auswahl gemerkt); Läufe = Ziele × Schreibmodelle, Belege mit `schreibmodell_id` und `lauf_nr`, Wiederfinden über
  `auftrags_id`. Ergebnisse je Ziel nebeneinander, je Ergebnis „Als bevorzugt“ und „Im Composer verfeinern“ (Ergebnis als
  neue Grundlage, nur dieses Ziel, ohne automatisches „bevorzugt“); „Als neue Sendung senden“ nach abgelehnter Fortsetzung.
  Fassungsname `<Aktion> <TT.MM.> · <Ziel> · <Schreibmodell>` (≤ 60 Zeichen, an Segmentgrenzen gekürzt). Alte Sendungen,
  Einzelweg und alte Belege laufen unverändert. Bau Codex Sol xhigh im Worktree (2 Läufe, 28 min), Abnahme Claude: Suite
  486 OK, Browser am Harness (3897). Commit 2a19445, Merge 90246b7. Werkstatt 3895 gestartet (der Rechner war um 10:02
  neu gestartet, Zentrale/Werkstatt/Atelier liefen nicht): Menü da, Konsole ohne Fehler. Log
  [SPEC-prompts-mehrere-schreibmodelle-REVIEW-LOG.md](SPEC-prompts-mehrere-schreibmodelle-REVIEW-LOG.md).
  Offen: echter Lauf mit zwei Schreibmodellen (z. B. Claude Opus 5.5 hoch + Codex GPT-6.1-Sol sehr hoch).
- **Echter Lauf mit zwei Schreibmodellen (09.11.2026, Sascha: „Ja, testen“):** Rohprompt „Übungsliste aus einem
  Transkript (Ausgangsstellung, Ausführung, Wiederholungen, worauf achten; Fehlendes vermerken statt erfinden)“, Ziele
  Qwen 27B und Flash-Next, Schreibmodelle Claude Opus 5.5 hoch und Codex GPT-6.1-Sol sehr hoch (beide Abo) → 4 Läufe
  parallel, alle nach ~90 s fertig. Opus 26/29 s, ~8.100 Token; Sol 34/55 s, ~20.000 Token. Spalten je Ziel, Namen
  „Schärfen 09.11. · Qwen 27B Q4 · Opus 5.5 · hoch“ wie geplant. Inhaltlich wie am 08.11.: Opus baut je Ziel aus (was als
  Übung zählt, Varianten, feste Lückenformel, Fall „keine Übungen“/„abgeschnitten“, für Qwen das Transkript vor die
  Anweisungen), Sol bleibt nah am Original. Beide Codex-Läufe melden wieder „Skilldatei wegen Zugriffssperre nicht
  lesbar“ (Regeln standen im Auftrag) – offen, ob die nur lesende Sandbox den Skill-Pfad sperrt.
- **Menüs und Laufanzeige (10.11.2026, Sascha nach dem Test: „unklar, ob das Modell noch denkt“, „hängt hier die
  Popup-Leiste“):** Aufklappmenüs (Prompt-Typ, Schreibmodelle, „Schärfen ▾“) schließen bei Klick oder Tab-Fokus
  daneben, höchstens eins ist offen (ein Handler auf `document`). Laufende Schärfen- und Testläufe zeigen „Läuft seit
  HH:MM – das Modell arbeitet noch …“ mit pulsierendem Punkt und Laufbalken, wartende „Wartet auf den Start …“; das
  missverständliche „offen“ fehlt während des Laufs. Bei `prefers-reduced-motion` (Büro-PC) stehen Punkt und Balken
  still. Bau Sol xhigh im Worktree, Abnahme Claude: Suite 487 OK, Browser am Harness (3897). Commit de0f64b, Merge 795d505.
- **Arbeitsfläche mit Rückfragen geplant (10.11.2026, Sascha: „Links mein Prompt … rechts neuer Prompt und dann dort
  auch einfach auf verbessern klicken“, Rückfragen-Fenster nach seinem Vorlagebild, Anordnung nach meinem Ermessen):**
  Spec SPEC-prompts-arbeitsflaeche.md – links dein Prompt mit Rückfragen/Versionen, rechts der neue Prompt (direkt
  bearbeitbar, Änderungen als Fassung „Bearbeitet TT.MM. · …“), „Prompt verbessern“ stellt 0–5 Fragen nach Priorität,
  „Direkt verbessern“ ohne Fragen. Astra xhigh drei Runden ohne APPROVED (Rest eingearbeitet, nicht mehr gegengelesen;
  Abnahme prüft die Punkte aus Runde 3 gezielt). Sascha: „Ja, alles“ → Bau Sol xhigh im eigenen Worktree.
- **Arbeitsfläche gebaut und abgenommen (10.11.2026):** Sol xhigh in drei Läufen (33 + 7 + 3 min, Kontingent
  36 → 38 %), Worktree `KI-Zentrale-bau-arbeitsflaeche`, Commit c774def, Merge 6314454. Neu ist die Aktion „Rückfragen“
  (JSON, 0–5 Fragen). Die Antworten gehen als `rueckfragen` in den Auftrag, nach „Hinweise von Sascha“. Alte Aktionen
  bauen Aufträge und Prüfsummen weiter byteweise gleich. Dazu kommen die Aktion `fassung_bearbeitet` mit `herkunft.json`,
  „Neu senden“ und ein gemeinsamer Sendetransport für Composer und Arbeitsfläche.
  Die Abnahme auf 3897 fand 10 Punkte, alle behoben:
  - P1: Eine Composer-Sendung zeigte die neue Runde nicht, wenn eine bevorzugte Fassung fest oben stand.
  - Editor zu niedrig, das Feld „Weitere Wünsche“ 340 px hoch (CSS-Spezifität).
  - Laufzeile beim Fragenstellen, Reihenfolge der Fehlermeldung, Scrollsprung, Vorgabe für „Fragen stellt“, Sperre ohne
    Hinweis (jetzt „Dorthin wechseln“).
  - Nach Wechsel und „Status prüfen“ blieb die alte Runde stehen.
  Suite 511 OK (1 übersprungen), 28 neue Bedienungsabläufe. Der unveränderte Test
  `test_paralleler_doppelpost_einreihung_dedupliziert` scheiterte einmal an „Zugriff verweigert“ (Windows-Dateisperre)
  und war danach 8 von 8 Mal grün: Wackeltest, offen. Die Suite belegt mit `test_abnahme_prompts.py` selbst Port 3897;
  ein Abnahme-Harness deshalb vor jedem Suite-Lauf stoppen. Log: SPEC-prompts-arbeitsflaeche-REVIEW-LOG.md, Act 3.

## Genauigkeit (CFG) für Bilder: Feld „Genauigkeit“ und „Vermeiden“ (12.11.2026, Stufe 3x)

- **Anlass (Sascha):** „Teilweise werden die Prompts nicht richtig umgesetzt.“ Befund bei der Suche nach der Ursache:
  Das Studio rechnet Bilder seit der Übernahme aus 2Wild mit **CFG 1** (`studio.cfg` in `werkstatt\config.json`,
  nie gemessen). Bei CFG 1 überspringt ComfyUI den Negativtext ganz (`comfy/samplers.py`), das Feld „Vermeiden“ war
  deshalb am 24.09.2026 entfernt worden. Turbo (Bilder) und alle Videos führen mit `BasicGuider` ohnehin nur den
  positiven Text. Dazu kommt: Der Prompt-Enhancer ersetzt den Wunsch und erfindet Details (STUDIO.md, Abschnitt 3),
  und nichts prüft das Ergebnis gegen den Prompt.
- **Entscheidung Sascha (12.11.2026):** keine Kopie der App, sondern „Feld + Testreihe“: ein optionales Feld
  „Genauigkeit (CFG)“ mit dem früheren „Vermeiden“ im Neu-Formular (leer = exakt wie bisher) und eine fertige
  Vergleichsreihe CFG 1 / 2,5 / 4 mit gleichen Nummern ins neue Projekt „CFG-Test“. Alte Aufträge und „Nochmal“
  bleiben unverändert.
- **Gebaut:** `cfg` und `negativ` waren schon immer Auftragsfelder von `erzeugen` und stehen in der Begleitdatei –
  neu sind nur das Formular und die Schätzung. `index.html`: Block `st-genau-feld` mit `st-cfg` (Zahl 1–20,
  Schritt 0,5, Platzhalter „leer = wie bisher“) und `st-negativ-feld`/`st-negativ` (Text, 2000 Zeichen).
  `studio.js`: Feld sichtbar bei Neu, Bearbeiten und Verbessern ohne Turbo; „Vermeiden“ erst ab CFG über 1;
  ausgeblendet bei Videos, Turbo, Pose, schnellem Freistellen, 3D-Modell und beim Freistellen mit Qwen (dort ist der
  Negativtext fest leer). `erstellen` schickt `cfg` nur, wenn das Feld sichtbar und ein Wert eingetragen ist
  (leer löscht auch einen Wert aus „Mit Änderungen“), `negativ` nur ab CFG über 1. „Mit Änderungen“ füllt beide,
  Großansicht und Bibliothek zeigen sie („· CFG x“).
- **Zeitschätzung:** `cfg_wirkt(a)` (kein Turbo und CFG über 1) verdoppelt `_erwartet_qwen` und hängt `cfg` als
  sechstes Teil an `zeit_gruppe` bzw. `zeitGruppe` – CFG-Aufträge lernen getrennt nach. Die Korrekturen werden aus den
  gespeicherten Aufträgen neu berechnet, es gibt keine persisted Schlüssel, die brechen könnten.
- **Skill:** `studio.py bild/bearbeiten/verbessern … --cfg 2,5 --vermeiden "…"`; `--cfg` mit Turbo und `--vermeiden`
  ohne `--cfg` über 1 brechen mit einer Erklärung ab (`bild_stufe`). SKILL.md und STUDIO.md nachgetragen.
- **Tests:** neue Klasse `Genauigkeit` in `werkstatt\tests\test_studio.py` (Graph mit CFG 2,5 und Negativtext,
  Turbo führt weiter ohne CFG, Auftrag ohne Angabe wie bisher, CFG 0 = nicht gesetzt, −1 und 21 → 400, Videos
  behalten `cfg: null` und `negativ: ''`, Schätzung verdoppelt und eigene Gruppe). Vier bestehende
  `zeit_gruppe`-Erwartungen auf den sechs Teil Schlüssel angepasst. Suite 515 OK (1 übersprungen), Zentrale 194 OK.
- **Browser geprüft (12.11.2026, ego-browser):** Neu/Standard leer → „etwa 20 s je Bild“; CFG 4 → „etwa 35 s“ plus
  Hinweis und sichtbares „Vermeiden“; CFG 1 → „Vermeiden“ aus; Turbo → Feld aus, Schätzung unverändert;
  Verbessern mit CFG 2,5 → 10 auf 20 s; Freistellen mit Qwen, Pose und Video → Feld aus. Formular danach wieder
  auf Neu/Max/leer.
- **Nebenbefund Neustart:** Die Werkstatt wurde um 12:10:44 neu gestartet, während zwei Video-Aufträge in ComfyUI
  lagen. Sie hat beide neu übernommen und fertig gerechnet; die erste Übergabe eines Jobs lief in ComfyUI weiter und
  schrieb eine zusätzliche Datei (`Video_00015_.mp4`). Lehre: vor einem Neustart `GET /api/studio` → `auftraege`
  prüfen (`zustand` `wartet`/`laeuft`), **nicht** `/api/stand` – das ist die Transkriptions-Warteschlange.
  Gelöscht wird nichts ohne Saschas Wunsch.
- **Messreihe (12.11.2026, Projekt „CFG-Test“, 10 Bilder, 1328², Standard, gleiche Nummer je Prompt):** Apfelreihe /
  Schild / Praxisecke je CFG 1 / 2,5 / 4, dazu Praxisecke CFG 4 mit „Vermeiden“. Rechenzeit CFG 1 ≈ 17–21 s,
  CFG 2,5/4 ≈ 30–32 s (Verdopplung bestätigt). Treue: Apfelreihe (3 Äpfel rot/grün/gelb, Löffel links, Serviette rechts)
  und Schild („PRAXIS OS“ / „Raum 12“) bei allen CFG voll treu; Praxisecke liefert bei allen CFG ein voll bestücktes
  Regal (6–7 Handtücher statt drei), Rest (Positionen, Licht, Ausschlüsse) treu. „Vermeiden“ hatte in dieser Reihe
  nichts zu entfernen (die verbotenen Dinge fehlten schon bei CFG 1). **Lehre:** CFG ist kein Garant für exakte
  Stückzahlen; ein Gewinn bei Prompttreue oder Ausschlüssen ist damit nicht nachgewiesen. „Vermeiden“ wird ab CFG
  über 1 technisch berücksichtigt; seine zuverlässige Ausschlusswirkung bleibt offen. Tabelle in STUDIO.md,
  „Genauigkeit (CFG) im Detail“ (Aussage nach Prüfung am 12.11.2026 korrigiert).

### Nachprüfung und Korrekturen (12.11.2026, Auftrag Sascha)

- **Skill-Aufruf:** `--cfg 2,5` scheiterte am Python-Zahlparser. `dezimalzahl` in
  `Skills\aktiv\bild-video-studio\scripts\studio.py` akzeptiert jetzt Komma und Punkt, bei `bild`, `bearbeiten`
  und `verbessern`. Die Sperren für Turbo sowie Negativtext ohne CFG über 1 bleiben bestehen.
- **Formular:** `formMerken` speichert CFG und Negativtext, `formEinrichten` stellt beide vor der ersten Anpassung
  wieder her; der Negativtext speichert auch bei alleiniger Änderung sofort. Ein leerer CFG-Wert bleibt leer.
  Bei Turbo/Videos gehen die ausgeblendeten Werte weiterhin nicht in den Auftrag.
- **Qualitätsaussage:** Oberfläche, Skripthilfe, STUDIO.md und Skill unterscheiden stärkere Textführung von
  belegter Prompttreue. Die vorhandene Messreihe belegt keinen Qualitätsgewinn; die wirksame Einbindung des
  Negativtextes garantiert keine zuverlässigen Ausschlüsse. Neue Qualitätsmessungen wurden nicht durchgeführt.
- **Parallel-Anzeige:** `bildvideo.js` zählt nur erreichbare Prozesse (`comfy`, `weitere[].an`), nicht alle
  konfigurierten. Der ausgeschaltete Prozess 3 führt deshalb nicht mehr zur Aufforderung, drei Prozesse zu starten.
  Die Bereitschaft berücksichtigt auch den Fall, dass nur ein weiterer Prozess erreichbar ist. Die Aussage zur
  möglichen Parallelität setzt genügend freien Grafikspeicher voraus.
- **Geprüft:** Zentrale 194 Tests OK; Werkstatt 515 Tests, davon 1 übersprungen, keine Fehler (vorhandene
  ResourceWarnings außerhalb dieser Änderung). Zusätzlich 10 isolierte CLI-Fälle (beide Dezimaltrennzeichen für
  alle drei Befehle, Turbo-/Negativtext-Sperren, ungültige Zahlen), 8 Zustandsfälle der Parallel-Anzeige und
  JavaScript-Syntaxprüfung. Im echten Browser: CFG/Negativtext nach Neuladen, alleinige Negativtextänderung,
  leerer CFG-Wert, Turbo nach Neuladen, Wechsel Bild/Video; Auftragsdaten für CFG 2,5 / 1 / leer / Turbo vor dem
  Versand abgefangen und geprüft. Live-Anzeige: „Bis zu zwei Aufträge“. Keine neuen Medienaufträge, kein Neustart
  erforderlich; die statischen Dateien werden beim Neuladen direkt vom Datenträger ausgeliefert.
- **Dokumentation:** STUDIO.md sowie `bild-video-studio` (`SKILL.md`, `scripts\studio.py`,
  `references\webseiten.md`) nachgeführt. Kein Commit oder Push.

## Edge0-145B als Zentrale-Eintrag (14.11.2026)

Anlass: Video „Edge0-145B … runs on 1 GPU“ (Shaown Ships AI). Edge0 ist ein Umbau von Qwen3.8 Flash-Next zu einem
„Latent MoE“ (512 Experten je Schicht, 10 + 1 aktiv, Breite 2560, Experten in 1.792 latenten Dimensionen) mit eigener
Strata-Abspaltung `edge0-strata`. Sascha: „Ja, planen“, „Ja, laden“, „Ja, bauen“, „Ja, starten und messen“, Bildteil
„nach der Messung mal testen“. Spec und Bauprotokoll: [SPEC-edge0.md](SPEC-edge0.md).

- **Geladen:** `edge0-chat-0.2.0-windows-x64.zip` (264 MiB, SHA-256 `c7146b76…31b9` geprüft) nach
  `C:\LLM\runtimes\Edge0\paket\`; Engine 0.1.55 (CUDA 13.5, Architekturen 75/86/89/120) und eingebettetes Python 3.12
  liegen bei. Das verlangte CUDA-Toolkit 13 ist nicht nötig: Die Engine läuft mit Strata's pip-DLLs (cuBLAS 13.0.2,
  cudart 13.0.96) über `lib_dirs`. Modell `Edge0/Edge0-145B-q3k` (93 Dateien, 98,1 GiB, Größen gegen Hugging Face
  geprüft) mit `hf` aus der Fibo-Umgebung nach `C:\LLM\models\Edge0-145B-q3k`.
- **Gebaut** (Codex Sol medium, Worktree `bau/edge0`, eine Runde, Merge `2ba8143`): Art `polystrata` nimmt den
  Engine-Namen aus der Konfiguration, `vision_exe` ist optional; Edge0s `strata.exe` zählt bei leerem Programmpfad nur
  über den eigenen Server (Port 8109) zu Edge0, nicht zu Flash-Next. 10 neue Tests.
- **Stolperstein:** Erster Start brach mit „latent dense: labels.bin missing“ ab. Die Engine leitet den Ordner von
  `labels.bin` aus `STRATA_LATENT_A` ab und sucht dabei nur `/` (die Variable `STRATA_LATENT_LABELS` kennt diese Engine
  gar nicht). Mit `/` in allen `env`-Pfaden der Einstellung startet sie.
- **Gemessen über die Zentrale** (FE, Monitor an der Suprim, Proben wie Strata 20.10.2026 ohne Bild, zwei Läufe,
  `Projekte\Lokale-Wissensextraktion\nachweise\2026-11-14-edge0\`): bereit nach 23 s, 22.846 MiB auf der FE (6.873
  Experten-Plätze = 10,4 GiB, 858 MiB frei), **45–48 Token/s Text, 54–61 Code, 70.602 Token in 48 s (1.463–1.478
  Token/s)**, Antwort richtig, `max_tokens` 140.000 → 200 (`--fit-max-tokens`). **Arbeitsspeicher:** frei fiel von
  49,7 auf 2,8–3,3 GiB – alle 37,3 GiB Experten liegen fest im RAM; die PLE-Tabelle liest die Engine direkt von der
  SSD (sie warnt: „~29 MB/s zufällige 4-KiB-Lesezugriffe“). Nach dem Beenden wieder 50,2 GiB frei, Grafikspeicher 0.
  `ram_bedarf_gib` daher 46 statt geschätzt 34.
- **Vergleich:** Flash-Next auf beiden Karten schreibt etwa doppelt so schnell (Q4 v3.1 88,7 Token/s, IQ3_XXS 115–117,
  Einlesen 2.000–3.900 Token/s). Edge0 lässt zwar die zweite Karte frei, belegt aber fast den ganzen Arbeitsspeicher –
  neben einem Studio-Video wird es eng. Die Herstellerwerte (RTX 4090: 70 Token/s Chat, 92 Agent) erreicht die 3090
  nicht. Qualität: ein erster Coding-Vergleich unten („Pac-Man-Vergleich“); Agentenarbeit über DSH noch offen.
- **Bildteil-Test** (Wunsch Sascha): Flash-Nexts `mmproj-Qwen3.8-Flash-Next-BF16.gguf` liefert Vektoren der Breite 2560 –
  wie Edge0 (beide `qwen4exp`). Mit Abschnitt `vision` in der Einstellung (Strata's `strata-vision.exe` als Kopie in
  `C:\LLM\runtimes\Edge0\vision-test\`, damit die Zentrale sie nicht Flash-Next zuordnet; auf der CPU, weil die FE voll
  ist) meldet der Server `images: true`. Testbild Raum: drei Pflanzen richtig gezählt und verortet, Fenster, Wand, Boden,
  Stuhl richtig; 2–10 s je Frage. **Geht.** Danach wieder ausgebaut (Einstellung ohne Bild; Fassung mit Bild liegt als
  `vision-test\einstellung-mit-bild-cpu.json`); fest einbauen nur auf Saschas Ja (dann `vision_exe` im Eintrag).
- **RAM sparen und beide Karten** (Sascha: ob der RAM-Bedarf „wie Flash-Next auf beide Karten verteilt“ deutlich
  sinkt → „Beide testen“). Alle Starts über die Zentrale, Proben wie oben (`ergebnisse.jsonl`, Läufe
  `1karte-sparmodus-a/b`, `hilfskarte-a`):

  | Aufbau | RAM belegt | Schreiben (Token/s) | 70K einlesen | Ergebnis |
  |---|---|---|---|---|
  | eine Karte, Standard | ~46 GiB | 45–48 Text, 54–61 Code | 1.463–1.478 | läuft |
  | eine Karte, `--resident-experts` | ~36 GiB, bis ~40 mit Gesprächsspeicher | 42–44 Text, 51–58 Code | 1.210–1.214 | läuft |
  | beide Karten, Schichten geteilt, Sparmodus | ~26 GiB | – | – | Absturz bei der ersten Anfrage |
  | FE rechnet, Suprim als Experten-Hilfscache, Sparmodus | ~12 GiB | – | – | jede Anfrage endet mit NaN |

  - *Sparmodus:* Nur Experten außerhalb des Grafikspeichers liegen gesperrt im RAM (32,4 statt 37,3 GiB); frei nach
    dem Laden 13,8 GiB, mit gefülltem Gesprächsspeicher 9,6 GiB. Kosten: Schreiben ~5 % langsamer, Einlesen ~18 %.
    Seit 14.11.2026 **Standard** „eine Karte · 128K · RAM sparen“ (Sascha: „Ja, als Standard“; der Eintrag zeigt auf
    `edge0-145b-q3k-1gpu-128k-ram-sparen.json`, RAM-Prüfung 40 GiB, kein neuer Code); die schnelle Fassung ist Variante
    „eine Karte · 128K · schnell“ (`…-1gpu-128k.json`, RAM-Prüfung 46 GiB). Start ohne Wahl über die Zentrale geprüft:
    Spar-Einstellung auf der FE, 13 GiB RAM frei, Antwort richtig, sauber beendet.
  - *Schichten geteilt* (`--gpu 0,1`, Reserven 700/1800 MiB): bereit nach 24 s, 21 GiB Experten im RAM (davon 11 GiB
    Leihbereich fürs Einlesen), 27,4 GiB auf den Karten. Erste Anfrage: „layer 22 never rang (an illegal memory access
    was encountered)“ – Schicht 22 ist die erste auf der Suprim. Offener Engine-Fehler
    [Edge0-AI/Edge0#205](https://github.com/Edge0-AI/Edge0/issues/205) (gleiche Meldung auf zwei sm_86-Karten): Das
    latente D/U-Paar liegt in einem prozessweiten Zeiger auf der ersten Karte; mit Einstellungen nicht zu umgehen, auch
    mit dem Patch des Meldenden bleibt die Anfrage hängen.
  - *Suprim als Experten-Hilfscache* (`--expert-cache-device1 12500`, feste Zahl wegen Monitor; Ergebnisse über
    angeheftete Host-Puffer, kein P2P nötig; ohne Zentrale-Code über `env` `CUDA_VISIBLE_DEVICES=0,1` in einer
    Test-Einstellung): bereit nach 15 s, 12.500 Experten = 18,98 GiB auf der Suprim, nur 7,9 GiB Experten im RAM. Aber
    „non-finite logits“ bei jeder Anfrage, sobald die Suprim Experten rechnet – der Hilfscache kann die latenten
    Experten nicht.
  - *Peer-Stufe* (`--peer-device`): braucht P2P; `nvidia-smi topo -p2p r` meldet für die beiden 3090 „CNS“. Nicht getestet.
  - Den Zentrale-Umbau für zwei Karten (SPEC-edge0.md, Nachtrag; Codex Sol medium, eine Runde, 212 Tests) wieder
    herausgenommen, nicht committet; neu bauen, wenn eine Engine #205 behebt. Test-Einstellungen
    (`…-2gpu-128k.json`, `…-hilfskarte-128k.json`) und Protokolle liegen in `C:\LLM\runtimes\Edge0\`.
  - **Antwort auf Saschas Frage:** Ja, auf beiden Karten fiele der RAM-Bedarf deutlich (26 bzw. 12 statt 36–46 GiB) –
    mit Engine 0.1.55 läuft aber keine Zwei-Karten-Art. Heute spart nur der Sparmodus (~10 GiB, jetzt Standard).
- **Pac-Man-Vergleich** (Sascha: ob Edge0 auf einer Karte „ein etwas leistungsstärkeres Modell“ ist). Saschas
  einfacher Prompt „Build me a pac-man game that works in the browser. Make it look high quality.“, Sampling der
  Modellkarte (beide Server ohne eigene Werte: Temperatur 1,0, top_p 0,95, top_k 20), Seed 7, `max_tokens` 65.536,
  je ein Lauf über die Zentrale (`nachweise\2026-11-14-edge0\pacman\`, Skript `pacman_edge0.py`, Befunde in
  `ergebnisse.jsonl`). Ein erster Lauf von Edge0 mit Temperatur 0,6 geriet beim Überlegen in eine Schleife und wurde abgebrochen.

  | | Edge0 (FE, RAM sparen) | Flash-Next Q4 v3.1 + Engram Q8 (beide Karten) |
  |---|---|---|
  | Dauer, Tempo | 21 min, 62.017 Token, 49 Token/s | 10,5 min, 62.603 Token, 99 Token/s |
  | wie geliefert | startet nicht (fehlende Klammer) | friert beim ersten Wandkontakt ein (`DIRV[e.dir]` statt `DIRV(e.dir)`, 8 Stellen) |
  | nach kleiner Korrektur | spielbar (Absturztest 3 × 300 s ok) | kein Absturz mehr, aber nicht spielbar: Figuren kommen von einer genauen Feldmitte nicht weg |
  | Aussehen | Neon, zufälliges Labyrinth; Pac-Man nur als Keil (Bogen falsch herum) | sehr hochwertig: Original-Labyrinth, Automaten-Gehäuse, Seitenleisten |

  Befund: Aussehen und Umfang sind bei Flash-Next deutlich besser (Saschas Eindruck, deckt sich mit der Prüfung);
  lauffähig wird mit einer Kleinkorrektur nur Edge0, das dafür die doppelte Zeit braucht. Fehlerfrei war keins beim
  ersten Versuch.

  *Zweite Runde Flash-Next* (Sascha: mit einer Bitte um Fehlerbehebung „wird das Game funktionieren“; Skript
  `pacman_nachbessern.py`): erster Auftrag + eigene Antwort + Fehlerbericht wie von einem Nutzer (was man sieht und die
  Konsolenmeldung, keine Lösung). 10,3 min, 21.499 Token Eingabe, 61.088 Ausgabe, 98,5 Token/s. Das Modell hat die
  Ursachen größtenteils richtig benannt. Ergebnis: kein Absturz mehr, die Figuren bewegen sich, die Geister verlassen
  das Haus und jagen, Punkte und Leben zählen. **Neuer Fehler:** Beim Geradeauslaufen wird die Wand nie geprüft – ohne
  Taste läuft Pac-Man nach 1,5 s links durch den Rand und kreist dann durch Reihe 26; mit Zufallstasten 20 von 20
  Simulationen nach 0,2–28 s in einer Wand oder außerhalb des Feldes. Das Labyrinth ist jetzt aus Rechtecken erzeugt
  statt des Originals. Geisterpunkte in beiden Runden 200/400/800/800 (Kette auf 3 begrenzt). Test im ausgeblendeten
  Browser-Bereich nur mit eigenem Zeitgeber möglich (requestAnimationFrame liefert dort 0 Bilder/s).
  Nur ein Lauf je Modell bei Temperatur 1,0 – Zufall spielt mit. Beim Laden von Flash-Next fehlten auf der Monitorkarte
  83 MiB (Snagit Editor ~377 MiB; Sascha hat ihn geschlossen).
- **Offen / Ideen:** Issue #205 beobachten und mit einer neuen Engine die Schichtaufteilung erneut testen;
  Herstelleroptionen aus `model.json` (`--pcie-mode dma`, `--pcie-frac 0.1`, `--pool-workers 24`) prüfen;
  `--ple-io mmap` gegen `direct`; weitere Qualitätsläufe (zweiter Seed, Agentenarbeit über DSH); Anbieter in
  DSH/Hermes erst danach.

## Apex-35B als Testeintrag (18.11.2026)

- **Anlass:** Video von Fahd Mirza (18.11.2026) über Apex-35B-V1.0 (Apex Intelligence). Das Modell ist ein Agenten-Finetune
  von Qwen3.6-35B-A3B: MoE mit 3B aktiv, 262K Kontext, laut Modellkarte BFCL V4 84,0 (Basis 75,2),
  AutomationBench 49,3 (10,0), SWE-bench Pro 92,4 (72,4). Verglichen wird es nicht mit Qwen3.8.
  Sascha: „Ja, vorbereiten“.
- **Datei:** `C:\LLM\models\Apex-35B\Apex-35B-V1.0-Q4_K_M.gguf` aus `Apexintelligence-AI/Apex-35B-V1.0-GGUF`, 21,7 GB,
  SHA-256 `c3b92d94…6ab3355` gleich wie bei Hugging Face. Ohne Bildteil.
- **Eintrag** `apex-35b`: Art `llamacpp`, Port 8110, llama-server b11838, 128K, q8-Cache, eine RTX 3090 nach Kartenwahl.
  Sampling laut Karte: 1,0 / 0,95 / 20 / Min-P 0, `--jinja`. Die MTP-Schicht ist noch aus.
- **Erster Start auf der FE:** 22.034 MiB (Bedarf 22.500 eingetragen), Schreiben ~160 Token/s bei kurzer Antwort.
  Ein Werkzeugaufruf (OpenAI-`tools`) kam sauber als `tool_calls`. Zentrale-Tests 204/204 grün.
- **Tempo auf der FE** (Zeitangaben von llama-server, ohne Prompt-Cache):

  | Kontext | Schreiben | Einlesen |
  |---|---|---|
  | kurz | 170 Token/s | – |
  | 9K | 156 Token/s | 3.533 Token/s |
  | 29K | 130 Token/s | 3.228 Token/s |
  | 78K | 94 Token/s | 2.628 Token/s |

  Das ist etwa dreimal so schnell beim Schreiben und mehr als doppelt so schnell beim Einlesen wie Qwen 27B Unsloth.
  Das Modell liegt ganz im VRAM: Geteilter Speicher 224 MiB, das ist der Grundwert. Die ~21 GB Arbeitsspeicher des
  Prozesses sind das mmap der Datei.
- **DSH-Vergleich, Umgebung:** liegt in `%LOCALAPPDATA%\dsh-vergleich`.
  - Bestandteile: eigener DSH-Ordner, `overlay.yml` mit den Anbietern `apex-local`, `qwen27-local` und `strata-local`,
    `vergleich.py <apex|qwen27|flash> <tarif|recherche>`. Sandbox `workspace-write`, keine Websuche, keine Unteragenten.
  - Aufgabe „tarif“: Solar-Rechner mit verstecktem Blocktarif-Fehler. Geprüft wird mit versteckten Tests in
    `pruefung\test_versteckt.py`, die eine Referenzlösung vollständig besteht.
  - Aufgabe „recherche“: vier Fragen zu Kopien von PLAN.md, README.md und config.json. Die Antworten stehen fest.
- **Probe Apex (18.11.2026):**
  - **Tarif:** 9 min, 126 Modellaufrufe, 140 Werkzeugaufrufe (77 pwsh, 48 write), ~52K Ausgabe-Token. Die Ursache ist
    richtig behoben (blockweise Abrechnung), dazu kommen 7 eigene Tests, die grün sind. Versteckte Tests: 6 von 7. Bei
    0 kWh wird die Grundgebühr doppelt berechnet. Die Zusammenfassung enthält falsche Zwischenzahlen (4210 als falscher
    Wert bezeichnet, Ersparnis 2435 statt 2750), das Endergebnis von 15,2 Jahren stimmt.
  - **Recherche:** 75 s, 3 Lesevorgänge, nichts geändert. Drei Antworten stimmen und sind mit Zeile belegt. Bei Frage 2
    stimmt der Grund, der Ablageort `engine\.previous` fehlt. Kleine Unstimmigkeit: „vier Einträge“ angekündigt, drei
    aufgelistet.
- **Fester Eintrag mit 256K** (18.11.2026, Sascha: „mit dem größtmöglichen Kontextfenster, das noch passt“):
  - Varianten `256k` (Standard, 262.144 = Höchstwert des Modells) und `128k`, je mit q8-Cache. Der Name hat kein „Test“ mehr.
  - 256K auf der FE: 23.778 MiB nach dem Start, 23.802 MiB nach 240K Token Einlesen, Bedarf 23.800 eingetragen.
    Geteilter Speicher 352 MiB, das ist der Grundwert, also keine Auslagerung.
  - Mit 240K Token: Einlesen 1.677 Token/s (143 s), Schreiben 48,5 Token/s. Die Suchfrage zu Edge0 hat es richtig
    beantwortet (8109).
  - 256K passt nur auf eine Karte ohne Monitor. Rest 770 MiB, die Monitorkarte braucht 2 GiB.
  - Die Zentrale erkennt die laufende Variante an `-c 262144` bzw. `-c 131072`.
- **Wahl „128K · fest auf der Suprim (Monitorkarte)“** (18.11.2026, Sascha: „schau mal, ob das auch auf der Suprim
  laufen könnte“):
  - Variante `128k-suprim` mit `feste_karte` 1 und `-ub 256` (Kennung). Mit `-ub 512` und Bedarf 22.500 fehlten bei
    ~1,7 GB Windows-Belegung 356 MiB. Bedarf jetzt 21.800.
  - Gemessen: 23.174 MiB auf der Karte samt Windows, rund 1,4 GB frei. Nach 124K Token Einlesen 23.188 MiB, geteilter
    Speicher 152 MiB, also keine Auslagerung.
  - Tempo: Schreiben 165 Token/s kurz und 77 Token/s nach 124K, Einlesen 1.863 Token/s (124K in 67 s).
  - Grenze: Wächst die Windows-Belegung auf der Monitorkarte stark (viele Fenster, Videos), wird es eng. Dann die FE nehmen.
- **Offen:** dieselben zwei Aufgaben mit Qwen 27B (FE) und Flash-Next, etwa 45 min. Am 18.11. verschoben, weil
  der Arbeitsspeicher fehlte. Danach entscheiden, ob Apex ein DSH-Anbieter wird oder nach
  `D:\LLM-lokal\Testmodelle` geht.
- **Zusammenfassen in der Werkstatt** (18.11.2026, Auftrag Sascha): `apex-35b` steht in der Liste der lokalen
  llama.cpp-Einträge (`werkstatt\auswertung.py`, `Lokal._eintraege`), Auswerter „Lokal · Apex-35B · Q4_K_M“ angelegt.
  Probe mit 256K auf der FE:
  - Schulter-Video (11 min): Kurzzusammenfassung in 12 s, Ausführliche Analyse in 34 s. Die Kurzfassung ist richtig
    und genauer als die von Codex Sol vom 23.09. (95 % nach vorn, Testnamen, 15 → 6 Wiederholungen). Die Sätze und
    die Häufigkeit für Level 1 und 2 fehlen.
  - Osteopathie-Interview (58 min, ~64.000 Zeichen): Ausführliche Analyse in 127 s, 33.441 Token. Sie hält sich an die
    Anweisung (13 Abschnitte mit Zeitbereich, Einordnung getrennt, Liste unklarer Stellen). Stichproben zu Zahlen,
    Namen, ISG und Fresenius stimmen.
  - Fehler: „gecrushed“ als „gedopt“ gedeutet; die 20.000 € Steuer-Vorauszahlung mit dem Urlaub zu „ein Jahr mit
    20.000 Euro mehr; das andere im Urlaub“ vermengt; einige holprige Wörter („Kollegine“, „deuterbar“).
  - Die Werkstatt-Prüfung meldet „keine Zeitmarken“, weil nur Abschnittsbereiche gesetzt sind.
  - Urteil: brauchbar und sehr schnell. Wie bei jedem lokalen Modell sind Stichproben nötig.
- **DSH Desktop** (18.11.2026, Auftrag Sascha, statt des 45-min-Vergleichs): Anbieter `apex-local` „Apex-35B – lokal“
  in `~\.dsh\profiles\desktop\cordis.patch.yml`. Er bietet zwei Modelle: `apex-35b-q4km` 256K (maxTokens 52428) und
  `apex-35b-q4km-128k` 128K (maxTokens 26214). llama-server nimmt jeden Modellnamen an (geprüft), daher reicht ein
  Server. Das DSH-Modell muss zur gestarteten Variante passen. Ohne Bilder. Die YAML-Datei liest DSHs Parser
  fehlerfrei. DSH Desktop übernimmt den Eintrag erst nach einem Neustart.

## Flash-Next: Route Tail Skip gemessen (18.11.2026)

- **Anlass:** Video „Basalt Runs Qwen 3.8 Flash Next At 224 Token/sec“ (Kai). Seit Engine 0.1.42 lässt Strata auf
  CUDA-Karten einen fehlenden Experten weg, den alle Token eines Prüffensters nur auf Rang 7–10 führen
  (`STRATA_ROUTE_TAIL_SKIP`, Standard 7). Basalt läuft nur auf RTX 50 und ist für uns kein Thema.
- **Bei uns an:** Das Engine-Protokoll zeigt `STRATA_ROUTE_TAIL_SKIP=7 is ON (default)`. Bei der Standardwahl Q4 v3.1 +
  Engram Q8 128K wurden rund 18 von 480 Expertenrechnungen je Token weggelassen, also etwa 4 %
  (112.404 in ~6.200 Token).
- **Messung:** Prompts Geschichte, Code und Interview-Transkript (20.107 Token), Temperatur 0, ohne Denken,
  700 Token. Je Durchgang 3 Runden, Reihenfolge mit Skip → ohne → mit Skip, jeweils frisch gestartet. Mediane in Token/s:

  | | Geschichte | Code | Dokument 20K | Einlesen 20K |
  |---|---|---|---|---|
  | mit Skip (6 Läufe) | 86,4 | 108,1 | 83,3 | 12,3–12,9 s |
  | ohne Skip (3 Läufe) | 85,5 | 101,1 | 79,7 | 12,4–13,0 s |

  Ohne Skip ist das Schreiben 1–6 % langsamer, im Mittel etwa 4 %. Das Einlesen ist gleich schnell.
- **Genauigkeit** nicht selbst gemessen. Ohne Skip rechnet die Engine laut Strata-Doku wieder byte-gleich wie vor 0.1.42.
- **Entscheidung Sascha (18.11.2026, „Ja, ausschalten“):** Der Skip ist für alle fünf Q4-Einstellungen aus.
  Dafür steht `"env": {"STRATA_ROUTE_TAIL_SKIP": "0"}` in `strata-unsloth-ud-iq4_xs-{2gpu-128k,2gpu-256k,v31-2gpu-128k,
  v31-q8engram-2gpu-128k,v31-q8engram-2gpu-256k}.json`. Nach dem Neustart gibt es keine „ON“-Zeile und keine
  übersprungenen Experten mehr, die Antwort ist richtig.
- **Überall aus (Sascha 18.11.2026: „überall bitte ausschalten ohne Rückfrage“):** `STRATA_ROUTE_TAIL_SKIP=0` steht im
  `env` aller 30 Server-Einstellungen in `C:\LLM\runtimes\Strata`, `PolyStrata`, `Edge0` und `Strata-DeepSeek`.
  Dazu gehören IQ3_XXS, Edge0 (alle vier), Ornith über PolyStrata, DeepSeek V4.1 Flash und die alten Testdateien;
  vorhandene `env`-Werte bleiben erhalten. Alle vier `serve\server.py` reichen `env` an die Engine weiter (geprüft).
  - Ornith über PolyStrata hatte nie übersprungen, weil alle 10.496 Experten im Grafikspeicher liegen.
  - Bei Edge0 (eine Karte, viele Fehltreffer) kostet das vermutlich mehr Tempo als die ~4 % bei Flash-Next.
    Das ist noch nicht gemessen.

## DaisyRose-27B als Testeintrag (19.11.2026)

- **Anlass:** ein Video über DaisyRose-27B von RadixArk. Das ist Qwen3.8 27B, nur mit Reinforcement Learning
  nachtrainiert (ohne SFT und ohne Distillation). Laut Hersteller ist es besser bei Agenten- und Terminalaufgaben:
  Terminal Bench 4.1 12,0 statt 5,6, DeepSWE 46,2 statt 42,2, IFBench 82,4 statt 79,5. Die Testumgebungen sind
  teils intern.
- **Datei (Sascha: „ja lad mal Xylolabs runter“):** Es gibt GGUF-Fassungen von Xylolabs, bartowski und angt.
  Gewählt wurde Xylolabs, weil sie Kalibrierdaten (imatrix) nutzt, dem Layout von Unsloth UD-Q4_K_M folgt und den
  MTP-Kopf in voller Dateigenauigkeit hat. Nach ihrer eigenen Messung liegt sie am nächsten an BF16 (KL 0,011,
  bartowski 0,012, angt 0,022).
  - `C:\LLM\models\DaisyRose-27B\DaisyRose-27B-Q4_K_M.gguf`: 16,65 GB, SHA-256 `ce34fbc0…ca8d`, stimmt mit
    Hugging Face überein.
  - `mmproj-DaisyRose-27B-Q8_0.gguf`: 0,63 GB, SHA-256 `22d95bf1…01c7`, stimmt überein.
  - Gebaut wurde sie mit llama.cpp b12531. Wir nutzen b11838; ob das lädt, ist noch ungeprüft. Die Bauart ist
    dieselbe wie beim laufenden `qwen27-unsloth`.
- **Eintrag `daisyrose-27b`:** Port 8111, gebaut wie `qwen27-unsloth`.
  - fest auf der FE, 128K, q8-Cache, MTP mit 3 Vorschlägen, Bildteil im Arbeitsspeicher
  - Sampling laut Modellkarte: 1,0 / 0,95 / 20 / 0
  - Die Chat-Vorlage kennt die Denkstufen `xhigh` (ihr Standard), `medium` und `low`. Daraus sind drei Varianten
    geworden, Standard ist `medium`.
  - Bedarf 23.000 MiB, gemessen 22.289
- **Startprobe (Sascha: „Ja, entladen“):** ComfyUI 1 wurde über die Zentrale entladen. Mit b11838 bricht der Start
  ab: `check_tensor_dims: tensor 'blk.0.ssm_beta.weight' not found`.
  - Die Xylolabs-Datei hat zusammengelegte Tensoren: `attn_qkv_gate` statt `attn_qkv` + `attn_gate`, `ssm_beta_alpha`
    statt `ssm_beta` + `ssm_alpha`. Die Unsloth-Datei von Qwen3.8 27B hat noch die getrennte Form.
  - Diese Form braucht einen neueren llama.cpp; Xylolabs nennt b12531. Auf dem Rechner liegen b10754, b11669, b11838
    und unsloth-b10715.
- **Neuer llama-server (Sascha: „Ja, neuer llama.cpp“):** b12549, das neueste Release vom 19.11.2026, in
  `C:\LLM\runtimes\llama-b12549-cuda`. Geladen wurden `llama-b12549-bin-win-cuda-13.5-x64.zip` und
  `cudart-llama-bin-win-cuda-13.5-x64.zip`, SHA-256 stimmt mit dem GitHub-Release überein. Nur `daisyrose-27b` nutzt
  ihn; alle anderen Einträge bleiben auf b11838. Der Treiber 617.42 meldet CUDA 13.4, die Laufzeit 13.5 läuft
  trotzdem.
  - Start auf der FE: bereit nach 9 s. Geladen sind der MTP-Entwurf, der Bildteil und 128K.
  - Speicher: 22.249 MiB nach dem Start, 22.289 nach 60K Einlesen und einem Bild.
- **Messung (Denkstufe medium, Werte aus den llama-server-Timings):**

  | Test | Einlesen Token/s | Schreiben Token/s | MTP angenommen |
  |---|---|---|---|
  | kurze Frage | – | 73,3 | 51 % |
  | Interview 20K | 1.374 | 71,9 | 60 % |
  | Interview ×3, 60K | 1.094 | 57,3 | 58 % |
  | Bild (1.789 Token) | – | 72,6 | 52 % |

  - Zum Vergleich `qwen27-unsloth` mit b11838: schreibt 54,6 / 53,5 / 41,9 Token/s (kurz / 34K / 72K) und liest
    1.210 / 994 Token/s ein (8K / 34K). DaisyRose schreibt also etwa ein Drittel schneller. Weil der llama-server
    neuer ist, ist nicht getrennt, wie viel davon auf ihn und wie viel aufs Modell geht.
  - Inhalt: Die Zusammenfassung mit Zeitmarken stimmt in den Stichproben, die Bildbeschreibung ist richtig.
    Einzelne Schreibfehler kommen vor, etwa „Z-Scheinen“ statt „Z-Scheiben“, „plädiiert“, „Sarcolemma“.
  - Gedacht wird kurz: bei medium 470 bis 3.400 Zeichen.
- **DSH Desktop:** Anbieter „DaisyRose 27B – FE (128K)“ (`daisyrose-local`, Modell `daisyrose-27b-q4km`, 128K, maxTokens
  26.214, Text und Bild).
- **Qwen 27B Q4 auf b11838 und b12549 (Sascha: „Ja, messen“):** Gemessen wurde `qwen27-unsloth`, Denkstufe low, mit
  demselben Skript und denselben Prompts, je ein Lauf auf der FE.

  | Test | b11838 Schreiben | b12549 Schreiben | Einlesen (b11838 / b12549) | MTP angenommen |
  |---|---|---|---|---|
  | kurze Frage | 58,4 | 70,5 | – | 45 % / 52 % |
  | Interview 20K | 63,9 | 68,9 | 1.285 / 1.303 | 63 % / 60 % |
  | Interview ×3, 60K | 48,5 | 53,2 | 1.051 / 1.050 | 54 % / 55 % |

  - Mit dem neuen Server schreibt Qwen 27B 8–20 % schneller; das Einlesen ist gleich. Die Werte stammen aus je einem
    Lauf, die Antwortlängen unterscheiden sich, die Zahlen sind also nur ungefähr.
  - Speicher: 23.109 MiB mit b11838, 23.157 MiB mit b12549.
  - DaisyRose ist damit nur noch 3–8 % schneller als Qwen 27B auf demselben Server. Der große Abstand in der ersten
    Messung kam also vor allem vom neuen llama-server.
  - `qwen27-unsloth` läuft seit dem 19.11.2026 auf b12549 (Sascha: „Ja, behalten“). Rückweg: `programm` wieder auf
    `llama-b11838-cuda`.
- **Noch offen:** Vergleich bei Agentenarbeit (testet Sascha selbst in DSH). In der Werkstatt ist DaisyRose noch kein
  Zusammenfasser. Auf b11838 laufen weiter `qwen27-iq3s`, `qwen27-abl`, `apex-35b`, `qwen35-3d-coder` und
  `qwen35-glb-coder`, auf b10754 `lightonocr`.

## Video weicht auf den freien Prozess aus (24.11.2026)

- **Anlass (Sascha):** Die Suprim sei „so voll, ohne dass etwas gemacht wird“, Videos liefen dort nicht mehr. Befund:
  Auf der Suprim lagen nur Windows und Programme, kein Modell und kein ComfyUI. Größter Einzelposten nach den
  Windows-Zählern war der Snagit Editor (rund 2 GiB zugesagt, läuft seit dem Windows-Start), dazu Desktop, Codex-App,
  Explorer und Claude; zusammen 4,1 GiB zugesagt, zum Messzeitpunkt 2,7 GiB tatsächlich belegt. Die Zähler je Programm
  sind in sich nicht stimmig (Spalte „dediziert“ summiert auf 15 GiB) und nur ein Hinweis. Die Zentrale schreibt die
  Belegung nicht mit; was mittags genau auf der Karte lag, ist nicht belegt.
- **Grenze:** Ein INT8-Video braucht auf der Monitorkarte 19.456 MiB. Mit 768 MiB Reserve passt es, solange Windows und
  Programme dort höchstens 4.352 MiB belegen.
- **Fehler im Studio:** `_wer_zuerst` gab ein Ein-Karten-Video dem Video-Prozess (Suprim), sobald der nichts rechnete,
  ohne zu prüfen, ob es dort passt; hatte Prozess 2 den Auftrag genommen, hielt er ihn fest. Im Log: 12:09–12:17 vier
  Videos bei Prozess 2 ohne Start, die FE war frei; 08:05–08:27 wartete ein Video 22 Minuten.
- **Geändert** ([SPEC-video-ausweichen.md](SPEC-video-ausweichen.md), gebaut von Codex Sol xhigh im Worktree, ein Lauf
  ohne Korrekturrunde; nur `werkstatt/studio.py`, Abschnitt „Ablauf“):
  - Verteilen: Mit frischem Stand bekommt das Video der erste freie Video-Prozess, bei dem es jetzt passt, sonst ein
    anderer freier Prozess, bei dem es jetzt ganz auf eine eigene Karte passt. Passt es nirgends oder ist der Stand
    älter als 15 s, bleibt es wie bisher beim Video-Prozess.
  - Zurückgeben: Fehlt einem Prozess, der das Video schon genommen hat, der Speicher, und würde ein anderer freier
    Prozess es laut demselben Stand jetzt rechnen, geht der Auftrag zurück in die Schlange (Protokollzeile „zurück in
    die Schlange“). Ein Abbruch gewinnt. Nicht bei Gründen der Zentrale, abgelehnter Anmeldung, Bildern,
    Hilfsabläufen und `video_hochrechnen`.
- **Tests:** 13 neue in `werkstatt/tests/test_parallel.py` (`VideoAusweichen`), eine vorhandene Behauptung angepasst
  (Suprim voll und FE frei → jetzt Prozess 1). Werkstatt 528 Tests: 1 Fehler, weil Port 3897 von einem anderen Programm
  belegt war (`test_echte_http_routen_auf_3897…`, nicht Teil dieser Änderung), 1 übersprungen; Zentrale 205 grün.
- **Am echten System geprüft (24.11.2026):** Suprim mit 2,6 GiB künstlich gefüllt (17,9 GiB frei), zwei Videos aus
  Text (960 × 544, 5 s, Schnell) bestellt. 14:43:41 Video 1 sofort auf der FE (51,7 s); 14:43:44 nahm Prozess 2 das
  zweite und wartete; 14:44:35 „zurück in die Schlange (ComfyUI 2 (Suprim) hat keinen Platz, ComfyUI ist frei)“, dann
  auf der FE (48,3 s). Gegenprobe ohne Füllung: Video 3 ging wie bisher an Prozess 2 auf die Suprim.
- **Beobachtet, nicht geklärt:** Das erste Video auf der Suprim brauchte 180 s. Das erste Laden des Videomodells
  dauerte dort etwa 3 Minuten (auf der FE 15 s), die Schritte danach liefen mit 8 s je Schritt wie auf der FE.
- **Nicht geändert:** Bilder und Hilfsabläufe; die Belegung durch Windows-Programme selbst.
- **Probe Snagit (24.11.2026, 16:28):** Sascha hat Snagit beendet (Editor und Capture laufen nicht mehr). Windows und
  Programme belegen auf der Suprim danach 1,7 GiB statt 2,7 GiB (Zentrale 1.787 statt 2.751 MiB, Windows-Zähler 1.662
  statt 2.732 MiB) – rund 1 GiB weniger, passend zu den 877 MiB, die der Editor vorher tatsächlich auf der Karte hielt
  (zugesagt 2.018 MiB). Abstand zur Grenze von 4.352 MiB: vorher 1,6 GiB, jetzt 2,6 GiB. Gemessen als Rest neben dem
  Zwischenspeicher von ComfyUI 2 (20,7 GiB), nicht auf leerer Karte. Schon mit laufendem Snagit lag die Karte bei der
  Messung um 12:20 unter der Grenze; was mittags zusätzlich belegt war, bleibt unbelegt.
- Eingecheckt als `eb16241` und gepusht; Bau-Worktree und Zweig `bau/video-ausweichen` sind entfernt.

## Apex-35B: MTP gemessen (24.11.2026)

- **Anlass:** Video „Qwen 3.8 Flash Next At 193 Tok/s“ (Locally) nennt MTP als ersten Hebel. Bei Strata (`--mtp` in allen
  Einstellungen), Qwen 27B Q4 und DaisyRose läuft es schon; nur bei Apex war die Schicht vorhanden, aber aus.
  Sascha: „Ja, messen“.
- **Messung:** Wahl 128K auf der FE über die Zentrale, llama-server b11838, einmal ohne und einmal mit
  `--spec-type draft-mtp --spec-draft-n-max 3`. Drei Prompts (Geschichte, Code, Auszug aus PLAN.md mit 32.363 Token),
  Temperatur 0, 1.000 Token Antwort, Denken an, ohne Prompt-Cache, je 3 Runden. Mediane:

  | | Geschichte | Code | Schreiben nach 32K | Einlesen 32K | Karte nach dem Start |
  |---|---|---|---|---|---|
  | ohne MTP | 168,3 Token/s | 168,3 Token/s | 128,2 Token/s | 3.227 Token/s | 22.034 MiB |
  | mit MTP | 167,0 Token/s | 188,7 Token/s | 141,6 Token/s | 2.941 Token/s | 23.160 MiB |

  Angenommene Vorschläge: 42 % (Geschichte), 54 % (Code), 44 % (Dokument).
- **Befund:** Schreiben 0–12 % schneller, Einlesen 9 % langsamer, 1.126 MiB mehr Grafikspeicher (23.216 MiB nach dem
  32K-Lauf). 256K (23.778 MiB ohne MTP) und die Suprim-Wahl (rund 1,4 GB frei) passten damit nicht mehr auf eine
  RTX 3090. Die Antworten weichen bei Temperatur 0 von denen ohne MTP ab (andere Prüfsummen); die Qualität ist nicht
  verglichen.
- **Entscheidung Sascha (24.11.2026, „Nein, aus lassen“):** MTP bleibt bei Apex aus, auch keine eigene Wahl
  „128K mit MTP“ für die FE. Der Eintrag ist wie vor dem Test, dazu `mtp_grund`. Zentrale neu gestartet,
  Tests 205/205 grün. Messdateien: `Projekte\Lokale-Wissensextraktion\nachweise\2026-11-24-apex-mtp`.

## Flash-Next: Strata v0.2.21 gegen v0.2.1.3 gemessen (24.11.2026)

- **Anlass:** Recherche „bessere Möglichkeiten für zwei RTX 3090“ (erster Punkt unter „Offen“); Sascha: „Ja neue Fassung
  testen“.
- **Aufbau:** zweite Installation `C:\LLM\runtimes\Strata-0.2.21` (Einzelheiten und Warnung zum Setup unter „Offen“).
  Testserver auf Port 8112, direkt gestartet, Grafikspeicher bei der Zentrale angemeldet (`/api/platz`, 23.400 +
  22.000 MiB). Test-Einstellungen `terminal\strata-test-q8engram*.json`: wie vom Setup geschrieben, dazu `--native` und
  `--ple-gguf` auf den Ordner mit Engram Q8, also dieselben Dateien wie die Standardwahl der Zentrale. Rechner vorher
  neu gestartet, 50–52 GiB RAM frei, Monitor an der Suprim.
- **Verfahren:** jede Fassung frisch gestartet. (a) `tools\strata_bench.py --long` der alten Installation gegen den
  jeweiligen Port, 3 Läufe, Mediane. (b) Drei lange Antworten (Geschichte, Code, Auszug aus PLAN.md mit 32.393 Token),
  Temperatur 0, ohne Denken, 700 Token, 3 Runden, Mediane.

  | | alt: v0.2.1.3, Engine 0.1.45.3, MTP | neu: Engine 0.1.67, MTP | neu: DFlash2 (Schwelle 0,35) | neu: DFlash2 (0,5) |
  |---|---|---|---|---|
  | Geschichte (Token/s) | 86,2 | 94,2 | 93,0 | 92,0 |
  | Code (Token/s) | 110,2 | 116,7 | 114,8 | 118,7 |
  | Schreiben nach 32K (Token/s) | 97,0 | 103,3 | 100,0 | 104,7 |
  | Einlesen 32K, lange Antwort (Token/s) | 2.012 | 2.193 | 2.363 | 2.336 |
  | Messwerkzeug: kurzer Chat (Token/s) | 100,1 | 106,5 | 99,5 | – |
  | Messwerkzeug: Einlesen 4K / 16K / 32K | 976 / 1.750 / 2.112 | 978 / 1.832 / 2.178 | 1.014 / 1.906 / 2.309 | – |
  | Agent: erstes Token je Folgerunde | 4,06 s | 2,16 s | 2,21 s | – |
  | Agent: Schreiben (Token/s, je 64 Token) | 77,2 | 127,6 | 103,6 | – |
  | Karten nach dem Laden (MiB) | 23.369 / 23.083 | 22.375 / 22.745 | 22.425 / 23.411 | – |
  | RAM frei, geladen | 11–12 GiB | 11–15 GiB | 10–13 GiB | 12–14 GiB |

- **Befund:** Schreiben 6–9 % schneller, Einlesen bis 9 % (mit DFlash2 bis 17 %, dann ist die MTP-Schicht nicht
  geladen). Deutlich besser in Agenten-Sitzungen: erste Runde 1,2 statt 2,7 s bis zum ersten Token, Folgerunden
  1,4–4,0 statt 3,5–4,4 s. DFlash2 schreibt hier nicht schneller als MTP, auch nicht mit Schwelle 0,5. Die rund
  150 Token/s des Linux-Rezepts werden unter Windows nicht erreicht (Engine-Protokoll: „page-locking refused (out of
  memory); trying pageable memory“). Die Engine hält ihre Reserve für die Monitorkarte selbst (WDDM, 1.280 MiB), kein
  Auslagern beobachtet. Drafter-Wortschatz: Bei DFlash2 wählt der Server nach der Systemsprache „latin“, die
  MTP-Kopie nutzt weiter „cjk“.
- **Nicht geprüft:** Genauigkeit der Antworten, Bilder, 256K, Werkzeugaufrufe über DSH, Dauerbetrieb.
- **Stand nach der Messung:** Zentrale und alte Installation unverändert, Karten danach frei. Programm 2,1 GB; Daten:
  `mtp`-Kopie 6,5 GB, Pack 1,4 GB, DFlash2 0,5 GB. Messdateien:
  `Projekte\Lokale-Wissensextraktion\nachweise\2026-11-24-strata-0221`.
- **Zusätzliche Wahl in der Zentrale (24.11.2026 abends, Sascha: „Ja, vorbereiten“, dann „ok testen“):**
  - Variante `q4-v31-q8-s21` „Q4 v3.1 + Engram Q8 · Strata 0.2.21 (neu, im Test) · 128K · mit Bildern“ im Eintrag
    `flash-next-strata`, gleicher Port 8095, RAM-Prüfung 40 GiB. Standard bleibt `q4-v31-q8` aus der alten Installation.
  - Feste Einstellung `C:\LLM\runtimes\Strata-0.2.21\terminal\strata-unsloth-ud-iq4_xs-v31-q8engram-2gpu-128k.json`:
    wie gemessen (Engram Q8, `--resident-budget-gib 45`, Tail Skip aus), `"drafting": "mtp"`, Modellname
    `…-v31-q8engram-s21` (daran erkennt die Anzeige die Variante), Aliasnamen der alten Fassung.
  - Code ([SPEC-strata-zweite-installation.md](SPEC-strata-zweite-installation.md), gebaut von Codex Sol xhigh im
    Worktree `C:\Worktrees\ki-zentrale-strata21`, Zweig `bau/strata-zweite-installation`, 3 min 40 s, keine
    Korrekturrunde, rund 0,94 Mio. Eingabe-Token, davon 0,87 Mio. aus dem Cache, 10.833 Ausgabe-Token): `erfassung.py` kennt die Engines, Bildprozesse und Server-Skripte des Eintrags und aller Varianten
    (`strata_engines`, `strata_visions`, `strata_skripte`), `aktionen.py` nutzt sie für die Reihenfolge beim Beenden.
    Abweichung vom Spec, angenommen: Die Kommandozeile des Python-Servers wird jetzt als ganze Argumente geprüft
    (Skriptpfad exakt, `--port 8095` als Paar) statt als Teilzeichenkette – enger als vorher.
  - Tests: 213 grün (vorher 205), im Worktree und im Hauptordner außerhalb des Sandkastens gelaufen.
  - **Abnahme am echten System** (53 GiB RAM frei, Zentrale neu gestartet): neue Wahl über `/api/plan` und
    `/api/starten` → bereit nach 32 s, Detail zeigt den Variantennamen, Grafikspeicher steht unter Strata (22.385 +
    22.033 MiB, daneben 751 MiB Windows), alle vier Prozesse stammen aus `Strata-0.2.21`, Anfrage mit dem DSH-Modellnamen
    beantwortet. Beenden über die Zentrale: Port frei, keine Prozesse übrig, Karten frei. Gegenprobe Standardwahl:
    startet aus der alten Installation, bereit, Speicher unter Strata, sauber beendet.
  - **256K-Wahl (25.11.2026, Sascha: „256k mit bilder bitte kurz testen und auch als wahlmöglichkeit installieren“):**
    Variante `q4-v31-q8-s21-256k` „… Strata 0.2.21 (neu, im Test) · 256K · mit Bildern“, RAM-Prüfung 42 GiB, Einstellung
    `…\terminal\strata-unsloth-ud-iq4_xs-v31-q8engram-2gpu-256k.json` = Kopie der 128K-Datei mit `--max-context 262144`
    und `--resident-budget-gib 43` (so rechnet es das neue Setup für 256K: der Kontextspeicher liegt mit 3,6 GB im RAM).
    Kein Code nötig, nur `config.json` und `test_varianten.py` (von Hand, 213 Tests grün).
    Kurztest über die Zentrale (46,5 GiB RAM frei): bereit nach 35 s, `/health` 262.144 mit Bildern, Anzeige zeigt die
    Variante. Testbild (Wort, Zahl, drei farbige Formen) in 2,7 s richtig gelesen. Prompt aus PLAN.md + STUDIO.md mit
    179.389 Token: Kennwort aus der Mitte und erste Überschrift richtig, Einlesen 2.584 Token/s (70 s). Drei lange
    Antworten, 2 Runden: Geschichte 93, Code 114, nach 32K 96 Token/s, Einlesen 32K 2.163 – wie bei 128K.
    Karten 22.415 + 23.389 MiB, RAM frei geladen 6,7–7,7 GiB (128K: 11–15). Sauber beendet. In DSH dazu den Eintrag
    „Qwen3.8-Flash-Next · Strata 256K“ wählen. Messdateien im selben Nachweise-Ordner (`strata_256k_test.*`,
    `neu_0167_256k.json`).
  - **Nicht geprüft:** DSH-Agentenlauf, Dauerbetrieb, Genauigkeit; Bilder nur mit einem einfachen Testbild.
  - **Committet und auf GitHub gepusht am 25.11.2026 (Sascha: „Ja, einchecken“, „Ja, pushen“):** Zentrale-Code,
    Tests, `config.json`, Kopfzeile, Spec und Doku dieser Arbeit als Commit `5cc56f8` auf `main`. Bau-Worktree und Zweig
    `bau/strata-zweite-installation` sind am 25.11.2026 entfernt (Sascha: „ja bauworktree entfernen“; vorher
    geprüft, dass dort nichts lag, was auf `main` fehlt).
  - **Lehre aus diesem Lauf:** Zeit kostete vor allem das Setup der neuen Strata-Fassung (Abschottung gegen das
    Einsammeln alter Modelldateien) und der Drafter, den das Setup trotz `--drafter dflash2` nicht lädt
    (`strata.py drafting fetch`). Der Bau selbst ging in einem Stück. Keine Änderung an Skills nötig.
- **Offen (Sascha entscheidet):** neue Wahl zum Standard machen (nach eigenem Eindruck über DSH).
- **Anzeigefehler in der Kopfzeile behoben (25.11.2026, Bildschirmfoto Sascha, dann „Ja, beheben“):** Während eines
  Starts schob sich die Reiterleiste (Modelle / Monitor / Chat) über den Titel „Modellzentrale“ und die Standzeit,
  wenn der Text der laufenden Aktion lang war (hier: „… (Q4 v3.1 + Engram Q8 · Strata 0.2.21 (neu, im Test) · 256K ·
  mit Bildern) wird gestartet …“). Ursache: Der Titelblock durfte auf 0 schrumpfen (`flex: 1; min-width: 0`), sein
  Inhalt lief dann unter die Reiter. Nur `zentrale\web\style.css` geändert: Titel schrumpft nicht mehr
  (`flex: 1 0 auto`), Reiter und Knopf bleiben fest, der Aktionstext bricht um statt zu drängen; bis 900 px Breite
  steht er in einer eigenen Zeile. Im Browser mit dem langen Text nachgestellt (per Skript gesetzt, kein echter
  Modellstart) bei 1280, 1000, 800 und 480 px, dazu Chat-Reiter und ein kurzer Text: nichts überdeckt sich, kein
  Querlauf, bei 1280 px bleibt die Kopfzeile gleich hoch, ohne Aktion sieht alles aus wie vorher. Kein Neustart der
  Zentrale nötig (Seite neu laden).

## Flash-Next UD-Q4_K_XL gegen UD-IQ4_XS gemessen (25.11.2026)

- **Anlass:** Saschas Frage nach +64 GB DDR5 und größeren Quantisierungen, dann „Ja, laden und messen“: mit den
  jetzigen 64 GB prüfen, was die größere Unsloth-Fassung kostet.
- **Geladen:** UD-Q4_K_XL (v3.1, Hugging Face Revision `f5d175de…`), Teile 1–3 nach
  `C:\LLM\models\Qwen3.8-Flash-Next\UD-Q4_K_XL-v3.1\UD-Q4_K_XL`, Teil 4 (Engram IQ4_NL) als Hardlink auf den
  gleichen Teil von UD-IQ4_XS; alle SHA-256 geprüft. Teile 1–3 sind 82,5 GB statt 64,9 GB. Dazu
  `UD-Q4_K_XL-v3.1-Q8engram` (Hardlinks: Teile 1–3 Q4_K_XL, Teil 4 = Engram Q8 wie beim Standard).
- **Eingerichtet** nur in Strata 0.2.21 (abgeschottet mit `STRATA_SETTINGS_FILE`/`--data-dir`): Pack
  `Strata-0.2.21-data\packs\unsloth-ud-q4_k_xl`, Einstellung `strata-unsloth-ud-q4_k_xl-q8engram-2gpu-128k.json`
  (Port 8112, sonst wie `q4-v31-q8-s21`: MTP, 128K, Bilder, `--resident-budget-gib 45`). **Nicht in der Zentrale.**
- **Gemessen, gleicher Tag, gleiches Skript** (Temperatur 0, ohne Denken, 700 Token, Median aus 3 Runden; Engine
  0.1.67, MTP, Engram Q8, beide Karten):

  | | Geschichte | Code | 32K-Dokument schreiben | 32K einlesen | RAM frei nach Laden |
  |---|---|---|---|---|---|
  | UD-IQ4_XS (jetziger Standard) | 94,9 | 121,8 | 101,9 | 2.146 | 14,1 GiB |
  | UD-Q4_K_XL | 66,5 | 74,5 | 71,0 | 1.638 | 3,5 GiB |

  Q4_K_XL ist beim Schreiben 30–39 % und beim Einlesen 24 % langsamer; der Arbeitsspeicher ist fast voll (danach
  2,7 GiB frei). Ursache: rund 17 GB mehr Expertengewichte, von denen weniger auf die Karten und in den RAM passen.
  Bereit nach 40 s (IQ4_XS 33 s). Genauigkeit nicht verglichen.
- **Einordnung:** Mit 64 GB lohnt Q4_K_XL nicht. Mit +64 GB RAM fiele der Engpass im Arbeitsspeicher weg, der
  Abstand beim Schreiben würde kleiner, bliebe aber wegen der größeren Experten (mehr Lesen je Token) bestehen –
  Schätzung, nicht gemessen.
- Belege: `Projekte\Lokale-Wissensextraktion\nachweise\2026-11-24-strata-0221\q4kxl_s21.json` und
  `q4iq4_s21_heute.json`. Zum Vergleich lief der Standard als Kopie `strata-vergleich-iq4-q8engram-8112.json`.
- **Verschoben am 25.11.2026 (Sascha: „Nach Testmodelle“):** alles nach
  `D:\LLM-lokal\Testmodelle\Qwen3.8-Flash-Next-UD-Q4_K_XL-v3.1` (Modellteile 1–4 mit SHA-256 auf D: geprüft, dann auf
  C: entfernt; `download.log`, `erwartet.sha256`; Unterordner `strata-0.2.21` mit Pack, Einstellungen, Startskript und
  Logs). Der Hybrid-Ordner bestand nur aus Hardlinks und ist entfernt; Standard-Dateien (UD-IQ4_XS, Engram Q8) unberührt.
  Rund 112,8 GB auf D:. Nicht in der Zentrale.

## Kleine Gesichter in Videos mit H3 nachrechnen: Probe (26.11.2026)

- **Anlass:** Clipping zum Workflow „H3 FaceFix“ (PixelAILabs): kleine, verschmierte Gesichter in H3-Videos als
  Ausschnitt neu rechnen. Das Studio konnte das nicht. Plan [SPEC-video-gesichter.md](SPEC-video-gesichter.md) (drei
  Astra-Runden, Protokoll daneben), Probeskript von Codex Sol xhigh in `C:\Worktrees\gesicht-probe` (nicht im Repo,
  **kein Einbau**). Nur Kernknoten von ComfyUI 0.37, Platz über `/api/platz` wie die Werkstatt.
- **Verfahren:** SAM 3.1 sucht „face“ → Ausschnitt 768 × 768 um das Gesicht (2,5 × Gesichtshöhe, Bahn geglättet) →
  H3 Ref2VA INT8 mit acc8-LoRA, leerer Prompt, Originalton als Führung (`MiniMaxH3AddGuide`), neu ab σ 0,92 (S92,
  8 Schritte) oder 0,80 (S80, 4 Schritte) → weich zurückgesetzt. Außerhalb der Maske bleibt jedes Pixel gleich, die
  Tonpakete sind bitgleich (MD5 geprüft).
- **Läufe** (warm, ComfyUI Prozess 1, Modell FE, Text-Encoder/VAE Suprim):

  | Lauf | Clip | Porträt | Sigmas | H3 | Spitze FE / Suprim | Ergebnis |
  |---|---|---|---|---|---|---|
  | L1 | A `Werkstatt-Abnahme/Video_00017_` (ohne Sprache, Frau links ~50 px) | ohne | S92 | 136 s (mit Laden) | 23.758 / 9.360 MiB | schärfer, aber andere, jüngere Frau, **redet** |
  | L2 | B `Gesicht-Test/Video_00001_` (aus Porträt `Bild_00027_`, Gesicht 18–39 px, zerlaufen) | mit | S92 | 133 s | 23.230 / 9.970 MiB | **klar besser**, ähnlich zum Porträt |
  | L3 | B | ohne | S92 | 97 s | 23.102 / 9.362 MiB | sauber, aber eine andere Frau |
  | L4 | B | mit | S80 | 62 s | 23.230 / 10.002 MiB | behebt zu wenig, Fehler bleiben sichtbar |

  Ein Gesicht in 5 s von Finden bis Datei (L2): Finden 32 s, Ausschnitt 8 s, H3 141 s, Zurücksetzen 38 s ≈ 3,7 min.
- **Befund Clip B:** Das Original hat ein zerlaufenes Gesicht (Augen verschmiert, Mund gespalten, bei 1× sichtbar).
  L2 zeigt über die ganze Länge ein stimmiges Gesicht mit Augen, Brauen und Lächeln, ruhiger als das Original
  (Bild-zu-Bild-Änderung im Gesicht 9,1 statt 11,7), ohne sichtbare Naht (Bildfolgen 55–61 und 96–107 geprüft).
  L3 ist ebenso sauber, aber schmaler im Gesicht und weniger wie das Porträt: **Das Porträt bringt die Ähnlichkeit**
  (Wertung L2 gegen L3). VAE-Rundlauf (bleibt zerlaufen) und Schärfung (verstärkt die Fehler) helfen nicht.
  Lippenschluss: zweites b in „blei-b-en“ bei Bild 58 (im Ton belegt: Einbruch auf −20 dB). In L2 und L3 schließt der
  Mund genau bei Bild 58, im Original ist das nur knapp zu erkennen.
- **Befund Clip A:** L1 ist schärfer, macht aus der Frau Ende 30 aber eine jüngere, andere Frau. Außerdem bleibt
  im Original ihr Mund die ganzen 5 s zu, bei H3 bewegt er sich von Bild 6 bis 96 wie beim Sprechen. H3 liest das
  Raumgemurmel im Führungston als Sprache. **Fällt durch.**
- **Freigaberegel:** L2 erfüllt sie: bei 1× klar besser als Original, Schärfung und VAE-Rundlauf, die Frau aus dem
  Porträt, keine Naht oder kein Flackern gesehen, Wirksamkeit 124/124 Bilder, Lippenschluss ±0, warm unter 5 min.
  Vorbehalte: nur eine Nummer und der günstige Fall (Clip aus demselben Porträt); das Video ist nur in Bildfolgen
  geprüft, nicht laufend; ohne Porträt kommt ein fremdes Gesicht heraus.
- **Korrektur am Probeskript:** Beim Zurücksetzen verglich die Tonprüfung die Kopfangabe der Tondauer. Das Studio-MP4
  rundet sie auf 1 ms (165.344 statt der tatsächlichen 165.334 Samples), das ergab einen Fehlalarm. Jetzt wird das
  Ende der Tonpakete verglichen (20 Tests grün).
- **Ablage:** `Arbeitsmaterial\Studio\Gesicht-Test\Video_00001_\` (Clip B, L2–L4, `vergleich\vergleich.mp4` mit sechs
  Fassungen A–F, Schlüssel in `schluessel.json`) und `…\Video_00017_\` (Clip A, L1).
- **Offen (Saschas Wahl):** verdeckte Wahl im Vergleichsvideo; bei Ja eine Einbau-Spec mit zweiter Nummer, nur mit
  Porträt, und für Clips, in denen die Person nicht spricht, Stille als Führungston (ungetestet; Lehre aus L1).

## Schalter „Gesicht verbessern“: gebaut, Abnahme offen (26.11.2026)

- **Auftrag (Sascha):** „bau einfach einen schalter ein.“ Gebaut wurde ohne zweite Nummer vorab. Spec
  [SPEC-video-gesichter-einbau.md](SPEC-video-gesichter-einbau.md) nach drei Astra-Runden eingefroren; Protokoll und
  Bauurteil in `SPEC-video-gesichter-einbau-REVIEW-LOG.md`.
- **Bau:** Codex Sol xhigh im Worktree `C:\Worktrees\ki-zentrale-gesicht` (26 min, keine Korrekturrunde). Diff gelesen,
  per `git apply` in den Hauptordner übernommen. Neue Art `video_gesicht`, Werkzeug `werkstatt\gesicht_werkzeug.py`
  (ComfyUI-venv), `studio.video.gesicht` in der Konfiguration, Häkchen bei „Aus Bild“/„Mit Referenz“, Knopf in der
  Großansicht. Claude hat danach den Hinweistext des Knopfs angepasst. Skill: `studio.py gesicht <video> [--variation n]`,
  `video … --gesicht`, Feld `gesicht` in `status`.
- **Geprüft ohne Grafikkarte:** Werkstatt-Tests 557 (1 Fehler: Port 3897 belegt, Umgebung wie in der Basis), Zentrale 213,
  Werkzeug 11 im ComfyUI-venv, gezielt 175. Werkstatt neu gestartet (vorher nichts in Arbeit), meldet
  `gesicht_verfuegbar`. Der Server-Prüfer nimmt Clip B und `Lippen-Test/Video_00001_` an und lehnt Video aus Text,
  weitergeführt, Zeitlupe, Hochgerechnet und 3D-Vorschau mit dem passenden Satz ab. In der Oberfläche erscheint das
  Häkchen nur bei „Aus Bild“/„Mit Referenz“ und ist bei 8 s aus (mit Grund). Der Knopf ist bei Clip B aktiv, bei einem
  Video aus Text aus; keine Konsolenfehler.
- **Offen:** Abnahme 2–6 am echten Studio (etwa 25–30 min Grafikkarte) nach Saschas Freigabe, dann STUDIO.md, SKILL.md,
  README. Nichts committet.

## Lippen-Test: Sprecherangabe im Prompt (26.11.2026)

- **Anlass:** Sascha: Bei Videos mit festem Satz kommt etwa die Hälfte nur als Stimme, der Mund bewegt sich nicht.
  Der H3-Leitfaden (MiniMax, `VIDEO_PROMPT_WRITING_GUIDE_base_en.md`) bindet Gesprochenes an einen Sprecher
  („… (S1) says: `<d>[English] …</d>`“); Saschas 51 Aufträge (Video aus Bild, 768 × 1344, „Schnell beste“) schreiben
  `Say: <d>…</d>` oder `<d>…</d>` ohne Sprecher und Sprachkennung.
- **Test** (Projekt „Lippen-Test“, Startbild `Trainings-App saschahauser\Bild_00002_.png`, gleicher Satz, gleiche
  Einstellungen wie Saschas Aufträge, Nummern 101 und 102, je ~3,7 min): `Video_00001_`/`_00004_` in Saschas Form,
  `Video_00002_`/`_00003_` in Leitfaden-Form mit „(S1)“, `[English]` und „Her lips move in sync with every word.“
  Dazu (Saschas „ja“) `Video_00005_`/`_00006_` nur mit `<d>…</d>`, ohne „Say:“ und ohne Sprecher (je ~3,8 min).
- **Ergebnis:** Mund bewegt sich 6 von 6 mit der Stimme, in allen drei Formen (Gesicht per OpenCV verfolgt,
  Mundstreifen alle 6 Bilder; Whisper hört bei `_00005_`/`_00006_` den ganzen Satz). Die Vermutung „ohne Sprecher legt
  das Modell den Satz als Stimme aus dem Off darüber“ trifft hier nicht zu: Bei einer Person in Nahaufnahme ist der
  Sprecher auch ohne Angabe klar.
  Die Leitfaden-Form bringt keinen Gewinn, aber Nebenwirkungen: „zoom out“ 2 von 2 nicht befolgt (102 zoomt hinein),
  bei 101 wechselt die Kleidung zum Blazer und das Haar zerfließt. Ältere Studio-Videos mit genanntem Sprecher:
  6 von 6 Nahaufnahmen und 15 von 15 Halbnah mit Mundbewegung.
- **Entscheidung:** Keine automatische Ergänzung in der Werkstatt (Saschas Frage „vorsichtshalber einbauen?“): sie
  schadet hier mehr als sie nützt. STUDIO.md und Skill: keine Lippen-Sätze, kein „(S1)“; den Sprecher nennen, wenn mehr
  als eine Person im Bild ist. Der Hinweis „Wer spricht?“ für die Sprechtext-Hilfe ist geprüft und vorerst nicht
  aufgenommen (er würde bei der häufigsten Form ohne belegten Nutzen jedes Mal anschlagen;
  SPEC-studio-sprechtext.md, „Offen“).
- **Offen:** Saschas 50/50 bleibt unerklärt; es trat mit seinen eigenen Startbildern (Fotos) auf, nicht mit unserem.
  Die Videos dieser 49 Aufträge liegen nicht mehr im Studio und lassen sich nicht nachmessen. Für kleine Gesichter
  könnte die Gesichtsreparatur (Abschnitt davor) den Mund nachträglich zur Stimme bewegen.

## Inkling 2 Mini über Strata, Testinstallation auf 0.2.22 (26.11.2026)

- **Auftrag:** Anlass Video Renairisu (Inkling auf 2× Tesla P100). Sascha: Weg „Strata 0.2.21“, dann „Schau mal ob wir
  auch die neueste Strata version haben … ja SQ-20 laden“ und „Ja, auf 0.2.22 heben“.
- **Testinstallation auf 0.2.22:** Der Ordner heißt weiter `C:\LLM\runtimes\Strata-0.2.21` (sonst brechen die Pfade
  der Zentrale), der Git-Klon steht jetzt auf Tag v0.2.22 (`b28ca95e3`). `setup.py --update` lief abgeschottet
  (`STRATA_SETTINGS_FILE`, `--data-dir`, dazu `STRATA_UPDATE_PULLED=1`, weil auf einem festen Tag kein `git pull` geht)
  und brachte die Pakete, aber keine neue Engine (Mindestversion im Setup 0.1.46). Engine 0.1.69 über Stratas eigene
  `update_installed_engine` mit Mindestversion 0.1.69 geholt (signierter Feed, `verify_engine_archive`); 0.1.67 liegt in
  `terminal\engine\.previous`, Rückweg `setup.py --rollback-engine`. Alle Laufkonfigurationen vorher/nachher
  byte-gleich. Wichtig in 0.2.22: Flash-Next mit MTP nimmt wieder das Sampling der Modellkarte (#7070; seit 0.2.20 lief
  jede Anfrage ohne eigenes Sampling greedy, das betraf die s21-Wahlen); für Inkling Denkstufe aus der Konfiguration
  (#7035), Claude Codes 31.999 Denk-Token auf 8.192 begrenzt (#7133), Bilder über 0,8 MP verkleinert (#7043),
  Zwei-Karten-Fix (#7093), Werkzeugname in Werkzeug-Antworten (#7051).
- **Nicht geprüft:** Die Flash-Next-Wahlen `q4-v31-q8-s21`/`-256k` sind mit Engine 0.1.69 noch nicht gestartet (nur
  33 GiB RAM frei, Prüfung 40). Die Engine selbst meldet `strata 0.1.69`. Die Wahlen heißen in der Zentrale weiter
  „Strata 0.2.21 (neu, im Test)“, weil `test_varianten.py` die Namen genau vorgibt; dahinter läuft jetzt 0.2.22.
- **Modell:** `C:\LLM\models\Inkling-2-Mini\` mit `Inkling-2-Mini-SQ-20.strata` (19.346.685.952 B) und
  `Inkling-2-Mini-Vision.strata` (636.526.592 B) von huggingface.co/strata-engine/Inkling-2-Mini-Strata; SHA-256 gegen
  `inkling_family.py` geprüft (in 0.2.21 und 0.2.22 gleich). SQ-20 ist Stratas Empfehlung für 24 GiB + 64 GB RAM.
- **Engine:** `strata-inkling` 0.1.69 (419 MB, CUDA 13) vom Setup aus dem signierten Feed, Signatur und Probestart vom
  Setup geprüft, abgeschottet in `Strata-0.2.21-data\components\shapes\inkling2\…` (`STRATA_COMPONENTS_DIR`; sonst
  `%LOCALAPPDATA%\Strata\components`). Setup: `--family inkling-2-mini --model SQ-20 --gguf-dir C:\LLM\models\Inkling-2-Mini
  --context 131072 --vision yes --gpu 0 --no-start --yes`. Tokenizer im Pack `Strata-0.2.21-data\packs\inkling-2-mini-sq-20`.
- **Laufkonfigurationen:** `terminal\strata-inkling-2-mini-sq-20.json` (Port 8114, weil 8113 Apex MiniPlus gehört;
  `exe` als fester Pfad statt `component:strata-inkling`, damit der Start nicht von `STRATA_COMPONENTS_DIR` abhängt;
  `drafting: off`) und `…-sq-20-dspark.json` (`drafting: dspark`). Mit `auto` ließ Strata DSpark beim ersten Start aus.
- **Gemessen** auf der FE (Monitor an der Suprim, nebenher nur 0,8 GiB ComfyUI-Grundlast ohne Auftrag; alle 3.072
  Experten auf der Karte, Kontextspeicher teils im RAM). `tools\strata_bench.py` und drei lange Antworten (Temperatur 0,
  ohne Denken, 700 Token, Median aus 3 Runden), Token/s:

  | | ohne DSpark | mit DSpark |
  |---|---|---|
  | Chat schreiben (Bench) | 86,4 | 87,4 |
  | Geschichte | 83,8 | 72,7 |
  | Code | 83,2 | 100,3 |
  | Schreiben nach 32K | 70,9 | 67,4 |
  | Agenten-Runden schreiben | 80,6 | 75,1 |
  | Agenten-Runde erstes Token (s) | 1,85 | 1,91 |
  | Einlesen 4K / 16K | 2.426 / 2.290 | 2.343 / 2.220 |
  | Einlesen 32K | 2.071 (Bench) | 31K in 18,4 s (Skript; ohne DSpark 18,1 s) |

  Zum Vergleich: Flash-Next UD-IQ4_XS auf beiden Karten 94,9 / 121,8 / 101,9, Einlesen 2.146 (25.11.); DaisyRose 72–73
  auf einer Karte; maya-ik2 laut Autor 128,7 ohne Drafter auf einer 3090 (UD-Q4_K_XL, kleiner als SQ-20).
- **Deutsch und Bilder:** Geschichte und Zusammenfassung eines 31K-Auszugs aus PLAN.md in sauberem Deutsch und
  inhaltlich richtig. Ein Bildschirmfoto der Zentrale (800 × 600) las es in 13,8 s (Bilder auf dem Prozessor), die
  Modellnamen fast fehlerfrei.
- **Zentrale:** Eintrag `inkling-2-mini` (Art `polystrata`, ohne Codeänderung: erkannt an Server-Skript plus
  `--port 8114` und an `strata-inkling.exe`, getrennt von Flash-Next auf 8095), Varianten „ohne DSpark“ (Standard) und
  „mit DSpark“, Bedarf 22.500 MiB (praktisch die FE), RAM-Prüfung 8 GiB (geschätzt). Über die Oberfläche gestartet:
  bereit nach 8 s auf der FE, Belegung 21.966 MiB als „Inkling 2 Mini“, „Chat öffnen“ da, sauber beendet. Tests 213 OK.
- **Lehre:** Mein erster Testserver außerhalb der Zentrale hielt einen Studio-Auftrag „Freistellen“ rund 5 min in der
  Schlange (17:33–17:38), weil die FE als „Windows & Programme“ voll erschien. Neue Modelle künftig erst nach dem
  Zentrale-Eintrag testen.
- **DSH Desktop:** Anbieter `inkling-local` „Inkling 2 Mini – lokal (eine RTX 3090, 128K)“ in
  `~\.dsh\profiles\desktop\cordis.patch.yml` (Port 8114, Modell `inkling-2-mini-sq-20`, maxTokens 26.214, Text und Bild);
  DSH Desktop übernimmt ihn nach einem Neustart.
- **DSH-Vergleich gegen DaisyRose (26.11.2026,** Sascha: „können wir gerne machen“, sofern ohne viel Arbeitsspeicher):
  DSH headless mit eigenem DSH-Ordner, keine Websuche, keine Unteragenten; jedes Modell allein auf der FE, über die
  Zentrale gestartet (Inkling „ohne DSpark“, DaisyRose Denkstufe mittel). Aufgaben „tarif“ und „recherche“ aus dem
  Apex-Vergleich vom 18.11., dazu neu „rechnung“ (4 eingebaute Fehler, neue Funktion `offene_posten`, verdeckter Test
  mit 6 Fällen, u. a. Sortieren nach Datum statt Datumstext).

  | | Inkling 2 Mini SQ-20 | DaisyRose 27B Q4 | Apex-35B Q4 (18.11.) |
  |---|---|---|---|
  | Rechnung | alles richtig, 58 s, 12 Werkzeugaufrufe | alles richtig, 113 s, 13 Werkzeugaufrufe | – |
  | Tarif (7 verdeckte Tests) | 7/7, 69 s, 20 Aufrufe, 0 Fehler, 4.040 Ausgabe-Token | 7/7, 207 s, 20 Aufrufe, 2 Fehler, 15.431 | 6/7, 542 s, 140 Aufrufe, 52.132 |
  | Recherche (4 Fragen) | 4/4, 76 s, Zeilenangaben stimmen | 4/4, 119 s, mit wörtlichen Zitaten | 3 richtig, 1 unvollständig, 75 s |

  - Beide fanden im Tarif die Ursache selbst und nannten 4.210 Cent, 2.750 Cent und 15,2 Jahre richtig.
    DaisyRose arbeitet gründlicher (6 statt 3 Regressionstests, Docstring und Typen, Grenzfall „fällig genau heute“,
    Zitate), Inkling ist 2–3-mal so schnell und braucht etwa ein Drittel der Ausgabe-Token.
  - Inkling: ein sinnloser Befehl (selbst bemerkt), Änderungen per PowerShell-Ersetzung statt Edit-Werkzeug,
    sortierte erst nach dem Datumstext und korrigierte das selbst. DaisyRose: eigener Test erst mit falscher
    Datumsrechnung, selbst korrigiert. Prüfsumme der vorgegebenen Testdatei bei beiden unverändert.
  - Deutsch in den Berichten bei beiden korrekt. Inkling knapp, kleine Wortfehler („ungenutzte/bezahlte Rechnungen“,
    „Default“); DaisyRose ausführlicher, mehr Denglisch („Tie-Test“), ein weicher Trennstrich im Wort. Beide denken
    auf Englisch. Physio-Texte (Fachsprache, Ton, Quellentreue, HWG) damit nicht geprüft.
  - Folge: Die Einschätzung vom 21.11. („für DSH-Agentenarbeit bleiben DaisyRose und Qwen 27B vorn“) gilt für Inkling
    über Strata nicht: Es arbeitet als Agent sauber und am schnellsten. Grenze: Beide getesteten Fassungen brauchen
    rund 22 GB, also eine 24-GB-Karte; für eine 20-GB-Karte gäbe es Inkling SQ-15 (14,3 GB, nicht geladen).
  - Dateien: `%LOCALAPPDATA%\dsh-vergleich` (`vergleich.py` und `overlay.yml` um `inkling` und `daisyrose` ergänzt;
    Rechnung-Aufgabe unter `vorlagen\rechnung`, `rechnung-auftrag.md`, `pruefung\test_rechnung_verdeckt.py`;
    Läufe `laeufe\2026-11-26_*`). Beide Modelle danach wieder beendet.
- **Sprachtest Physio-Experte (26.11.2026, Sascha „Erst nur Sprachtest“):**
  - Aufbau: Praxis-OS-Probe mit denselben Fällen D3/D2/D4 und derselben Checkliste wie der Cloud-Vergleich vom 19.11.
  - Beide Modelle lokal; alle Spuren außer `patient` liefen darauf, auch Abschlussprüfung und Begleiter.
  - Inkling: schnell (Median 18 s, alles in 3,5 min), aber zu dünn:
    - keine Kalkulation;
    - D4 ohne Flyer und Leitfaden; der Leitfaden war angekündigt und kam nicht;
    - Sinnfehler im Deutsch („raus aus der Bankkommode“) und eine missverstandene Eingabe.
    - Für den Physio-Experten nicht geeignet.
  - DaisyRose: liefert alles und klingt im Gespräch menschlicher. Dagegen stehen:
    - ein falscher Deckungsbeitrag (erfundene 16 Personalstunden);
    - 3× „Inhaber“ und Tippfehler („Türöffler“);
    - Median 76 s, Werkstück-Züge bis 158 s.
  - Keines erreicht Luna (Median 9 s, alles geliefert).
  - Für eine geschlossene Umgebung wäre DaisyRose der Kandidat, mit Inhaberin-Fix, Rechenprüfung und Korrekturlesen.
  - Protokoll: `Arbeitsmaterial\praxis-os-probe-team\protokoll\modellvergleich.md`, Nachtrag 26.11.; Startskript
    `modellvergleich\start-vergleichslauf-lokal.ps1`.
  - Danach beide Modelle und Instanzen beendet.
- **Offen:** s21-Wahlen mit Engine 0.1.69 starten, sobald 40 GiB RAM frei sind; Variante mit 256K. Möglich, wartet auf
  Sascha: Inkling SQ-15 für 20-GB-Karten (nach dem Sprachtest kaum lohnend, weil schon SQ-20 für den Physio-Experten
  nicht reicht).

## Higgsfield-Vergleich, Freefield, zwei Specs: Bausteine und Cloud (28.11.2026)

Anlass: Sascha legte am 28.11.2026 zwei ChatGPT-Ausarbeitungen zum Higgsfield-Black-Friday-Angebot vor und fragte, ob
ein Umstieg auf den offenen Nachbau Freefield lohnt, wie mehr Qualität entsteht und ob der Kauf lohnt.

**Befund (Repositories gelesen, offizielle Preisliste geprüft, nichts installiert):**

- **Freefield** (`neuregex/freefield`, MIT, 1.801 Sterne, seit 20.10.2026): 120 Apps, davon 72 feste Prompts über wenigen
  Abläufen. Lokal nur über Docker Desktop mit festem ComfyUI 0.42, eine Karte, eigenes Gateway. H3 läuft dort auf 24 GB
  nicht („needs Modal“), Cinema-Studio-Video braucht 44 GB. Bildmodell laut Freefields eigener Quelle gleichauf
  (FLUX 3 Klein 1043, Qwen-Image 2.1 1042). **Kein Umstieg.** Übernehmenswert: Look-Auswahl, Kamerafahrten, einige
  Vorlagen.
- **Openjutsu** (`D3voz/openjutsu`, baut auf H3): Ideen „Fix colours“ (H3-Look entschärfen) und „Fix faces“; braucht
  ComfyUI ≥ 0.41.2 und zwölf fremde Knotenpakete, deshalb nur als Idee. ComfyArt entspricht dem Atelier. Imagination
  Studio zielt auf RTX Spark/Mac mit 96–128 GB. AI Media Router ist zu jung (4 Sterne).
- **Higgsfield Ultra 3.000:** 480 $ im ersten Jahr, Credits verfallen monatlich, Unlimited gilt nicht über CLI/MCP,
  Verlängerung zum Normalpreis. Rechnet sich gegenüber APIs ab etwa 25–35 Premium-Clips je Monat. Empfehlung Claude:
  eher nicht kaufen, stattdessen bei Bedarf kie.ai nach Verbrauch. Saschas Entscheidung zum Kauf ist hier nicht
  festgehalten (das Angebot endete am 29.11.2026 um 01:00 Uhr).
- **Wo wir stehen:** Bei Bildern gleichauf mit den besten offenen Modellen; bei realistischen Werbeclips mit Personen
  liegt H3 hinter Seedance 2.5 und Kling 4.0. Das löst kein Nachbau, nur ein besseres Modell.

**Auftrag Sascha:** „Spec schreiben und mit Astra auf max Review machen und auch Ideen von Astra holen“, dazu: alles
über die Oberfläche einstellbar; Zugang zu kie.ai für bessere Modelle bei Bedarf.

**Ergebnis (nichts gebaut, nichts committet):**

- [SPEC-studio-bausteine.md](SPEC-studio-bausteine.md): Look-Bausteine beim neuen Bild, Kamerafahrt und Tempo bei
  Videos, neue Vorlagen, Verwaltung in der Oberfläche. Erst verblindete Proben (P1 Bild, P2 Video, P3 Vorlagen), dann
  Scheiben V, S1a, S1b, S2.
- [SPEC-studio-cloud.md](SPEC-studio-cloud.md): kie.ai als ausdrückliche Wahl je Auftrag mit Angebot, einmaliger
  Bestellung, SQLite-Bestand, Schätzgrenzen. Erst Probe C0 mit verblindetem Qualitätsvergleich, dann S3a, S3b, S4.
- [SPEC-studio-look-cloud-REVIEW-LOG.md](SPEC-studio-look-cloud-REVIEW-LOG.md): drei Runden Astra (max, je 9–11 min),
  **kein „APPROVED“**. Alle Befunde sind eingearbeitet; die Einarbeitung der Runde 3 ist nicht mehr gegengelesen.
  Astra: „Die Proben P1–P3 können beginnen“, „C0 kann vorbereitet werden“. Bausteine: in Runde 3 kein P0 mehr. Cloud:
  in Runde 3 noch fünf P0 (eingearbeitet) – **vor einer Baufreigabe für S3a neues Gegenlesen**.
- Einschränkung gegenüber dem Wunsch „alles in der Oberfläche“: Bausteine, Vorlagen, Grenzen und Sichtbarkeit sind
  dort änderbar; Preise und Eingabefelder der Cloud-Modelle bewusst nicht (sonst wäre die Kostenfreigabe wertlos). Ein
  geführter Weg „Modell hinzufügen“ ist als spätere Scheibe offen.

**Ideen von Astra** (in den Specs vermerkt): Vorlage „Behandlung nach Foto mit Teamporträt“; Überschrift und Logo nach
dem Rendern setzen statt malen lassen; Startbild erst freigeben, dann animieren; ruhige Kamerafahrt aus einem
Praxisfoto ohne KI (ffmpeg); Beschnittvorschau für Website, Feed und Story; Detailansicht, die beim Variantenwechsel
denselben Ausschnitt hält; Ausschussgrund beim Verwerfen erfassen.

**Nächste Schritte, jeweils nur mit Saschas Ja:**

1. Proben P3, P1, P2 (lokal, zusammen rund eine Stunde Rechenzeit, in kleinen Teilen).
2. Zustimmung zu Schätzgrenzen und Kosten der Probe C0 (geplant höchstens 150 Credits ≈ 0,75 $); Guthaben bei kie.ai
   prüft die Probe zuerst.
3. Nach den Proben: Bau der bestandenen Teile durch Codex Sol; Cloud erst nach neuem Gegenlesen.

## Probe P3: Vorlagen beim Bearbeiten gegen einen einfachen Satz (29.11.2026)

Erste Stufe aus [SPEC-studio-bausteine.md](SPEC-studio-bausteine.md), Auftrag Sascha („weiter“ auf die Frage nach P3).
Kein Code geändert. Projekt „Look-Probe“, Qwen-Image 2.1, Turbo, über den Skill `bild-video-studio`.

**Aufbau:** Acht Eingangsbilder aus dem Studio (zwei Produkte mit Etikett, zwei Selfies, zwei Behandlungsfotos, zwei
Teamporträts; Nummer 7, `Bild_00001_`–`_00005_`, `Bild-2_00001_`–`_00003_`). Je Vorlage 2 Eingaben × 2 Nummern (11, 22),
einmal mit dem langen Vorlagentext, einmal mit einem einfachen Satz – 56 Bilder (`Bearbeitet_00001_`–`_00028_` und
`Bearbeitet-2_…`), Rechenzeit zusammen etwa 5½ Minuten. Die Prompts stehen in den Begleitdateien. Verblindung: je Paar
ein neu gebautes Rasterbild (Original offen, A und B in zufälliger Reihenfolge), bewertet von frischen
Codex-Sol-Instanzen (medium, nur lesend, ohne Zuordnung); danach offene Schadensprüfung durch Claude an
Detailausschnitten in Originalgröße.

| Vorlage | langer Text erfüllt den Zweck | einfacher Satz erfüllt ihn | langer Text besser | Urteil |
|---|---|---|---|---|
| Studio-Porträt aus Selfie | 4 von 4 | 0 von 4 (blieb ein Selfie) | 4 von 4 | **besteht**; dieselbe Person in 4 von 4, Haut nicht geglättet |
| Farbstimmung ändern (warm, Bernstein) | 4 von 4 | 4 von 4 | 4 von 4 | **besteht**; Hände, Gesichter, Haltung unverändert |
| Packshot | 4 von 4 | 4 von 4 | 2 von 4 | kein Gewinn: ein Satz genügt |
| Produkt in der Hand | 4 von 4 | 4 von 4 | 1 von 4 | kein Gewinn: ein Satz genügt |
| Haut natürlich retuschieren | 0 von 4 | 4 von 4 | 0 von 4 | fällt durch: der lange Text glättet stärker (Falten weg, wirkt jünger) |
| Produkt-Makro | 1 von 4 | 0 von 4 | 4 von 4 | fällt durch: nur ein näherer Ausschnitt, kein Makro |
| Behandlung nach Foto mit Teamporträt | 3 von 4 | 3 von 4 | 1 von 4 | fällt durch: einmal Rollen vertauscht (die Patientenrolle wurde ersetzt), sonst Blick in die Kamera |

Etiketten („ARNIKA“, „SPORTGEL kühlend“) blieben in allen gesichteten Produktbildern erhalten.

**Lehren:** (1) Ein langer Vorlagentext lohnt nur dort, wo der einfache Satz zu wenig ändert (Porträt) oder die Richtung
genauer sein muss (Farbstimmung). (2) „Poren bleiben sichtbar, keine Plastikhaut“ bewirkte das Gegenteil; kurz bleiben.
(3) „Die behandelnde Person“ versteht Qwen nicht sicher – Personen mit Aussehen benennen (wie im Rezept „Person
einsetzen“). (4) Ein echtes Makro entsteht nicht aus einem Produktfoto.

**Grenzen der Probe:** Eingangsbilder sind KI-Bilder, keine echten Fotos; je Vorlage nur vier Paare; Bewerter 1 sah
Zellen mit 720 Bildpunkten. Beim Porträt verrät das blaue Poloshirt die Vorlage – verblindet war dort nur der Zweck.

**Offen:** Saschas eigenes Urteil über die zwei bestandenen Vorlagen (laut Spec geht es vor); die Gegenprobe
„Überschrift nachträglich setzen“; danach Scheibe V (die bestandenen Texte als Vorschläge in `studio.js`). Die
Befunde stehen in STUDIO.md (Abschnitte 6 und 8) und im Skill `bild-video-studio`.

**Nebenbefund:** `studio.py start` des Skills endet nach erfolgreichem Start mit einem Fehler
(`AttributeError: 'bool' object has no attribute 'get'`, Zeile 1276: `gesicht` ist dort `True`). Die Dienste laufen
trotzdem; nicht behoben, weil die Stelle zur laufenden Arbeit „Gesicht verbessern“ gehört.

## Probe P1: Look-Bausteine am Bild (29.11.2026)

Zweite Probe aus [SPEC-studio-bausteine.md](SPEC-studio-bausteine.md), Auftrag Sascha („ja weitermachen“). Kein Code
geändert. Projekt „Look-Probe“, Qwen-Image 2.1, Turbo, `quer169`; Zusatz von Hand als ` Look: <Text>.` ans Ende des
deutschen Prompts gehängt (so, wie es später der Server tun soll).

**Aufbau:** 33 Kandidaten in sechs Gruppen. Stufe 1 (Sichtung): je Kandidat 2 Motive × 2 Nummern (11, 22), dazu je
Motiv und Nummer eine Basis und eine neutrale Kontrolle (`Look: a photograph.`) – 146 Bilder. Stufe 2 (Bestätigung):
die 14 Überlebenden mit neuem Motiv (Therapeut behandelt Nacken einer Patientin) und Nummer 33 – 16 Bilder. Zusammen
162 Bilder, Rechenzeit etwa 12 Minuten. Verblindung: je Gruppe, Motiv und Nummer ein neu gebautes Rasterbild, Basis
offen als „Referenz“, Kandidaten und Kontrolle gemischt mit Buchstaben. Frische Codex-Sol-Instanzen (medium, nur
lesend) ordneten jedem Feld frei eine Eigenschaft der Gruppe oder „keine Änderung“ zu (Mehrfachnennung erlaubt).
Danach offene Schadensprüfung (Codex über alle Bögen, Claude an acht Bögen selbst).

| Gruppe | Besteht (Stufe 1 erkannt, Stufe 2 bestätigt) | Fällt durch |
|---|---|---|
| Licht | **Goldene Stunde** 4 von 4 ✓ · **Low key** 4 von 4 ✓ · **Gegenlicht** 3 von 4 ✓ · Helles Studio 3 von 4 ✓, aber Nebenwirkung (siehe unten) | Fensterlicht 2 von 4 · Weiches Kreuzlicht 0 · Silhouette 0 (nie eine Silhouette) · Lampen im Bild 0 |
| Farbe | **Teal und Orange**, **Warm bernstein**, **Kühl blau**, **Erdtöne**, **Pastell** je 4 von 4 ✓ | Schwarzweiß 0 von 4 (das Porträt blieb farbig) · Bleach Bypass 2 von 4 · Verblasster Film 3 von 4, in Stufe 2 nicht erkannt |
| Schärfe | **Offen** (f/1.4) 4 von 4 ✓ | Mittel 2 von 4 · Durchgehend scharf 0 von 4 |
| Objektiv | Klinisch scharf 3 von 4 ✓ (Wirkung für mich kaum sichtbar) | **Anamorph** 4 von 4 erkannt, aber 3 von 4 mit schwarzem Rahmen oder starker Vignette · Tilt-Shift 3 von 4, in Stufe 2 nicht erkannt, einmal anderes Produkt · Vintage 2 von 4 · Halation 1 von 4 |
| Bildwinkel | – | 24 mm 3 von 4, in Stufe 2 nicht erkannt · 35 mm 2 · 50 mm 1 · 85 mm 0 · Makro 0 |
| Kamera-Look | – | alle vier (1–2 von 4); Gruppe nicht auswertbar, 2 von 4 Kontrollen falsch zugeordnet |

Kontrollen: Stufe 1 20 von 24, Stufe 2 5 von 5 als „keine Änderung“ erkannt.

**Befunde:**
- **Zehn Bausteine tragen** (drei Licht, fünf Farbe, „Offen“, dazu „Klinisch scharf“ mit geringer Wirkung). Das liegt
  über der Hürde von sechs; die Gruppen Bildwinkel und Kamera-Look bleiben leer.
- **Farbe wirkt über die Einrichtung:** Qwen färbt Wände, Liegen und Stühle in der Farbwelt (türkise Liege bei „Teal und
  Orange“, bernsteinfarbene Wand), nicht nur die Tönung. Für neue Bilder passt das; es ist keine Farbkorrektur.
- **„Helles Studio“** (eigener Wortlaut „… clean and friendly“): Im Zwei-Personen-Motiv lächelten beide in die Kamera
  statt zu behandeln. „friendly“ muss raus; neuer Wortlaut braucht eine eigene Prüfung.
- **„Look: black and white.“** macht das Porträt nicht schwarzweiß. Anderer Wortlaut wäre zu prüfen.
- Brennweiten und Kameratypen (Freefields Wortlaut für FLUX 3 Klein) erkennt bei Qwen niemand wieder.

**Grenzen:** Bewerter war ein Modell; je Baustein vier Bilder plus eines; Gesichter wechseln bei neuen Bildern ohnehin
(kein Schaden). Belege: alle Bilder mit Prompt in „Look-Probe“ (`Bild_00006_`–`_00085_`, `Bild-2_00004_`–`_00083_`).

**Offen aus P1:** Saschas Urteil über die Finalisten; die vier Zusatzfragen (Kombination mehrerer Bausteine, deutscher
Wortlaut, mit „Wunsch ausformulieren“, Stelle vorn/hinten); neue Wortlaute für „Helles Studio“ und „Schwarzweiß“.
Danach P2 (Kamerafahrten am Video).

**Zusatzfragen zu P1 (29.11.2026, 59 Bilder, gleiche Verblindung; Sascha zu den Bögen der Hauptprobe: „sieht gut aus“):**
- **Kombination** (`Look: <Licht>; <Farbe>; <Schärfe>.`, sechs Sätze × 2 Motive × 2 Nummern): Licht blieb in 20 von 24
  Fällen erkennbar (Goldene Stunde 11 von 12, Low key 4 von 4, Gegenlicht 5 von 8), Farbe in 19 von 24 (Bernstein, Erdtöne,
  Teal je 4 von 4, Kühl blau 5 von 8, Pastell 2 von 4). **Die offene Blende ging in der Kombination fast immer unter**
  (3 von 16). Das widersprüchliche Paar Goldene Stunde + Kühl blau verliert meist die Farbe.
- **Deutscher Wortlaut** (sechs Bausteine, Motiv a, 2 Nummern): 10 von 12 erkannt; „warme Bernstein- und Brauntöne“
  0 von 2. Regel der Spec: bei Gleichstand englisch – es bleibt bei englisch.
- **Mit „Wunsch ausformulieren“:** 4 von 4 erkannt. Die Bausteine dürfen bei gesetztem Häkchen aktiv bleiben.
- **Stelle vorn statt hinten:** Goldene Stunde, Low key, Offen je 2 von 2, Teal und Orange 0 von 2 (hinten 4 von 4).
  Es bleibt bei hinten.
- **Neue Wortlaute:** Schwarzweiß mit `a black-and-white photograph, monochrome` 4 von 4 – kommt in den Satz. „Helles
  Studio“ ohne „clean and friendly“ 0 von 4 erkannt – entfällt (die frühere Erkennung kam vom Lächeln).
- **Stand nach allem:** tragfähig sind Licht (Goldene Stunde, Low key, Gegenlicht), Farbe (Teal und Orange, Warm
  bernstein, Kühl blau, Erdtöne, Pastell, Schwarzweiß neu) und – nur allein – die offene Blende.

## Cloud-Probe C0: Vorbereitung, Guthaben und Preise (29.11.2026)

Sascha, 29.11.2026: Die eigentliche Frage sei, ob über eine API ohne Higgsfield bessere Bilder und Videos entstehen,
„so dass man bei max. Qualität und Ergebnis auf API umstellt“. Die lokalen Proben P1 und P3 beantworten das nicht; dafür
ist die Probe C0 aus [SPEC-studio-cloud.md](SPEC-studio-cloud.md) da, jetzt mit Bildern **und** Videos.

- **Guthaben** (kostenlos abgefragt, `GET /api/v1/chat/credit`, Schlüssel aus `kie.env`, nicht ausgegeben): 960 Credits
  ≈ 4,80 $. Der Schlüssel funktioniert.
- **Preise laut kie.ai-Modellseiten, 29.11.2026** (1 Credit = 0,005 $): Seedance 2.5 ohne Referenzvideo 480p 28, 720p 63,
  1080p 158 Credits je Sekunde (5 s in 720p = 315 Credits = 1,58 $). Kling 4.0 ohne Referenzvideo 720p 28,5, 1080p 42,5
  Credits je Sekunde (5 s in 720p = 142,5 Credits = 0,71 $). Nano Banana 2.1: 4 (1K), 6 (2K) Credits je Bild. Nano Banana
  Pro: 18. Seedream 5.5: 3,6 (1,5K), 6,3 (2K), 14,2 (3K). GPT Image 2.6: Economy ab 5 Credits je Bild, Sunburst/Flare
  nach Tokens.
- **Vorschlag an Sascha (noch nicht bestätigt, nichts ausgegeben):** drei Bildmotive (Anzeige mit Überschrift, Behandlung
  mit Händen, Produkt mit Etikett) mit vier Cloud-Modellen ≈ 120 Credits; zwei Videomotive (Sprechsatz in die Kamera,
  Behandlung mit Kamerafahrt) mit Kling 4.0 (2 Clips, 285) und Seedance 2.5 (1 Clip, 315); lokal dieselben Motive mit
  Qwen-Image 2.1 und MiniMax-H3; verblindeter Vergleich. Geplant ≈ 720 Credits (3,60 $), Obergrenze 800 Credits.

## Cloud-Probe C0: Bilder und Videos über kie.ai gegen lokal (29.11.2026)

Freigabe Sascha, 29.11.2026: Bildschirmfoto des Guthabens (960 Credits), „Die könntest du erstmal verpulvern“;
automatische Aufladung laut ihm und Bildschirmfoto aus; „Mir geht's jetzt erstmal nicht darum, ein paar Cent zu
sparen, sondern wirklich maximale gute Higgsfield-Ergebnisse zu erzeugen.“ Kein Code im Studio geändert; einmaliges
Probeskript im Scratchpad (ein Anlegen je Auftrag, kein Wiederholen, Schlüssel und Adressen nie ausgegeben).
Ergebnisse dauerhaft unter `C:\Workstation\Arbeitsmaterial\Cloud-Probe\2026-11-29\` (15 Dateien, je mit
`.herkunft.json`); lokale Gegenstücke im Studio-Projekt „Look-Probe“.

**Abrechnung (kie.ai meldet Credits je Auftrag, alle genau wie die Preisliste):**

| Auftrag | Modell, Stufe | Credits |
|---|---|---|
| 3 Bilder | Nano Banana Pro, 2K | 3 × 18 |
| 3 Bilder | Nano Banana 2.1, 2K | 3 × 6 |
| 3 Bilder | Seedream 5.5, 3K | 3 × 14,2 |
| 3 Bilder | GPT Image 2.6 Sunburst, 2K, Qualität hoch | 7,74 + 1,45 + 7,73 |
| 2 Videos, 5 s | Kling 4.0 Keyframe, 1080p | 2 × 212,5 |
| 1 Video, 5 s | Seedance 2.5, 720p, mit Ton | 315 |
| **Summe** | | **871,52 Credits ≈ 4,36 $**, Restguthaben 88,48 |

**Bilder (je ein Bild je Modell, lokal Qwen-Image 2.1 in Stufe „max“, 4 MP; blind von Claude gereiht, dann aufgedeckt):**
- *Anzeige mit Überschrift:* GPT Image 2.6 vorn (fette, saubere Schrift, wirkt wie eine fertige Anzeige); Nano Banana
  Pro und 2.1 fehlerfrei; Seedream mit schwachem Layout; **lokal mit Tippfehler** („onliene“).
- *Behandlung mit Händen:* GPT Image 2.6 und Nano Banana 2.1 setzen den Griff (Hand an der Schulter, andere führt den
  gebeugten Arm am Ellbogen) genau um; Seedream gut; Nano Banana Pro mit Händeknäuel; **lokal ohne den Griff**.
- *Produkt mit Etikett:* GPT, Nano Banana Pro, Nano Banana 2.1 und Seedream schreiben „ARNIKA / Massageöl / 200 ml“
  richtig; **lokal Pipettenflasche statt Pumpflasche und „MassageOl“**.
- In allen drei Motiven war das lokale Bild das schwächste. Für Schrift und genaue Umsetzung bringt die API klar mehr,
  für 1,5 bis 18 Credits je Bild (unter 0,10 $).

**Videos (alle vom selben lokalen Startbild, 5 s; lokal MiniMax-H3 960 × 544, je rund 3 min):**
- *Sprechsatz:* Kling 4.0 (1912 × 1084) und Seedance 2.5 (1274 × 722) halten die Kamera ruhig, wie verlangt; lokal zoomt
  H3 ungewollt stark aufs Gesicht. Alle drei haben Ton. **Ob der deutsche Satz stimmt und die Lippen passen, ist nicht
  geprüft** (Claude kann den Ton nicht hören) – Saschas Urteil steht aus.
- *Behandlung mit Kamerafahrt:* Lokal fährt die Kamera wie verlangt heran; bei Kling bleibt sie fast stehen, die
  Bewegung der Patientin (Augen schließen, entspannen) wirkt dafür ruhiger. Hier ist die Cloud nicht eindeutig besser.

**Technische Befunde für die Cloud-Spec:**
- `createTask`, `recordInfo`, Upload (`file-stream-upload`, Uploads laut Doku nach 24 h gelöscht) und Guthabenabfrage
  arbeiten wie dokumentiert; `recordInfo` meldet `creditsConsumed` je Auftrag. Ergebnisadressen lagen alle auf
  `tempfile.aiquickdraw.com`.
- **Kling bucht bei der Annahme, Seedance und die Bildmodelle bei Fertigstellung.**
- Seedance 2.5 mit Startbild verlangt `aspect_ratio: "adaptive"`; `16:9` wird vor der Annahme abgelehnt (Code 422,
  nichts berechnet).
- GPT Image 2.6 in hoher Qualität braucht 5 bis über 10 Minuten; die Frist von 10 Minuten für Bilder ist zu kurz
  (ein Bild wurde erst beim zweiten Abfragen geholt, ohne neue Bestellung). Die übrigen Bilder kamen in unter einer
  Minute, die Videos in 5 bis 6 Minuten.
- Kling 4.0 Keyframe hat kein Feld für Ton, liefert aber eine Tonspur.

**Offen:** Saschas Urteil an den Clips (vor allem Sprache und Lippen); Entscheidung, ob die Cloud-Anbindung ins Studio
gebaut wird (vorher neues Gegenlesen der Spec); für weitere Cloud-Läufe muss Sascha Guthaben aufladen.

## Body-Scan-Reel als Messlatte für Werbeclips über die API (29.11.2026)

Anlass: Sascha misst die API an fertigen Werbeclips („Higgsfield-Niveau“). Prüfstück ist ein Reel für den 3D-Body-Scan
(9:16, 15 s, Praxisinhaber, „Demo anfragen“), so als würde es heute beworben: kein Wort von Beta, Vormerkung oder
Starttermin, keine Zahlen und keine Heilaussagen. Am Studio wurde dafür nichts geändert.

- **Projekt:** `C:\Workstation\Arbeitsmaterial\Video-Regie\2026-11-29 Body-Scan Reel\` (brief, beat-sheet, stil,
  shotplan, `komposition\`, `pruefung\`). Skills `ki-werbevideo` (Shot-Plan) und `video-regie` (Text, Musik, Render).
- **Aufbau:** 1 Aufnahme in der Praxis (KI) · 2 und 3 echte App-Aufnahmen aus dem Kopffilm vom 25.11.2026, hochkant
  1:1 aus 4K geschnitten · 4 Therapeutin zeigt, Patientin versteht (KI) · 5 Endkarte. Text und Musik aus Code,
  KI-Szenen mit „KI-generierte Szene“ gekennzeichnet.
- **Startbilder über kie.ai**, je Szene zwei Modelle mit den Figuren aus dem Kopffilm als Vorlage: Nano Banana Pro
  (2 × 18 Credits, unter 1 min) und GPT Image 2.6 (12,26 und 8,73 Credits, je rund 10 min; das zweite kam wieder erst
  beim zweiten Abfragen, ohne neue Bestellung). Alle vier brauchbar (Hände, Gesichter, Stativ, keine Schrift, dieselben
  zwei Personen in beiden Szenen). Gewählt GPT: mehr Tiefe, größere Gesichter, natürlichere Haut. Zusammen 56,99 Credits.
- **Lehre fürs Hochformat mit Titel:** Die Bildmodelle setzen Köpfe gern ins obere Drittel, wo der Titel steht. Gelöst
  in der Komposition: Titelband in Bühnenfarbe oben, das Bild sitzt 240–290 px tiefer und blendet darunter ein. Für die
  Clips deshalb „statische Kamera“ bestellen; das Einschieben macht die Komposition.
- **Stand:** `vorschau-standbilder.mp4` (15 s, 1080 × 1920, 450 Bilder, −14 LUFS, Prüflauf ohne Befunde); die zwei
  KI-Szenen sind darin noch Standbilder. Der Begrenzer griff bei der Musik in 16 % der Zeit; mit etwas weniger Energie
  sind es 12 % (Effekte leiser änderte nichts). Den Klang beurteilt Sascha.
- **Clips (nach Saschas Aufladen, „Ist aufgeladen“):** Kling 4.0 (`kling-4.0/keyframe-to-video`, 1080p, 9:16, 5 s,
  GPT-Startbild als erstes Bild, englischer Prompt mit „static locked-off camera“), je 212,5 Credits. Erst Szene 4,
  angesehen, dann Szene 1. Beide im ersten Versuch brauchbar: Kamera steht, Personen bleiben über 5 s dieselben, Finger
  stimmen, keine Schrift; in Szene 1 wird der Dutt beim Kopfdrehen etwas voller. Rechenzeit 7 und 23 Minuten. Kling
  liefert 24 Bilder/s, das Reel läuft mit 30 (jedes fünfte Bild doppelt).
- **Ergebnis:** `body-scan-reel-vorschau.mp4` mit beiden Clips (15 s, 1080 × 1920, 450 Bilder, −14,1 LUFS, True Peak
  −1,1 dBTP, Prüflauf ohne Befunde). `bericht.md`, `shotplan.md` (beide Clips `final`, `freigabe: offen`) und
  `pruefung\kritik.md` liegen im Projekt.
- **Kosten:** Startbilder 56,99 + Clips 425 = 481,99 Credits (rund 2,41 $). Guthaben danach 1.606,49 Credits.
- **Saschas Urteil zur ersten Fassung (29.11.2026): „Noch nicht“ – „wirkt amateurhaft“, „Kein Wow-Moment“.** Meine
  Diagnose: stehende Kamera (so bestellt), weißes Titelband über einem Drittel, flaches Tageslicht, kein Haken. Er
  wählte „Kinofassung ganz“, höchstens 1.200 Credits.
- **Kinofassung (`body-scan-reel-kino-vorschau.mp4`, 15 s, 1080 × 1920, −14,7 LUFS, True Peak −1,2 dBTP, Prüflauf ohne
  Befunde):** Praxis am Abend, App im dunklen Thema (`thema=dunkel`, leuchtende Figur auf schwarzer Bühne), alle Bilder
  formatfüllend, Titel oben auf der dunklen Wand. Sechs Einstellungen: Fahrt über die Schulter der Therapeutin (KI) ·
  Lichtstreifen, die Patientin wird zur 3D-Figur (KI) · echte Figur dreht sich · Nacken nah (beide echte App) ·
  Patientin begreift und lächelt (KI) · Endkarte.
- **Was den Unterschied machte (Lehre für Werbeclips über die API):**
  1. **Kling 4.0 mit Start- und Endbild** (`first_frame_url`, `last_frame_url`, dazu bis zu 8 `keyframe_urls`; im
     Prompt `@first_frame`/`@last_frame`). Endbild der Verwandlung ist ein echtes App-Bild, deshalb geht der KI-Clip
     ohne sichtbaren Schnitt in die echte Aufnahme über.
  2. **Startbild aus dem Endbild ableiten:** Das Bildmodell ersetzt die Figur im App-Bild durch die Patientin „in
     genau gleicher Haltung, Lage und Größe“. Nano Banana Pro und GPT Image 2.6 trafen die Lage beide deckungsgleich.
     Ebenso das Startbild der Fahrt aus dem Startbild der Patientin („gleiche Szene, Kamera weiter hinten“).
  3. **Kling rechnet je Sekunde ab** (1080p 42,5 Credits/s, 720p 28,5, 4K 99; 3–30 s). Kurze Einstellungen bestellen:
     3 s kosten 127,5 statt 212,5 Credits.
  4. **24 → 30 Bilder/s ohne doppelte Bilder:** Clip 1,25-fach laufen lassen (jedes Clipbild genau ein Bild). Für
     Tempowechsel nur ganze Schritte (jedes, dann jedes zweite Bild), sonst ruckelt eine Kamerafahrt.
  5. **Startbilder gleich mit dunklem oberen Drittel bestellen** („The top third of the frame is dark wall“), dann
     steht der Titel auf dem Bild statt auf einem Band.
- **Kosten Kinofassung:** Startbilder 95,14 (drei Motive je mit beiden Modellen) + Clips 552,5 (3 + 5 + 5 s) =
  647,64 Credits (rund 3,24 $); alle drei Clips im ersten Versuch brauchbar, Rechenzeit je unter 15 Minuten. Guthaben
  danach 958,85 Credits. App-Aufnahme: `werkzeug\szenen.mjs` im Reel-Projekt (Kopie des Kopffilm-Werkzeugs), App über
  den neuen Starteintrag `haltungsanalyse` in `.claude\launch.json`.
- **Offen:** Saschas Abnahme mit Ton und sein Urteil, ob die Kinofassung an Higgsfield heranreicht (neuer Musikstil
  „puls“, nicht gehört). Der Lichtstreifen ist ein Bildeffekt, die App tastet niemanden mit Licht ab – als KI-Szene
  gekennzeichnet, Saschas Entscheidung. Kein Vergleich mit Seedance 2.5 gerechnet. Veröffentlicht wird erst auf sein
  Wort. Die Cloud-Anbindung im Studio ist weiter nicht gebaut (Probe-Skript im Projekt unter `cloud\auftraege`).

## Qwen Concept 27B als Testeintrag, dazu FLYX probiert (01.12.2026)

- **Anlass:** Videos „This Model FIXES Qwen 3.8 27B's Biggest Problem“ (Samuel Gregory) und FLYX (Morgans Code, siehe
  „Offen“). Sascha: „Anschauen, runterladen, testen … nutze die Suprim, der Monitor hängt jetzt an der FE“, danach
  „Gleich FLYX laden“.
- **Modell:** ConceptCountry/qwen-concept-27b, `gguf/qwen-concept-27b-Q4_K_M.gguf` (16,8 GB, SHA-256 80f86009…f771
  geprüft) in `C:\LLM\models\Qwen-Concept-27B`. Qwen3.8 27B mit neun umgeschriebenen Down-Projektionen (Schichten
  32–48, ohne Training), gleich groß wie das Original; MTP-Kopf in der Datei, kein eigener Bildteil (Bildteil des
  normalen Qwen 27B eingetragen, Bilder noch nicht geprüft). Hersteller: nur Q8 gemessen, Q4 ungeprüft.
  Die Download-Teilstücke liegen noch in `…\qwen-concept-27b-Q4_K_M.gguf.parts` (Befehlswächter sperrte das Löschen).
- **Zentrale-Eintrag** `qwen-concept-27b`: llama-server b12549, Port 8115, fest auf der Suprim, 128K, q8-Cache, MTP,
  Varianten `xhigh` (Standard) und `low`. Die Vorlage kennt nur xhigh/medium/low, „high“ wirft einen Fehler (die
  Unsloth-Vorlage des Basismodells setzt high still auf xhigh). Gemessen 22,0 GB auf der Karte. Zentrale-Tests 213/213.
- **Messung Runde 1** (je ein Lauf, Denkstufe xhigh, Temperatur 1,0; Basis = `qwen27-unsloth` auf der FE mit Monitor):

  | | Rechnen (deutsch) | Bugfix (6 Tests) | Preisseite (HTML) |
  |---|---|---|---|
  | Basis, llama.cpp | 8 s · 398 Denk-Token · richtig | 19 s · 1.178 · richtig | 441 s · 24.000 · **bei 32K abgebrochen** |
  | Concept, llama.cpp | 7 s · 373 · richtig | 9 s · 507 · richtig | 288 s · 10.600 · fertig |
  | Concept, FLYX, MTP | 4 s · 326 · richtig | 6 s · 519 · richtig | 205 s · 12.300 · fertig |
  | Concept, FLYX, DFlash2 | 4 s · 250 · richtig | 5 s · 393 · richtig | 240 s · 11.300 · fertig |

  Schreiben: Basis 69–78 Token/s (FE), Concept llama.cpp 75–88, Concept FLYX mit MTP 90–117, mit DFlash2 99–113
  (Suprim; bei FLYX aus Token und Zeit gerechnet). Ein Lauf je Aufgabe, Denklänge streut stark – Hinweis, kein Beleg.
  **Karten nicht gleich:** Die Suprim ist laut Sascha ~5 % schneller als die FE, und die FE trägt jetzt den Monitor;
  der Token/s-Abstand Basis–Concept ist darum nicht dem Modell zuzuschreiben (Denk-Token und Abbruch schon).
  llama.cpp gegen FLYX ist sauber verglichen (gleiche Datei, gleiche Suprim). Für den Modellvergleich die Basis
  ebenfalls auf der Suprim messen.
- **DFlash2 in FLYX:** z-lab/Qwen3.8-27B-DFlash2 (Apache-2.0, 3,85 GB BF16, SHA-256 67fc76d6…5c geprüft) in
  `C:\LLM\models\Qwen3.8-27B-DFlash2`, Start mit `--drafter-file <Ordner> --drafter dflash2`. FLYX nimmt ihn als q8;
  Gewichte dann 18,6 GB, von 128K Kontext bleiben 71.680 Token auf der Karte, der Rest im Arbeitsspeicher (3,3 GB).
  Bei Text/Code mit Denken **nicht schneller als MTP** (Preisseite 99 statt 117 Token/s) – wie DFlash2 bei
  Flash-Next/Strata am 24.11. Die 234 Token/s des Entwicklers für die 3090 gelten für einen einzelnen Code-Prompt
  mit 128 Token Antwort; mit Denken und langen Antworten nicht erreicht. MTP bleibt die bessere Wahl.
- **FLYX v0.2.3** in `C:\LLM\runtimes\FLYX\v0.2.3` (Windows-ZIP von github.com/enwove/flyx, SHA-256 683afb1f…4bb2 gegen
  SHA256SUMS.txt geprüft; Build-Herkunft der Release-Dateien unbelegt). Gestartet von Hand, nicht über die Zentrale:
  `CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=1 HF_HUB_OFFLINE=1 flyx.exe serve <gguf> --host 127.0.0.1
  --port 8116 --no-browser --no-monitor --no-request-log --sessions 1 --ctx 131072 --mmproj <Bildteil> --drafter mtp`.
  Lädt in 7 s, 16,6 GB Gewichte + 5,4 GB für 128K (fp8-K/V), kein `/tokenize`, keine Zeitangaben in der Antwort.
  Gleiche Datei, gleiche Karte, MTP: etwa 1,2–1,4-mal so schnell beim Schreiben wie llama.cpp (passt zum Video).
- **FLYX + MTP mit 256K** (`--ctx 262144`, sonst wie oben; Sascha: „die schnellste Combo … gehen auch 256k?“): geht.
  Die ersten 88.064 Token liegen auf der Karte, der Rest im Arbeitsspeicher (7 GB je Sitzung), ab dort liest FLYX über
  PCIe mit einer 2-Bit-Kopie und nur den wichtigsten Stellen exakt. Karte nach dem Start 17,6 GB, nach 200K 23,3 GB.
  Gemessen mit PLAN.md als Text, ohne Denken, eigener Anfang je Lauf (kein Prompt-Cache):

  | Prompt | Einlesen | Schreiben |
  |---|---|---|
  | 30K | 36 s · 843 Token/s | 75 Token/s |
  | 100K | 161 s · 621 Token/s | 74 Token/s |
  | 200K | 418 s · 479 Token/s | 60 Token/s |

  Gegenmessung gleich aufgebaut mit Concept in llama.cpp (Eintrag `qwen-concept-27b`, 128K, MTP) auf derselben Suprim:

  | Prompt | llama.cpp Einlesen | FLYX Einlesen | llama.cpp Schreiben | FLYX Schreiben |
  |---|---|---|---|---|
  | 30K | 1.257 Token/s | 843 | 65 Token/s | 75 |
  | 100K | 892 Token/s | 621 | 46 Token/s | 74 |

  **Befund:** Auf der 3090 liest llama.cpp etwa 1,4-mal schneller ein, FLYX schreibt schneller, je länger der Kontext,
  desto mehr (bei 100K 1,6-mal). Der Einlese-Vorsprung aus dem Video gilt offenbar nur für Blackwell (NVFP4-Prefill).
  Für Agenten mit großen, wechselnden Prompts spricht das eher für llama.cpp, für lange Antworten und Chats tief im
  Kontext eher für FLYX. Messskript `lang_messung.py` bei den Messdateien.
- **FLYX läuft weiter** (Sascha: schnellste Kombination mit 256K) auf der Suprim, Port 8116, losgelöst gestartet über
  `gemeinsam\winapi.starte_losgeloest` (Log `C:\LLM\runtimes\FLYX\flyx-8116.*.log`). Nicht in der Zentrale: dort
  erscheint es als „Windows & Programme“; Beenden nur nach Prüfung des Programmpfads `C:\LLM\runtimes\FLYX\…\flyx.exe`.
- **FLYX in der Zentrale** (Sascha: „FLYX als Eintrag in die Zentrale aufnehmen und verschiedene Kontextfenster-
  Optionen gleich mit einbauen“): keine neue Art, sondern `"starter": "flyx"` an einem `llamacpp`-Eintrag
  ([SPEC-flyx.md](SPEC-flyx.md)). Gebaut von Codex Sol 6.2 xhigh im Worktree `C:\Worktrees\ki-zentrale-flyx`
  (Zweig `bau/flyx-eintrag`, nicht committet), eine Runde ohne Korrektur; Diff von Claude gelesen und in den
  Hauptordner übernommen. Eintrag `flyx-concept-27b`: Port 8116, fest auf der Suprim, Varianten 64K (20.500 MiB),
  128K (Standard, 23.000), 256K (23.500). Tests: Zentrale 221/221, Werkstatt OK. Am echten System: Die Zentrale
  erkannte das von Hand gestartete FLYX samt Variante „256K“, beendete es, startete es mit 128K (bereit in 7 s,
  22,5 GB auf der Suprim), Antwort richtig.
- **Hauptkarte Suprim** (Sascha: „Monitor bleibt an der FE, als Hauptkarte eher die Suprim“): `ninfer` → Karte 1,
  `ninfer-2` → Karte 0 (96K, Monitorkarte; Name in DSH „NInfer 2 (Suprim, 96K)“ noch alt), `qwen27-unsloth` und
  `daisyrose-27b` → Karte 1 (Namen „… · RTX 3090 Suprim“, DSH-Anbieternamen nennen noch „FE“), Apex-Variante
  `128k-suprim` → `128k-fe` (Karte 0), Begründungstexte angepasst. Die Monitorkarte erkennt die Zentrale live.
- **Strata-Reserven umgestellt** (Sascha: „Ja, umstellen“): `--vram-reserve-mib 1800` (FE, Monitor) und
  `--vram-reserve-later-mib 1000` (Suprim) wie 16.–20.10.2026, in allen sieben Einstellungen der alten Installation,
  die die Zentrale nutzt, und in den beiden der Installation 0.2.21 (dort kam `--vram-reserve-later-mib` neu dazu,
  vorher 700 für beide Karten). Alte Fassungen liegen im Scratchpad der Sitzung. Bedarf des Eintrags getauscht:
  `{"0": 22700, "1": 23200}` statt `{"0": 23400, "1": 22000}`.
  Geprüft über die Zentrale (je zwei Läufe, 600 Token, ohne Denken, Temperatur 0):

  | Wahl | FE | Suprim | Text | Code |
  |---|---|---|---|---|
  | Q4 v3.1 + Engram Q8 (Standard) | 22.598 MiB | 23.934 MiB | 79–92 Token/s | 99–135 Token/s |
  | dasselbe · Strata 0.2.21 | 22.313 MiB | 23.045 MiB | 85–103 Token/s | 106–161 Token/s |

  Keine Auslagerung (die gäbe 16–19 Token/s); die neue Engine meldet „1800 MiB reserved“. Auf der Suprim belegen
  Windows-Programme ohne Monitor ~0,7 GiB (Chrome, Claude, Explorer); der Plan meldete vor dem Start 150 MiB zu wenig,
  der Start lief trotzdem. Danach FLYX 128K wieder gestartet.
- **Offen:** weitere Runden (Streuung), Basis auf der Suprim messen, Bild-Test, Concept auf Deutsch in
  DSH gegen DaisyRose, Anbieternamen in DSH Desktop an die neuen Karten anpassen (etwa „NInfer 2 – Suprim“).
  Erledigt am selben Tag: FLYX-Eintrag, feste Karten auf die Suprim, Strata-Reserven.
- Messdateien: `Projekte\Lokale-Wissensextraktion\nachweise\2026-12-01-qwen-concept`.
- **Committet und gepusht** (01.12.2026, Sascha „Ja, committen + pushen“): `9a0a4cb` mit dem Zentrale-Teil, dazu die
  schon laufenden Einträge Inkling 2 Mini und Apex Miniplus und die PLAN.md-Notizen seit 26.11. Nicht darin: Studio
  und Werkstatt (Gesicht verbessern, Bausteine, Cloud, 3D-Figur; Abnahme teils offen) samt STUDIO.md und deren Specs.
  Bau-Worktree `ki-zentrale-flyx` und Zweig `bau/flyx-eintrag` entfernt.

## Nur noch Flash-Next und Concept sichtbar, ungenutzte Modelle auf D (01.12.2026)

- **Anlass:** Sascha: „alle 27 und 35 B usw können auf D verschoben werden, da ich diese nicht nutze … visuell aus
  der Werkstatt streichen und nur bei Bedarf wieder reaktivieren, weil ich eh nur das beste Modell nehme: Flash Next
  und das neue heute getestete Modell“. Gewählt: 27B/35B/4B-Gruppe plus Edge0 verschieben (Ornith bleibt auf C),
  „Ausblenden, zuschaltbar“.
- **Ausblenden** ([SPEC-modelle-ausblenden.md](SPEC-modelle-ausblenden.md), gebaut von Codex Sol xhigh in einer Runde,
  Thread 01a230fb-52e6-7920-ba2a-c6c6fec6dbf6): Feld `"ausgeblendet": true` in `zentrale/config.json` bei 17 Einträgen
  (NInfer 1/2, Ornith Q4/Q5/Q6/PolyStrata, Edge0, Inkling, Qwen 27B IQ3_S/unzensiert/Unsloth, DaisyRose, Concept
  llama.cpp, Apex 35B und Miniplus, beide 4B-3D-Coder). Die Zentrale zeigt sie in einem zugeklappten Abschnitt
  „Weitere Modelle (ausgeblendet, N)“ ganz unten, startbar wie bisher; läuft ein ausgeblendeter Eintrag, steht er
  in seiner normalen Gruppe. Sichtbar bleiben Flash-Next, Concept FLYX, LightOnOCR, ComfyUI, Fibo und DSH. Die
  Werkstatt bietet ausgeblendete Modelle nur an, solange sie geladen sind, und kennt jetzt `flyx-concept-27b` als
  lokales Modell. `/api/konfig` reicht das Feld durch (einzige Abweichung von der Spec, nötig). Zum Reaktivieren
  `ausgeblendet` entfernen bzw. den Abschnitt aufklappen. Tests: Zentrale 223, Werkstatt 527 grün; im Browser geprüft
  (zwei Sprachmodelle sichtbar, 17 im zugeklappten Abschnitt).
- **Verschoben nach `D:\LLM-lokal\Testmodelle`** (Kopie mit SHA-256 beim Schreiben, danach alle 23 großen Dateien neu
  eingelesen und gegen die Download-Prüfsummen geprüft, 0 Fehler): Qwen3.8-27B-DFlash2, Qwen3.8-27B-GSQ-RCO (in den
  vorhandenen Ordner, Prüfsummen als `sha256-IQ3_S.txt`), Qwen3.8-27B-abliterated, Qwen3.8-27B (Unsloth),
  DaisyRose-27B, Apex-35B, Inkling-2-Mini, Qwen3.5-4B-3D-Coder, Qwen3.5-4B-GLB-3D-Coder, Edge0-145B-q3k – zusammen
  239 GB. Die ausgeblendeten Einträge und die Strata-Einstellungen von Edge0/Inkling zeigen weiter auf C: zum
  Reaktivieren den Ordner nach `C:\LLM\models` zurückkopieren. Ornith (Ollama 107 GB, Strata 72 GB, 122B 143 GB),
  NInfer (in `Documents\Codex\…`), DeepSeek-ISTA und Maya bleiben, wo sie sind.
- **Concept-Bildteil** `mmproj-Qwen3.8-27B-BF16.gguf` vorher in `C:\LLM\models\Qwen-Concept-27B` kopiert (SHA-256
  13cb7beb…3e16), beide Concept-Einträge zeigen dorthin. FLYX über die Zentrale neu gestartet (128K), Bildtest
  richtig („Rot“).
- **Originale auf C noch da:** Der Befehlswächter sperrt rekursives Löschen unter `C:\LLM\models`; Sascha löscht die
  zehn Ordner und `Qwen-Concept-27B\qwen-concept-27b-Q4_K_M.gguf.parts` (16,8 GB) selbst.
- **DSH Desktop** (`~\.dsh\profiles\desktop\cordis.patch.yml`, Sicherung `.vor-ausblenden-<Zeit>` daneben): Anbieter
  nur noch Strata Flash-Next, neu „Qwen Concept 27B – FLYX (Suprim)“ (Modelle 128K und 256K; FLYX nimmt jeden
  Modellnamen an) und OpenRouter. Die zehn übrigen Anbieter liegen zum Zurückkopieren in
  [zentrale/dsh-anbieter-ausgeblendet.yml](zentrale/dsh-anbieter-ausgeblendet.yml). Das Headless-Profil (NInfer,
  Strata) ist unverändert.

## Studio: Durchsatz, Sprechtext-Hilfe, P3-Rezepte & Look-Bausteine + Cloud-Spec APPROVED (01.12.2026)

- **Anlass:** Nach Rücksprache zwischen Gemini (Head-KI), Fable (`high`) und Astra (`xhigh`) zu den beiden Higgsfield-/Werkstatt-Chats hat Sascha alle drei Pakete freigegeben und nach Abnahme das Live-Schalten, Committen sowie den Start von Cloud-Scheibe S3a beauftragt.
- **Eingebaut & live geschaltet ([SPEC-studio-durchsatz-und-looks.md](SPEC-studio-durchsatz-und-looks.md), gebaut von Codex Sol 6.2 `xhigh` im Worktree `ki-zentrale-durchsatz`):**
  1. **Sprechtext-Hilfe (`<d>[Deutsch|English] …</d>`):** Knopf „Als Sprechtext“ + Sprachwahl unter `#st-prompt` und je Szene, Hinweise mit Direkt-Reparatur („Richten“ bei `<d>[Wortlaut</d>`, „Beste nehmen“ bei DMAD/„Schnell“ mit Sprache, Wortmengen-Richtwert).
  2. **Großansicht & Tasten:** „Neue Variation“ (`N`) als Hauptknopf vorn, „Identisch wiederholen“, „Mit Änderungen …“ (`M`), „In den Papierkorb …“ (`Entf`), sauber abgestimmt auf `video_gesicht`.
  3. **Weiterblättern & Ausschussgrund:** Nach Löschen aus der Großansicht öffnet automatisch die nächste Datei; Fokus liegt auf „Behalten“ (`Entf` + `Enter` behält); Tasten `1`–`5` (`Hände`, `Gesicht`, `Schrift`, `Aufbau`, `Sonstiges`) speichern kompakte Metadaten ohne Prompt in `werkstatt\daten\studio_ausschuss.jsonl`.
  4. **P3-Bearbeiten-Vorschläge:** `Studio-Porträt aus Selfie` (`hoch45`) und `Farbstimmung ändern` (`vorlage`) in `VORSCHLAEGE`.
  5. **10 P1-Look-Bausteine für „Neues Bild“:** 3× Licht, 6× Farbe (inkl. Schwarzweiß), 1× Schärfe als einklappbare Chip-Leiste unter `#st-prompt` (`Strg+Z`-fähig, sichtbarer `Look: …`-Anhang).
  - **Abnahme:** Zentrale 223/223, Werkstatt 572/572 (inkl. 12 neuer Tests in `test_studio_durchsatz.py`), `test_gesicht_werkzeug.py` 11/11 im ComfyUI-venv sowie Headless-Edge-DOM-Prüfung bestanden. Live-GPU-Abnahme von „Gesicht verbessern“ bleibt offen, solange `FLYX 128K` die Suprim hält.
- **Cloud-Spezifikation ([SPEC-studio-cloud.md](SPEC-studio-cloud.md)):** Nach Einarbeitung der C0-/Reel-Befunde (`preis_art: fest|bis_zu`, `buchung_ab: annahme|abschluss`, 25/40-min-Fristen, Seedance-`adaptive`) und Gegenlese-Runden 4–5 mit Astra `xhigh` (`01a2311c-6317-7ee3-b1f3-412e53f5c934`) **`VERDICT: APPROVED`**. Sascha hat Schätzgrenzen + Vorkasse-Guthaben sowie Scheibe S3a am 01.12.2026 freigegeben.

## Studio-Cloud S3a gebaut (01.12.2026)

- Nano Banana Pro und GPT Image 2.6 für neue Bilder mit Einzelangebot, ausdrücklicher Bestellung, SQLite-Kostenbuch
  und eigener Auftragsleiste. Portbindung und Dateisperre schützen den Wiederanlauf. Das Dateijournal führt
  Veröffentlichung, Verschieben und Papierkorb nach.
- Technische Prüfung im Worktree mit künstlichem Schlüssel, lokalen Nachbauten und Windows-Junctions. Die 43
  Cloud-Tests, der JavaScript-Syntaxcheck, die Werkstatt-Suite (615 Tests, davon 12 abhängigkeitsbedingt übersprungen)
  und die Zentrale-Suite (223 Tests) waren erfolgreich. Die Abnahme am laufenden Studio und die Ergänzung des
  gemeinsamen Skills folgen separat.
- Review-Runde 2: Bestellstand ist eine reine Abfrage. Uneindeutige Anbieterantworten halten die Reservierung, und
  manuelle Zuordnungen brauchen einen passenden Anbieterauftrag. Bestätigte Buchungen behalten den jüngsten Beleg.
  Vorübergehende SQLite-Sperren lassen sich erneut prüfen. Windows-Dateihandles sichern den Datensatz beim
  Verschieben und bei der Vorbereitung des Papierkorbs. Bei der Veröffentlichung werden Medium und Begleitdatei
  gemeinsam geprüft. Tests mit lokalen Nachbauten: 65 Cloud-Tests, 637 Werkstatt-Tests (12 abhängigkeitsbedingt
  übersprungen), 223 Zentrale-Tests und JavaScript-Syntaxcheck erfolgreich.
- Schlusskorrektur: Eine unvollständige HTTP-429-Antwort hält die Reservierung. Ein Doppelklick auf die
  Bestellprüfung kann keinen Kauf auslösen. SQLite-Sperren wiederholen die lokale Speicherung desselben
  Anbieterbelegs und die frische Schemaanlage. Beim Verschieben bleibt das Zielverzeichnis über ein durchgehendes
  Verzeichnis-Handle auch über Kollisions-Wiederholungen hinweg für Medium, Begleit-JSON und SQLite-Commit gebunden;
  Tempdateien werden über ein exklusives Handle ohne Pfad-Unlink geschrieben und umbenannt. Der Papierkorb wurde mit
  offenem Datei- und Ordnerhandle sowie temporärer DACL an Testdateien mit der echten Windows-Shell geprüft; bestätigte
  Shell-Papierkorbfehler werden `SQLITE_BUSY`-fest als `-1` gespeichert und bleiben auch über einen Neustart hinweg
  offen. Erfolgreich: 74 Cloud-Tests, 646 Werkstatt-Tests (12 abhängigkeitsbedingt übersprungen), 223 Zentrale-Tests,
  JavaScript-Syntaxcheck, Headless-Edge-E2E und Adversarial Diff-Review durch Astra `xhigh` (`VERDICT: APPROVED`).

## Studio-Cloud S3b gebaut (01.12.2026)

- Cloud-Bearbeitung mit bis zu acht Studio-PNGs für GPT Image 2.6, Nano Banana Pro und Nano Banana 2.1.
  Seedream 5.5 ergänzt die Auswahl für neue Bilder. Anzahl 1–4 gilt für neue Bilder und Bearbeitungen. Eine
  Bestellung legt alle Aufträge und Einzelreservierungen in einer Transaktion an. Das SQLite-Schema bleibt auf Version 1.
- Der Arbeiter liest Vorlagen über Windows-Dateihandles und prüft den vollständigen Vorlagensatz vor dem ersten
  Upload. Geänderte Vorlagen führen zur Stornierung und Freigabe. Begleitdateien enthalten relative Bibliothekspfade,
  die auch beim Vergleich mit dem Original und beim Wiederholen verfügbar sind.
- Review-Runde 2: Angebote und Uploads prüfen die Bibliotheksregeln auch am geöffneten Handle. Gespeicherte Pfade
  verwenden die NTFS-Schreibweise. Nach einem Uploadfehler wird bei SQLite-Sperren nur die Speicherung wiederholt.
  Eindeutige Upload-Ablehnungen beenden den Auftrag und geben die Reservierung frei. Ersatz-Angebote verfallen bei
  Formularänderungen. Wiederholungen prüfen einen frischen Bibliotheksstand. Die lesende Bestellprüfung berücksichtigt
  bei offenen Angeboten Profil, Revision, Modellsperre und Cloud-Bereitschaft.
- Schlusskorrektur: Die Upload-Vorabfrage und der Fehlerhandler des Arbeiters wiederholen belegte SQLite-Schritte.
  Ein abgebrochener HTTP-Fehlertext lässt eindeutige Upload-Ablehnungen erkennen und hält bei unklarer Bestellung
  die Reservierung. Der Angebotsabgleich erfasst Vorlagen aller Rollen, Szenenfolge-Einträge und sämtliche Formularfelder.
  Die Bibliothek prüft exakte Pfade direkt, löst abweichende Schreibweisen serverseitig über das Windows-Dateihandle
  (`vorlagen_pruefen`, NTFS trennt `ß` und `ss`) gegen den frischen Bibliotheksstand auf und lehnt fehlende Vorlagen vor
  einem Angebot ab.
- Prüfung mit lokalen Nachbauten, Headless-Edge-E2E und Node-Formulartests erfolgreich. Cloud 100 Tests (1 übersprungen),
  Werkstatt 672 Tests (13 übersprungen), Zentrale 223 Tests, Adversarial Diff-Review durch Astra `xhigh` (`VERDICT: APPROVED`).
  JavaScript-Syntax und Git-Diff geprüft. Windows verweigerte dem
  Testprozess das Anlegen eines Datei-Symlinks. Der Austausch eines Projektordners gegen eine echte Junction beim
  Öffnen des Handles und die Ablehnung eines simulierten Reparse-Attributs wurden geprüft.

## Studio-Cloud S4 gebaut (01.12.2026)

- Kling 4.0 Keyframe nimmt ein PNG-Startbild und optional ein PNG-Endbild. Die geprüften 1080p-Stufen kosten
  127,5 Credits für 3 s und 212,5 für 5 s. Das Angebot weist auf die sofortige Buchung bei Annahme durch kie.ai hin.
  Seedance 2.5 liefert 720p · 5 s · mit Ton für 315 Credits und bucht bei Abschluss. Mit Startbild folgt das
  Seitenverhältnis der Vorlage (`adaptive`), bei Text gilt das gewählte Format. Pro Bestellung gibt es ein Video.
  Das Abfrageintervall beträgt 10 s, die Frist 40 min. SQLite verwendet Schema 1.
- Das Studio prüft MP4/MOV vor der Veröffentlichung und speichert Maße, Bildzahl, Bildrate, Dauer und Ton. Fehlerhafte
  Downloads bleiben abholbereit. Die Bibliothek prüft die Datei erneut und schaltet lokale Folgeaktionen gemäß
  Medienformat, H3-Ton- und Bildraster, Clip-Länge und Zielgröße frei. Start- und Endbild bleiben im Angebot, in der
  Begleitdatei und beim Wiederholen ihren Rollen zugeordnet.
- Worktree-Prüfung mit lokalen Nachbauten und synthetischen MP4/MOV-Dateien. Die zehn gezielten S4-Tests und
  insgesamt 108 von 109 Cloud-Tests liefen erfolgreich (ein Übersprung). Werkstatt 681 Tests (14 übersprungen),
  Zentrale 223 Tests, JavaScript-Syntaxcheck und `git diff --check` erfolgreich. Die Prüfung vorhandener
  Studiovideos wurde im isolierten Lauf übersprungen.
- Korrekturrunde 1 prüft die Sample- und Chunkbereiche klassischer MP4/MOV sowie alle Fragmentläufe gegen die
  `mdat`-Nutzdaten. Eine Hybrid-MP4 mit 744 Bildern überschreitet bei doppelter Zeitlupe die Obergrenze.
  Weiterführen verlangt unfragmentierte MP4, Hochrechnen unterstützt auch geeignete MOV. Stumme Referenzclips
  übernehmen keinen Ton. Die Bibliothek liest Cloud-Medien und Begleitdaten auch ohne Cloud-Konfiguration über
  geprüfte Windows-Dateihandles. Einträge ohne Metadaten geben Folgeaktionen erst nach einer erfolgreichen
  Dateiprüfung frei.
- Korrekturprüfung im System-Tempordner mit lokalen Nachbauten. 16 gezielte S4-Tests bestanden. ffprobe dekodierte
  in drei FFmpeg-Testdateien je 120 Bilder (klassisch, fragmentiert mit leerem Filmkopf, Hybrid). Werkstatt 687 Tests,
  davon 673 bestanden und 14 übersprungen. Zentrale 223 Tests, JavaScript-Syntaxcheck und `git diff --check` erfolgreich.
- Korrekturrunde 2 dekodiert Cloud-Videos vor der Dateiplanung per FFmpeg mit 25 s Zeitlimit und gleicht Bildzahl,
  Laufzeit und bestellte Tonspur ab. Fragmentnummern und Spurzeitstempel müssen durchlaufen. Edit-Listen begrenzen die
  präsentierte Bildzahl. Eine beschnittene Bildspur sperrt die H3-Folgeaktionen. HTTP-Voll- und Teilabrufe lesen aus
  demselben geöffneten Handle, auch bei einer Umbenennung. Das Journal findet veröffentlichte und geplante Dateien
  über interne Junction-Projekte und ihre aufgelösten Pfade.
- Korrekturprüfung im System-Tempordner mit lokalen Nachbauten und echten H.264/AAC-Testdateien. 22 gezielte S4-Tests
  bestanden. Werkstatt 693 Tests, davon 679 bestanden und 14 übersprungen. Zentrale 223 Tests,
  JavaScript-Syntaxcheck und `git diff --check` erfolgreich.
- Korrekturrunde 3 gleicht vor `_planen` zusätzlich die codierten und per `YUV4MPEG2` dekodierten Bildmaße gegen die
  gebuchte Auflösungsstufe (`720p` / `1080p`) und das bestellte Seitenverhältnis (`16:9`, `9:16`, `1:1` bzw. `adaptive`
  anhand der im Angebotssnapshot festgehaltenen Startbildmaße) ab, weist ausgeblendete Tonspuren über Audio-Edit-Liste
  und dekodierte PCM-Bytes nach (`hat_ton=False`, dauerhaft bewahrt beim erneuten Lesen der Bibliothek; Sperre bei
  `generate_audio=True`), wählt bei Mehrspur-MP4s einheitlich die Standard-Wiedergabespuren (`Track_enabled`) für
  Container, Decoder und Bibliothek, berücksichtigt MP4-Drehmatrizen (`90°`/`270°`) für orientierte Wiedergabemaße und
  sperrt anamorphe sowie gedrehte Quellen für H3, berechnet relative Projektpfade über den logischen Journalpfad sowie
  laufwerksübergreifend gegen `wurzel` und `reale_wurzel`, und begrenzt den FFmpeg-Prüfprozess per stufengenauem
  `-max_pixels` sowie Windows-Job-Object (`JOB_OBJECT_LIMIT_PROCESS_MEMORY = 512 MiB` + `KILL_ON_JOB_CLOSE`), inklusive
  `ffprobe`-Prüfung konstanter nativer Frame-Maße bis zum letzten Bild, aktiver Bilddauer ohne leeren Edit-Vorlauf,
  getrenntem Video- und Audio-Prüflauf (damit nachlaufender Ton `out_time_us` nicht verfälscht) und automatischer
  FFmpeg-Standardwiedergabe auch bei gleichrangigen Standardspuren. 126 Cloud-Tests (1 übersprungen), 698
  Werkstatt-Tests, 223 Zentrale-Tests, Headless-Edge-CDP-E2E und Echtdatei-Prüfung gegen die drei realen `kie.ai`-MP4s
  (`kling_V1_1.mp4`, `seedance_V1b_1.mp4`, `kling_K1a_1.mp4`) bestanden. Adversariales Diff-Review durch Astra (`xhigh`,
  Thread `01a23290-b5f0-7081-ae62-f8470b82f28d`): `VERDICT: APPROVED` (siehe `SPEC-studio-look-cloud-REVIEW-LOG.md`).

## Offen

- **Flash-Next auf zwei RTX 3090: bessere Möglichkeiten? (Recherche 24.11.2026, nichts geändert):** Anlass: Video
  „Qwen 3.8 Flash Next At 193 Tok/s“ (Locally); Sascha: „schauen, ob es schon bessere Möglichkeiten gibt für 2 Karten,
  Q6 z. B.“
  - **Q6/Q5 scheitern am Arbeitsspeicher:** UD-Q6_K_XL 169 GB (Experten 101,7 GiB), UD-Q5_K_XL 158 GB (91,6 GiB).
    Strata hält erst ab etwa 118 GB RAM alle Experten im Arbeitsspeicher (`docs\UNSLOTH_Q6.md`), darunter kommt der Rest
    von der SSD. Der 6-Bit-Lauf aus dem Video (72–86 Token/s, llamaperf, ohne Link) hatte 256 GB RAM. Hier stecken
    2 × 32 GB DDR5-6400, zwei Steckplätze sind frei (Z890 AERO G).
  - **UD-Q4_K_XL** (111 GB, Experten 71,7 GiB) wäre der Schritt dazwischen: Abweichung gegen Q8 etwa halb so groß wie
    bei UD-IQ4_XS (KL 0,056 statt 0,101), rund 20 % langsamer (Rezept alesha-pro, 256 GB RAM). Mit 64 GB knapp, ungetestet.
  - **Strata ist hier alt:** v0.2.1.3 / Engine 0.1.45.3 (20.10.), aktuell v0.2.21 / Engine 0.1.67 (24.11.). Laut
    Release-Notes dazwischen: DFlash2 als Standard-Drafter (0.2.10, +8–15 % gegen MTP), neue Prompt-Kernels (0.2.11,
    32K +11 % auf sm_86), RAM-Regel „RAM minus 17 GiB“ (0.2.17), RTX 3090 Einlesen +12–26 % und Schreiben +13–20 %,
    bitgleich (0.2.19, genannt für IQ3_S, UD-Q4_K_XL, IQ2_XS). „All-cards split“ nur unter Linux.
    Rezept alesha-pro (2 × 3090 mit 300 W, Linux, 256 GB RAM, 0.2.10, dieselbe UD-IQ4_XS v3.1, DFlash2, 262K): Code 152,
    englischer Text 131 Token/s, Einlesen 16K 2.550 Token/s. Hier: 101–108 / 85–88 / rund 1.700.
  - **Windows:** Unter WDDM werden bei zwei Karten nur 8 GiB der Experten-Arena fest gehalten (`STRATA_ARENA_PIN_GIB`);
    bekannter Absturz 0xC0000409 bei kleiner Auslagerungsdatei (0.2.16).
  - **Sonst:** Beide Karten laufen unter Last mit PCIe 4.0 ×8 (geprüft; im Leerlauf zeigt nvidia-smi Gen 1).
    gpu-unlock (Kernel-Modul, Einlesen +8–16 %) gibt es nur für Linux. Bild-Grenze `vision.max_tokens` steht auf 1024;
    ein Nutzer liest kleine Schrift in Screenshots erst mit 4096 (ruashots).
  - **Nachtrainieren:** Für Flash-Next beschreibt ms-swift LoRA auf 8 Karten mit rund 70 GB je Karte – lokal nicht
    machbar. QLoRA für Qwen3.8 27B passt laut Unsloth in 24 GB.
  - **Zweite Installation eingerichtet (24.11.2026, Sascha: „Ja neue Fassung testen“):**
    `C:\LLM\runtimes\Strata-0.2.21` (Tag v0.2.21, `d46f5f26`, neuer Aufbau mit `terminal\setup.py`, eigene
    `terminal\.venv`), Engine 0.1.67 aus dem signierten Feed, Daten in `C:\LLM\runtimes\Strata-0.2.21-data`: GGUF-Teile
    der UD-IQ4_XS v3.1 und Bildteil als Hardlinks (kein Zusatzplatz, SHA-256 vom Setup geprüft), `mtp` als Kopie
    (6,5 GB, vom Setup angenommen), Pack neu gebaut. Einstellung `terminal\strata-unsloth-ud-iq4_xs-v31.json`: Port
    8112, beide Karten, 128K, Bilder, `--resident-budget-gib 45`, `--vram-reserve-mib 700`, Tail Skip aus; noch ohne
    Engram Q8 und ohne eigene Reserve für die Monitorkarte. Nicht in der Zentrale eingetragen; die alte Installation
    (8095) und `%APPDATA%\Strata\settings.json` sind unverändert.
    **Achtung bei jedem Aufruf des neuen Setups:** immer mit `STRATA_SETTINGS_FILE=C:\LLM\runtimes\Strata-0.2.21\settings-test.json`
    und `--data-dir`. Ohne beides sammelt es die Modelldateien älterer Strata-Ordner derselben Platte in seinen
    Datenordner ein und schreibt deren Einstellungen um (`data_folder()` in `setup.py`).
    Der Rechner-Check des Setups: UD-Q4_K_XL „fits“, UD-Q5_K_XL und UD-Q6_K_XL „may run slower“.
    Gemessen am 24.11.2026 abends und danach als zusätzliche Wahl `q4-v31-q8-s21` in die Zentrale aufgenommen; beides
    steht im Abschnitt „Flash-Next: Strata v0.2.21 gegen v0.2.1.3 gemessen“ direkt über „Offen“. Seit 25.11.2026 auch
    mit 256K (`q4-v31-q8-s21-256k`). Offen: neue Wahl zum Standard machen.

- **3D-Figuren mit Skelett (21.11.2026, vorübergehendes Arbeitswissen):** Video „New Best 3D AI Workflow for Game-Ready
  Characters“ (PixelArtistry, `Janlg9BOt1A`), nur Rohtranskript, keine Bilder ausgewertet.
  - Ablauf: Figur mit Qwen 2.1 Edit in Teile zerlegen (vorher zuschneiden), jedes Teil mit Pixal3D/TRELLIS.2 in 3D
    umwandeln, auf Low-Poly bringen, mit UltraTex texturieren, in Blender zusammensetzen. Das Skelett kommt von
    Mixamo, AccuRig oder SkinTokens, Zusatzknochen und Animationen baut Claude in Blender.
  - Bei uns: Zerlegen, Pixal3D, „leicht“ und Blender per MCP gehen schon. Es fehlen TRELLIS.2 (5,25 GB),
    UltraTex, Skelett und Animation.
  - Idee: eine Übungsfigur für Praxis und Reels.
  - Ordner: `C:\Workstation\Arbeitsmaterial\watch\Technik-und-KI\New Best 3D AI Workflow for Game-Ready Characters [Janlg9BOt1A]`.

- **FLYX-Engine für Qwen 27B (01.12.2026, vorübergehendes Arbeitswissen):** Video „FLYX Runs Qwen 3.8 27B at 565
  Tokens/s on One GPU? I Tested It“ (Morgans Code, `7Debj42vRiU`), nur Rohtranskript, keine Bilder ausgewertet.
  - Befund des Autors (RTX Pro 6000): 565 Token/s gelten nur für einen Code-Prompt; acht Code-Prompts im Mittel 288,
    Chat 220, freie Texte 191. Gegen llama.cpp mit demselben Drafter etwa 1,3–1,4-mal beim Schreiben, gut doppelt beim
    Einlesen; ohne Drafter kaum schneller (83 gegen 77). Repo enwove/flyx, sechs Tage alt, im Wesentlichen ein Entwickler.
  - Release v0.2.1 nennt 234 Token/s auf einer RTX 3090 (ein Code-Prompt, DFlash2, Bestfall); Windows nicht geprüft.
  - Bei uns: `qwen27-unsloth` und DaisyRose laufen mit MTP (72–73 Token/s). Möglicher Test: externer Drafter statt MTP in
    llama.cpp b12549; bei Flash-Next/Strata brachte DFlash2 gegen MTP nichts (24.11.2026). FLYX selbst erst nach
    unabhängigen 3090-/Windows-Berichten.
  - Ordner: `C:\Workstation\Arbeitsmaterial\watch\Technik-und-KI\FLYX Runs Qwen 3.8 27B at 565 Tokens - s on One GPU - I Tested It [7Debj42vRiU]`.

- **Inkling 2 Mini (Thinking Machines, 21.11.2026, Sascha: „Ja, später prüfen“):** Das Modell hat 26B, davon 5,4B
  aktiv, ist ein looped MoE und kann Bilder. Auf dem Papier liegt es etwa auf Höhe von Qwen 27B, beim Coden und bei
  Screenshots besser. Eingerichtet ist noch nichts. In ein paar Tagen nachsehen:
  - **maya-ik2** (github.com/alesha-pro/maya-inkling-mini, MIT, eine Abspaltung von Strata über Project Maya): eigene
    Engine für eine RTX 3090. Laut Autor schreibt sie 124–128 Token/s, mit dem DSpark-Drafter 150–210 bei Code, liest
    2.000–2.700 Token/s ein und schafft bis 344K Kontext; sie liest nur Unsloth `UD-Q4_K_XL`. Warten auf:
    Windows-Build (PR #3, offen), kaputte Werkzeugaufrufe (Issue #2, z. B. `{"name":"read_file"args":…}`, für DSH
    ein Ausschlussgrund) und Rückmeldungen anderer Nutzer.
  - **llama.cpp:** Seit b12600 kann es die Schleife, schreibt aber nur ~30 Token/s (Qwen 27B ~60). Unter CUDA kommt ab
    ~7K Token Prompt Unsinn heraus (#32710). Beim Verteilen auf zwei Karten liegt der Schleifen-Speicher teils auf der
    falschen Karte (#32718), Tensor-Split fehlt (#32739). Der Fork realugbun/llama.cpp liest bis viermal so schnell
    ein und schreibt 37 % schneller.
  - **Weitere Befunde (21.11.2026):**
    - Fahd Mirza (Q8, llama.cpp, Hermes-Agent): Die Fehlersuche in einer App brach er nach über einer Stunde
      Denkschleife ab, auch ohne Denken. Ohne Agentenumgebung waren Skizze→HTML und Diagramm lesen gut, und es hat
      nichts erfunden.
    - Laut Modellkarte ist es außerhalb von Englisch schwächer; das ist wichtig für deutsche Texte.
    - Ein Nutzer misst als Q5 auf einer AMD-Karte 20 Token/s, Gemma-4-26B-A4B macht dort 100.
    - Folge: Für DSH-Agentenarbeit und Deutsch bleiben DaisyRose und Qwen 27B vorn. Inkling eher für
      Bild-Einzelaufgaben testen.
  - **Erst einrichten, wenn** maya-ik2 unter Windows läuft und richtige Werkzeugaufrufe liefert oder llama.cpp #32710
    behoben ist. Dann gegen DaisyRose mit demselben DSH-Auftrag testen.
  - **Nachgesehen 26.11.2026** (Anlass: Video Renairisu, 2× Tesla P100 mit Scream-P100, ~80 Token/s Schreiben, ~780
    Einlesen, Pagode über Cline in ~10 min, laut Autor schwächer als Flash-Next): Die Bedingung für maya-ik2 ist erfüllt.
    Windows-Build seit 22.11. in `main` (PR #3, #10). Werkzeugaufrufe repariert (549d734, Issue #2 zu): Das kaputte JSON
    schreibt das Modell selbst, llama.cpp verdeckt es nur per Grammatik; maya liest die Argumente jetzt fehlertolerant,
    danach 13–15 von 15 Aufrufen richtig, der Rest leere `{}`. Windows-Bericht RTX 3090 Ti (#14): ohne Patches gebaut
    (CUDA 13.5, MSVC 19.44), 134–139 Token/s, Einlesen 2.243 Token/s, im Agentenalltag (OpenCode) Median 139; die
    mitgelieferten Kontexte passen nicht ganz auf 24 GB (dort 212.992 mit Drafter). Offen: #13 (Aufmerksamkeit am
    Fensterrand rechnet falsch), #16 (CPU-Spur unter Windows aus); llama.cpp #32710 weiter offen. Nächster Schritt:
    einrichten und gegen DaisyRose testen, wartet auf Saschas Ja.
  - **Noch nichts geladen (26.11.2026):** keine Inkling-Datei in `C:\LLM\models`, Downloads oder den Strata-Datenordnern.
    Zweiter Weg ohne eigenen Build: Die zweite Installation Strata 0.2.21 kennt Inkling 2 Mini selbst
    (`terminal\strata_control\inkling_family.py`, eigene Engine-Komponente `strata-inkling.exe`, noch nicht vorhanden;
    Zwei-Karten-Verteilung `ep_dual_gpu`). Sie liest die Unsloth-GGUF `UD-Q4_K_XL` (17,6 GB, auf einen Commit
    festgelegt, weil Unsloth am 23.11. alles neu hochgeladen hat) oder eigene `.strata`-Fassungen; `SQ-15` (14,3 GB)
    soll laut Strata besser sein als UD-Q4_K_XL und ganz auf eine 20-GiB-Karte passen.
  - **Eingerichtet 26.11.2026** über Strata (SQ-20, Zentrale-Eintrag `inkling-2-mini`, Abschnitt „Inkling 2 Mini über
    Strata, Testinstallation auf 0.2.22“). DSH-Vergleich gegen DaisyRose am 26.11. erledigt (ebenda).

- **ComfyUI 0.44 und Sol-H3-VAE** (Phase B, [SPEC-comfyui-044.md](SPEC-comfyui-044.md)): nur Skizze; vor einem Update
  Pfadprüfung in `gehoert_zu_comfy`, getrennter Testverbraucher, laufzeitunabhängiger Modellpfad, Wechsel-/Rückweg.
  Nach Phase A (INT8-VAE, oben) eher geringer Zusatznutzen.
- **Qwen 27B IQ3_S** (`qwen27-iq3s`, 04.11.2026): war für die 3080 neben Strata gedacht; ohne 3080 landet er auf einer
  3090, wo der Unsloth Q4 (`qwen27-unsloth`) besser ist. Behalten oder entfernen entscheidet Sascha.
- **Qwen3.5-4B-3D-Coder** (01.11.2026): Eintrag `qwen35-3d-coder`, getestet auf der Suprim (Abschnitt direkt oben).
  Offen: Messung auf der RTX 3080, sobald sie wieder an ist; ggf. Startvariante „Denken aus“ prüfen (schneller, weniger
  Schleifen?).

- **Vorgemerkt für 31.10.2026:** Test A (Open-H3-Regenerate-2K) und Test B (Singularity V2), Abschnitt direkt oben.
  Dateien geladen, nichts gerechnet.

- **Zwei RTX 3090 seit 14.10.2026** (Stufe 6): Ein-Karten-Einstellung abgelöst, freie Kartenwahl, Strata gemessen. Offen:
  Möglich (nur auf Auftrag): Monitor an die Intel-Grafik, dann könnte die Reserve der FE kleiner werden
  (Saschas Idee, 14.10.2026); IQ3_S als genauere Strata-Fassung (Download ~80 GB). Möglich (nur auf Auftrag): Transkription und Bilder/Videos auf
  getrennten Karten gleichzeitig – erledigt 16.10.2026 (Stufe 7: gemeinsame GPU-Sperre entfernt).

- Starter (entschieden 23.09.2026): bleibt so. Kein Autostart; jeder Starter startet nur seinen Dienst,
  „Werkstatt starten“ die Zentrale nur mit, wenn eine Transkription sie braucht.
- Erledigt 23.09.2026 (Auftrag Sascha): `PARAMETER num_batch 256` steht jetzt im Modelfile von
  `ornith-q5-128k:latest` und `ornith-1.5:35b`. Grund: **Hermes** nutzt Ornith Q5 als Standardmodell über
  Ollamas `/v1`-Schnittstelle (`%LOCALAPPDATA%\hermes\config.yaml`), die `num_batch` nicht mitgeben kann.
  Umgesetzt mit `ollama create <Name> -f` (`FROM <Name>`, bisherige Parameter + num_batch); Gewichte
  unverändert, nichts kopiert; Vorlage und übrige Parameter vorher/nachher verglichen. Neue IDs:
  Q5 `1e57d0e420a0` (vorher `459961ddb2de`), Q4 `2fe00ff8ce7c` (vorher `9f3b89b25219`).
  Zurück: dasselbe ohne die Zeile `num_batch`. Zentrale und Werkstatt geben die Option weiterhin mit.
- Leerer Ordner `C:\Workstation\Projekte\LLM-Starter` kann entfernt werden.
- Starter liegen unter `C:\Workstation`; Desktop-Verknüpfungen nur auf Wunsch.
- Erledigt 23.09.2026: die neun Testordner `Arbeitsmaterial\watch\Werkstatt-Abnahme … [datei-…]` liegen im
  Papierkorb (Auftrag Sascha); Claude angemeldet; DeepSeek direkt angebunden (Stufe 2b).
- **Lizenz Qwen-Image 2.1 und Turbo-LoRA:** entschieden von Sascha am 24.09.2026, Thema abgeschlossen und nicht erneut
  ansprechen.
  - Die Bilder dürfen privat und gewerblich kostenlos genutzt werden, etwa für YouTube.
  - Eine Lizenz braucht es erst, wenn das System weitergegeben wird, etwa zusammen mit einem PC ausgeliefert.
    Heute ist es der eigene PC.
- **Lizenz MiniMax-H3 (Videos):** Befund 06.10.2026: Die MiniMax H3 Community License (Videomodell, ebenso die H3-LoRAs) nimmt die EU, Großbritannien, Südkorea und die USA vom Lizenzgebiet aus; Nutzung des Modells und seiner Ergebnisse dort ist nach dem Wortlaut nicht erlaubt, MiniMax bietet dafür eine eigene Lizenz an. Gefunden bei der Character-Swap-LoRA (Stufe 3q), Wortlaut
  in deren `LICENSE` („Excluded Territories“, Abschnitt „Applicable Territory“). Bisher war nur die Qwen-Lizenz
  entschieden. Entscheidung Sascha 06.10.2026: festhalten, das Studio rechnet Videos weiter; der Vorversuch läuft.
- Optional später: ein eigenes Upscaler-Modell (Hochskalieren geht seit 3f mit Qwen selbst). Nur auf Auftrag.
  Kandidat aus der GitHub-Recherche vom 16.10.2026: SeedVR2 (Kernknoten schon in ComfyUI 0.37, Modelle fehlen).
  Die Recherche steht in `Projekte\Lokale-Wissensextraktion\auswertungen\2026-10-16-github-recherche-2x3090.md`.
- Idee (16.10.2026, auf Saschas „Ja“ festgehalten): **erzeugte Bilder automatisch vorprüfen** mit einem lokalen
  Entscheidungsmodell. Gemeint ist eines, das keinen Text schreibt, sondern Wahrscheinlichkeiten für vorgegebene Antworten
  liefert, etwa „Hände in Ordnung?“, „Schrift lesbar?“, „Gesicht verzerrt?“. Bei niedriger Sicherheit entscheidet Sascha.
  - Offener Kandidat: `Mapika/decider-2b-vision` (4,1 GB, Apache 2.0, Basis Qwen3.5).
  - Braucht eine eigene Python-Umgebung (PyTorch, transformers ≥ 5); passt nicht in die Werkstatt (nur Standardbibliothek).
    Deshalb nur als externer Aufruf wie `pdf_seiten.py`.
  - Ob das kleine Bildmodell solche Fehler zuverlässig erkennt, ist völlig offen.
  - Anlass: Video „Jev Can Now SEE“ (The AI Automators, 15.10.2026). Details in der Kundenbox-Akte, Abschnitt 27
    (`AI-Knowledge-System\Workspace\Handoffs\2026-09-07 Hardwarediskussion Tesla V100 und lokale Kundenbox.md`).
  - Nur auf Auftrag.
- Erledigt 27.09.2026 (Auftrag Sascha, Stufe 3l): SAM3.1, SDPose, INT8-Modell und -Text-Encoder, BiRefNet und der
  Prompt-Enhancer sind geladen und eingebaut. Die ungenutzten Depth Anything 3 (1,34 GB) und Lucida (0,88 GB) liegen
  seit 27.09.2026 auf Saschas Wunsch im Papierkorb (rückholbar). Die BF16-Fassungen von Bildmodell und Text-Encoder
  bleiben für „Nochmal“ älterer Bilder nötig.
- Erledigt 27.09.2026 (Auftrag Sascha „Lösche was wir nicht mehr brauchen“): 171 Testdateien der Stufen 3a–3l aus
  „Werkstatt-Abnahme“ über die Papierkorb-Funktion des Studios entfernt (542 MB, rückholbar; die Befunde stehen hier
  und in STUDIO.md). Behalten (33 Dateien): Ausgangsbilder für Tests und Beispiele (`Bild_00005_`, `_00007_`,
  `_00008_`, `_00009_`, `_00011_`, `_00017_`, `_00025_`, `_00026_`, `_00027_`, `_00077_`, `Vorlage_Logo-Test.png`), die
  abgenommenen Moodboards (`Bild_00062_`–`_00067_`, `_00071_`–`_00074_`, neues Quadrat `_00090_`–`_00092_`) und die
  Testvideos `Video_00001_`–`_00008_` mit ihrem Startbild `Bild_00001_`. Ebenfalls im Papierkorb: meine
  Probe-Uploads in ComfyUIs Eingangsordner (`versuch_*`, `bank_10_0.png`, `klein_praxis.jpg`, `portrait_hell.jpg`).
- Möglicher nächster Schritt (nur auf Auftrag): „Ausformuliert“ in der Großansicht als Prompt übernehmen; der
  Enhancer für Bearbeitungen (`pe_i2i`, 9,47 GB) ist nicht geladen.
- Erledigt 27.09.2026 (Stufe 3m): meine 16 Probe-Videos der Vorversuche (`Studio\_versuche`, 20 MB) und die beiden
  „Nochmal“-Doppel `Video_00016_`, `_00017_` über die Papierkorb-Funktion des Studios entfernt (rückholbar). Behalten
  als Belege: die Abnahmevideos `Video_00009_`–`_00015_` in „Werkstatt-Abnahme“. `Video_00012_` lässt sich nicht mehr
  „nochmal“ rechnen, seine Quelle war eine Probe.
- Mögliche nächste Schritte zu Stufe 3m (nur auf Auftrag): Übergang nach dem Verbinden automatisch messen und bei
  einem Sprung warnen (bräuchte ffmpeg in der Werkstatt); fremde Videos (andere Bildrate) vorher umwandeln;
  Zwischenbilder für „Video aus Bild“; ein Video-Editor mit Zeitleiste wie im Repo ist nicht geplant.
- Erledigt 05.10.2026 (Auftrag Sascha zu den Bewertungen vom 04.10.2026, nacheinander mit Tests): Stufe 3n (Vorbild
  für die Stelle), 3o (Realism-LoRA), 3p (Szenenfolge; Referenzbilder beim Weiterführen geprüft, kein Gewinn), Vergleich
  Head-Swap-LoRA (nicht übernommen). DualPass nicht beauftragt; H3 als Bildmodell, AnyAngle und Body Swap nicht einbauen.
- Erledigt 05.10.2026 (Auftrag Sascha „aufräumen“): 51 Testdateien der Stufen 3n–3p über die Papierkorb-Funktion des
  Studios entfernt (rückholbar): `Verbessert_00001_`–`_00019_`, `Video_00016_`–`_00023_` in „Werkstatt-Abnahme“ und die
  24 Probevideos in `Studio\_versuche\realism` und `…\weiter` (leere Ordner entfernt). Behalten: `Bild_00093_`
  (Ausgangsbild). Die nicht übernommene LoRA `bfs_head_v1.1_qwen_2.1.safetensors` bleibt in `ComfyUI\models\loras`
  liegen (Entscheidung Sascha 05.10.2026). Die Belege der Stufen 3n–3p stehen in den Tabellen oben; die Dateinamen dort meinen die
  gelöschten Dateien (ComfyUI vergibt die Nummern neu).
- Entschieden 05.10.2026 (Sascha): Videos in der Großansicht starten weiter mit Ton (nicht stumm). Wer im Browser
  testet, schließt die Großansicht nach dem Prüfen, sonst läuft der Ton in Schleife weiter.
- Erledigt 09.10.2026 (Stufe 3r): Videos freistellen mit SAM3 + BiRefNet, ohne LTX. Ebenso erledigt: „Ausformuliert als
  Prompt übernehmen“ und die zu niedrige Zeitschätzung beim Bearbeiten.
- Entschieden 09.10.2026 (Sascha): die FLUX.2-Klein-4B-Dateien (16 GB, Stufe 3r) bleiben in `ComfyUI\models` (etwa
  für einen späteren 9B-Test); die Versuchsdateien der Stufe 3r (`Studio\_versuche\…`, Belege in „Werkstatt-Abnahme“)
  bleiben ebenfalls.
- **Zurückgestellt 05.10.2026 (Sascha): Videos freistellen.** Erst Bedarf klären, dann `SAM3_VideoTrack` testen (kein
  Download), erst danach evtl. LTX 2.5 Alpha Gen (etwa 40 GB). Siehe Abschnitt „Bewertet 05.10.2026: LTX 2.5 Alpha Gen“.
- Erledigt 24.09.2026 (Entscheidung Sascha): Feld „Vermeiden“ entfernt; es wirkte bei CFG 1 nicht (Stufe 3h).
- Zeitschätzung beim Bearbeiten zu niedrig, wenn das Format neu ist oder zwei Vorlagen mitlaufen (10 statt 13–20 s,
  18–20 statt 29–55 s; Stufe 3i). Anpassen nur auf Auftrag.
- Erledigt 24.09.2026 (Auftrag Sascha): Viggle-Turbo-LoRA v0.2.1 geladen, verglichen und als Stufe „Turbo“ eingebaut
  (Stufe 3e, Nachtrag).
- Das Projekt „Werkstatt-Abnahme“ bleibt als Test- und Referenzprojekt (Entscheidung 23.09.2026); seine Testdateien
  bis 3l sind aufgeräumt (siehe oben).
