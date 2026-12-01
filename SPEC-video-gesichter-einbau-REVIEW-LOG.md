# Review-Log: Einbau „Gesicht verbessern“ (SPEC-video-gesichter-einbau.md)

Begonnen 26.11.2026, Claude. Reviewer gpt-6.2-astra, Stufe xhigh, nur lesend. MAX_ROUNDS=3 (Runde 3 nur bei offenen P0/P1).
Auftrag Sascha: „bau einfach einen schalter ein.“ Grundlage: Probe L2 (PLAN.md, 26.11.2026).

## Runde 1 — Codex (Astra xhigh, Thread 01a218b3-3ed1-7423-ad7a-7c367b07b08c)

**Der Plan braucht vor dem Einbau Änderungen.** Nach einem Werkstatt-Neustart kann ein Wiederholungsversuch denselben Ordner benutzen, in den ComfyUI noch schreibt. Außerdem kann die Automatik das Porträt der Hauptperson auf das Gesicht einer Nebenperson setzen. Beide Fälle sind mit den vorgesehenen Erfolgstests vereinbar. Die Prüfung erfolgte lesend an Plan, Studio-Code, Probe, Konfiguration und den Begleitdaten der Abnahmeclips.

## P0 – Datenverlust und Neustart

| Befund | Korrektur |
|---|---|
| **Alter und neuer Versuch teilen sich einen Ordner.** Beim Start markiert die Werkstatt laufende Aufträge als `abgebrochen`. „Wiederholen“ verwendet dieselbe Auftrags-ID. Der externe ComfyUI-Prozess kann noch rechnen. Zudem steht die `prompt_id` erst nach der Übergabe im Auftrag. Damit kann ein Versuch die Bilder des anderen einlesen oder löschen. [Neustart](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2216) · [Wiederholen](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3789) · [Prompt-Übergabe](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4472) | Je Versuch eine eigene ID und einen exklusiven Arbeitsordner anlegen, Prompt-ID und Phase **vor** dem Senden speichern und beim Neustart den alten Versuch mit Queue, History und Prozesszustand abgleichen. |
| **Die Löschprüfung schützt einen fremden Ordner unzureichend.** Der vorhandene Pfadhelfer vergleicht normalisierte Pfadnamen. Eine Windows-Junction in der Ordnerkette oder ein bereits existierender Ordner mit passendem Namen erfüllt damit die vorgeschlagene Prüfung. [Pfadprüfung](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/quellen.py:28) · [Löschregel im Entwurf](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:148) | Nur den vom Versuch exklusiv erzeugten und als zugehörig belegten Ordner löschen, den tatsächlichen Pfad gegen die Studio-Wurzel prüfen und bei Reparse Points, unklarer Herkunft oder laufendem Schreiber die Bereinigung zurückstellen. |
| **MP4 und Begleitdatei haben keinen gemeinsamen Abschluss.** Erscheint die MP4 zuerst, kann die Bibliothek nach zehn Sekunden selbst eine JSON anlegen. Der übliche Abschluss überschreibt JSON per `os.replace`. Ein Abbruch oder Absturz zwischen Umbenennen, JSON und Auftragsstatus hinterlässt eine sichtbare Datei mit falscher Herkunft oder einen zweiten Export beim Wiederholen. [Bibliothek](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2837) · [Ergebnisablage](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4376) | Beide Dateien verdeckt fertigstellen und prüfen, den freien Zielnamen für das Paar sichern, die JSON exklusiv und die MP4 zuletzt veröffentlichen und diesen Abschluss nach Neustart eindeutig zu Ende führen. |

## P1 – Fehler im Ablauf und im Ergebnis

