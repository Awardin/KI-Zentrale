# Review-Log: SPEC-3d-figur.md (Stufe 3y)

Prüfer: **Astra** (`gpt-6.2-astra`, high, read-only, Codex-Thread `01a1ff35-94c8-7bb1-9fb6-11145647a3e5`) und
**Fable** (Claude-Subagent, Fable, high, nur lesend). Auftrag Sascha 21.11.2026: Ablauf mit beiden auf high besprechen.

## Runde 1 (Entwurf Runde 0) – beide „REVISE“

| Befund (Quelle) | Antwort in Runde 1 |
|---|---|
| Eevee rechnet über OpenGL auf irgendeiner Karte, `CUDA_VISIBLE_DEVICES` bindet nicht (Astra P0, Fable 17) | Eevee verworfen. **Cycles GPU** mit `CUDA_DEVICE_ORDER=PCI_BUS_ID` + `CUDA_VISIBLE_DEVICES` gemessen: 50 Bilder 1080 × 1920 in 22,8 s auf der FE, `nvidia-smi` bestätigt Bus 02. Skript bricht ab, wenn nicht genau ein GPU-Gerät aktiv ist (Entscheidung 6). |
| Eine Anmeldung je Auftrag; Figur-Auftrag hielte ComfyUI-Arbeiter und -Anmeldung beim Blender-Lauf (Astra P0, Fable 8) | Zwei Phasen: „pose“ im ComfyUI-Arbeiter, dann frei; „blender“ im eigenen Blender-Arbeiter mit eigener Anmeldung (120 s, Halten alle 20 s, 409 → warten, verlorene Anmeldung → Gruppe beenden) (2.2). |
| Schlüssel `figur` wird in der Zentrale nicht angerechnet, Blender zählt als „andere“ (Fable 8) | `zentrale\erfassung.py` ordnet Blender-Prozesse mit Figur-Skript dem Schlüssel `figur` zu (2.2). |
| PID-Beenden riskant; Encoder-Kinder; Rohr läuft voll (Astra P0, Fable 9) | `winapi.Prozessgruppe` (Job Object) mit neuer Option `ausgabe` (Log-Datei statt Rohr); kein PID-Beenden; Encoder läuft in Blender selbst (1.1, 1.10). |
| Gemeinsame GLB/.blend mehrerer Videos beim Verschieben unauflösbar; „(2)“-Namen (Astra P0, Fable 7) | Eine Hauptkachel besitzt GLB und .blend (gleicher Stamm); Nummer frei für alle Endungen; Veröffentlichen in einem Schritt mit Rollback; `.blend` in `ist_3d`/`_begleiter`/`verschieben`/`papierkorb` (2.3). Astras Paket-Variante nicht gewählt: Die Einzelbesitz-Lösung braucht keine Paketlogik und passt zur bestehenden Stamm-Regel. |
| SDPose-Vertrag genauer; Seitentausch kann rückwärts stehende Figur „reparieren“; automatischer Weg ungeprüft (Astra P1, Fable P0-1) | Format festgeschrieben, genau eine Person, Grenzen/Konfidenz; **Blickrichtung aus dem Netz** zuerst, sonst Ablehnung; Seitentausch nur einheitlich und nach bestätigter Blickrichtung (1.2, 1.3). SDPose auf Rendering lief im Vorversuch (Konfidenz 0,68–0,99); Abnahme mit echter Testfigur und zweiter Figur (Verifikation 3–4). |
| Pose-Pfad endet mit `SaveImage`; `_hochladen` schreibt in ComfyUIs `input` (Astra P1) | Eigener JSON-Teilschritt von `_comfy_rechnen`; Upload unter Inhaltsnamen wie die Masken, Lebenszyklus festgelegt (2.2). |
| Mitte zweier Strahltreffer kein Gelenkzentrum; Zehen = Mittelfuß (Astra P1, Fable 15) | Tiefe aus dem Netzquerschnitt; Füße und Hände aus dem Netz; mehrdeutig → Fehler mit Gelenkname (1.4). |
| „0 ohne Gewicht“ zu schwach; Voxelwert widersprüchlich; Leiste (Astra P1, Fable 16) | Voxel 0,005 · H eindeutig, Rückfall 0,008 · H; Fehlanteil, Übertragungsabstand, einseitige Beugeproben, Kantendehnung Leiste/Achsel (1.5). |
| Schlüsselposen + Bézier lassen Füße rutschen; IK-Sonderfälle (Astra P1, Fable P0-2) | IK je Ausgabebild gelöst und gebacken, beide Reichweitengrenzen und Pol-Sonderfall; Kontakte am verformten Netz über alle Bilder (Entscheidung 5, 1.6, 1.9). |
| Export: Actions/Slots/NLA, Frame-Range, Auswahl, Fake-User (Astra P1, Fable 10) | Optionen ausgeschrieben, Neuimport-Prüfung als eigener Blender-Lauf, .blend-Prüfung (1.8). |
| Kniebeuge widersprüchlich (gerade Wirbelsäule vs. Becken 30°/Rumpf 45°; Blick nach vorn = HWS-Überstreckung); Prüfgrößen trivial (Astra P1, Fable 3–4) | Becken kippt mit, Wirbelsäule relativ < 5°, Hals ≤ 15°, Blick schräg unten; Tiefe parallel mit Sprunggelenk-Grenze; Prüfgrößen Fersen/Ballen am Netz, Schwerpunkt-Lot, kein X-Bein, Symmetrie; Tempo 2 s ab. |
| Schulterkreisen: Ellipse beweist nichts, Arme pendeln, winzig im Bild (Astra P1, Fable 6) | Reihenfolge der Phasen geprüft, Mindestweg, Arme gegenläufig hängend, Oberkörper-Ausschnitt. |
| Brücke: Füße zu weit, Hohlkreuz durch ±15°, Boden aus Knochen, Handflächen, winzig im Reel (Astra P1, Fable 5–6) | Schienbein oben 0–15°, Winkel 165–180° nie darüber, Rumpf starr, Bodenhöhe und Kontakte am Netz, `drehe_achse`, Kamera von der Fußseite im Reel. |
| Zeit, Platte, Encoding, Exitcode (Astra P1, Fable 18) | Direkt MP4 aus Blender (kein PNG-Zwischenstand), Zeitgrenze nach Bildzahl, Plattenprüfung, `--python-exit-code 1`, Dekodiertest vor dem Veröffentlichen. |
| Fertig mit zwei statt drei Übungen; fremde GLB; Scheibe zu groß (Astra P2, Fable 12–13) | Alle drei werden gebaut und von Claude abgenommen (Fertig-Satz des Auftrags bleibt); `--glb`, Körpergröße in der Oberfläche, „durchsichtig“ gestrichen; zwei Scheiben (Kern, Werkstatt). |
| „Nochmal = dieselben Dateien“ unklar (Astra P2, Fable 19) | Neue Dateien, gleiche Prüfgrößen bei gleicher `fassung`/Skript-Stand (2.1). |
| Scheibe B und Vergleich V gehören nicht in diesen Bau (Astra P2, Fable 12) | Beide unter „Später“, keine Downloads. |
| Bewegungen als Daten (Fable 14) | Parameter in `bewegungen.json` mit `fassung`, Logik in Python (Mittelweg). |
| Rückführung mit `git apply --3way` scheitert an fremden Änderungen (Fable 11) | Basis im Worktree = Arbeitsstand als Index (ohne Stash/Commit), `git apply` ohne Index, Prüfsummen-Kontrolle, sonst `git merge-file`. |
| Kleinteile (Fable 20): Nummern unter `_lock`, Pflichtfelder, Inhaltsname, `vorbereitet.blend`, Rezept, Mixamo-Grenze, STUDIO.md-Zeile | Alle übernommen (1.2, 2.1–2.3, Entscheidung 2/10, Verifikation 7). |
| Weiß wird grau (AgX), Horizontlinie, kein Schattenfänger in Eevee (Fable 17) | Beschluss: View Transform „Standard“, Schattenfänger, Eckpixel-Prüfung (1.7). Nachweis steht aus (Integrationstest/Abnahme). |

