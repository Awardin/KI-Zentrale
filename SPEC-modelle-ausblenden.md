# SPEC: Modelle ausblenden, bei Bedarf zuschalten (01.12.2026)

Auftrag Sascha (01.12.2026): Nicht genutzte Modelle „visuell streichen und nur bei Bedarf wieder reaktivieren“, weil er
nur das beste nutzbare Modell nimmt (Flash-Next über Strata und Qwen Concept über FLYX). Gewählt: „Ausblenden,
zuschaltbar“ – Einträge bleiben in `zentrale/config.json`, sind aber standardmäßig nicht zu sehen.

## Stand

- `zentrale/config.json` hat schon bei 17 Einträgen `"ausgeblendet": true` (direkt nach `"id"`), u. a. `ninfer`,
  `ornith-*`, `qwen27-*`, `daisyrose-27b`, `apex-*`, `inkling-2-mini`, `edge0-145b`, `qwen-concept-27b` (llama.cpp),
  `qwen35-*`. Sichtbar bleiben `flash-next-strata`, `flyx-concept-27b`, `lightonocr`, `bild-video`, `dsh`, `fibo2`.
- Viele der ausgeblendeten Modelle werden gerade nach `D:\LLM-lokal\Testmodelle` verschoben; ihre Modelldatei fehlt
  dann auf C. Das ist gewollt.

## Umsetzung

### Zentrale (`zentrale/web/app.js`, `zentrale/web/style.css`, ggf. `index.html`)

1. `zeilenAnlegen()`: Einträge mit `ausgeblendet: true` kommen nicht in ihre Gruppe, sondern in einen eigenen Abschnitt
   ganz unten: ein `<details class="gruppe weitere">` mit `<summary>` „Weitere Modelle (ausgeblendet, N)“, standardmäßig
   **zu**. Darin dieselben Zeilen wie sonst (gleiche Funktion, gleiche Knöpfe), nach ihrer Gruppe sortiert in
   Konfigurationsreihenfolge. Unter der Überschrift ein Satz: „Diese Modelle nutzt du gerade nicht. Liegt ein Modell auf
   Laufwerk D, erst zurückkopieren, dann starten.“
2. Ein ausgeblendeter Eintrag, dessen Zustand nicht `aus` ist (läuft, startet, teilweise, bereit), wird **zusätzlich
   sichtbar** gemacht: die Zeile wandert in ihre normale Gruppe (oder der Abschnitt öffnet sich und die Zeile ist
   hervorgehoben – die einfachere robuste Lösung wählen und begründen). Nichts Laufendes darf unsichtbar sein.
   Entscheidung aus dem echten Zustand (`STAND`), nicht aus Klicks.
3. Der Auf-/Zu-Zustand des Abschnitts darf in `localStorage` gemerkt werden; sonst keine Zeitgeber, keine
   periodischen Neuladungen außer den vorhandenen.
4. Server (`zentrale/server.py`, `planung.py`, `aktionen.py`): unverändert. Ausgeblendete Einträge bleiben startbar,
   planbar, erkennbar und beendbar wie bisher. Nur falls eine Gruppe dadurch leer wäre, die leere Überschrift nicht
   zeigen.

### Werkstatt (`werkstatt/auswertung.py`, ggf. `werkstatt/server.py`)

5. `LokalAnbieter.katalog()` (Auswahl der lokalen Modelle für Zusammenfassungen): ausgeblendete Einträge nur
   aufnehmen, wenn sie gerade geladen sind (`_geladen`). `_eintraege()` selbst liefert weiter alle (bestehende Aufträge
   und `verfuegbar` bleiben unverändert).
6. In `_eintraege()` die feste Liste der erlaubten `llamacpp`-Einträge um `flyx-concept-27b` erweitern (FLYX meldet
   unter `/v1/models` die `modell_id` des Eintrags, `qwen-concept-27b-flyx`).
7. Messlauf-Liste in `werkstatt/server.py` (`lokale_modelle`) folgt automatisch über `katalog()`; nichts weiter ändern.
   Reiter Prompts (`prompts.py`, Zielprofile) **nicht** anfassen.

## Tests

- `zentrale/tests`: Die Oberfläche hat keine JS-Tests; einen Python-Test ergänzen, der prüft: jede `ausgeblendet`-Angabe
  in `config.json` ist bool; `flash-next-strata` und `flyx-concept-27b` sind nicht ausgeblendet.
- `werkstatt/tests`: `katalog()` mit Attrappen – ausgeblendet + nicht geladen → fehlt; ausgeblendet + geladen → drin;
  nicht ausgeblendet → drin wie bisher; `flyx-concept-27b` erscheint im Katalog.
- Bestehende Tests bleiben grün.

## Grenzen

- Nur die genannten Dateien plus Tests. Nicht `zentrale/config.json` (schon erledigt), nicht `werkstatt/studio.py`,
  `werkstatt/web/*`, `gemeinsam/`, `atelier/`, `fibo/`.
- Keine neuen Pakete, keine Netzzugriffe, keine echten Prozesse starten/beenden, keine Dateien unter `C:\LLM` oder `D:\`.
- Oberflächentexte deutsch, aus Sicht des Nutzers. Nicht committen.

## Nachweis

`python -m unittest discover -s zentrale\tests` und `python -m unittest discover -s werkstatt\tests` grün (Werkstatt-Suite
nur falls im Sandkasten möglich; sonst prüft Claude außerhalb).