| Befund | Korrektur |
|---|---|
| **Die Kind-ID allein garantiert keinen Folgeauftrag.** `_schleife()` setzt `fertig` vor dem gesperrten Abschluss. Ein anderer Worker kann diesen Zwischenstand speichern. Umgekehrt kann die MP4 bereits vorliegen, während auf Platte noch `laeuft` steht. Für beide Fälle fehlt der Startabgleich. Das Hashen der 1,7-GB-LoRA im Abschluss unter dem gemeinsamen Lock würde zudem Status und Abbruch blockieren. [Worker-Abschluss](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4035) · [Auftragspersistenz](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2243) | Die Folgeabsicht dauerhaft am Elternauftrag führen, die teuren Prüfungen außerhalb des Locks ausführen und Kind, Elternverweis und Abschluss gemeinsam speichern. Beim Start offene Absichten anhand des veröffentlichten Ergebnisses abgleichen. |
| **Eine gehaltene Platzanmeldung garantiert den H3-Bedarf über den Stufenwechsel nicht.** `fest` erzeugt in `verteilungen()` eine eigene Ein-Karten-Alternative. Außerdem meldet die Werkstatt nur Bedarf oberhalb des vorhandenen Comfy-Caches an. Schrumpft dieser Cache beim Wechsel von SAM zu H3, kann ein Parallelauftrag den frei gewordenen Platz beanspruchen. Eine abgelaufene Anmeldung wird vom Haltefaden lediglich protokolliert. [Verteilungen](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:1992) · [Reservierungsrechnung](C:/Workstation/Werkzeuge/KI-Zentrale/zentrale/planung.py:201) · [Haltefaden](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4099) | Für Prozess 1 eine geteilte Verteilung mit `standard_zusatz` für SAM bilden und vor H3 die gültige Deckung je physischer Karte sicherstellen. Bei verlorener Anmeldung oder fehlendem Platz H3 erst nach erfolgreicher Reservierung starten. |
| **Die Speicherwerte sind keine Prozessmessung.** Die Probe misst mit `nvidia-smi` die gesamte Kartenbelegung. Beim geplanten Hauptbedarf von 23.552 MiB bleiben auf einer 24-GiB-Karte nach der Zentralenreserve von 768 MiB nur 256 MiB für fremde Belegung. Zugleich fehlt eine gemessene Grenze für Windows-Commit und Arbeitslaufwerk bei größeren Maskenreihen. [Messung](C:/Worktrees/gesicht-probe/gesicht_probe.py:777) · [Zentralenreserve](C:/Workstation/Werkzeuge/KI-Zentrale/zentrale/config.json:3) · [Commit-Prüfung beim Hochrechnen](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4121) | Prozessbelegung, fremde Belegung, freien Commit und temporären Plattenbedarf für die größte freigegebene Größe kalt und warm messen und daraus die Warte- und Fehlergrenzen ableiten. |
| **Die automatische Personenwahl kann die falsche Identität einsetzen.** Ein großes Hauptgesicht und ein kleines Nebengesicht ergeben genau einen Kandidaten. Das erste Referenzbild kann die Hauptperson zeigen. Bei einer Kreuzung kann die Spur außerdem ohne großen Positionssprung die Person wechseln. Für fehlende Masken der zweiten Person verlangte die Probe eine Sichtprüfung. [Auswahlregel](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:53) · [Spurprüfung der Probe](C:/Worktrees/gesicht-probe/gesicht_probe.py:656) | Für die erste Fassung genau eine eindeutig sichtbare Person in Referenz und Video verlangen. Bei weiteren Gesichtern, unklarer Verdeckung, Spurwechsel oder ausgeschöpfter Objektgrenze den Grund anzeigen und den Lauf beenden. |
| **Ein einziges Bild mit `gewicht > 0` löst den vollen Lauf aus.** Das kann ein Rundungsrest unmittelbar unter der Größenschwelle sein. Die Probe berechnet bereits, wie viele sichtbare Bilder wirksam und ausreichend abgedeckt sind. Außerdem ist für „eine große gültige Spur plus eine abgebrochene kleine Spur“ keine eindeutige Meldung festgelegt. [Wirksamkeitsberechnung](C:/Worktrees/gesicht-probe/gesicht_probe.py:667) · [Freigaberegel der Probe](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter.md:158) | Eine Mindestwirkung vor H3 verlangen, etwa die vorhandene Deckungsregel der Probe, und die Entscheidung für leere, große, unsichere und mehrdeutige Spuren mit klarer Priorität festlegen. |
| **„Stelle per Wort“ liefert das gewünschte Porträt nicht direkt.** Der Graph liefert eine verkleinerte Vereinigungsmaske mit `individual_masks=False`. Seine Knoten-ID `101` kollidiert beim Zusammenführen mit dem Video-Suchgraphen. ComfyUI richtet Bilder nach EXIF aus. Bei „Aus Bild“ wird das Startbild zusätzlich mittig auf das Videoformat beschnitten. Unter diesen Bedingungen kann der CPU-Ausschnitt die falsche Bildstelle treffen. [Porträt-Suchgraph](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:466) · [Video-Suchgraph](C:/Worktrees/gesicht-probe/gesicht_probe.py:111) · [Startbildbeschnitt](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:806) | Kollisionsfreie Knoten-IDs und die einzelnen SAM-Rahmen in Originalkoordinaten verwenden, EXIF konsistent anwenden und bei „Aus Bild“ prüfen, ob das gewählte Gesicht im tatsächlich verwendeten Startbild liegt. |
| **Die Quellenprüfung ist weiter als der Bedienvertrag.** `video_referenz` erlaubt reine Clip-Referenzen. Der Hochrechnen-Helfer akzeptiert auch externe Dateien und MOV. Eine fehlende Begleitdatei führt laut Entwurf zu `ton`, obwohl dann Art und Porträt womöglich unbekannt sind. Ändert sich ein externes Porträt zwischen Elternvideo und Kindanlage, beglaubigt der neue Hash bereits das falsche Bild. [Referenzrollen](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2984) · [Video-Hilfsprüfung](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3327) | Knopf, Häkchen und Skill denselben serverseitigen Prüfer verwenden lassen. Er muss Studio-MP4, Herkunft, Ton und passende Bildrolle belegen. Beim automatischen Lauf den Porträthash bereits bei Verwendung im Elternauftrag festhalten. |
| **Die Zusage „alle H3-Formate“ reicht bis 2048 × 2048.** Die quadratischen Presets sind 704 und 992 px. Eigene Größen reichen weiter. Die Probe benutzt feste Abmessungen auch bei Maskenprüfung, Gültigkeit, Rückprojektion und Farbstatistik. Die kürzere Seite als Gewichtungsmaß ist eine neue Qualitätsregel. [Formatgrenzen](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3094) · [Quadratische Presets](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/config.json:553) · [Rückprojektion](C:/Worktrees/gesicht-probe/gesicht_probe.py:488) | Die tatsächlich dekodierten Maße durch sämtliche Schritte führen, jede Maskenreihe dagegen prüfen und nur Größen freischalten, für die Randgeometrie, Gewichtsgrenzen und Ressourcenbedarf abgenommen sind. |
| **124 Bilder sind bei 24 fps rund 5,17 Sekunden.** Eine UI-Prüfung `> 5 s` sperrt den Referenzclip. Umgekehrt erlaubt der Plan kürzere Rasterlängen, die das Studio für diese Elternarten gar nicht erzeugt. Bei 39 Bildern ist die Audioauffüllung null. Der Probe-Ausdruck `daten[-0:]` prüft dann die gesamte Sprachaufnahme auf Stille. Bei 56 Bildern ist die gerundete Latentdauer sogar kürzer als die Bilddauer. [Studio-Raster](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:718) · [Tonprüfung](C:/Worktrees/gesicht-probe/gesicht_probe.py:270) | Die erste Fassung in UI, API und Skill auf **genau 124 dekodierte Bilder bei 24 fps** begrenzen. Für kürzere Längen später Kürzen, unveränderte Länge und Auffüllen getrennt implementieren und testen. |
| **`<d>` bestimmt den Sprecher nicht.** Ein Off-Kommentar kann den Tag enthalten. Ein Referenzclip kann Sprache ohne Tag liefern. Die Stille-Abnahme kann zudem scheinbar bestehen, wenn die Auswahl `nichts` ergibt und H3 gar nicht lief. [Übernahme des Referenztons](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:793) · [Stille-Abnahme](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:217) | Den Tag als Vorschlag für „Diese Person spricht“ behandeln, die Entscheidung am Auftrag speichern und für den Stille-Nachweis einen ausgeführten H3-Lauf mit wirksamer Gesichtsmaske und samplegenau stummer Führung verlangen. |
| **Ein Ordner mit PNGs belegt weder Vollständigkeit noch Reihenfolge.** `_ausgaben()` sammelt Ausgaben aller Knoten. Die Probe prüft dagegen Knoten, Typ, Verzeichnis, Präfix, Anzahl und lückenlose Bildfolge. `_gesicht` wird beim Auflisten übersprungen, `datei()` akzeptiert aber auch verschachtelte Medienpfade. [Ausgabesammler](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4436) · [Dateizugriff](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2904) · [History-Prüfung der Probe](C:/Worktrees/gesicht-probe/gesicht_probe.py:926) | Pro Graph nur erwartete Knoten aus der eigenen Prompt-History übernehmen und dem Werkzeug eine geprüfte, geordnete Dateiliste geben. Interne Arbeitsdateien von normalen Datei-, Vorlagen-, Verschiebe- und Papierkorbzugriffen ausschließen. |
| **„Nochmal“ friert die Gesichtsauswahl nicht vollständig ein.** Im gespeicherten `sam` stehen Schwelle und Objektzahl, der SAM-Checkpoint fehlt. Porträtrahmen, ausgewählte Spur und Regeln für Glättung und Einsetzen sind ebenfalls nicht vollständig festgelegt. Beim Elternvideo kommt ein Cachefall hinzu. Derselbe Videograph kann eine vorhandene MP4 zurückgeben, deren Begleitdatei noch den früheren Häkchenwert trägt. [Eingefrorene Felder](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:132) · [Cachetreffer im Studio](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4364) | Ein versioniertes Rechenrezept mit Modellidentitäten und Auswahlparametern festlegen, Porträtrahmen und einen prüfbaren Fingerabdruck der Spur speichern. Den Folgewunsch des aktuellen Elternauftrags auch bei wiederverwendeter MP4 eindeutig behandeln. |