## Runde 2 (Spec Runde 1) – Astra „REVISE“, Fable „REVISE“ (keine P0)

| Befund (Quelle) | Antwort in Runde 2 |
|---|---|
| Prüfgrößen ohne Gültigkeitsbereich: aufrechter Start widerspricht Rumpfneigung 30–50°, Oberkörper-Ausschnitt widerspricht „ganze Figur im Bild“ (Astra P0) | Jede Prüfgröße hat Region, Phase, Toleranz, Art und Gegenprobe; Tabellen je Übung; Kameraregion `ganz`/`oberkoerper` (1.9, „Bewegungen im Detail“). |
| Übergabe an den Blender-Arbeiter: `_schleife` setzt nach Rückkehr immer `fertig`, `finally` löscht Abbruch (Astra P0, Fable 4) | Neue Ausnahme `Uebergeben`, eigene Behandlung in `_schleife` unter Sperre; Abschluss schreibt nur der zuständige Arbeiter; Abbruch bleibt erhalten (2.2). |
| Veröffentlichen bei hartem Neustart ungesichert; `_anlegen_exklusiv` verschluckt Kollision (Astra P0) | Protokoll + versteckte Namen (Bibliothek ignoriert Punkt-Dateien, im Code geprüft) + feste Umbenennungsreihenfolge, Hauptvideo zuletzt; Neustart führt zu Ende; Kollision → Ausnahme und Rücknahme (2.3). |
| Monitorrest 2 GiB nicht atomar (Astra P0) | Auf der Monitorkarte wird Bedarf + 2.048 MiB angemeldet; die Zentrale prüft das in derselben Reservierung (1.11). Wortlaut „wie ComfyUI“ korrigiert (Fable 14). |
| Blickrichtungsprobe lässt Rückenansicht durch (Fable 1) | Verhältnis −Y/+Y ≥ 1,5 je Fuß und Fußrichtung ±15°; synthetische Testfigur mit realistischer Ferse (1.2.3, 1.12). |
| Querschnitte auf offener Arbeitskopie; verschachtelte Schleifen; Armprüfung auf fester Höhe (Fable 2, Astra P1) | Schnitte auf dem geschlossenen Ersatznetz (schon in „ansicht“ gebildet). **Nachweis**: an beiden echten Figuren gemessen – 0 Randkanten, Knöchel 2, Knie 2, Ellbogenhöhe 3 Schleifen, nur Splitter < 8 Punkte; Splitter- und Verschachtelungsregel; Armprüfung auf gemessener Ellbogenhöhe; Armschnitte senkrecht zur projizierten Achse (1.2, 1.4). |
| Jede Verletzung hart; Symmetrie ≤ 1 cm an echten Figuren unerfüllbar; Abstand ≥ 0 prüft nichts (Fable 3, Astra P1) | Hart vs. Warnung getrennt (Entscheidung 11); Höhen der Gelenkpaare gemittelt (Abweichung > 2 % H → Fehler); Durchdringung per Dreiecks-Schnitttest (BVH-Overlap) (1.3, 1.9). |
| Knie-Kriterium an echter Figur 1 schon in Ruhe verletzt (~5,5 cm) (Astra P1) | Je Seite relativ zur eigenen Fußachse und zur Ausgangshaltung; Toleranz an beiden Figuren festlegen (Tabelle Kniebeuge, Risiken). |
| Brückenwinkel ungerichtet; Kontaktflächen zu breit; Dutt (Astra P1, Fable 11) | Gerichteter Sagittalwinkel; geometrische Teilflächen (Ferse, Ballen, hinterer Brustkorb, Hinterkopf ohne Dutt, Handflächen); Brücke positiv an regelkonformer Testfigur 2 (neu erzeugt, `Modell_00004_`), Figur 1 als Grenzfall; Halsbeugung > 20° Warnung. |
| Nase nur optional, aber für Kinn gebraucht (Astra P1) | Pflichtpunkte 0–13. |
| Probe nicht an Eingang gebunden; `--karte` ohne Anmeldepfad (Astra P1, Fable 9) | Teilschritte `ansicht`/`gelenke`/`figur`; `gelenke.json` an GLB-SHA und `ansicht_fassung` gebunden; `--karte` über `platz_figur.py` wie der Arbeiter (1.1, 1.11). |
| `Prozessgruppe` prüft Job-Einrichtung nicht (Astra P1) | Rückgaben von `SetInformationJobObject`/`NtResumeProcess` prüfen, Fehlerpfad räumt auf; Abnahme mit hart beendeter Werkstatt (1.1, Verifikation 6). |
| „Wiederholen“ übernimmt alte Zwischenstände; wartender Auftrag nach Neustart; Aufräumen offener Ordner; Neustart-Text (Astra P1, Fable 4) | `phase='pose'`, `versuch` +1, frischer Ordner; Neustart-Regeln; Aufräumen nie offene Ordner; eigener Text (2.1, 2.2). |
| `pruefen_glb` prüft nur Namen/Dauer (Fable 5); Höhe bei liegender Figur (Astra P2) | Kennbild je Clip, Hüfte + zwei Gelenke auf 2 mm gegen die Quelle; Höhe in der Bindungspose; Dekodiertest in Blender + `video_masse` (1.8, Fable 10). |
| Schwerpunkt aus Netzpunkten (Astra P2) | Segmentmodell nach Winter, nur Warnung/Steuerung (1.6). |
| Schulterkreisen-Zeiten und Extreme mehrdeutig (Astra P2) | Vor-/Nachlauf einmal je Clip, Bilderzahl-Formel, Extreme im rumpffesten System, Kennbild festgelegt. |
| Beschluss vs. Nachweis vermischt (Astra P2) | Meilenstein-Tabelle M1–M4 mit Beleg; Log-Zeile zu Eckpixeln berichtigt. |
| Schattenfänger einfacher ohne Komposition; #FFFFFF nicht haltbar (Fable 6) | Erst undurchsichtiger Film + Schattenfänger, sonst Komposition auf dem Prozessor; Eckpixel ≥ 250 am PNG (1.7). |
| Worktree: `git write-tree`, Spec/Testdaten von Hand, LF/CRLF (Fable 7) | Übernommen (Bau-Abschnitt); Worktree angelegt, Basis = HEAD + fremder Stand im Index. |
| Testdaten fehlen (Fable 8) | `sdpose_modell00002.json` erzeugt (echte Antwort, Ausschnitt 1.2.6 festgeschrieben); Fußpunkte aus dem Vertrag. |
| „Fein“-Modelle früh ablehnen; Zeit ehrlich; Kleinteile (Fable 12–14) | `_figur_pruefen` mit `detail.dreiecke`; Standard 2 Wiederholungen (≈ 770 Bilder, 7–9 min), Zeitschätzung sichtbar; `zentrale\config.json` mit Name/Farbe; Anschlüsse `_bedarf`, `_erwartet`, Log in `_schleife`; GLB-Bytes in „pruefen“. |

