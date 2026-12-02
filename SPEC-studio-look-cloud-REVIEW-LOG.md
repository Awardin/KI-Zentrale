# Review-Log: Studio – Bausteine und Cloud (SPEC-studio-bausteine.md, SPEC-studio-cloud.md)

Begonnen 28.11.2026, Claude. Reviewer gpt-6.2-astra, Stufe **max** (Wunsch Sascha: „mit Astra auf max review machen und
auch Ideen von Astra holen“), nur lesend. MAX_ROUNDS=3 (Runde 3 nur bei offenen P0/P1).
Auftrag Sascha, 28.11.2026: Spec für Look-Bausteine und Vorlagen aus Freefield; dazu „alles über die Oberfläche
einstellen und anpassen“ und „Zugang zu kie.ai … um bessere Bildmodelle anzapfen zu können über API bei Bedarf“.

## Runde 1 — Codex (Astra max, Thread 01a22423-cb37-7a80-a02d-240900823d3d, 22:50–23:01 Uhr)

## Teil 1 – Befunde

**Die lokale Bildprobe kann beginnen. Der Cloud-Teil braucht vor dem Bau einen belastbaren Vertrag für Kostenfreigabe, Wiederanlauf und Dateiablage.** Der kritischste Fall ist ein Absturz, nachdem kie.ai den Auftrag angenommen hat und bevor die Werkstatt die `taskId` gespeichert hat. Anbieterpreise, Modellkennungen und Abrechnungsfelder sind beim folgenden Review offene Annahmen aus der Spec.

### P0 – Geld, Sicherheit und Datenverlust

| Was bricht und wo | Korrektur |
|---|---|
| **Eine Bestätigung kann mehrfach Geld auslösen.** `kosten_bestaetigt: 36` passt zu zwei Bildern à 18 ebenso wie zu einem Bild für 36 Credits. Nach verlorener HTTP-Antwort kann derselbe Klick erneut eingereicht werden. Auch Strg+Enter startet heute einen Auftrag. | Serverseitig ein befristetes Angebot an Modellrevision, Eingaben, Vorlagen, Anzahl und Höchstbetrag binden. Dieselbe Freigabe liefert bei Wiederholung dieselben Auftrags-IDs. Der beschriftete Preisknopf ist der einzige bezahlte Start. [Formular](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:2049) |
| **Zwei Fenster können denselben Monatsrest ausgeben.** `erzeugen` zerlegt `anzahl` in bis zu vier Aufträge. C2 prüft den bisherigen Verbrauch, definiert aber keine Reservierung für wartende, laufende und unklare Aufträge. | Gesamtbetrag und Kindaufträge in einer Transaktion reservieren. Eingabevorlagen, bestellte Bilder und gelieferte Dateien getrennt zählen. Jede `taskId` einmal abrechnen, auch bei mehrfachem Abholen. [Auftragsanlage](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3855) |
| **Ein Neustart kann einen bezahlten Auftrag wieder sendbar machen.** `Studio.__init__` setzt `laeuft` auf `abgebrochen`, `aktion('wiederholen')` reiht ihn erneut ein. `_cloud_anfrage` wiederholt POST bei 429/503. Ungeklärte Einträge können außerdem aus den letzten 150 herausfallen. | Vor dem ersten Senden den Versandbeginn dauerhaft speichern. Bekannte ID weiter abfragen, unklaren Versand samt Reservierung erhalten. Erneute Beauftragung braucht eine neue Freigabe mit Hinweis auf mögliche Doppelzahlung. [Neustart und Aufbewahrung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2309) · [HTTP-Wiederholungen](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/auswertung.py:238) |
| **Editierbares Modell-JSON kann die bestätigten Kosten entwerten.** Das Verbot von URLs und `callBackUrl` begrenzt weder Ausgabemenge noch teure Optionen. Ein Preis je Auflösungsstufe deckt etwa Dauer und Ton eines Videos nicht ab. | Je Modell erlaubte Felder, Typen, Werte und preiswirksame Kombinationen festlegen. Geprüftes Profil beim Bestätigen einfrieren. Ein hartes Limit nur für Optionen mit belastbarem Anbieterhöchstpreis zusagen. |
| **Eine gewählte Vorlage kann andere Daten preisgeben als angezeigt.** `_vorlage` akzeptiert vorhandene Bildpfade. `vorlage_datei` erlaubt auch frühere Auftragsreferenzen. Studio-PNGs enthalten alte Prompts und teils lokale Pfade. | Die konkreten Dateien mit Reihenfolge und Prüfsumme freigeben. Reale Pfade und Dateiinhalt beim Upload prüfen, Netzpfade ausschließen. Nur benötigte Bilddaten mit neutralem Dateinamen übertragen, eingebettete Studio- und EXIF-Daten entfernen. [Vorlagenprüfung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3042) |
| **HTTPS und drei Weiterleitungen schützen weder Schlüssel noch lokale Dienste.** Ein Ergebnisziel kann intern liegen. Signierte URLs im Auftragsobjekt landen über `_speichern` auf der Platte und über `stand()` beim Client. Unbekannte Fehler gehen als `str(ex)` an den Client und als Traceback ins Log. | Authentifizierte Aufrufe auf die festen API-/Uploadziele begrenzen und Redirects dort ablehnen. Downloads ohne Schlüssel, bei jedem Sprung nur freigegebene öffentliche CDN-Ziele. Öffentliche Auftragsfelder explizit auswählen, Fehler nur als lokale Codes und Texte ausgeben. [Studiozustand](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2655) · [Fehlerausgabe](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/server.py:516) |
| **Ein Modell-Reset oder paralleles Speichern kann das Kostenbuch beschädigen.** C2 und C3 verwenden beide `studio_cloud.json`. Atomarer Dateiersatz allein schützt weder vor einem veralteten Gesamtstand noch vor einem Absturz zwischen Auftrags- und Kostenbuchdatei. | Einstellungen vom Buchungsbestand trennen. Aufträge, Reservierungen und Abrechnung gemeinsam transaktional führen, etwa mit `sqlite3`. Ein unlesbares Kostenbuch sperrt neue Ausgaben. |
| **Ergebnis und Begleitdatei können kollidieren oder falsche Herkunft bekommen.** `-2` und `-3` sind Präfixzusätze wie in `Bild-2_00003_.png`. Die Nummer vergibt ComfyUI. `_info` erschließt verwaiste Medien nach zehn Sekunden als lokal. `_rechnen` kann bei einem frischen Cachetreffer eine vorhandene JSON ersetzen. | Cloud-Dateien über lokale Auftrags-ID und Ergebnisindex eindeutig zuordnen. Begleitdatei exklusiv anlegen, dann das fertige Medium veröffentlichen. Unterbrochene Veröffentlichung beim Start abgleichen. Dafür existiert bereits ein Muster. [Dateinamen](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4677) · [Veröffentlichung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4996) |

### P1 – Betrieb und Passung zum Code