## P2 – Bedienung und Nachweis

- **„Nichts geändert“ verschwindet aus der Oberfläche.** `_schleife()` leert beim Erfolg `meldung`. Die Oberfläche zeigt fertige Aufträge nur mit `hinweis`. **Korrektur:** Den Grund dauerhaft als `hinweis` speichern und ohne Ergebnisdatei nur die passende Abschlussaktion anbieten. [Worker](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4037) · [Listenfilter](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:1325)
- **Die vier Fortschrittsstufen werden überschrieben.** `_comfy_rechnen_mit()` setzt bei jedem Graphen `schritt='rechnet'` und startet `rechnen_ab` neu. **Korrektur:** Fachliche Phase und Comfy-Wartezustand getrennt führen und die Gesamtdauer ab Auftragsbeginn messen. [Comfy-Übergabe](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4489)
- **Clip B ist kein kontrollierter Vergleich mit L2.** Das Quellvideo hat Variation **7**, die Gesichtsprobe verwendete **1** und das ganze Brustbild. Der neue Porträtbeschnitt ändert eine weitere Eingabe. **Korrektur:** Clip B einmal mit Seed 1 und ursprünglichem Referenzbild als Kontrolle rechnen, dann bei gleichem Seed ausschließlich den neuen Beschnitt ändern. [Clip-B-Begleitdatei](C:/Workstation/Arbeitsmaterial/Studio/Gesicht-Test/Video_00001_.mp4.json) · [Probe-Seed](C:/Worktrees/gesicht-probe/gesicht_probe.py:40) · [Probe-Referenz](C:/Worktrees/gesicht-probe/gesicht_probe.py:993)

## Fehlende Abnahmekriterien

- Werkstatt nach Prompt-Übergabe, nach Elternexport und zwischen JSON- und MP4-Veröffentlichung neu starten. Jeder Fall endet mit nachvollziehbarem Status, höchstens einem Kind und höchstens einem vollständigen Ergebnis.
- Abbruch unmittelbar vor und nach Veröffentlichung sowie während CPU- und ffmpeg-Lauf prüfen. Ergebnisstatus, vorhandene Dateien und Ende des eigenen Prozessbaums stimmen überein.
- Während eines Bibliotheksscans einen Versuch wiederholen. Vorhandene gleichnamige MP4/JSON und fremde Arbeitsordner bleiben bytegleich, Zwischenbilder erscheinen in keiner Kachel.
- Parallelbetrieb mit Prozess 2, warmem und schrumpfendem Cache, Null-Zusatzbedarf, HTTP 409 und abgelaufenem Platz-Ticket prüfen. H3 startet ausschließlich mit gültiger Deckung und korrekter Kartenverteilung.
- Alle freigegebenen Formate mit asymmetrischer Markierung und Gesichtern an allen vier Rändern prüfen. Der geometrische Rundlauf bleibt innerhalb von 0,25 px und Außenpixel bleiben vor dem Kodieren identisch.
- Großes Hauptgesicht plus kleine Nebenperson, kreuzende Personen, zeitweise fehlende zweite Maske, mehrere Porträtgesichter und ausschließlich Clip-Referenzen ergeben jeweils den festgelegten Grund.
- Originalton mit AAC-Vorlauf und gerundeter Kopfdauer prüfen. Paketinhalt, Zeitfolge und A/V-Versatz bleiben erhalten. Beim Stille-Test enthält allein die Führungsdatei Stille.
- Fehlende oder vertauschte PNGs, volle Platte, fehlendes ffprobe und ungültige Werkzeugantwort erzeugen einen verständlichen Fehler, keine sichtbare Teildatei und einen weiterhin funktionsfähigen Worker.
- „Nochmal“ aus der Großansicht nach geleertem Comfy-Cache prüfen, einschließlich geändertem Standard, ersetztem SAM-Modell und Elternvideo mit identischem Graphen bei unterschiedlichem Häkchenwert.

VERDICT: REVISE
### Claudes Antwort