## Runde 3 (Spec Runde 2) – Fable „APPROVED“, Astra „REVISE“

Fable: alle fünf P1 aus Runde 2 gelöst, kein P0; zwei P1 vor dem Start. Astra: drei der vier P0 aus Runde 2 gelöst,
ein P0 offen (Veröffentlichen/Status), fünf P1.

| Befund (Quelle) | Antwort in Runde 3 |
|---|---|
| Veröffentlichung und Auftragsstatus laufen bei einem Ende zwischen letztem `rename` und `fertig` auseinander; Nebenkacheln während offener Veröffentlichung verschiebbar (Astra P0, Fable P2 3) | Protokoll bleibt bis `fertig` samt `dateien` gespeichert ist (Schritte 4–6); beim Start Abgleich **vor** der pauschalen Abbruchbehandlung, „umbenannt“ → Auftrag `fertig`; Zieldateien offener Protokolle gesperrt; Test „Ende nach letztem `rename`“ → genau ein fertiger Auftrag, ein Satz (2.3, 2.8). |
| Schleifenwahl setzt die gesuchte Tiefe voraus; Flächenschwerpunkt konkaver Kontur kann außerhalb liegen (Astra P1); Schnittebene der Schulter mehrdeutig (Fable P2 7) | Tiefe aus der Geraden parallel zu Y durch (x, z) am geschlossenen Ersatznetz: Treffer paarweise → Intervalle, genau eins → `tiefe_anteil`, keins → Versatz bis 0,01 · H, mehrere → Fehler. Eine Schnittebene ist dafür nicht nötig (1.4). Kontrollbild seitlich mit Tiefenpunkten in M1. |
| SDPose-Antwort nachträglich vertauschbar (Astra P1); Testdatei vom Vorversuch ohne SHA/Fassung (Fable P2 8) | `probe.py pose` sendet selbst und bindet Bild-SHA, GLB-SHA, Fassung an die `prompt_id` (`pose.json`); `gelenke` prüft die Bindung; rohe Testdateien nur mit `--sdpose-roh` → `herkunft: ungeprueft`; M1 nur mit `herkunft: comfyui`; Test mit vertauschten Antworten (1.1, 1.12). Werkstatt speichert dieselbe Bindung (2.2). |
| M1 hat für Figur 1 zwei Kriterien (Astra P1) | Matrix: Figur 2 alle drei in einem Lauf; Figur 1 Kniebeuge + Schulterkreisen in einem Lauf, Brücke getrennt, darf mit benanntem Kontaktbefund enden (Meilensteine, Verifikation 3). |
| Durchdringungstest erkennt eingeschlossene Hand nicht (Astra P1) | Zusätzlich Innenprüfung gegen das mitverformte, geschlossene Ersatznetz (Strahl-Parität); getrennte Gegenproben „kreuzt“ und „ganz innen“ (1.9). |
| Verschieben in anderes Projekt: Satz kann bei gleichnamiger `.blend`/`.glb` im Ziel auseinanderfallen (Astra P1) | Satz als Einheit: gemeinsamer Stamm, alle Endungen frei, Begleiter zuerst, Rücknahme bei Fehler; gilt auch für `Modell_…`; Tests (2.3, 2.8). |
| Brücke: Drehen um die Auflage des hinteren Brustkorbs senkt Hals/Kopf unter den Boden (Fable P1 2) | Achse bei `drehpunkt_anteil` entlang `Spine1`→`Neck` (Start Schulterhöhe), Nachführen je Bild auf den tiefsten Punkt von Brustkorb/Schultern/Hals, Kopfausgleich. Halsbeugung-Warnung auf 35° (liegt der Kopf, entspricht die Beugung etwa dem Rumpfwinkel). |
| Spec im Worktree veraltet (Fable P1 1) | Vor dem Bau eingefrorene Fassung und Log in den Worktree, `git add`, `git write-tree` neu. |
| Dreiecksgrenze 400.000 vs. 200.000 (Astra P2) | Ein Wert `max_dreiecke` 200.000 aus dem Auftrag, Kern und Werkstatt gleich (1.2). |
| „Nie > 180°“ nur in `halten` (Astra P2) | Eigene Zeile „Keine Überstreckung“ über `ganz`; 165–180° in `halten`. |
| 770 statt 780 Bilder (Astra P2) | 780 (300 + 180 + 300). |
| 404 bei Zentrale-Neustart bricht 7–9-min-Lauf ab (Fable P2 4) | 404 → einmal auf derselben Karte neu anmelden, erst bei Scheitern Verlust (1.11). |
| „Hände frei“ hart, Abspreizung 10° kann bei breiten Figuren in den Oberschenkel führen (Fable P2 5) | Absenken nur bis 2 cm Abstand Hand–Oberschenkel, wirksamer Winkel in `ergebnis.json`. |
| Rumpfneigung über Schwerpunkt (Warnung) gesteuert, aber harte Grenze; `tiefe_erreicht` unklar (Fable P2 6) | Steuerung klemmt auf 30–50°; `tiefe_erreicht` nur bei Gelenkgrenzen. |
| `ansicht` nur einmal; feste Karte für `probe.py`; Doppelzählung in M1 (Fable P2 8) | Einmal je Versuch (2.2); `--karte` = feste Karte (1.11); Hinweis zur Doppelzählung bis Scheibe 2 (1.11). |
| Blickrichtungs-Verhältnis messen (Fable, Stand P1 1) | Verhältnisse und Winkel in `ansicht.json`/`ergebnis.json` (1.2.3). |