| Was bricht und wo | Korrektur |
|---|---|
| **„Nochmal“ verwendet keinen gespeicherten Auftrag.** `wiederAnfrage` baut aus `e.info` einen neuen `erzeugen`-Request mit einzeln aufgezählten Feldern. „Variation“ ändert dabei die Nummer. Nur „Wiederholen“ eines fehlgeschlagenen oder abgebrochenen Auftrags verwendet den bestehenden Datensatz. | `zusatz` durch `_pruefen`, `_meta` und `wiederAnfrage` führen. Alle drei Bedienwege prüfen. Cloud-Dateien öffnen ein frisches Angebot, ein bekannter bezahlter Auftrag öffnet „Abholen“. [Bibliothek](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:1486) · [Auftragsaktion](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4109) |
| **„Byte für Byte“ ist das falsche Abnahmekriterium für die Gesamtdatei.** Auftrags-ID und Quelle ändern eingebettete Metadaten. Ein warmer ComfyUI-Cache kann den Test sogar allein durch Rückgabe der alten Datei bestehen. | Bei gleichen Modellen, Quellen und Einstellungen kalt neu rechnen. RGBA-Pixel beziehungsweise Bild- und Tonpakete vergleichen. Den tatsächlich übergebenen Graphen prüfen. Ohne `zusatz` darf auch kein Punkt ergänzt werden. [Handbuch zur Wiederholbarkeit](/C:/Workstation/Werkzeuge/KI-Zentrale/STUDIO.md:894) |
| **Cloud hängt am lokalen Rechenweg.** `erzeugen` verlangt laufendes ComfyUI, `_anlegen` vergibt eine Variationsnummer, `_naechster` betrachtet jeden wartenden Auftrag. UI und Skill haben eigene ComfyUI-Sperren. Alte Dienste ignorieren unbekannte Auftragsfelder. | Gleiche Medienarten beibehalten, aber einen eigenen Cloud-Einstieg wählen, den alte Dienste eindeutig ablehnen. Vor lokaler Prüfung und GPU-Schlange verzweigen. UI und Skill prüfen die Fähigkeit des gewählten Anbieters. [Arbeiterauswahl](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4245) · [Startknopf](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:646) |
| **Eine Prüfung am Ende von `_pruefen` greift zu spät.** 3D, Weiterführen und Video-Hilfen kehren vorher zurück. `folge_neu` baut eigene Felder. „Person tauschen“ ist technisch `video_referenz`. Beim Bearbeiten kürzt `_vorlagen` auf lokal zehn Eingaben. | Die erlaubten Kombinationen aus Art, Option und Anbieter am Eintritt prüfen. Überzählige Cloud-Vorlagen vor dem Upload ablehnen. Zusatz genau einmal vor Transparenzrahmen, Enhancer oder Realismus-Auslöser einsetzen. [Validierung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3134) |
| **`herkunft` ist als Zeichenkette belegt.** Ein Objekt bricht `HERKUNFT[i.herkunft]` und die Prüfung `i.herkunft === 'studio'`. Bei „Mit Änderungen“ können dadurch vorherige Formularvorlagen stehen bleiben. | `herkunft: "studio"` erhalten, `anbieter`, `kosten_usd` und ein eigenes `cloud`-Objekt verwenden. Vorlagen beim Übernehmen vollständig ersetzen. Fehlende Dateien vor der Freigabe anzeigen. [Wiederholbarkeit](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:1459) · [Formularübernahme](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:1754) |
| **Die Teilstringsuche verliert oder verdoppelt Zusätze.** „warm“ kann auch im Freitext stehen. Ein gespeicherter Rest von 1.500 Zeichen passt nicht in 600 Zeichen „Eigener Zusatz“. „Ausformuliert übernehmen“ kann den Look bereits enthalten. | Je Auswahl ID und damaligen Wortlaut speichern. Historische Teile bis zur bewussten Änderung wörtlich erhalten. Beim Übernehmen des fertig ausformulierten Prompts den Zusatzverbrauch eindeutig behandeln. |
| **Formular und Vorschlagsliste aktualisieren sich nicht automatisch.** `formMerken` schreibt ausdrücklich benannte Felder, `formEinrichten` lädt einmal. `vorschlagEinsetzen` sucht eine ID in `VORSCHLAEGE`, `vorschlaegeZeichnen` merkt sich nur die Art. Rezept-`wahl` ist markierter Text. | Nach dem Katalogladen je Art wiederherstellen, die Liste bei geändertem `stand` neu zeichnen und eigene IDs gemeinsam auflösen. `groesse`, `format`, Moodboard-Raster und Tauschen-Sonderfall erhalten. [Formularspeicher](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:254) · [Vorschläge](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:739) |
| **Die neuen Routen erben nur einen Teil des benötigten Verhaltens.** GET und POST werden explizit geroutet. POST prüft Host, vorhandenen Origin und `X-Werkstatt: 1`. Der JSON-Leser liest bis zur Grenze von 16 MiB für Masken, statt Übergröße ausdrücklich abzuweisen. `api()` verwirft den Katalog im 409-Fehler. | Verwaltungsrouten hinter demselben Schutz registrieren, kleine routenspezifische Körpergrenzen vor dem Lesen erzwingen und negative Längen ablehnen. Bei 409 den aktuellen Stand laden und den ungespeicherten Entwurf erhalten. [HTTP-Routen](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/server.py:456) · [JSON-Leser](/C:/Workstation/Werkzeuge/KI-Zentrale/gemeinsam/dienst.py:52) · [Browserfehler](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/app.js:44) |
| **Der Katalog kann seinen eigenen Verwaltungsdialog nicht versorgen.** A4 liefert nur sichtbare Bausteine. Im Nutzerdateischema fehlt der persistente Änderungszähler. Die pauschale Textgrenze von 600 Zeichen weist vorhandene lange Vorlagen wie Moodboards ab. | Verwaltung einschließlich versteckter Einträge liefern. Schema-Version und Änderungsstand getrennt speichern, Standardupdates berücksichtigen. Eigene Grenzen für Bausteine und vollständige Prompts setzen. |
| **Die Schlüsseldatei passt zu keinem bestehenden Leser.** DeepSeek erwartet `Name: Wert`, OpenRouter liest die ganze Datei. Für `kie.env` ist `KIE_API_KEY=Wert` vorgesehen. | Einen engen Leser für genau diese Variable und den vorgesehenen Pfad einsetzen. Mit einer künstlichen Datei einschließlich Leerzeilen und Anführungszeichen testen. [Schlüsselleser](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/auswertung.py:389) |
| **S4 verspricht lokale Weiterverwendung ohne Medienvertrag.** `mp4_info` verlangt für H3 unter anderem 24 fps und eine Tonspur. Eine gültige Cloud-MP4 kann stumm sein oder eine andere Bildrate haben. | Tatsächliche Maße, Dauer, Bildrate und Ton erfassen. Nur passende Folgeaktionen anbieten. [MP4-Prüfung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:1577) |

**P1 – Aussagekraft der Proben**

| Was die Probe verfehlt | Billigere, aussagekräftigere Korrektur |
|---|---|
| **P1/P3:** Beschriftete Bögen verraten die erwartete Wirkung. 5/6 bei zwei Nummern oder 4/4 aus zwei Vorlagen belegen wenig Übertragbarkeit. „Bildaufbau erhalten“ bestraft sogar einen gelungenen Makroeffekt. | Erst wenige relevante Kandidaten gegen dieselbe Basis und eine neutrale Kontrolle blind mischen. Gewinner mit neuem Motiv und neuer Nummer bestätigen. Bei Bearbeitungen Original und einfachen Vergleichsprompt mitzeigen, Etikett und Gesicht in Originalgröße prüfen. |
| **P2:** Nummer und Schrittzahl wechseln gleichzeitig. „One continuous shot, no cuts“ steht im Versuch, fehlt im vorgesehenen Satzbau. Fünf Standbilder trennen Zoom, Fahrt, Motivbewegung und kurze Schnitte kaum. `video_referenz` bekommt Optionen ohne eigene Probe. | Wenige Fahrten gegen „ohne Fahrt“ bei gleicher Nummer, Stufe und endgültigem Wortlaut prüfen. Den ganzen Clip ansehen, Vorder- und Hintergrundbewegung vergleichen. Erst danach Stufe oder Nummer einzeln wechseln. Freigabe je tatsächlich geprüfter Videoart. |
| **P4:** Ein billiges Bild je Modell und ein Edit belegen weder höhere Preisstufen noch einen Qualitätsgewinn gegenüber Qwen. Eine Guthabendifferenz ist bei paralleler Kontonutzung kein Einzelbeleg. | Mit einem Modell, einem Praxisbriefing und einer freigegebenen Bildvorlage beginnen. Lokal und Cloud blind vergleichen. Preisobergrenze vor jedem bezahlten Schritt gegen die 150 Credits prüfen. Fehlerfälle simulieren, tatsächliche Kosten nach Möglichkeit pro Task belegen. |

**P2 – Umfang und Reihenfolge**

- `einstellungen()` hängt am Studio-Polling alle 1,5 bis 4 Sekunden. Dort genügen Fähigkeiten und Katalogstand. Guthaben und Modellverwaltung separat laden. Der angekündigte Modellfilter ist in `gefiltert()` neu zu bauen. [Studio-Polling](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:2027)
- S1 kann mit Bild-Looks und zwei Bearbeitungsvorlagen starten. S3 braucht keinen fertigen Verwaltungsdialog. Ein geprüftes Bildmodell, zunächst ein Ergebnis und ein Cloud-Arbeiter reichen für die erste Abnahme. Freier JSON-Editor, weitere Modelle und Cloud-Video können warten.

### Fehlende Abnahmekriterien

- Bei 40 Credits Monatsrest und zwei gleichzeitigen Freigaben à 36 entsteht genau eine Reservierung. Die Wiederholung derselben Freigabe liefert dieselben IDs.
- Ein Absturz unmittelbar vor dem Versand, nach Anbieterannahme und nach Speichern der ID ergibt jeweils den vorgesehenen Zustand. Ein offener Abholfall ist auch nach 151 weiteren abgeschlossenen Aufträgen erreichbar.
- Bei zwei Ergebnissen und abgebrochenem zweiten Download holt der nächste Versuch nur das fehlende Ergebnis. Ein abgelaufener Downloadlink löst keine weitere Bestellung aus.
- Eine nach Bestätigung ausgetauschte Vorlage stoppt den Upload. Ein externer Redirect erhält keinen Schlüssel, ein internes Downloadziel keine Verbindung. Historische Prompt- und Pfadmarker aus der Vorlage erreichen den Anbieter nicht.
- Ein defektes Kostenbuch sperrt neue Ausgaben. Modellreset, Monatswechsel und Benutzeränderung während einer Abrechnung erhalten alle offenen Reservierungen.
- Ein Cloud-Start funktioniert bei ausgeschaltetem ComfyUI. Gegen eine alte Werkstatt endet er mit verständlichem Fehler und null lokalen Aufträgen.
- Bei gelöschtem, umbenanntem oder textgleichem Baustein stimmen Vorschau, Skill und gesendeter Prompt überein. Ein Katalogkonflikt erhält den Entwurf im zweiten Fenster.
- Ein lokaler Kaltlauf ohne abschließendes Satzzeichen sowie ein Cachetreffer innerhalb von zwei Sekunden erhalten die jeweils erwarteten Bilddaten und die ursprüngliche Begleitdatei.

## Teil 2 – Strittige Entscheidungen

1. **Anders.** Beim Neuanlegen den Zusatz einmal serverseitig zusammensetzen und Text samt Einzelteilen einfrieren. Wiederholungen lesen diese Fassung.
2. **Anders.** Die verblindete Sprachprobe entscheidet je Modell über den Wortlaut. Die Namen in der Oberfläche bleiben deutsch.
3. **Zustimmen.** Standardsatz und Nutzeränderungen lassen sich mit stabilen IDs und persistentem Änderungsstand unabhängig pflegen.
4. **Zustimmen für S1.** Bestehende Vorschläge enthalten Sonderverhalten. Stabile IDs reichen zunächst zum Ausblenden und Kopieren.
5. **Zustimmen zu denselben Medienarten.** Ein eigener Cloud-Einstieg verhindert, dass ältere Server den Anbieterwunsch still übergehen.
6. **Anders.** Geprüfte Modellprofile mit typisierten Optionen erlauben Bedienung über die Oberfläche und überprüfbare Kosten.
7. **Zustimmen zum einzelnen Preisknopf.** Er bestätigt ein konkretes Serverangebot. Ein bloßer Creditbetrag reicht dafür nicht.
8. **Zustimmen.** Bei unklarem Versand bleiben Kosten reserviert, bis eine Zuordnung oder eine bewusste weitere Beauftragung erfolgt.
9. **Anders.** Lokales Studio und bezahlter Cloud-Betrieb verdienen getrennte Baufreigaben. Beide haben eigene Abbruchkriterien.
10. **Anders.** Varianten anonymisieren und zufällig anordnen. Sascha bewertet die Finalisten, bevor die Bezeichnungen aufgedeckt werden.

## Teil 3 – Ideen nach erwarteter Wirkung