Übernommen (Spec neu geschrieben):
- P0 Ordner: je Versuch eigener, exklusiv angelegter Ordner `_gesicht\<auftrag>-<versuch>`; Entfernen nur mit realpath-, Namens-, Reparse-Point- und Gedächtnisprüfung; Start-Aufräumen nur alter, nicht laufender Versuche (> 6 h). Kein Neustart-Abgleich mit ComfyUIs Warteschlange (verwaister Lauf schreibt nur in seinen Ordner) – bewusst Nicht-Teil.
- P0 Veröffentlichen: freier Name, Begleitdatei zuerst exklusiv, MP4 danach ohne Überschreiben, Rückbau der JSON bei Fehler.
- P1 Folgeauftrag: dauerhafte Absicht, Anlegen außerhalb des Locks, Kind + Elternverweis in einem Schritt unter dem Lock, Duplikatprüfung über `eltern`, Nachholen beim Start, Ablehnung als `hinweis`.
- P1 Platz: Bedarf = geteilte Verteilung von Stufe 3 von Anfang an; Deckung vor Stufe 3 erneut prüfen, warten bzw. neu anmelden.
- P1 Speicher: Bedarf wie Hochrechnen (haupt 22.528), neben 10.240; Messung in der Abnahme. Commit- und Plattengrenze nicht eingeführt (gleiches Modell wie normale Referenzvideos, ~150 MB Zwischendateien).
- P1 Personenwahl: genau eine Person im Video und im Porträt; feste Entscheidungsreihenfolge; Wirksamkeitsregel der Probe als Mindestwirkung.
- P1 Porträt: eigener SAM3_Detect-Zweig mit Einzelmasken, kollisionsfreie IDs, EXIF wie LoadImage; „Stelle per Wort“ nicht wiederverwenden.
- P1 Quellen: ein serverseitiger Prüfer für Knopf, Häkchen, Skill; nur Studio-MP4 mit Begleitdatei und Bild-Rolle; Porträt-Prüfsumme gegen die Begleitdatei.
- P1 Formate/Länge: nur die sechs Studio-Formate und genau 124 Bilder; dekodierte Maße durch alle Schritte; Geometrietests in allen sechs Formaten.
- P1 Führung: `<d>` oder Ton-/Clip-Bezug → Originalton, sonst Stille; Stille-Abnahme verlangt einen echten H3-Lauf.
- P1 Ausgaben: geordnete, geprüfte Dateilisten aus der eigenen History; interne Pfade für Datei-/Vorlagen-/Verschiebe-/Papierkorb-Zugriffe gesperrt.
- P1 Nochmal: versioniertes Rezept mit SAM-Modell und Glättungswerten; Porträt-Rahmen, Objekt, Spur-Fingerabdruck in der Begleitdatei; Häkchenwert des aktuellen Auftrags gilt auch bei Cachetreffer.
- P2 alle drei (hinweis statt meldung; eigene Phasenangabe, Gesamtzeit; Clip B mit Variation 1).
Abgelehnt / verkleinert:
- Schalter „Diese Person spricht“: Nicht-Teil (Sascha wollte es einfach); Regel aus `<d>` und Ton-Bezug bleibt.
- Chaos-Abnahmen (Neustart zwischen JSON und MP4, volle Platte, 409, Prozess-2-Parallelbetrieb live): als Unit-Tests mit Fälschungen, live nur Abbruch und die Fachfälle.

## Runde 2 — Codex

**Die zweite Fassung hat noch zwei Freigabeblocker.** Die erneute Platzprüfung kann einen Auftrag trotz vollständig reserviertem Speicher dauerhaft anhalten. Außerdem kann die Startbereinigung einen Ordner löschen, in den ComfyUI noch schreibt.

Die Eingrenzung auf sechs Formate und genau 124 Bilder behebt den früheren Längenfehler. Auch Clip B passt zur neuen Wirksamkeitsregel. In den gespeicherten SAM-Masken fand ich je Objekt **124, 0, 0 und 0** belegte Bilder. Alle 124 Zielbilder bestehen die Deckungsprüfung. Zwischen Original und L2 stimmen bei allen **163 Audiopaketen** Zeitstempel, Dauer, Größe und Nutzdaten-Hash überein. Das habe ich lesend an den vorhandenen Dateien geprüft. [Probe-Transform](C:/Workstation/Arbeitsmaterial/Studio/Gesicht-Test/Video_00001_/transform.json) · [L2-Ergebnis](C:/Workstation/Arbeitsmaterial/Studio/Gesicht-Test/Video_00001_/L2/haupt.mp4)

## P0 – vor dem Einbau klären

| Befund | Korrektur |
|---|---|
| **Stufe 3 wartet auf die eigene Reservierung.** Ich habe die vorhandenen Planungsfunktionen mit einer 24-GiB-Karte durchgerechnet. Bei 22.528 MiB Zielbedarf und 8.192 MiB tatsächlicher SAM-Belegung hält das Ticket noch 14.336 MiB frei. `/api/platz` meldet deshalb nur 1.280 MiB frei. `platz_fehlt()` verlangt die 14.336 MiB erneut und meldet **13.056 MiB Fehlbedarf**. Solange die Werkstatt das Ticket hält, löst sich dieser Zustand auch auf einem sonst leeren Rechner nicht auf. [Geplante zweite Prüfung](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:157) · [Reservierungsrechnung](C:/Workstation/Werkzeuge/KI-Zentrale/zentrale/planung.py:236) · [Werkstatt-Prüfung](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:1961) | Die Zentrale muss die **eigene Ticket-ID** kennen, deren gedeckten Rest je physischer Karte anrechnen und einen etwaigen Mehrbedarf atomar reservieren. Bei Ticketwechsel müssen Haltefaden und abschließende Freigabe dieselbe neue ID verwenden. |
| **Sechs Stunden belegen keinen Stillstand.** Die getrennten Versuchsordner verhindern die Kollision beim Wiederholen. Beim Neustart setzt die Werkstatt laufende Aufträge aber auf `abgebrochen`, während ComfyUI weiterlaufen oder den Prompt noch in der Queue haben kann. Ohne den ausdrücklich ausgeschlossenen Queue-Abgleich lässt sich „Versuch läuft nicht“ für die Bereinigung nicht belegen. [Bereinigungsregel](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:179) · [Ausgeschlossener Abgleich](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:259) · [Neustartverhalten](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2216) | Die einfachste Lösung ist, die altersbasierte Startbereinigung zu streichen. Nur nach bestätigtem Ende bereinigen. Soll die automatische Bereinigung bleiben, Prompt-ID vor der Übergabe speichern und den alten Schreiber prüfen. |