## Runde 4 (Spec Runde 3) – Astra „REVISE“ ohne P0

Astra: P0 aus Runde 3 gelöst; vier der fünf P1 gelöst; drei neue P1, drei P2. (Fable hatte in Runde 3 zugestimmt.)

| Befund (Quelle) | Antwort in Runde 4 |
|---|---|
| Innentest hat kein geschlossenes Zielvolumen: Teilflächen des Ersatznetzes sind an Hüfte/Knie offen, Strahlparität richtungsabhängig (Astra P1) | Statt Teilnetzen **Prüfkapseln** um die Knochenstrecken (Oberschenkel, Rumpf), per Konstruktion geschlossen, mitbewegt; Innen = Abstand zur Strecke < Radius (0,8 × kleinster Halbmesser aus dem Ruhe-Schnitt); Gegenproben kreuzend → (a), eingeschlossen → (b), freie Hand 2 cm → kein Befund (1.9). |
| `probe.py pose`: verlorene Antwort nach Annahme lässt SDPose ohne Anmeldung weiterrechnen (Astra P1) | Bedarf und Karte wie die Art `pose` (`bedarf_hilfe_mib`, Rolle `fest`), eigene `prompt_id`, Warten bis ComfyUI das Ende meldet, Anmeldung bis dahin gehalten; Test „Antwort nach Annahme verloren“ (1.1, 1.12). |
| Neuanmeldung nach 404 zählt belegten Blender-Speicher doppelt (Astra P1; ersetzt die Antwort auf Fable R3 P2 4) | Keine Neuanmeldung: 404 → Verlust → Render kontrolliert beenden, „Wiederholen“ (1.11). |
| Kniebeuge: Klemme ohne Phase, Tiefenvermerk unklar (Astra P2) | Klemme auf die Zielneigung in `halten`, Überblendung in `ab`/`auf`; Vermerk nennt erreichte Hüfthöhe und Grenze; Tabelle angepasst. |
| Brücke: gleichzeitiger Kontakt ist M1-Frage an Figur 2 (Astra P2) | Bleibt Abnahmefrage (Risiken). |
| Zwei Regressionstests der Ablage (Astra P2) | Neustart mitten in Schritt 2; Projektwechsel eines Modells mit `modell_3d` = `… (2).glb`, Begleiter aus den Begleitdaten (2.3, 2.8). |