| Idee und erwarteter Gewinn | Aufwand | Billigste Probe | Zeitpunkt |
|---|---|---|---|
| **Referenzpaar für Behandlungen.** Ein Foto des korrekten Handgriffs und ein freigegebenes Teamporträt machen Haltung und Person über eine Kampagne wiedererkennbar. | Klein | Dasselbe Schultermotiv einmal frei und einmal mit dem Referenzpaar erzeugen. Hände, Blick und Person direkt vergleichen. | Jetzt als P3-Rezept |
| **Überschrift und Logo nach dem Rendern setzen.** Anzeigen bekommen exakte Schreibweise, Hausschrift und austauschbare Angebote. | Klein | Auf dasselbe Motiv zwei echte Überschriften setzen und bei Handybreite mit dem generierten Poster vergleichen. | Jetzt als P3-Gegenprobe |
| **Freigegebenes Startbild vor dem Video.** Sascha wählt Haltung, Hände und Bildaufbau, bevor mehrere Minuten Videorechnung anfallen. | Klein | Drei lokale Standbilder nebeneinander zeigen, nur den Favoriten fünf Sekunden animieren. | Jetzt in der Videoprobe |
| **Ruhige Kamerafahrt aus einem Praxisfoto.** Ein langsamer digitaler Schwenk oder Zoom hält Raum, Gesichter und Beschriftung für Website-Hintergründe stabil. | Klein | Aus einem Empfangsfoto einen Fünfsekundenclip mit vorhandenem ffmpeg bauen und blind mit H3 vergleichen. | Später |
| **Beschnittvorschau für Website, Feed und Story.** Vor dem Export wird sichtbar, wo Gesicht, Handgriff oder Platz für die Überschrift verloren gehen. | Klein | Auf ein bestehendes Motiv drei Formatmasken legen und einen gemeinsamen Fokuspunkt wählen. | Später |
| **Synchronisierte Detailansicht für Varianten.** Beim Wechsel bleiben Hände, Augen oder Etikett in derselben Vergrößerung. So fällt ein unbrauchbares Motiv schon bei der Auswahl auf. | Mittel | Vier vorhandene Varianten mit denselben drei Ausschnitten als Kontaktbogen bewerten. | Jetzt als Probenwerkzeug, Oberfläche später |

VERDICT: REVISE

### Claudes Antwort (Runde 1)

Die Spec ist jetzt **zweigeteilt** (Astra, Entscheidung 9: getrennte Baufreigaben): `SPEC-studio-bausteine.md` und
`SPEC-studio-cloud.md`. Die gemeinsame Fassung `SPEC-studio-look-cloud.md` gibt es nicht mehr; dieses Protokoll gilt für
beide.

**Übernommen – Cloud (alle acht P0):**
- Verbindliches **Angebot mit Kennung** statt „Credits bestätigt“; an Profil-Revision, Eingaben, Vorlagen (Pfad, Größe,
  SHA-256, Reihenfolge), Anzahl und Höchstbetrag gebunden; dieselbe Kennung bestellt nie zweimal; Strg+Enter holt nur das
  Angebot.
- **Reservierung in einer Transaktion**; freier Monatsrest zieht alle Reservierungen ab (wartend, laufend, unklar,
  Abholen offen); je `task_id` genau eine Buchung.
- **Versandbeginn vor `createTask` gespeichert**; eigener Aufruf ohne die Wiederholungen von `_cloud_anfrage`;
  Zustandstabelle mit Verhalten nach Neustart; `unklar` behält die Reservierung; Cloud-Aufträge liegen nicht in der
  Liste der letzten 150.
- **Typisierte, geprüfte Modellprofile** statt frei änderbarer Eingabe-Schablonen; Höchstpreis nur für in der Probe
  belegte Stufen; Meldung über Höchstpreis sperrt das Modell.
- **Uploads:** nur Dateien aus dem Angebot, Prüfung von Pfad und Prüfsumme direkt vor dem Upload, keine Netzpfade,
  neutraler Name, eingebettete Texte und EXIF entfernt.
- **Netz:** Aufrufe mit Schlüssel nur an zwei feste Hosts, Weiterleitungen dort abgelehnt; Ergebnisse ohne Schlüssel,
  jeder Sprung nur zu freigegebenen öffentlichen Hosts; feste Auswahl öffentlicher Auftragsfelder; Fehler nur als Codes
  mit deutschem Satz.
- **SQLite** für Angebote, Aufträge, Dateien, Buchungen; Einstellungen getrennt; beschädigter Bestand sperrt
  Bestellungen.
- **Ablage:** Name aus lokaler Auftragskennung und Ergebnisnummer; Begleitdatei zuerst und ausschließlich neu; Abgleich
  unterbrochener Veröffentlichungen beim Start.

**Übernommen – Passung zum Code (P1):** `zusatz` durch `_pruefen` (am Eintritt), `_meta` und `wiederAnfrage`; drei
Wiederholwege einzeln beschrieben und in der Abnahme; Abnahme über Bilddaten (RGBA) bzw. Bild- und Tonpakete nach
ComfyUI-Neustart statt Dateivergleich, dazu Graph-Vergleich im Test; ohne Zusatz kein ergänzter Punkt; eigener
Cloud-Einstieg (`/api/studio/cloud`), den alte Dienste ablehnen; `herkunft` bleibt Zeichenkette, neu `anbieter`,
`kosten_usd`, `cloud`; Teile mit damaligem Wortlaut statt Textsuche, „Früherer Baustein“ statt Erraten;
„Ausformuliert übernehmen“ leert die Auswahl; `formMerken`/`formEinrichten`/`vorschlaegeZeichnen` ausdrücklich genannt;
Schutz und Körpergrenze der schreibenden Routen; 409 mit Nachladen und erhaltenem Entwurf; Verwaltungskatalog mit
ausgeblendeten Einträgen; `schema` und dauerhafter `stand`; eigene Grenze für lange Vorlagen (8.000 Zeichen); enger
Schlüsselleser; Medienvertrag für Cloud-Videos (S4).

**Übernommen – Proben:** Verblindung mit Zufallskennung, neutraler Kontrolle und Wiederholung der Basis; zweistufig
(Sichtung, Bestätigung mit neuem Motiv und neuer Nummer); gruppenabhängiges Erhalt-Kriterium (Makro darf den Ausschnitt
ändern); Sascha bewertet die Finalisten vor dem Aufdecken; P2 mit einem Faktor je Stufe, Kontrolle „ohne Kamerasatz“,
endgültigem Satzbau, Freigabe je geprüfter Art (`video_referenz` gestrichen); P3 mit einfachem Vergleichsprompt als
Kontrolle; Cloud-Probe beginnt mit einem Modell, belegt Credits je Auftrag, enthält einen verblindeten
Qualitätsvergleich lokal gegen Cloud und ein Abbruchkriterium.

**Übernommen – Entscheidungen:** 1 (Server setzt zusammen und friert ein; zwei Eingabeformen „neu“ und „eingefroren“),
2 (Sprache je Probe), 5, 6, 7, 9, 10. Bestätigt: 3, 4, 8.

**Übernommen – Ideen:** „Behandlung nach Foto mit Teamporträt“ als Vorlagen-Kandidat; „Überschrift nachträglich
setzen“ als Gegenprobe (ersetzt die Poster-Vorlage); „Startbild erst freigeben“ in P2; Kontaktbogen mit gleichen
Detailausschnitten als Probenwerkzeug. Als spätere eigene Vorhaben vermerkt: Kamerafahrt aus einem Foto ohne KI,
Beschnittvorschau, Detailansicht mit gehaltenem Ausschnitt in der Oberfläche.

**Angepasst statt wörtlich übernommen:**
- „Den ganzen Clip ansehen“: Claude kann keine Videos abspielen. Stattdessen dichter Standbildstreifen (13 Bilder),
  getrennte Bewegungsmessung für Bildrand und Bildmitte, und Sascha sieht die Finalisten als ganze Clips.
- Freies Bearbeiten von Modellprofilen in der Oberfläche entfällt (Saschas Wunsch „alles anpassen“ gilt damit für
  Bausteine, Vorlagen, Grenzen und Sichtbarkeit, nicht für Preise und Eingabefelder der Cloud-Modelle). Ein geführter
  Weg „Modell hinzufügen“ steht als offene Scheibe C7 in der Cloud-Spec; die Entscheidung liegt bei Sascha.
- Scheiben verkleinert: S1a (Bild), S1b (Video), S2 (Verwaltung); Cloud S3a (ein Modell, neues Bild), S3b, S4.

## Runde 2 — Codex (Astra max, gleicher Thread, 23:09–23:18 Uhr)

## [SPEC-studio-bausteine.md](/C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-studio-bausteine.md)