## P1 – materielle Funktionsfehler

| Befund | Korrektur |
|---|---|
| **Ein Porträt ohne Gesicht kann den Suchgraphen mit einem Fehler beenden.** `SAM3_Detect(individual_masks=True)` liefert bei null Treffern einen Batch der Länge null. Das installierte `SaveImage` greift vor dem Speichern auf `images[0]` zu. Außerdem braucht die direkte Verbindung von `MASK` zu `SaveImage` eine Typumwandlung. Die vorgesehene Meldung „Im Porträt ist kein ausreichend großes Gesicht“ würde so nie erreicht. [Suchgraph im Plan](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:25) · [SAM-Ausgabe](C:/Users/sasch/Documents/Codex/2026-09-15/ek/outputs/Lokale-LLM/ComfyUI/comfy_extras/nodes_sam3.py:247) · [SaveImage](C:/Users/sasch/Documents/Codex/2026-09-15/ek/outputs/Lokale-LLM/ComfyUI/nodes.py:1693) | Für den Porträtbeschnitt reicht der vorhandene `bboxes`-Ausgang. Dessen Liste auslesen und null, einen oder mehrere Rahmen ausdrücklich behandeln. Damit entfallen die Porträt-Maskendateien. |
| **Die Veröffentlichung übersteht einen Prozessabsturz noch nicht eindeutig.** Nach exklusiver JSON, aber vor MP4 bleibt eine verwaiste JSON. Nach MP4, aber vor `fertig` ist das Ergebnis sichtbar und der Auftrag nach Neustart wiederholbar. Der bestehende Helfer `_anlegen_exklusiv()` verschluckt außerdem `FileExistsError`. Ein Aufrufer kann damit den eigenen Besitz der JSON nicht feststellen und beim Rückbau die falsche JSON entfernen. [Veröffentlichung](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:172) · [Exklusiver Helfer](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2867) | Zielname und Versuch vor Veröffentlichung speichern, die exklusive Anlage mit eindeutigem Erfolg zurückmelden und beim Start ein eigenes vollständiges Paar übernehmen beziehungsweise eine nachweislich eigene Einzel-JSON bereinigen. |
| **Der Startabgleich übersieht bereits exportierte Elternvideos.** Er betrachtet nur gespeicherte `fertig`-Eltern. Liegt die Eltern-MP4 bereits vor, während `studio.json` noch `laeuft` enthält, setzt der Startcode den Elternauftrag auf `abgebrochen`. Dann fehlt das Kind dauerhaft. Eine endgültige Ablehnung hat das umgekehrte Problem: `hinweis` allein lässt den Elternauftrag bei jedem Start erneut als offen erscheinen. [Folgeauftrag](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:193) · [Ergebnisablage](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4376) | Die Folgeabsicht mit den Zuständen „offen“, „Kind angelegt“ und „abgelehnt“ speichern. Beim Start offene Absichten auch gegen die Auftrags-ID der veröffentlichten Datei prüfen. Die letzte Duplikatprüfung gehört unter denselben Lock wie Kind und Elternverweis. |
| **Die Porträt-Prüfsumme wird zu spät erstmals gebildet.** Der Prüfer vergleicht nur, *falls* die Eltern-Begleitdatei schon einen Hash enthält. Der Plan benennt keinen Schritt, der ihn beim Erzeugen des Elternvideos schreibt. Wird ein externes Startbild bis zur Kindanlage ersetzt, erhält das Ersatzbild einen gültigen neuen Hash. [Quellenprüfung](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:143) · [Vorlagenübergabe](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4289) | Bei gesetztem Häkchen den Hash der tatsächlich für das Elternvideo verwendeten Bilddaten am Elternauftrag und in dessen Begleitdatei speichern. Für bestehende Videos ohne historischen Hash die Herkunft nur ab dem manuellen Start zusagen. |
| **„Genau eine Person“ hat eine konkrete Lücke.** Ein zweites Gesicht in fünf aufeinanderfolgenden Bildern zählt überhaupt nicht, selbst wenn es die Einsetzmaske kreuzt. Außerdem kann das einzige Gesicht eines Startfotos durch den mittigen Videobeschnitt vollständig verschwinden. Ein einzelnes späteres Gesicht im Video belegt dann keine Übereinstimmung mit dem Porträt. [Sechs-Bilder-Regel und Identitätsannahme](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:62) · [Tatsächlicher Startbildbeschnitt](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:806) | Kurze Nebenspuren bildweise auf Überschneidung mit der Einsetzmaske prüfen. Bei `video_bild` verlangen, dass der Porträtrahmen im verwendeten Startbildbeschnitt liegt. Uneindeutige Mehrbildreferenzen aus der automatischen Auswahl nehmen. |
| **Die Wiederholungsprüfung kann ihren eigenen Test nicht bestehen.** A5 verlangt einen Fehler bei verändertem SAM-Modell. Das eingefrorene Rezept enthält dafür nur den Dateinamen. `spur_sha256` wird nachträglich gespeichert, bei „Nochmal“ aber nicht mitgeschickt oder verglichen. Der Hash der Probe-`transform.json` umfasst zudem Zwischenmedien und Maskenpfade. [Rezept](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:149) · [Testforderung](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:223) · [Transform-Inhalt](C:/Worktrees/gesicht-probe/gesicht_probe.py:672) | Den SAM-Dateihash einfrieren. Für die Wiederholung einen stabilen Fingerabdruck aus Objekt, Rahmen, Bahn und Gewichten bilden und ihn nach der Suche **vor H3** mit dem gespeicherten Wert vergleichen. |
| **Ein beibehaltener Referenzton kann den bekannten L1-Fehler wieder auslösen.** Ein stummer Mensch vor Raumgemurmel erhält nach der neuen Regel allein wegen eines Referenzclips `fuehrung=ton`. Genau dieses Geräusch ließ die Frau in L1 scheinbar sprechen. Die geplante Stille-Abnahme mit einer Bildreferenz deckt das nicht ab. [Führungsregel](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:80) · [Beobachtung an L1](C:/Workstation/Werkzeuge/KI-Zentrale/PLAN.md:4441) | Ohne zusätzlichen Schalter auskommen: Clips mit übernommenem Ton und unklarer Sprecherzuordnung für die automatische Verbesserung auslassen und den Grund anzeigen. |