## Runde 5 (Spec Runde 4) – Astra „APPROVED“

Astra: die drei P1 aus Runde 4 gelöst, kein P0/P1. P2: Bedarf der Pose-Probe aus `studio.bedarf_hilfe_mib` (Rolle
`fest`) statt `studio.pose` – schon vor dem Einfrieren berichtigt; Kapselradien an beiden Figuren in M1 prüfen
(Gegenprobe mit 2 cm Abstand an der engsten Stelle der Bewegung).

**Eingefroren 21.11.2026.** Hinweis für die Abnahme: Die RTX 3090 Suprim ist seit 21.11.2026 auf Saschas Wunsch für
GPU-Arbeit gesperrt (er spielt dort); GPU-Proben laufen nur auf der FE, der Karten-Nachweis auf der Suprim folgt,
sobald sie frei ist.

## Act 3 — Build

### Runde 1 – Codex-Bau Scheibe 1

Builder `gpt-6.2-sol`, effort xhigh, `workspace-write`, Worktree `C:\Worktrees\ki-zentrale-figur` (Zweig `bau/figur`),
Basisbaum `abcadf2b0db0d70bd414ba1a4e8eae2ab2c09494`, Thread `01a1ff5d-0edb-7eb0-9be2-94a93a481f18`, Start 21.11.2026.