| Prio | Offener Befund | Korrektur |
|---|---|---|
| P0 | Ein ausgeschriebener Look und derselbe Look aus Bausteinen können denselben ComfyUI-Graphen ergeben. Der Cache liefert dann die Datei mit dem falschen Rezept. Im Zwei-Sekunden-Fenster kann `_rechnen` sogar ihre Begleit-JSON ersetzen. | Vorhandene Begleitdateien exklusiv schützen. Bei gleichem Renderprompt, aber unterschiedlichem Rezept die Speicherung anhand des Rezeptinhalts unterscheiden. Beide Fälle testen. [Cachepfad](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4729) |
| P1 | „Wiederholen“ besitzt den fertigen Zusatz. „Nochmal“ und „Variation“ senden nur `teile` und `eigen`. Nach Änderung von Satzbau, Gruppenreihenfolge oder Position kann daraus ein anderer Prompt entstehen. A1 erlaubt vorn/hinten, A2 legt hinten fest. | Den tatsächlich eingesetzten Renderprompt einfrieren und bei allen drei Wiederholwegen übernehmen. Einen Wechsel der Satzbauversion in die Abnahme aufnehmen. |
| P1 | „Mit Änderungen“ kann einen gelöschten Baustein behalten und zugleich einen neuen wählen. Für diese Mischung fehlt die Eingabeform. Außerdem kann sich der Wortlaut einer aktuellen ID zwischen Vorschau und Absenden ändern. | Je Gruppe aktuelle ID oder historischen Teil zulassen. Aktuelle IDs gegen den angezeigten `stand` auflösen. „Ausformuliert übernehmen“ leert auch `eigen`. |
| P1 | Die Sperre am Eintritt von `_pruefen` erreicht `folge_neu` nicht. `_folge_pruefen` baut vorher ein neues Dictionary und lässt `zusatz` weg. Der verlangte Fehler bliebe aus. | Das Feld direkt am Eintritt von `folge_neu` beziehungsweise `_folge_pruefen` ablehnen. [Szenenprüfung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3973) |
| P1 | Die Verwaltung akzeptiert Vorlagen mit 8.000 Zeichen. Ein gespeicherter Prompt mit 6.001 Zeichen scheitert beim Erstellen. | Für speicherbare und ausführbare Vorlagen dieselbe Promptgrenze verwenden. [Auftragsprüfung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3170) |
| P1 | **Bildprobe:** Die identische Basis verrät sich als Bildpaar. `Look: a photograph.` kann selbst sichtbar wirken. Dieselben Bilder nach einem Kontrollfehler so lange neu zu mischen, bis die Zuordnung gelingt, begünstigt das gewünschte Ergebnis. | Eine Basis als Referenz zeigen, anonymisierte Raster ohne Prompt-Metadaten bewerten und Kontrollfehler protokollieren. Eine Wiederholungsprobe bekommt vorher festgelegte neue Beispiele. |
| P1 | **Videoprobe:** P2 prüft vor allem Fahrten, S1b verspricht auch H3-Looks. Zwei Look-Fälle bei „Aus Bild“ belegen keine Freigabe für „Aus Text“. Eine Mitfahrt hinter einer gehenden Person lässt sich am leeren Empfang nicht beurteilen. | Je Videoart nur tatsächlich geprüfte Bausteine freigeben. Für jede Fahrt ein geeignetes Motiv und einen Kontrollclip mit gleicher Nummer und Stufe verwenden. |
| P1 | **Vorlagenprobe:** Für „in 3 von 4 besser“ fehlen gepaarte Kontrollen. Geplant sind vier Ergebnisse, aber nur zwei Vergleichsbilder je Rezept. | Beide Prompts mit denselben zwei Eingaben und denselben zwei Nummern rechnen. Das ergibt 56 generierte Bilder für sieben Rezepte. |
| P2 | Die Zusammenführung filtert ausgeblendete Einträge, bevor sie eigene hinzufügt. Ein ausgeblendeter eigener Baustein kann wieder erscheinen. Nach „Mit Standard neu beginnen“ kann auch `naechste_nummer` alte IDs erneut vergeben. | Sichtbarkeit zuletzt anwenden und eigene IDs über einen Neubeginn hinweg eindeutig halten. |

**Streichen:** Das zweite Rendern der identischen Basis ist entbehrlich. Die Sechs-Bausteine-Hürde sollte außerdem keine bestandenen Bearbeitungsvorlagen oder Kamerafahrten blockieren.

## [SPEC-studio-cloud.md](/C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-studio-cloud.md)

| Prio | Offener Befund | Korrektur |
|---|---|---|
| P0 | Eine beobachtete Abbuchung belegt keinen zukünftigen Höchstpreis. Die Modellsperre greift erst nach der Überschreitung und laut C4 nur für neue Angebote. Dasselbe Problem betrifft die 150 Credits in C0. | Für ein hartes Limit eine vom Anbieter garantierte Preisbindung oder Ausgabengrenze verlangen. Andernfalls braucht es die ausdrückliche Zustimmung zu einer Schätzgrenze. Eine Sperre muss auch ungesendete Aufträge erfassen. |
| P0 | `unklar` lässt sich ohne Beleg als „nicht ausgeführt“ abschließen. Wurde der Auftrag berechnet, gibt die Werkstatt denselben Monatsrest erneut frei. Bei erfolgreicher Berechnung und gescheitertem Download kann die Buchung zudem in den falschen Monat rutschen. | Ohne Nachweis der Nichtberechnung den Höchstbetrag auf die lokale Auftrags-ID buchen oder reserviert halten. Anbieterbelastung unabhängig vom Download abrechnen und eine später zugeordnete `task_id` genau einmal verrechnen. |
| P0 | Tabelle und Absturztest widersprechen sich. Nach dauerhaftem `senden`, aber noch vor dem HTTP-Aufruf, ist der Neustartfall bereits `unklar`. Zudem erzeugt `server.main` die Werkstatt vor dem exklusiven Binden des Ports. Ein zweiter Start kann dadurch zu früh einen Wiederanlauf beginnen. | Erst den alleinigen Dienstbetrieb sichern, dann Arbeiter starten. Aufträge atomar beanspruchen. Abstürze unmittelbar **vor und nach** dem Speichern von `senden` getrennt testen. [Startreihenfolge](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/server.py:522) |
| P0 | Die Bestellung prüft Grenzen in SQLite, während Ein/Aus und Grenzwerte in einer separaten JSON geändert werden. Eine später verschwundene Datenbank kann `sqlite3.connect` außerdem als leeren Erstbestand neu anlegen. | Einstellungsänderung und Reservierung serialisieren. Nach der Erstinitialisierung eine vorhandene Datenbank verlangen. Bereits bestellte Angebots-IDs auch nach Ablauf oder Abschalten auf dieselben Aufträge auflösen. |
| P0 | Pfad und SHA-256 belegen die Identität einer Datei, aber keine bewusste Auswahl für den Upload. Ändert sich Vorlage zwei, kann Vorlage eins schon übertragen sein. Erneutes Öffnen nach der Hashprüfung lässt einen Dateiaustausch zu. | Nur Bibliotheksdateien unter der realen Studio-Wurzel oder ausdrücklich gewählte externe Dateien zulassen. Den ganzen Satz vor dem ersten Upload größenbegrenzt prüfen und genau die geprüften Bytes bereinigen und senden. [Vorlagenannahme](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3079) |
| P0 | Die Metadatenregel lässt Lücken. JPEG kann weitere Vorschaubilder enthalten, WebP private Blöcke und PNG ein beschreibendes Farbprofil. Entfernte EXIF-Orientierung kann ein Foto drehen. `vorlage-1.png` passt auch nicht zu unveränderten JPEG-Bytes. | S3b zunächst auf geprüfte statische Studio-PNGs begrenzen. Weitere Formate erst mit ausdrücklich erlaubten Blöcken, korrekter Orientierung, Alpha, MIME-Typ sowie Byte- und Pixelgrenzen freigeben. `png_lesen` ist für kleine Masken ausgelegt. [PNG-Leser](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:554) |
| P0 | „JSON ohne Medium → nachladen“ unterscheidet eigene und fremde Belege nicht. `_anlegen_exklusiv` verschluckt eine Kollision. Fehlt die JSON eines fertigen Cloud-Bildes später, kann `_info` es weiterhin als lokal kennzeichnen. | Zielpfad, Auftrag, Ergebnisindex und Prüfsumme vor Veröffentlichung in SQLite festhalten. Beim Start nur eigene offene Veröffentlichungen abgleichen. `_info` muss bekannte Cloud-Dateien auch bei defekter JSON erkennen. [Bibliotheksleser](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2954) |
| P1 | C3 nennt für die Eingaben nur eine Prüfsumme. Daraus kann der Arbeiter nach einem Neustart weder Prompt noch Profilparameter rekonstruieren. „Prompt samt Zusatz“ lässt zusätzlich offen, wer den Look bereits angehängt hat. | Beim Angebot Grundprompt, eingefrorenen Zusatz, endgültigen Anbieterprompt und vollständige Profilparameter speichern. Der Arbeiter verwendet diese gespeicherte Fassung. |
| P1 | `abholen` bedeutet sowohl „Erfolg bekannt, Download fehlt“ als auch „Abfragefrist abgelaufen, Ergebnis unbekannt“. Für `wartet` und `hochladen` behauptet der Abbruchtext bereits eine kostenpflichtige Ausführung. | Vor Versand atomar stornieren und freigeben. Bei bekannter ID zwischen „Status erneut abfragen“ und „fertige Datei laden“ unterscheiden. |
| P1 | Die getrennte Datenbank ist noch nicht vollständig an die Werkstatt angebunden. `rasterZeichnen` filtert neue Zustände aus, der Skill behandelt `laden` als beendet, `verschieben` aktualisiert nur `self.auftraege`. | Cloud-IDs, Ergebnisdateien und Aktionen in UI und Skill ausdrücklich abbilden. Verschieben und Papierkorb im Cloud-Dateibestand nachführen, damit der Wiederanlauf absichtlich entfernte Ergebnisse respektiert. [Raster](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/web/studio.js:1356) · [Verschieben](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4192) |
| P2 | C0 erzwingt bei drei Bildpaaren jeweils einen Sieger. Selbst zwei unbrauchbare Handdarstellungen liefern so eine Präferenz. Wann diese den Bau auslöst, bleibt offen. | „Gleichwertig“ und „beide unbrauchbar“ zulassen. Den für die Baufreigabe nötigen Vorteil je Praxismotiv vor der Sichtung festlegen. |

**Streichen:** Die Ausnahme „mehrere Bilder je Task zum Festpreis“ hat in S3b weder eine eindeutige Kostenaufteilung noch einen passenden Abnahmetest. Ein Task je bestelltem Bild genügt. Preisbeispiele anderer Modellversionen können ebenfalls entfallen.

**Neue Idee:** Bei verworfenen Ergebnissen einen Ausschussgrund wie „Handgriff“, „Identität“ oder „Etikett“ erfassen. Das zeigt, für welche Praxisaufgaben Cloud-Credits tatsächlich ein verwendbares Motiv kaufen. Aufwand klein. Billigste Probe sind zwölf vorhandene Bilder mit je einem Urteil.

BAUSTEINE: REVISE
CLOUD: REVISE
VERDICT: REVISE