## P2 – Präzisierungen

- **SAM läuft auf der Standardkarte von Prozess 1.** Bei umgestecktem Monitor kann H3 seine Hauptkarte wechseln, SAM bleibt auf `gpu:0`. **Korrektur:** Den SAM-Bedarf über `standard_zusatz` auf der tatsächlichen Standardkarte berücksichtigen und beide Monitorlagen testen. [Kartenmodell](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:1980)
- **Die Dateilisten brauchen einen eindeutigen Übergabeweg.** Die vier Maskenlisten von Clip B ergeben als JSON mit absoluten Pfaden bereits **67.960 Zeichen**. Als Windows-Kommandozeilenargument ist das zu lang. **Korrektur:** `--masken` und `--bilder` ausdrücklich als Pfade zu UTF-8-Manifestdateien im Versuchsordner definieren. [Werkzeugschnittstelle](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:94)
- **Der Clip-B-Knopftest verlangt Variation 1, die Oberfläche legt sie nicht fest.** Das Quellvideo hat Variation 7. Nur für den Skill ist `--variation` spezifiziert. **Korrektur:** Den kontrollierten L2-Vergleich mit `gesicht … --variation 1` ausführen und den Großansicht-Knopf separat mit seinem dokumentierten Standardwert abnehmen. [Abnahme](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:267) · [Clip-B-Begleitdatei](C:/Workstation/Arbeitsmaterial/Studio/Gesicht-Test/Video_00001_.mp4.json)

## Noch fehlende Abnahmekriterien

- Die zweite Platzprüfung mit den echten Planungsfunktionen und den obigen Zahlen ausführen. Volle eigene Deckung führt unmittelbar zu H3. Ein konkurrierendes Ticket bleibt vollständig berücksichtigt.
- Den Prozessabbruch unmittelbar nach JSON-Anlage, nach MP4-Umbenennung und nach Elternexport simulieren. Nach Neustart gibt es pro Versuch höchstens ein gültiges Ergebnis und pro freigegebenem Elternauftrag genau ein Kind oder eine dauerhafte Ablehnung.
- Einen über sechs Stunden alten Versuch mit weiter ausstehendem Comfy-Prompt simulieren. Sein Arbeitsordner bleibt erhalten.
- Den Porträtzweig mit null Treffern bis zur Werkzeugantwort prüfen. Erwartet sind `fertig`, der fachliche Hinweis und keine H3-Übergabe.
- Eine fünf Bilder sichtbare Nebenperson im Einsetzbereich sowie ein vollständig aus dem Startbild herausgeschnittenes Gesicht müssen vor H3 zu einem nachvollziehbaren Stopp führen.
- Bei „Nochmal“ eine SAM-Datei unter gleichem Namen ersetzen und separat eine abweichende Spur bei gleichem Rezept simulieren. Beide Abweichungen werden vor dem teuren Rechenschritt erkannt.

VERDICT: REVISE
### Claudes Antwort

Sascha mitten in Runde 2: „bitte nichts auf die karte laden aktuell“ – Bau und Tests ohne GPU, die Abnahme wartet auf seine Freigabe.

Übernommen:
- P0 Platz: zweite Platzprüfung vor Stufe 3 gestrichen; eine Anmeldung mit dem Bedarf von Stufe 3 über beide Graphen (wie „Stelle per Wort“); SAM-Bedarf über `standard_zusatz`.
- P0 Aufräumen: kein Aufräumen beim Start; verwaiste Versuchsordner bleiben (unsichtbar), höchstens von Hand.
- P1 Porträt: nur `bboxes`-Ausgang über `PreviewAny` und `GetImageSize`, keine Porträtmasken; null/ein/mehrere Rahmen.
- P1 Veröffentlichen: Ziel und Versuch vorher im Auftrag, eigenes O_EXCL statt `_anlegen_exklusiv()`, JSON mit Auftrag/Versuch; Startabgleich (Paar da → fertig, nur eigene JSON → entfernen).
- P1 Folgeauftrag: Zustände offen/angelegt/abgelehnt, letzte Duplikatprüfung unter dem Lock, Nachholen nur `offen`. Vom Neustart abgebrochene Eltern bekommen kein Kind (Knopf bleibt) – bewusst.
- P1 Porträt-Prüfsumme beim Anlegen des Elternvideos (`gesicht_portraet_sha256`); alte Videos ab manuellem Start.
- P1 eine Person: jedes andere Objekt bildweise gegen die Einsetzmaske geprüft; Porträtrahmen muss im Startbild-Beschnitt liegen; „Mit Referenz“ nur mit genau einem Bild.
- P1 Nochmal: SAM-Prüfsumme eingefroren; stabiler Spur-Fingerabdruck ohne Pfade; Abweichung → Hinweis statt Fehler (SAM-Rundungen sollen „Nochmal“ nicht unbrauchbar machen).
- P1 Referenzton: „Mit Referenz“ mit Ton-/Clip-Referenz ausgeschlossen; Führung nur noch aus `<d>`.
- P2 Manifestdateien statt Kommandozeile; Clip-B-Vergleich über `studio.py gesicht --variation 1`, Knopf separat.

## Runde 3 — Codex (letzte Runde)

## P0