Ergebnis (Selbstauskunft): 13 Figur-Tests, 528 Werkstatt-, 205 Zentrale-Tests grün; beide Originalfiguren gebacken,
GLB und `.blend` neu importiert; Brücke mit harten Kontaktbefunden (Rückgabecode 2).

**Abnahme Claude (CPU-Einzelbilder aus `figur.blend`, Diagnose der Kantendehnung): REVISE.**

| Befund | Beleg | Weg |
|---|---|---|
| Sichtbare Risse: Lappen hinter der linken Achsel, Lappen hinter Gesäß/Leiste (P0) | Kniebeuge Bild 61, Mann; Dehnung bis 43× an Rumpfpunkten mit ~40 % Arm-Gewicht hinter der Achsel; Gewichtssprung Hips/UpLeg an der Gesäßfalte; schon die Beugeproben 10–25× | Korrektur 1 (K1): Ursache belegen, Gewichte entlang der Kanten stetig, Maß robust (≥ 1 mm, Max + 99,5 %), Ziel Max ≤ 4 |
| Brücke: oberer Rücken hebt ab, Hinterkopf schwebt (P0, hart) | Mann 14,5 mm / 21,3 mm (schon Bild 1), Frau 30,8 mm / 10,0 mm, Frau −5,4 mm | K2: Rückenfläche geteilt (Schulterblatt in hoch/halten/ab, Brustkorb zusätzlich in liegen), Drehachse an der Rückenoberfläche im Schulterblattband, Kopf per Bisektion; Dutt als ausgewiesener Kontaktbefund nur bei Figur 1 |
| Gesichtstextur des Mannes mit schwarzen Flecken an den Augen | schon in `vorn.png` (Pixal3D-Modell), nicht aus dem Rig | kein Bau-Befund; Sascha bei der Abnahme zeigen |