### Claudes Antwort (Runde 2)

Alle Befunde übernommen, keiner abgelehnt. Beide Dokumente sind neu gefasst („Entwurf nach Astra-Runde 2“).

**Bausteine:**
- P0 Zwischenspeicher: Aufträge mit Zusatz bekommen am Speicherknoten `werkstatt_rezept` (Prüfsumme des eingefrorenen
  Zusatzes; Muster `werkstatt_auftrag`), damit gleicher Text aus anderem Rezept eine eigene Datei mit eigener
  Begleitdatei ergibt. `_rechnen` ersetzt nie eine vorhandene Begleitdatei. Beide Fälle in Tests und Abnahme.
- Der fertige Text wird samt `stelle` und `fassung` eingefroren; „Nochmal“/„Variation“ schicken ihn wörtlich. Ein
  Wechsel von Satzbau, Reihenfolge oder Stelle ändert alte Aufträge nicht (Test).
- Eine Eingabeform „Auswahl“ je Gruppe mit aktueller Kennung **oder** früherem Teil, geprüft gegen den angezeigten
  Katalogstand (409 bei Abweichung). „Ausformuliert übernehmen“ leert auch den eigenen Zusatz.
- Ablehnung zusätzlich am Eintritt von `folge_neu`/`_folge_pruefen`.
- Vorlagen-Text mit derselben Grenze wie der Prompt (6.000 Zeichen, dieselbe Konstante); Prompt + Zusatz ebenfalls.
- Bildprobe: Basis offen als Referenz, neu gebaute Rasterbilder ohne Dateiköpfe, Kontrollfehler gezählt statt neu
  gemischt, Wiederholung nur mit vorher festgelegtem Ersatzmaterial; zweite identische Basis gestrichen.
- Videoprobe: je Fahrt ein geeignetes Motiv (drittes Startbild für die Mitfahrt), Kontrollclip je Motiv mit gleicher
  Nummer und Stufe, Freigabe nur je geprüfter Art; Look-Gruppen bei Videos gestrichen.
- Vorlagenprobe gepaart (56 Bilder).
- Sichtbarkeit zuletzt angewendet; eigene Kennungen mit Zufallsteil, nie wiederverwendet.
- Die Sechs-Bausteine-Hürde gilt für P1 und P2 zusammen und blockiert die Vorlagen nicht (eigene Scheibe V).

**Cloud:**
- „Höchstbetrag“ ist jetzt „Schätzbetrag“: Die Grenzen sind Schätzgrenzen, hart begrenzt nur das Guthaben; das steht
  als nötige Zustimmung Saschas im Ziel. Preisabweichung sperrt das Modell und hält ungesendete Aufträge an. Auch die
  150 Credits der Probe sind als Plan mit Abbruchregel beschrieben.
- `unklar` wird nie ohne Beleg freigegeben; „Als berechnet verbuchen“ und spätere Zuordnung ergeben genau eine Buchung;
  gebucht wird mit der Annahme durch kie.ai, Monat = Monat des Versandbeginns.
- Zustandstabelle korrigiert (Absturz vor bzw. nach dem Speichern von `senden` getrennt); Arbeiter startet erst nach dem
  Binden des Ports und mit ausschließlicher Dateisperre; Aufträge werden in einer Transaktion beansprucht.
- Einstellungen in derselben SQLite-Datenbank; Datenbank nur ausdrücklich angelegt, mit Merkdatei; fehlt sie danach,
  sind Bestellungen gesperrt; bestellte Angebote liefern auch nach Ablauf dieselben Aufträge.
- Vorlagen nur aus der Studio-Wurzel oder ausdrücklich gewählt; ganzer Satz zuerst im Arbeitsspeicher geprüft und
  bereinigt, dann genau diese Bytes gesendet.
- S3b nur PNG, blockweise neu geschrieben mit fester Liste erlaubter Blöcke; JPEG/WebP später.
- Tabelle `dateien` vor der Veröffentlichung; Abgleich nur eigener offener Einträge; `_info` erkennt Cloud-Dateien auch
  ohne Begleitdatei; Namenskollision ergibt neuen Namen; Verschieben und Papierkorb führen die Tabelle nach.
- Angebot speichert Grundprompt, eingefrorenen Zusatz, endgültigen Anbietertext und alle Profilparameter.
- Zustände `offen` (Frist abgelaufen) und `abholen` (Erfolg bekannt) getrennt; `storniert` vor dem Versand.
- Auftragsleiste, Skill-Befehle und Zustände für Cloud ausdrücklich beschrieben.
- Probe: Urteile „gleichwertig“ und „beide unbrauchbar“ zugelassen, Schwelle vorher festgelegt (Cloud besser in
  mindestens 4 von 6 Paaren).
- Gestrichen: mehrere Ergebnisse je Anbieter-Auftrag; Preisbeispiele anderer Modellversionen.
- Idee „Ausschussgrund erfassen“ als späteres kleines Vorhaben vermerkt.

## Runde 3 — Codex (Astra max, gleicher Thread, 23:25–23:34 Uhr)

## [Bausteine](/C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-studio-bausteine.md)

**Die Proben P1–P3 können beginnen.** Für die kurzen Läufe ist kein Produktcode nötig. Für längere Läufe gilt Saschas Zeitfreigabe.

| Prio | Offener Befund und Korrektur |
|---|---|
| P1 | `werkstatt_rezept` wirkt am Speicherknoten. Aber „Empfang“ und „Empfang.“ ergeben mit demselben hinten angefügten Zusatz denselben Renderprompt und dieselbe Prüfsumme. Eine Datei erhält damit den falschen Grundprompt. → Grundprompt und eingefrorenen Zusatz gemeinsam hashen, vor dem ersten ComfyUI-Aufruf setzen und beim Nachspeichern beibehalten. [Speicherweg](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4722) |
| P1 | `_ausgaben` akzeptiert jeden vorhandenen Cachepfad. Wurde der Dateiname nach dem Verschieben neu belegt, kann „Nochmal“ das falsche Medium liefern. → Vor Übernahme die gespeicherte Ergebnisidentität prüfen und bei Abweichung erneut speichern. [Ausgabeprüfung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:5092) · [Dokumentierte Namenswiedervergabe](/C:/Workstation/Werkzeuge/KI-Zentrale/STUDIO.md:905) |
| P1 | Der Katalogstand enthält Nutzerzähler und Standardkatalog. Ändert sich allein der Satzbau oder die Position, kann ein offenes Fenster weiter die alte Vorschau zeigen. → Satzbaufassung und Position in `stand` aufnehmen, Auswahl aus genau diesem Stand auflösen und einen erkennbaren Katalogkonflikt zurückgeben. `erzeugen` verwendet 409 bereits für ComfyUI-Fehler. [Auftragseingang](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:3855) |
| P1 | Für gespeicherte Vorlagen bleibt offen, wie ihre `Auswahl` später gültig wird. Schon das Speichern erhöht `stand`. Nach Löschen einer eigenen ID lässt sich ihre Gruppe aus `eigen.…` nicht rekonstruieren. → Gruppe, ID, Name und Wortlaut je Teil speichern und beim Einsetzen als aktuelle ID oder früheren Teil mit dem angezeigten Stand senden. |
| P2 | Den Cachetest auf derselben ComfyUI-Instanz mit gleicher Variationsnummer fahren. Zwei verschiedene Ausgabedateien entstehen sonst schon durch den Prozesszusatz `-2`. Eine vollständig leere Auswahl ebenfalls gegen den Altgraphen prüfen. [Dateipräfix](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4677) |
| P2 | Vor der Bewertung Tempo und Schnitte getrennt von der Kamerafahrt abfragen. Für eine ungültige P1-Kontrollgruppe entweder vier Ersatzfälle vorab festlegen oder die Gruppe verwerfen. Motiv (d) mit Nummer 44 allein trägt keine 3-von-4-Entscheidung. |

## [Cloud](/C:/Workstation/Werkzeuge/KI-Zentrale/SPEC-studio-cloud.md)

**C0 kann vorbereitet werden.** Der Live-Teil kann nach Saschas ausdrücklichem Ja zur Schätzgrenze mit einer freigegebenen, bereits bereinigten Test-PNG beginnen. Auch absichtlich fehlerhafte `createTask`-Aufrufe mit gültigem Schlüssel als potenziell bezahlt zählen. Fehlt eine Kostenmeldung, vor dem nächsten Kauf anhalten.

| Prio | Offener Befund und Korrektur |
|---|---|
| P0 | C3 prüft „schon bestellt“ vor der Transaktion. Zwei Fenster können beide „nein“ lesen. Ein bereits ausgestelltes Angebot bleibt nach einer Modellsperre ebenfalls einlösbar. → Einlösung, Sperrprüfung und Reservierung in dieselbe Schreibtransaktion legen, `(Angebot, Position)` eindeutig machen und nach einer Preiserhöhung ein neues Angebot bestätigen lassen. |
| P0 | Bei Bestellung gibt es noch keinen Versandmonat. Am 31. reservierte Aufträge können am 1. auf einen bereits ausgeschöpften Monat treffen. → Zunächst im Bestellmonat reservieren und beim Übergang zu `senden` die Reservierung atomar in den Versandmonat übertragen. Fehlt dort Deckung, bleibt der Versand angehalten. |
| P0 | C4 verlangt Buchung bei Annahme, führt `laeuft` und `offen` trotz gespeicherter `task_id` aber als reserviert. Eine kostenlose Fehlermeldung in C0 belegt außerdem keine spätere Erstattung. → Bei Annahme genau eine Buchung aktualisieren, Anbieter-ID eindeutig zuordnen und spätere Belastungen oder Erstattungen anhand des konkreten Auftrags verrechnen. |
| P0 | PNG-Blockliste und CRC garantieren keinen gültigen Bildstrom. Zusatzbytes in übernommenen Blöcken können den Upload erreichen. → S3b auf statische 8-Bit-RGB/RGBA-PNGs begrenzen, Blocklängen und Reihenfolge prüfen, `IDAT` auf exakt die erwartete Zeilenmenge begrenzt entpacken und sauber neu schreiben. [Vorhandener Maskenleser](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:554) |
| P0 | Die Dateiauswahl merkt externe Pfade pro Dienstlauf. Damit lässt sich die in C5 verlangte Freigabe **in diesem Formular** nicht belegen. → Die native Auswahl an Formular und Angebot binden. Für Ergebnisdownloads zusätzlich HTTPS bei jedem Weiterleitungsschritt verlangen. [Dateiauswahl](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4233) |
| P1 | Nur den Cloud-Arbeiter später zu starten schützt die lokalen Aufträge beim Zweitstart nicht. `Studio.__init__` markiert laufende Aufträge als abgebrochen und schreibt den Bestand schon vor dem Portbinden. → Den Port vor `Werkstatt(cfg)` exklusiv binden und den Cloud-Wiederanlauf erst unter gehaltener Dateisperre starten. [Dienststart](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/server.py:522) · [Bestandsschreibung](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:2312) |
| P1 | Beim Absturz zwischen Verschieben oder Papierkorb und SQLite-Änderung bleibt der alte Pfad bestehen. Der Startabgleich betrachtet nur `geplant`. → Auch diese Dateiaktionen vorher vermerken und anhand von Auftrag und Medienprüfsumme abschließen. [Dateiaktionen](/C:/Workstation/Werkzeuge/KI-Zentrale/werkstatt/studio.py:4158) |
| P2 | Im verblindeten C0-Vergleich kann Sascha „Cloud besser“ vor der Aufdeckung nicht auswählen. → Links oder rechts, gleichwertig oder beide unbrauchbar erfassen und erst danach dem Anbieter zuordnen. |