**Die Platzanmeldung kann während des Auftrags einen Teil ihrer Deckung verlieren.** Der Plan setzt voraus, dass die erste Anmeldung den H3-Bedarf bis Stufe 3 sichert. Mit den echten Planungsfunktionen ergibt sich für eine Karte folgender Fall: Hält ComfyUI anfangs 20.480 MiB, meldet die Werkstatt für das Ziel von 22.528 MiB nur 2.048 MiB zusätzlich an. Sinkt die Belegung während SAM auf 8.192 MiB, bleiben weiterhin nur 2.048 MiB reserviert. Die Zentrale lässt dann einen fremden Auftrag mit 8.192 MiB zu, obwohl H3 anschließend nicht mehr passt. Auch ein `404` beim Verlängern des Tickets wird lediglich protokolliert. **Korrektur:** Für diesen Auftrag je Karte den absoluten Zielbedarf hinterlegen und den reservierten Rest aus `Zielbedarf − aktuelle Prozessbelegung` berechnen. Vor H3 die Gültigkeit derselben Ticket-ID bestätigen. Den beschriebenen Cache-Abfall mit einem konkurrierenden Auftrag als Regressionstest verwenden. [Einbauplan](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:175) · [Reservierungsrechnung](C:/Workstation/Werkzeuge/KI-Zentrale/zentrale/planung.py:223) · [Ticketverlängerung](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4099)

## P1

- **Formular und Server-Prüfer erlauben andere Referenzen als der Folgeauftrag.** A3 und A4 nennen „mindestens ein Bild“, die Fachregel verlangt genau ein Bild und keinen Clip. Dadurch lässt sich das Häkchen für einen Auftrag setzen, der nach dem Videoexport abgelehnt wird. Umgekehrt hat selbst der gültige Abnahmeclip B `ton_behalten: true`, obwohl er ausschließlich eine Bildreferenz hat. **Korrektur:** Für Häkchen, Knopf und Skill dieselbe Bedingung verwenden: genau eine Rolle `bild` und keine Rolle `clip`. `ton_behalten` allein darf Clip B nicht ausschließen. [Fachregel](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:87) · [Server-Prüfer](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:157) · [Formular](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:234) · [Clip B](C:/Workstation/Arbeitsmaterial/Studio/Gesicht-Test/Video_00001_.mp4.json)
- **Der Porträthash des Elternvideos wird vor dem tatsächlichen Lesen gebildet.** Ändert sich ein externes Bild während der Wartezeit, kann das Elternvideo mit Bild B entstehen, während seine Begleitdatei den Hash von Bild A ausweist. Beim Kind kann eine inzwischen geänderte Quelle zudem schon als `nichts` enden, bevor die für Stufe 3 geplante Hashprüfung greift. **Korrektur:** Beim Elternauftrag die tatsächlich übergebenen Bilddaten gegen den gespeicherten Hash prüfen. Beim Kind Quelle und Porträt bereits vor dem Suchgraphen verifizieren. [Elternauftrag](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:215) · [Zeitpunkt der Vorlagenübergabe](C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4291) · [Prüfung im Kind](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:183)
- **Der Startabgleich kann gültige Begleitdaten eines längst fertigen Videos löschen.** Er soll für *jeden* Gesichtsauftrag mit gespeichertem Ziel eine allein vorgefundene eigene JSON entfernen. Verschiebt Sascha später nur die MP4 im Explorer, löscht der nächste Werkstattstart die verbliebene Begleitdatei samt Rezept und Herkunft. **Korrektur:** Eine dauerhafte Phase `veröffentlicht gerade` vor der ersten Datei setzen und mit `fertig` gemeinsam abschließen. Ausschließlich Versuche in dieser offenen Phase beim Start reparieren. [Veröffentlichungsregel](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:190)

## P2

- **Ein Absturz beim direkten Schreiben der exklusiv angelegten Ziel-JSON hinterlässt eine leere oder unlesbare Datei.** Der Startabgleich kann daraus weder Auftrag noch Versuch ermitteln. **Korrektur:** Die JSON zunächst im Versuchsordner vollständig schreiben und schließen, dann unter Windows ohne Überschreiben auf den Zielnamen umbenennen. Eine Namenskollision ausdrücklich an den Aufrufer melden. [Veröffentlichung](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:191)
- **Die Abnahme benötigt einen CLI-Befehl, dessen Einbau erst danach vorgesehen ist.** **Korrektur:** `gesicht --variation` vor dem kontrollierten Clip-B-Lauf bereitstellen oder den Lauf über dieselbe Werkstatt-API mit expliziter Variation 1 ausführen. [A6](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:269) · [Abnahmeschritt 2](C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-video-gesichter-einbau.md:299)

VERDICT: REVISE
### Claudes Entscheidung (MAX_ROUNDS erreicht, kein APPROVED)

- P0 Platz-Deckung bei Cache-Abfall während SAM: **nicht in diesem Bau.** Gilt schon heute für jeden Auftrag mit zwei Graphen („Stelle per Wort“); eine Lösung bräuchte absolute Zielbedarfe in der Zentrale (planung.py) – eigener Umbau, nicht „einfach einen Schalter“. Als bekanntes Restrisiko in der Spec. Übernommen der billige Teil: vor Stufe 3 Ticket verlängern, bei Verlust neu anmelden, neue ID in Haltefaden und Abmelden.
- P1 eine Regel für Häkchen/Knopf/Folgeauftrag/Skill: genau eine Bild-Referenz, kein Clip; `ton_behalten` allein schließt nicht aus. Übernommen.
- P1 Porträt-Prüfsumme aus den tatsächlich hochgeladenen Daten; Kind prüft Quelle/Porträt/SAM schon vor Stufe 1. Übernommen.
- P1 Startabgleich nur für Aufträge in der Phase `veroeffentlichen`; fertige nie anfassen. Übernommen.
- P2 JSON im Versuchsordner schreiben und ohne Überschreiben umbenennen. Übernommen.
- P2 `studio.py gesicht --variation` vor der Abnahme (Claude); Werkstatt-Schnittstelle nimmt `variation` an. Übernommen.
Spec eingefroren für den Bau.

## Act 3 — Build

### Runde 1 — Codex Sol baut (26.11.2026, 17:50–18:16)