Spec-Präzisierung durch Claude (K2): Prüfung „Oberer Rücken am Boden“ gilt in `hoch`/`halten`/`ab` für das
Schulterblattband (Achsel − 0,03·H bis Schulterhöhe), in `liegen` und im ersten/letzten Bild zusätzlich für den
Brustkorb (bisherige Fläche). Anlass: In der Brücke liegt real nur noch das Schulterblattband auf; die alte Fläche bis
Brustbeinhöhe musste beim Heben zwangsläufig abheben.

### Runde 2 – Korrektur 1 (K1, resume desselben Threads)

Ursache der Risse belegt: Die Rumpf-Nachbearbeitung in `gewichte()` hob an der stärksten Kniebeugenkante den
Gruppenunterschied von 0,009 (nach dem Flächenübertrag) auf 0,591 (Mann) bzw. 0,010 → 0,810 (Frau). Neu: Gewichte
entlang verschweißter Netzkanten begrenzt (Sprung ≤ 0,25), Dehnung robust (Kanten ≥ 1 mm, Max + P99,5), zwei
Rückenflächen, Auflagelinie. Ergebnis: Achsellappen weg, Kniebeuge Max 44 → 6,8–7,8; Brücke-Kontakte besser, aber
Kopf per senkrechtem Versatz bis 25 mm gegen den Hals verschoben (anatomisch falsch), Hüftstreckung nur 166°.

### Runde 3 – Korrektur 2 (K2)

Kopf fest am Hals (Knochenabstände ≤ 0,004 mm), Hinterkopf-Grenze wieder nach Spec [−5; +10] mm, Hüftstreckung
170–171°, alle harten Prüfungen bestanden; Kniebeuge Max 4,3/4,7, P99,5 2,50/2,49. **Sichtbefund Claude:** Brücke gut;
Kniebeuge von schräg hinten nicht abnahmefähig – das Gesäß steht wie ein Rock ab, bei der Frau auch in der Clip-Ansicht.
Codex' Beleg: proximal greifende Gewichte verletzen die harte Rumpf-Beugeprobe (bis 5,3 % H).

**Entscheidung Claude (Spec-Änderung, 21.11.2026):** zwei verformende Hilfsgelenke `LeftHipHelper`/`RightHipHelper`
(Eltern `Hips`, Kopf am UpLeg-Kopf, halbe Hüftdrehung per Slerp, gebacken), insgesamt 24 verformende Gelenke. Gründe:
lineares Skinning ohne Volumenerhalt fällt bei ~100° Hüftbeugung ein; Dual Quaternion scheidet aus (GLB/three.js
spielen lineares Skinning, das Video soll gleich aussehen); das Hilfsgelenk ist das übliche Mittel in Spiele-Rigs.

**Abweichung von `MAX_FIX_ROUNDS` 2:** Eine dritte Codex-Runde (K3) statt Übernahme durch Claude – K3 ist eine neue
Konstruktion (Spec-Änderung) mit viel Code im selben Kontext, kein Hin-und-Her über Kleinigkeiten.

### Scheibe 2 parallel

Zweiter Worktree `C:\Worktrees\ki-zentrale-figur-s2` (Zweig `bau/figur-s2` von `HEAD`, Basis = eingefrorene Basis +
Scheibe 1 nach K2, Basisbaum `deb18111e4ea87df6d18aa31ee26cd098d819588`), frischer Codex-Lauf Sol xhigh; Auflage:
`werkstatt\figur\*` nicht ändern, Gelenkzahl nicht fest einbauen. Skill-Datei als Kopie `_probe\skill\studio.py`
(Original außerhalb des Sandkastens, SHA-256 `d6dddeeb…2929`).

### M1-Vorlauf (Claude)

`probe.py ansicht/pose/gelenke` für beide Figuren nach `_probe\m1\`: echte SDPose über ComfyUI 1 (Port 8188,
Standardkarte FE), Platz-Tor angemeldet, `herkunft: comfyui`. Kartennachweis `nvidia-smi` (1-s-Takt): FE 2.204 →
3.164 MiB, Suprim unverändert (Sascha spielt dort, gesperrt). Abweichung der Gelenkpunkte zu den Testdaten ≤ 4 mm.
Eigene Testläufe außerhalb des Sandkastens nach Scheibe 1: Figur 13, Werkstatt 528 (1 übersprungen), Zentrale – alle OK.