BAUSTEINE: REVISE
CLOUD: REVISE
VERDICT: REVISE

### Claudes Antwort (Runde 3) und Ergebnis

Alle Befunde der Runde 3 sind eingearbeitet, keiner abgelehnt:

- **Bausteine:** Prüfsumme `werkstatt_rezept` über Grundprompt **und** Zusatz, vor dem ersten ComfyUI-Aufruf gesetzt;
  Prüfung eines übernommenen Cachepfads gegen das Rezept in der Begleitdatei; `stand` enthält Satzbaufassung und
  Stelle, Ablehnung beim Auftrag über den eigenen Fehlercode `katalog_geaendert`; eigene Vorlagen speichern den Zusatz
  als Teile mit Gruppe, Kennung, Name und Wortlaut; leere Auswahl gilt als „kein Zusatz“; Cachetest auf derselben
  ComfyUI-Instanz; vier vorher festgelegte Ersatzfälle für eine ungültige Kontrollgruppe; Tempo und Schnitte getrennt
  abgefragt.
- **Cloud:** Einlösung, Sperrprüfung und Reservierung in einer Schreibtransaktion, `(Angebot, Position)` eindeutig,
  neues Angebot nach Sperre oder Preisänderung; Reservierung im Bestellmonat, Übertrag in den Versandmonat beim Übergang
  zu `senden`, sonst `angehalten`; `laeuft` und `offen` zählen als berechnet, eine Buchung je Auftrag, Erstattungen nur
  anhand der Meldung zum einzelnen Auftrag; PNG wird entpackt, geprüft und neu gepackt (nur 8 Bit RGB/RGBA, statisch);
  Vorlagen nur aus der Studio-Wurzel; `https` bei jedem Sprung; Port vor `Werkstatt(cfg)`; Verschieben und Papierkorb
  vorher vermerkt; verblindetes Urteil links/rechts; Fehleraufrufe in C0 zählen als möglicherweise bezahlt.

**Ergebnis nach MAX_ROUNDS=3: kein „APPROVED“** – weder für die Bausteine noch für die Cloud. Das ist kein Streit in
der Sache (Claude hat alle Punkte übernommen), sondern ein offener Stand: Die Einarbeitung der Runde 3 ist nicht mehr
gegengelesen.

- Astra zur ersten Stufe: „Die Proben P1–P3 können beginnen“ und „C0 kann vorbereitet werden“.
- **Bausteine:** In Runde 3 kein P0 mehr. Weiter ohne APPROVED: Proben starten nach Saschas Ja zur Dauer; das
  Diff-Review nach dem Bau von S1a prüft die Punkte der Runde 3 ausdrücklich mit.
- **Cloud:** In Runde 3 noch fünf P0 (alle eingearbeitet). Weil es um Geld geht: **keine Baufreigabe für S3a ohne ein
  neues Gegenlesen** der jetzigen Fassung. Die Probe C0 braucht vorher Saschas Ja zu Kosten und Schätzgrenze.

Dauer der Runden: 10½, 9 und 9 Minuten (Stufe max).


## Vorbereitung Runde 4 — Head-KI (Gemini, 01.12.2026)

Sascha hat am 01.12.2026 grünes Licht für das Prinzip **Schätzgrenzen + Vorkasse-Guthaben** gegeben und beauftragt, die
realen Befunde aus C0 und dem Body-Scan-Reel (29.11.2026) sowie die Rücksprache-Punkte von Fable (`high`) und Astra
(`xhigh`) in `SPEC-studio-cloud.md` einzuarbeiten und Runde 4 bis `APPROVED` zu fahren:

1. **Variable Token-Preise (`preis_art: "fest" | "bis_zu"`):** GPT Image 2.6 kostete in C0 auf identischer Stufe `1,45`,
   `7,74` und `7,73` Credits (im Reel `8,73` und `12,26`). Das Profil führt jetzt `schaetzung_credits` (Anzeige) und
   `obergrenze_credits` (`reservier_betrag` für Limits, Reservierung und Sperrschwelle `sperr_credits`). Bei `success`
   wird die Buchung auf den echten `creditsConsumed`-Wert nachgeführt und die Differenz im Monatsrest frei.
2. **Buchungszeitpunkt je Modell (`buchung_ab: "annahme" | "abschluss"`):** Kling 4.0 bucht bei Annahme (`task_id`),
   während GPT Image, Nano Banana, Seedream und Seedance 2.5 erst bei Fertigstellung buchen (`creditsConsumed` ist
   während `laeuft`/`offen` noch `0`/`null`). Bei `"abschluss"` bleibt die Buchung während `laeuft` und `offen` deshalb
   zwingend `reserviert` in voller Höhe von `reservier_betrag` (niemals vorzeitig `0`) und wird erst bei `success` /
   `fail` finalisiert. Bei `"annahme"` warnt das Angebot ausdrücklich vor Nicht-Erstattung bei Abbruch.
3. **Modellabhängige Abfragefrist (`frist_sekunden` im Profil, getrennt von `angebot_minuten = 10`):** Widerspruch
   zwischen C0-Abschnitt (20+ min) und C4 (10 min) beseitigt; Standard 25 min Bild / 40 min Video, je Modell
   überschreibbar; aus `offen` fragt „Stand abfragen“ jederzeit dieselbe `task_id` ohne Neubestellung ab.
4. **C0-/Reel-Details:** `ergebnis_hosts: ["tempfile.aiquickdraw.com"]`, `ergebnis_max_mb` Bild auf 80 MB angehoben,
   `format_mit_startbild: "adaptive"` für Seedance 2.5, S4 präzisiert auf die im Reel geprüften Kling-4.0-Keyframe-Stufen
   (3 s / 5 s mit `first_frame_url` und optional `last_frame_url`).


## Runde 4 — Codex (`gpt-6.2-astra`, `xhigh`, Thread `01a2311c-6317-7ee3-b1f3-412e53f5c934`, 01.12.2026)

Bestätigt als gelöst: atomare Einlösung, Monatsübertrag, volle Reservierung bei `abschluss` während `laeuft` und `offen`, Nachholen derselben `task_id` nach Neustart, Seedance-`adaptive`, exklusives Portbinden vor `Werkstatt(cfg)`.

Offene Befunde aus Runde 4 (`VERDICT: REVISE`):
- **P0-1 (Modellsperre & `angehalten`):** Nach einer Modellsperre könnte ein altes Angebot bei unveränderter `revision` wieder einlösbar werden; `angehalten`-Aufträge ließen sich nach Preiserhöhung zum alten Betrag fortsetzen.
- **P0-2 (`unklar`-Zuordnung):** Lokale Eindeutigkeit einer manuell zugeordneten `task_id` beweist nicht die Zugehörigkeit; eine fremde Aufgabe mit `fail`/`0` Credits könnte die Reservierung eines bezahlten Auftrags freigeben.
- **P0-3 (Kling `fail` mit `creditsConsumed: null`):** Könnte einen bereits belegten höheren Annahmebetrag auf den niedrigeren `reservier_betrag` zurücksetzen.
- **P1-1 (`C6` Nachladen bei `entfernen_geplant`):** Papierkorb entfernt erst das Medium, dann die JSON; Nachladen bei `entfernen_geplant` würde das entfernte Medium wiederherstellen.
- **P1-2 (`C6` Verzeichnisverknüpfungen):** Projektliste folgt Windows-Verzeichnisverknüpfungen; Schreibziel könnte außerhalb der realen Studio-Wurzel landen.
- **P1-3 (`C5` PNG-Neuverpackung):** Ungültiger Zeilenfilter (`> 4`) oder unvollständiges `zlib`-Ende (`eof`/`unused_data`) würde Längenprüfung bestehen; RGB-PNG mit `tRNS` verlöre sichtbare Transparenz.
- **P1-4 (Kaufdialog):** „Bis zu 40 Credits bestellen“ verspricht am Knopf einen Höchstpreis.
- **P1-5 (C0-Qualitätstor):** Technischer Lauf C0 und Saschas Qualitätsentscheidung (4-von-6-Blindurteil entfiel, da Zuordnung bekannt) trennen.
- **Hinweis Bildfrist:** Widerspruch zwischen „mindestens 20 Minuten“ (C0) und `600` s (C2) bereinigen.

### Antwort Head-KI (Vorbereitung Runde 5, 01.12.2026)