Builder `gpt-6.2-sol`, Stufe xhigh, `-s workspace-write`, Worktree `C:\Worktrees\ki-zentrale-gesicht` (Branch `bau/gesicht`,
Basis = Arbeitsstand von `main` gestaged), Thread `01a218c3-fa9e-72e1-9550-8ad4eb47c4ed`. Dauer 26 min, 9,46 Mio.
Eingabe-Token (9,21 Mio. davon aus dem Cache), 67.000 Ausgabe-Token. Ohne Grafikkarte, nur mit Fälschungen.

Bericht (Kurzfassung): neue Art `video_gesicht` in `studio.py` (gemeinsamer Prüfer `_gesicht_quelle` /
`gesicht_portraet_vorlage`, Rezept `_gesicht_rezept` / `_gesicht_objekt` mit SHA von SAM, LoRA und VAE, Suchgraph und
Rechengraph aus `video_freistellen_graph` bzw. `hochrechnen_graph` wie in der Probe, Versuchsordner, Werkzeugaufruf in
`winapi.Prozessgruppe`, Ticket vor Stufe 3, Veröffentlichung, Startabgleich, Folgeauftrag), neues Werkzeug
`gesicht_werkzeug.py` (Spur, Entscheidungsregeln, Porträt-Ausschnitt samt Startbild-Beschnitt, Führungston, Einsetzen,
Mux-Prüfung), `config.json` (`studio.video.gesicht` wie A2), `server.py` (Aktion `gesicht_pruefen`), Oberfläche (Häkchen,
Knopf mit Serverprüfung, Phasen, Detailzeile, „Nochmal“), Tests `test_gesicht.py` (18) und `test_gesicht_werkzeug.py` (11).
Eine Abweichung: Beim Rückbau einer Veröffentlichung geht die eigene Begleitdatei in den Versuchsordner zurück, statt
gelöscht zu werden. Sie verschwindet damit ebenfalls aus der Bibliothek, und gelöscht wird weiterhin nur im Versuchsordner.

### Claudes Urteil

- Diff vollständig gelesen (studio.py +715, studio.js +87, config, server, index.html, drei neue Dateien). Er folgt der Spec.
  Die Graphen sind knotengleich mit `finden_graph` / `rechnen_graph` der Probe (ohne VAE-Kontrollzweig). Die
  Porträtrahmen kommen aus `SAM3_Detect` `bboxes` (x/y/width/height, in ComfyUI 0.37 nachgesehen) über `PreviewAny`
  (JSON-Text). Der Startbild-Beschnitt entspricht `ImageScale crop=center` (common_upscale). Die Entscheidungsreihenfolge
  und die Wirksamkeitsregel stimmen, ebenso der Bedarf mit `standard_zusatz` auf dem vorhandenen Weg in `verteilungen()`.
  Das Modell kommt nie auf die Monitorkarte, die Art läuft nur auf Prozess 1. Die Porträt-SHA wird aus den tatsächlich
  hochgeladenen Bytes gebildet, „Mit Änderungen“ ist aus.
- Abweichung akzeptiert: Die Begleitdatei zurück in den Versuchsordner zu legen ist gleichwertig und löscht nichts
  außerhalb.
- Sicherheit (lokal, nur 127.0.0.1): Die neue Aktion `gesicht_pruefen` liest nur über `datei()` innerhalb des Studios.
  Interne Pfade unter `_gesicht` sperrt sie für Datei, Vorlagen, Ordner und Bibliothek. Das Werkzeug wird als Liste ohne
  Shell gestartet. `rmtree` greift nur nach Prüfung von Auftrag, Versuch, realpath und Reparse-Punkt. Kein Befund.
- Tests selbst gelaufen, im Worktree und nach der Übernahme im Hauptordner: Werkstatt 557 Tests, 1 Fehler
  (`test_abnahme_prompts`: Port 3897 von einem fremden Prozess belegt, wie in der Basis), sonst OK (12 übersprungen).
  Gezielt `test_gesicht` + `test_hochrechnen` + `test_studio`: 175 OK. Zentrale 213 OK. Werkzeug im ComfyUI-venv
  (`python.exe -I -B werkstatt\tests\test_gesicht_werkzeug.py`): 11 OK.
- 345 leere `tmp…`-Ordner, die der Sandkasten im Worktree hinterlassen hat, entfernt.
- Keine Korrekturrunde nötig. Diff per `git apply` in den Hauptordner übernommen, die drei neuen Dateien kopiert.
  Nichts committet.
- Offen: Abnahme 2–7 am echten Studio, sobald Sascha die Grafikkarte freigibt; davor `studio.py gesicht --variation`
  im Skill (A6).

### Lehre aus diesem Lauf

- Zeit gekostet hat nichts Nennenswertes: Eine Spec nach drei Astra-Runden mit Muster-Stellen (Hochrechnen, Stelle per
  Wort) und einer Probe als Referenzcode ergab einen Bau in einem Durchgang (26 min, keine Korrekturrunde).
- Änderung an Skill oder Vorlage: keine. Bestätigt wurde die bekannte Sandkasten-Lehre (`tempfile`, WinError 5, leere
  `tmp…`-Ordner): Ordner nach dem Bau außerhalb des Sandkastens entfernen.

### Nach der Übernahme (Claude)

- `studio.js`: eigener Hinweistext `GESICHT_KNOPF` für den Knopf in der Großansicht (der Bau nutzte den Text des
  Häkchens mit „danach“ und „4 Minuten mehr“). `node --check` OK, im Browser geprüft.
- Skill `bild-video-studio\scripts\studio.py`: `gesicht <video> [--variation n] [--projekt]` (Projekt standardmäßig das
  des Videos), `video … --gesicht` mit Warten auf den Folgeauftrag (`gesicht_folge`/`gesicht_auftrag`), Phase in der
  Fortschrittszeile, Feld `gesicht` in `status`.
- Werkstatt neu gestartet (vorher nichts in Arbeit). Prüfer und Oberfläche ohne Grafikkarte geprüft (PLAN.md 26.11.2026).