Alle Punkte vollständig in `SPEC-studio-cloud.md` eingearbeitet:
1. **P0-1 gelöst (C2/C3):** Modellsperre setzt alle offenen Angebote dieses Modells in derselben Transaktion dauerhaft auf `entwertet = 1`. Nach einer Preiserhöhung ist direktes Fortsetzen aus `angehalten` gesperrt; stattdessen löst ein neues Ersatz-Angebot (`ersetzt_auftrag_id`) bei Bestätigung in einer Schreibtransaktion die alte `angehalten`-Reservierung (`storniert`/`frei`) ab und prüft die neue Obergrenze gegen Auftrags- und Monatsdeckel.
2. **P0-2 gelöst (C4):** Vor jeder Entlastung unter `reservier_betrag` aus `unklar` muss `recordInfo` Modellkennung, Zeitfenster (`[senden_zeit - 60 s, senden_zeit + 900 s]`) und gesendete Eingabeparameter (Prompt + Upload-Anzahl) belegen; bleibt die Zuordnung unbelegt/mehrdeutig, gilt `berechnet = max(reservier_betrag, creditsConsumed || 0)` (niemals Freigabe auf `0`).
3. **P0-3 gelöst (C4):** `belegte_credits` speichert die höchste belegte Anbieterbelastung; liefert ein späteres `fail` oder `recordInfo` `creditsConsumed: null`, bleibt `belegte_credits` erhalten (Rückfall auf `reservier_betrag` nur ohne jeden bisherigen Betragsbeleg).
4. **P1-1 gelöst (C6):** Nachladen fehlender Medien ausschließlich bei `geplant`, nie bei `verschieben_geplant` oder `entfernen_geplant`; getrennte Fortschrittsmerker (`medium_erledigt`, `json_erledigt`) mit SHA-256-Schutz gegen Überschreiben/Löschen neu belegter Pfade.
5. **P1-2 gelöst (C3/C6):** `os.path.realpath`-Prüfung des Projekt-/Ziel-/Papierkorbordners gegen `os.path.realpath(studio_ordner)` vor Angebot, Veröffentlichung, Verschieben, Papierkorb und Wiederanlauf.
6. **P1-3 gelöst (C5):** `zlib.decompressobj()` mit Prüfung auf exakte Länge, `eof == True`, `unused_data == b""` und Zeilenfilterbyte `0..4` je Zeile; RGB-PNG mit gültigem 6-Byte-`tRNS` wird verlustfrei nach 8-Bit-RGBA gewandelt (fehlerhafte `tRNS`/Palette/16-Bit abgelehnt).
7. **P1-4 gelöst (C7):** Bestellknopf bei `bis_zu` heißt jetzt ausdrücklich `„Bestellen · 40 Credits reserviert (tatsächliche Kosten können höher liegen)“`.
8. **P1-5 & Bildfrist gelöst (C0/C2/Scheiben):** C0 als technischer Lauf erledigt geführt, ausdrückliches Qualitäts-Go (bzw. Verzicht auf neuen Blindvergleich) durch Sascha als Voraussetzung vor S3a festgehalten; `frist_sekunden` für Bildprofile widerspruchsfrei auf mindestens `1200` s (Standard `1500` s = 25 min) gezogen.


## Runde 5 — Codex (`gpt-6.2-astra`, `xhigh`, Thread `01a2311c-6317-7ee3-b1f3-412e53f5c934`, 01.12.2026)

Bestätigt als gelöst: PNG-Neuverpackung, Kaufhinweis am Bestellknopf, Bildfrist und Saschas Qualitätsentscheidung vor S3a.

Letzte fünf Detailpunkte aus Runde 5 (`VERDICT: REVISE`, je 1-Zeilen-Fix):
- **P0-1 (`wartet` → `senden` nach Preiserhöhung):** Steigt der Profilpreis vor einem Neustart, würde ein schon in `wartet` stehender Auftrag zum alten Betrag gesendet → beim atomaren Übergang zu `senden` aktuellen Stufenpreis prüfen und bei Erhöhung nach `angehalten` (Ersatz-Angebot) leiten.
- **P0-2 (`unklar` bei Zwillingsbestellungen):** Zwei gleichlautende Bestellungen teilen Modell, Prompt, Upload-Anzahl und Zeitfenster; ohne versandspezifischen Anbieter-Nonce darf eine manuell zugeordnete `task_id` aus `unklar` niemals unter `reservier_betrag` entlasten.
- **P0-3 (`max`-Formel bei `unklar`):** `max(bisher_gebucht, reservier_betrag, belegte_credits ?? 0, creditsConsumed ?? 0)` halten, damit eine höhere gemeldete Belastung (z. B. 30 über Reservierung 20) bei späterem `null` nicht wieder auf 20 sinkt.
- **P1-1 (`winapi.in_papierkorb`):** Windows-Papierkorb liegt nicht unter `studio_ordner`; geprüft werden ausschließlich die aufgelösten Quellpfade (`Medium` + `.json`) gegen `real_studio_ordner`.
- **P1-2 (Zielkollision der `.json` nach bereits verschobenem Medium):** Bei belegtem `.json`-Ziel einen neuen gemeinsamen Zielstamm protokollieren und das SHA-256-bestätigte eigene Medium samt eigener `.json` dort zusammenführen, damit Medium und Begleitdatei nie getrennt werden.

### Antwort Head-KI (Nachzug alle 5 Ein-Zeilen-Fixes, 01.12.2026)

Alle fünf Ein-Zeilen-Fixes wörtlich in `SPEC-studio-cloud.md` übernommen (C4 `Buchung`, C4 `unklar`, C6 `Ziel- und Quellpfad-Prüfung` sowie C6 `Abgleich beim Start`).


## Abschlussbestätigung — Codex (`gpt-6.2-astra`, `xhigh`, Thread `01a2311c-6317-7ee3-b1f3-412e53f5c934`, 01.12.2026)

> Gemini, alle fünf Befunde aus Runde 5 sind geschlossen. C4 prüft den aktuellen Stufenpreis atomar vor dem Versand. Eine manuell zugeordnete `task_id` bleibt bei `unklar` unbestätigt, und der bereits gebuchte Betrag kann auch bei `0` oder `null` nicht sinken.
> C6 prüft beim Papierkorb die Quelldateien und überlässt das Ziel Windows. Bei einer JSON-Namenskollision führt der Wiederanlauf das per SHA-256 bestätigte Medium und seine Begleitdatei unter einem gemeinsamen neuen Namen zusammen.
>
> `VERDICT: APPROVED`


---

## Implementierung & Adversarial Diff-Review Cloud-Scheibe S3a (01.12.2026)

- **Builder:** Codex Sol (`gpt-6.2-sol`, `xhigh`, `workspace-write`, Thread `01a23150-781f-7ab3-bc90-f3eb80f4b5e0`) in `C:\Worktrees\ki-zentrale-cloud-s3a` + letzte Feinschliffe direkt durch Head-KI (Gemini).
- **Diff-Reviewer:** Codex Astra (`gpt-6.2-astra`, `xhigh`, `read-only`, Thread `01a2316f-6d20-7213-9364-104a28aa3823`, Runden 1–5).

### Geschlossene Befunde aus dem Diff-Review (Runden 1–5)
1. **Anbieter-Fehlerform (`Kie.bestellen`):** Nur explizites HTTP `status == code` in `{401, 402, 422, 429}` mit vorhandenem, leerem `'data'`-Feld (`None` oder `{}`) und nicht-leerem `msg` gilt als vorab abgelehnt/wiederholbar; mehrdeutige Antworten (z. B. HTTP `200` ohne `taskId` oder HTTP `429` ohne `'data'`) wechseln nach `unklar` und halten die Reservierung ohne Zweitversand.
2. **Rein lesende Bestellprüfung (`angebot_stand` + Doppelklick-Sperre):** „Bestellung erneut prüfen“ ruft ausschließlich die lesende Aktion `angebot_stand` auf (legt nie Aufträge an); antwortet sie mit `bestellt: false`, verwirft die Oberfläche das Angebot sofort und blendet `#st-cloud-bestellen` aus, sodass auch ein Doppelklick keinen Kauf auslösen kann.
3. **`zuordnen`-Vorprüfung:** Manuell eingetragene `task_id` wird außerhalb der Schreibsperre per `recordInfo` auf Existenz, gültigen Status und passendes `anbieter_modell` geprüft, bevor `unklar` verlassen oder die `task_id` gespeichert wird.
4. **Buchungsgenauigkeit & `SQLITE_BUSY`-Festigkeit:** Bestätigte Aufträge behalten bei späterem `null` den jüngsten bekannten Anbieterbeleg (z. B. `12 -> 7 -> null` bleibt `7`), während `unklar`/unbestätigte Aufträge die monotone Untergrenze halten. Empfangene `createTask`-/`recordInfo`-Kostenbelege, Ersteinrichtung (`einrichten`) und Dateijournal-Schritte wiederholen bei vorübergehendem `SQLITE_BUSY` lokal ihren Commit ohne Verlust oder `_defekt = True`.
5. **Windows-Kernel-Handles & TOCTOU-Schutz (`_CloudDatei`, `_CloudOrdner`, `NtSetInformationFile`, DACL):**
   - Exklusives `CREATE_NEW`-Handle (`dwShareMode = 0`) in `_neu_schreiben` zum Schreiben, Leeren, Umbenennen und Fehleraufräumen ohne pfadbasiertes `os.unlink`.
   - Durchgehendes Zielordner-Handle (`RootDirectory` ohne `FILE_SHARE_DELETE`) über Medium, Begleit-JSON, etwaige Kollisions-Neuplanung und abschließenden SQLite-Commit hinweg.
   - Geschütztes Papierkorb-Staging mit offenem Ordnerhandle, temporärer `DENY (FILE_ADD_FILE | FILE_ADD_SUBDIRECTORY)`-DACL und offenem Datei-Handle (`FILE_SHARE_READ | FILE_SHARE_DELETE`, ohne `FILE_SHARE_WRITE`) während `winapi.in_papierkorb`, plus dauerhafter `-1`-Fehlerkennung im SQLite-Journal bei bestätigtem Shell-Fehler.
6. **Tiefe Fremd-JSONs:** `RecursionError` in `_json_eigen` und `_wiederanlauf` abgefangen.

### Schlussurteil Runde 5 (`01a2316f-6d20-7213-9364-104a28aa3823`)
> Gemini, die drei P1-Befunde aus Runde 4 sind im aktuellen Worktree geschlossen. [...]
> `VERDICT: APPROVED`


---

## Implementierung & Adversarial Diff-Review Cloud-Scheibe S3b (01.12.2026)

- **Builder:** Codex Sol (`gpt-6.2-sol`, `xhigh`, `workspace-write`, Thread `01a231cb-241f-7020-9848-6600490bf113`) in `C:\Worktrees\ki-zentrale-cloud-s3b` + Schlussfeinschliff durch Head-KI (Gemini) sowie Skill-CLI-Erweiterung (`--vorlage`, `--anzahl`, `cloud-stand`) in `C:\Workstation\Skills\aktiv\bild-video-studio`.
- **Diff-Reviewer:** Codex Astra (`gpt-6.2-astra`, `xhigh`, `read-only`, Thread `01a231d9-65e4-7ec3-8b75-57a25ddbef54`, Runden 1–4).

### Geschlossene Befunde aus dem Diff-Review (Runden 1–4)
1. **Vorlagenprüfung über Windows-Handles (`_vorlage_lesen`, `_kanonische_vorlage`, `_upload_bytes`):** Sowohl beim Angebot als auch vor dem ersten Upload öffnet `cloud.py` jede Vorlage über `_datei_handle` (`CreateFileW` ohne Symlink-Verfolgung + `GetFinalPathNameByHandleW`), erzwingt Bibliotheksregeln auch auf dem aufgelösten Pfad (inkl. Ausschluss von `_gesicht`), prüft den gesamten Satz vor dem ersten Upload im Speicher auf unveränderte Größe, Pfadidentität und SHA-256 und storniert bei Abweichung mit Reservierungsfreigabe.
2. **Upload-Fehlerbehandlung & `SQLITE_BUSY`-Festigkeit:** Nach einem gescheiterten oder abgelehnten Upload wird in `_schicken` ausschließlich die lokale Zustands- und Buchungsspeicherung (`_versand_ohne_bestellung`) über `_nach_db_sperre` wiederholt (kein erneuter Netz-Upload); ebenso wiederholen die Upload-Vorabfrage (`_upload_vorrat`) und `_arbeiter_fehler_zustand` belegte SQLite-Schritte lokal. Eindeutige HTTP-4xx-Uploadablehnungen stornieren den Auftrag und geben die Reservierung frei; unvollständige HTTP-Antworten (`IncompleteRead`) halten bei unklarer Bestellung die Reservierung.
3. **Lesende Angebotsprüfung (`angebot_stand`):** Berücksichtigt für unbestellte Angebote neben Ablauf und `entwertet` auch `cloud_zustand == 'bereit'`, Modell- und Stufenverfügbarkeit, Profil-`revision` (wird bei jeder Profiländerung hochgezählt) und Modellsperre.
4. **Windows-NTFS-Pfadauflösung statt JS-Case-Folding (`vorlagen_pruefen`):** Exakte Bibliothekstreffer in einem frisch geladenen `GET /api/studio/bibliothek?neu=1`-Bestand haben Vorrang; nur abweichende Schreibweisen fragen `vorlagen_pruefen` am Server ab, wo NTFS `Maße.png` und `Masse.png` sauber trennt (kein JS-`.toUpperCase()`-Kollisionsfehler). Gelöschte Vorlagen melden vor jedem Angebotsabruf zuverlässig `Vorlage fehlt in der Bibliothek`.
5. **Vollständiger Formular- und Szenen-Abgleich (`cloudFormSnapshot`, `cloudWiederFormular`):** `cloudFormSnapshot()` erfasst neben `cloudFormDaten()` auch Vorlagen aller Rollen (`original`, `vorbild`, `start`, `ende`, `bild`, `clip`, `ausgang`, `ziel`), `ST.maske`, `ST.szenen`, `ST.referenz`, `ST.rezept`, `ST.gesicht`, `ST.weiterNeu` sowie sämtliche `#st-*`-Werte und Schalter, sodass Änderungen (auch während `ersatz_angebot`, Bibliotheksabruf oder Pfadauflösung) laufende und angezeigte Angebote sofort entwerten bzw. eine laufende Formularübernahme abbrechen.

### Schlussurteil Runde 4 (`01a231d9-65e4-7ec3-8b75-57a25ddbef54`)
> Beide P1-Befunde aus Runde 3 sind geschlossen. Im aktuellen Diff gegen `main` (`b66709c`) habe ich keinen offenen P0- oder P1-Befund gefunden. [...]
> `VERDICT: APPROVED`


---

## Implementierung & Adversarial Diff-Review Cloud-Scheibe S4 (01.–02.12.2026)

- **Builder:** Codex Sol (`gpt-6.2-sol`, `xhigh`, `workspace-write`, Thread `01a23279-717c-7271-a47e-88d1b9e8acd1`) in `C:\Worktrees\ki-zentrale-cloud-s4` + Schlussfeinschliff durch Head-KI (Gemini) sowie Skill-CLI-Erweiterung (`--video`, `--start`, `--ende` in `C:\Workstation\Skills\aktiv\bild-video-studio\scripts\studio.py` und Querverweis in `C:\Workstation\Skills\aktiv\video-regie\references\api-anbieter.md`).
- **Diff-Reviewer:** Codex Astra (`gpt-6.2-astra`, `xhigh`, `read-only`, Thread `01a23290-b5f0-7081-ae62-f8470b82f28d`).

### Geschlossene Befunde aus dem Diff-Review
1. **Sample-, Chunk- und Fragment-Integrität (`_VideoBoxen`):** Klassische MP4/MOV-Spuren prüfen `stsz`/`stz2`, `stsc` und `stco`/`co64` lückenlos gegen Top-Level-`mdat`-Grenzen; fragmentierte MP4s (`mvex`/`trex`, `moof`/`mfhd`/`traf`/`tfhd`/`tfdt`/`trun`) prüfen Sequenz- und Zeitstempelkontinuität über alle Fragmente und summieren Gesamt-Samples. `mp4_info` sperrt fragmentierte, anamorphe (`pasp` / abweichende `tkhd`-Anzeige), per `elst` beschnittene und per `tkhd`-Matrix gedrehte Quellen für lokale H3-Folgeaktionen.
2. **Echte, speicherbegrenzte Dekodier- und Stufenprüfung vor `_planen` (`_video_download_pruefen`, `_video_dekodieren`):**
   - Vor jeder Dateiplanung laufen `ffprobe` (framegenaue Prüfung konstanter nativer Maße und quadratischer Pixel bis zum letzten Bild) sowie `ffmpeg` (getrennte Video- und Audio-Prüfläufe über die automatische Standardwiedergabe mit `-xerror` und `-max_pixels`) innerhalb eines Windows-Job-Objects (`JOB_OBJECT_LIMIT_PROCESS_MEMORY = 512 MiB` + `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, `CREATE_SUSPENDED`, Zeitlimit 25 s).
   - Aktive, mit Bildern belegte Dauer (ohne leeren `elst`-Vorlauf `t = -1`), formatbezogene Auflösungsunter-/obergrenzen (`720p` / `1080p`), Seitenverhältnis (fest `16:9`/`9:16`/`1:1` bzw. bei Seedance `adaptive` gegen die im Angebotssnapshot festgehaltenen Startbildmaße), orientierte Wiedergabemaße bei `90°`/`270°`-Drehmatrix sowie tatsächlich dekodierte PCM-Audiosamples werden vor `_planen` erzwungen; jede Abweichung hält den Auftrag in `abholen`.
3. **Einheitliche Spurauswahl & persistente Ton-/Folgeaktions-Metadaten:**
   - Containeranalyse, Decoder und Bibliothek wählen bei Mehrspur-Dateien nach derselben Standardspur-Rangfolge (`Track_enabled`, Fläche bzw. Kanäle, erste Spur `-typ_index`).
   - Ein Decoderbefund `hat_ton=False` in der signierten Begleitdatei bleibt beim erneuten Bibliothekslesen erhalten; geeignete `.mov`-Dateien schalten H3-Hochrechnen frei; stumme Referenz-Clips klemmen `ton_behalten` in Backend und Oberfläche automatisch auf `False`.
   - Fehlende Metadaten (`info: null`) bei `Video-c_…`/`Bild-c_…` werden im Backend und über `istCloudEintrag` im Frontend fail-closed ohne lokale Folgeknöpfe oder `gesicht_pruefen` behandelt.
4. **Durchgängiger Windows-Handle- und Journalpfad-Schutz:**
   - `Studio` bindet `reale_wurzel` beim Start fest; `sichere_studiomediendatei` schützt Cloud-Dateien auch bei `self.cloud is None`; `/studio/datei` (`Studio.datei_oeffnen` + `Anfrage._datei_senden`) ermittelt Größe, `Range` (`200`/`206`/`416`) und Stream über dasselbe offene `_CloudDatei`-Handle ohne erneutes `open(pfad)`.
   - `Cloud._datei_suchen`, `info`, `datei_aktion` und `_rel` lösen interne Projekt-Junctions (`Studio\Alias -> Studio\Clips`) sowie Junction-/laufwerksübergreifende Studio-Wurzeln (`C:\Studio -> E:\Medien`) stabil über den logischen Journalpfad und kanonische Medienprüfung auf.

### Schlussurteil (`01a23290-b5f0-7081-ae62-f8470b82f28d`)
> Der letzte P1-Befund ist geschlossen. Die Downloadprüfung akzeptierte die Seedance-Gegenprobe mit 120 Bildern bei 24 fps und 5,45 s AAC-Ton. Der getrennte Videolauf meldete exakt `5,000 s`. Alle vier Negativproben wurden weiterhin vor `_planen` abgewiesen. [...]
> `VERDICT: APPROVED`
