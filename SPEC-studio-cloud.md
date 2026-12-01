# Spec: Studio – Cloud-Modelle über kie.ai (bei Bedarf, mit Kostenfreigabe)

_Stand 01.12.2026, **APPROVED** durch Astra (`xhigh`, Thread `01a2311c-6317-7ee3-b1f3-412e53f5c934`) nach Einarbeitung aller Live-Befunde aus C0 und Body-Scan-Reel (29.11.2026) sowie Rücksprache Fable (`high`) & Astra (`xhigh`). Protokoll:
`SPEC-studio-look-cloud-REVIEW-LOG.md` (gemeinsam mit [SPEC-studio-bausteine.md](SPEC-studio-bausteine.md); beide
Teile haben getrennte Baufreigaben)._

## Anlass und Auftrag

Befund vom 28.11.2026 (Higgsfield-Vergleich): Bei Bildern ist Qwen-Image 2.1 mit den besten offenen Modellen gleichauf;
für Schrift, schwierige Kompositionen und realistische Werbeclips mit Personen sind Cloud-Modelle besser. Sascha,
28.11.2026: „… und der Zugang zu kie.ai z. B. eröffnet wird, um bessere Bildmodelle anzapfen zu können über API bei
Bedarf“, und: alles über die Oberfläche einstellbar. In PLAN.md steht seit 23.09.2026 „Cloud (kie.ai) evtl. später, in
dieselbe Bibliothek, mit Kosten je Datei“. Ein Schlüssel liegt vor (`00_Secrets\agenturos\secrets\kie.env`, Variable
`KIE_API_KEY`, Guthaben ungeprüft).

## Ziel und „fertig“

Im Studio-Formular lässt sich statt des lokalen Modells ein Cloud-Modell wählen. Vor dem Start zeigt das Studio ein
**Angebot** (Modell, Zahl der Bilder, voraussichtliche Credits, welche Dateien hochgeladen werden); ein Klick auf den
Preisknopf bestellt genau dieses Angebot, höchstens einmal. Ergebnisse liegen wie alle anderen in der Bibliothek, mit
Modell und Credits. Grenzen je Auftrag und je Monat greifen vor jedem Aufruf. Lokal bleibt der Standard; es gibt
**keinen automatischen Rückfall** auf Cloud. Bestehende lokale Aufträge ändern sich nicht.

**Was die Grenzen leisten und was nicht (von Sascha am 01.12.2026 freigegeben):** kie.ai nennt in der Doku
keinen verbindlichen Höchstpreis je Auftrag, und einzelne Modelle (z. B. GPT Image 2.6 Sunburst: in C0 1,45 bis 12,26 Credits)
rechnen variabel nach Tokens ab. Die Werkstatt rechnet deshalb mit den **Preisen bzw. Preis-Obergrenzen (`bis_zu`) des
geprüften Profils**; ihre Grenzen sind **Schätzgrenzen**. Die einzige harte Obergrenze ist das **aufgeladene Guthaben**
bei kie.ai (Vorkasse, automatische Aufladung aus) – also nur so viel aufladen, wie im schlimmsten Fall weg sein darf.
In C0 gab es keine Ausgabengrenze je Schlüssel; `recordInfo` liefert aber verlässlich `creditsConsumed` je Auftrag.

**Abbruchkriterium:** Zeigt die Probe C0 für Saschas Motive keinen klaren Gewinn gegenüber dem lokalen Studio (Regel
dort), wird nichts gebaut.

## Grundsätze

- Cloud ist immer eine ausdrückliche Wahl je Auftrag. Kein automatischer Rückfall, auch nicht bei belegten Karten.
- Schlüssel und Guthaben legt Sascha an. Die Werkstatt liest den Schlüssel bei jedem Gebrauch aus der Datei, hält ihn nur
  im Arbeitsspeicher und gibt ihn nie über eine Schnittstelle, in Fehlertexten, Logs, Auftrags- oder Begleitdaten aus.
- **Jeder Auftrag wird höchstens einmal bei kie.ai angelegt.** Ist unklar, ob er angelegt wurde, bleibt sein Betrag
  gebucht, bis ein Beleg das Gegenteil zeigt.
- Hochgeladen wird nur, was im Angebot steht – ohne eingebettete Daten.
- Logs ohne Prompts, Schlüssel und Adressen. Cloud-Aufträge melden keinen Grafikspeicher an und brauchen kein ComfyUI.
- KI-Kennzeichnung, Prüfpflicht (Hände, Schrift) und Papierkorb-Regeln gelten wie für lokale Dateien.

## Stand der kie.ai-Doku (gelesen 28.11.2026, in C0 zu prüfen)

- Anlegen `POST https://api.kie.ai/api/v1/jobs/createTask` mit `{model, input}`; Abfragen
  `GET /api/v1/jobs/recordInfo?taskId=…`; Guthaben `GET /api/v1/chat/credit`; Uploads
  `https://kieai.redpandaai.co/api/file-stream-upload`; Download-Adressen laut Doku 20 Minuten gültig
  (`POST /api/v1/common/download-url`). `callBackUrl` wird nicht benutzt (die Werkstatt ist nur lokal erreichbar).
- Modellkennungen: `gpt-image-2-6/sunburst-text-to-image` und `…/sunburst-image-to-image` (`input_urls`),
  `nano-banana-2-1` (`image_input`), `seedream/5-5-text-to-image` und `…-image-to-image`; Video
  `bytedance/seedance-2-5` (`first_frame_url`, `last_frame_url`), Kling 4.0 (Keyframe).
- 1 Credit ≈ 0,005 $. Preise je Modell und Stufe stehen erst nach C0 im Profil. Laut kie.ai werden fehlgeschlagene
  Aufträge nicht berechnet (in C0 zu belegen).

## C0: Probe vor dem Bau (kostet Geld: nur nach Saschas Ja)

**Gelaufen am 29.11.2026** (Ergebnis und Abrechnung in PLAN.md, „Cloud-Probe C0“): 871,52 von 960 Credits. Bilder: in
allen drei Motiven war das lokale Bild das schwächste, GPT Image 2.6 und Nano Banana vorn. Videos: Kling 4.0 und
Seedance 2.5 mit ruhiger Kamera und höherer Auflösung; Sprache und Lippen muss Sascha noch beurteilen. Für den Bau
folgt daraus: Abfragefrist für alle Bildprofile mindestens 20 Minuten (`1500` s = 25 min als einheitlicher Bild-Standard, da GPT Image 2.6 bis über 10 Minuten braucht; Video `2400` s = 40 min); Seedance mit Startbild nur
mit `aspect_ratio: "adaptive"`; Kling bucht bei der Annahme, die übrigen bei Fertigstellung; Ergebnis-Host
`tempfile.aiquickdraw.com`; `creditsConsumed` kommt je Auftrag und stimmte in 15 von 15 Fällen mit der Preisliste. Der
technische Probelauf ist damit abgeschlossen; der verblindete 4-von-6-Vergleich durch Sascha (Schritt 3) entfiel in dieser Form, weil er die Zuordnung der Bögen bereits gesehen hat – vor dem Baustart von S3a hält Sascha daher ausdrücklich fest, ob ihm die vorliegenden C0-/Reel-Ergebnisse als Qualitätsnachweis genügen (Verzicht auf neuen Blinddurchgang) oder ein frischer Blindvergleich gefahren wird.

Einmaliges Probeskript im Scratchpad (Python-Standardbibliothek); der Schlüssel wird nie ausgegeben. **Geplant sind
höchstens 150 Credits (≈ 0,75 $) nach Preisseite.** Vor jedem bezahlten Schritt prüft das Skript die Summe der bisher
gemeldeten und des nächsten erwarteten Betrags; meldet kie.ai für einen Schritt mehr als erwartet, endet die Probe
sofort. Hart begrenzt ist auch hier nur das Guthaben.

1. **Kostenlos:** Guthaben abfragen. Reicht es nicht, meldet Claude das; aufladen macht Sascha. Fehlerfälle ohne Kosten
   auslösen (falscher Parameter, unbekanntes Modell, falscher Schlüssel in einem Extra-Lauf) und ihre Form festhalten.
   Absichtlich fehlerhafte Anlege-Aufrufe mit gültigem Schlüssel zählen dabei als möglicherweise bezahlt und gegen den
   Plan. Meldet kie.ai für einen Schritt keine Kosten, hält die Probe vor dem nächsten Kauf an.
   Nachsehen, ob es eine Ausgabengrenze je Schlüssel und eine Liste der letzten Aufträge gibt.
2. **Ein Modell zuerst** (GPT Image 2.6, kleinste Stufe): ein Praxis-Briefing als neues Bild, ein Bearbeiten mit einer
   von Sascha freigegebenen, vorher bereinigten Test-PNG. Festhalten: Antwortform von `createTask` und `recordInfo` (Zustände, Ort der
   Ergebnis-Adressen, Credits **je Auftrag** – nicht aus der Guthabendifferenz), Hosts der Ergebnis-Adressen,
   Upload-Host und Haltbarkeit, Dauer, ob ein zweites Abholen etwas kostet, ob ein fehlgeschlagener Auftrag etwas kostet.
3. **Qualitätsvergleich, verblindet:** drei Motive aus Saschas Alltag (Anzeige mit Überschrift, Behandlung mit Händen,
   Produkt mit Etikett), je zwei Paare aus lokal (Qwen-Image 2.1) und Cloud, gemischt mit Kennung, als neu gebaute
   Rasterbilder ohne Dateiköpfe. Sascha urteilt je Paar, bevor aufgedeckt wird: links besser / rechts besser /
   gleichwertig / beide unbrauchbar; erst danach wird zugeordnet, welche Seite Cloud war. **Vorher festgelegt:** Gebaut wird nur, wenn Cloud in mindestens 4 von 6 Paaren besser
   ist und in keinem Motiv beide Paare „lokal besser“ oder „beide unbrauchbar“ lauten.
4. Erst danach, wenn Schritt 3 besteht: je ein Bild mit den zwei anderen Modellen und jede Stufe, die ins Profil soll
   (einmal belegt).
5. Ergebnis als Tabelle in PLAN.md; die Modellprofile bekommen ihren Prüfstand.

## Aufbau

### C1 Eigener Einstieg, eigener Bestand

- **Eigene Route** `POST /api/studio/cloud` (und `GET` für den Zustand), nicht `erzeugen`: Der lokale Weg verlangt ein
  laufendes ComfyUI, vergibt Variationsnummern und stellt in die GPU-Schlange. Eine ältere Werkstatt kennt die Route
  nicht und antwortet mit einem Fehler; Oberfläche und Skill prüfen vorher `cloud_verfuegbar` in den Einstellungen.
  Die Medienarten bleiben dieselben (`bild`, `bearbeiten`, später `video_text`, `video_bild`).
- **Neues Modul** `werkstatt\cloud.py` (nur Standardbibliothek) mit eigenem Arbeiter (höchstens zwei Aufträge
  gleichzeitig), unabhängig von den ComfyUI-Arbeitern und von `_naechster`.
- **Alleinbetrieb:** `server.main` bindet den Port **ausschließlich, bevor** `Werkstatt(cfg)` angelegt wird. Heute ist
  es umgekehrt: `Studio.__init__` markiert laufende Aufträge schon vor dem Binden als abgebrochen und schreibt den
  Bestand – ein zweiter Start beschädigt so auch lokale Aufträge. Der Cloud-Wiederanlauf beginnt erst danach.
  Zusätzlich hält der Arbeiter für die Lebenszeit des Prozesses eine ausschließliche Dateisperre
  (`studio_cloud.sperre`); ohne sie arbeitet er nicht. Aufträge werden in einer Transaktion beansprucht (Zustand
  wechselt nur, wenn er noch der erwartete ist).
- **Bestand** `werkstatt\daten\studio_cloud.sqlite` (`sqlite3`, Transaktionen): Tabellen `einstellungen`, `angebote`,
  `auftraege`, `dateien`, `buchungen`. **Auch Ein/Aus und die Grenzen liegen hier**, damit Bestellung und
  Einstellungsänderung nacheinander statt nebeneinander laufen. Cloud-Aufträge liegen **nicht** in der Liste der letzten
  150 Studio-Aufträge und fallen deshalb nie heraus.
- **Anlegen nur ausdrücklich:** Die Datenbank entsteht durch die Aktion „Cloud einrichten“ in der Oberfläche; dabei
  schreibt die Werkstatt eine Merkdatei (`studio_cloud.angelegt`) daneben. Danach wird die Datenbank nur noch im Modus
  „muss vorhanden sein“ geöffnet. **Fehlt sie oder ist sie beschädigt, obwohl die Merkdatei da ist, sind Bestellungen
  gesperrt** (kein stilles Neuanlegen, das den Monatsverbrauch auf null setzen würde); die Oberfläche sagt das in einem
  Satz.
- Für die Anzeige liefert die Cloud-Route die Aufträge mit einer **festen Auswahl öffentlicher Felder** (Kennung, Art,
  Modellname, Zustand, Credits, Projekt, Zeit, Dateien, Fehlertext als deutscher Satz) – keine Adressen, keine
  Anbieter-Eingaben.

### C2 Modellprofile (geprüft, typisiert, mit Preisart, Buchungszeitpunkt und Frist)

- `werkstatt\studio_cloud_modelle.json` (Repository). Je Modell: `id`, `revision`, `name`, je Art die kie-Kennung,
  `buchung_ab` (`"annahme"` bei Kling 4.0, `"abschluss"` bei GPT Image 2.6, Nano Banana, Seedream, Seedance 2.5),
  `frist_sekunden` (automatische Abfragefrist je Auftrag, getrennt von der 10-minütigen Angebotsgültigkeit; für alle Bildprofile mindestens `1200` s, Standard `1500` s = 25 min, für Videoprofile `2400` s = 40 min),
  das Feld für den Prompt, das Feld für Bilder samt Höchstzahl (sowie bei Keyframe-Videos `first_frame_url` und optional
  `last_frame_url`), die Zuordnung Studio-Format → Wert des Modells (inkl. Sonderregel `format_mit_startbild:
  "adaptive"` für `bytedance/seedance-2-5`, da `16:9` mit Startbild HTTP 422 liefert), feste Felder (etwa
  `output_format: "png"`) und **Stufen**: je Stufe die dazugehörigen Felder sowie das **Preismodell**:
  - `preis_art: "fest"` mit `preis_credits` (z. B. Nano Banana Pro 2K = `18`, Nano Banana 2.1 2K = `6`, Seedream 5.5 3K = `14.2`, Kling 4.0 1080p 3 s = `127.5`, 5 s = `212.5`), oder
  - `preis_art: "bis_zu"` mit `schaetzung_credits` (für die Anzeige, z. B. `10`) und `obergrenze_credits` (für Reservierung, Monatsdeckel und Modellsperre, z. B. `20` bei GPT Image 2.6 Sunburst 2K high, real beobachtet `1.45`–`12.26`),
  jeweils mit `preis_stand` und `geprueft` (Datum und Auftrag aus C0/Reel).
- Es gibt keine freien Eingabefelder: Was nicht im Profil steht, wird nicht gesendet. Jede preiswirksame Wahl (Stufe,
  Dauer und Ton bei Videos) ist eine benannte Stufe mit eigenem Preis bzw. eigener Obergrenze. Angeboten werden nur
  Stufen, deren Preisverhalten in C0/Reel belegt wurde. **Ein Auftrag bei kie.ai liefert genau ein Ergebnis.**
- Neue Modelle oder Preise sind eine Änderung dieser Datei mit `revision` + 1 und einem belegenden Auftrag. In der
  Oberfläche lassen sich Modelle ein- und ausblenden und die Standardstufe wählen – **nicht** frei bearbeiten: Ein
  falscher Preis oder ein teures Zusatzfeld würde die Kostenfreigabe entwerten. Ein geführter Weg „Modell hinzufügen“
  mit typisierten Feldern ist als spätere Scheibe vorgesehen (offen, Entscheidung Sascha).
- **Preisabweichung:** Maßgeblich für die Sperrschwelle ist `sperr_credits` (= `preis_credits` bei `"fest"`,
  `obergrenze_credits` bei `"bis_zu"`). Meldet kie.ai in `creditsConsumed` für einen Auftrag mehr Credits als
  `sperr_credits`, wird das Modell in derselben Transaktion sofort gesperrt: (1) alle noch nicht eingelösten Angebote dieses Modells werden dauerhaft `entwertet` (sie werden auch nach einem späteren Entsperren bei unveränderter `revision` nie wieder einlösbar), (2) neue Angebote sind gesperrt, und (3) noch nicht gesendete Aufträge dieses
  Modells (`wartet`, `hochladen`) gehen in `angehalten`. Nach einer Entsperrung gilt für `angehalten`-Aufträge: Liegt der Einzel-`reservier_betrag` des aktuellen Profils über der bisherigen Reservierung des Auftrags (Preiserhöhung), ist direktes Fortsetzen gesperrt; stattdessen wird ein Ersatz-Angebot (`ersetzt_auftrag_id`) zum neuen Preis erstellt, dessen Bestätigung in **einer Schreibtransaktion** den alten `angehalten`-Auftrag auf `storniert` (`frei`) setzt, `neuer_reservier_betrag ≤ Grenze je Auftrag` und `≤ freier Monatsrest` prüft und den neuen Auftrag samt neuer Reservierung anlegt (alternativ kann Sascha den `angehalten`-Auftrag direkt stornieren). Nur wenn der aktuelle `reservier_betrag` unverändert oder niedriger ist, darf „Fortsetzen“ nach Prüfung des Versandmonats-Deckels direkt nach `wartet` zurückkehren. Liegt `creditsConsumed`
  bei `"bis_zu"` unter `obergrenze_credits` (Normalfall bei Token-Abrechnung), wird die Buchung bei Abschluss auf den
  echten `creditsConsumed`-Wert nachgeführt und die Differenz im Monatsrest wieder frei.

### C3 Angebot und Bestellung

1. **Angebot** (`aktion: "angebot"`): Die Oberfläche schickt Modell, Stufe, Art, Prompt, Zusatz (falls
   Vorhandenes/Bausteine übergeben werden), Format, Anzahl, Projekt und die Vorlagen (sowie optional `ersetzt_auftrag_id` bei Ablösung eines `angehalten`-Auftrags). Der Server
   prüft alles **am Eintritt** (Cloud eingeschaltet, Schlüssel lesbar, Modell nicht gesperrt, Stufe im Profil, Format
   erlaubt – bei `format_mit_startbild` automatisch umgesetzt –, `os.path.realpath` des Ziel-Projektordners liegt echt unter `os.path.realpath(studio_ordner)` ohne Verzeichnisverknüpfung nach außen, Zahl der Vorlagen ≤ Höchstzahl des Modells – überzählige
   werden abgelehnt, nicht gekürzt; Vorlagen aus erlaubter Quelle, C5) und **speichert das Angebot vollständig**:
   Kennung, `entwertet = 0`, optional `ersetzt_auftrag_id`, Profil und `revision`, `buchung_ab`, `frist_sekunden`, Stufe, Art, Projekt, Grundprompt, eingefrorener Zusatz,
   **der endgültige Text für den Anbieter** (vom Server zusammengesetzt), alle Profilparameter, je Vorlage wirklicher
   Pfad, Größe und SHA-256 in fester Reihenfolge, Anzahl, `schaetzung_betrag` (= Anzahl × `preis_credits` bei `"fest"`
   bzw. Anzahl × `schaetzung_credits` bei `"bis_zu"`), **`reservier_betrag`** (= Anzahl × `preis_credits` bei `"fest"`
   bzw. Anzahl × `obergrenze_credits` bei `"bis_zu"`), gültig `angebot_minuten` (10 Minuten, unabhängig von der
   späteren Abfragefrist `frist_sekunden`). Antwort: Kennung, Aufstellung (`preis_art`, `schaetzung_betrag`,
   `reservier_betrag`, `hinweis_annahme` bei `buchung_ab == "annahme"`), Liste der hochzuladenden Dateien, Guthaben (mit
   Alter), freier Monatsrest.
2. **Bestellung** (`aktion: "bestellen"`, nur die Angebotskennung): alles in **einer Schreibtransaktion**. (a) Ist
   das Angebot schon eingelöst, kommen **dieselben Auftragskennungen** zurück – auch wenn es inzwischen abgelaufen, `entwertet` oder
   Cloud ausgeschaltet ist. Ein doppelter Klick, zwei Fenster oder eine verlorene Antwort bestellen nie zweimal;
   `(Angebot, Position)` ist in der Datenbank eindeutig. (b) Sonst prüfen: Angebot gültig und `entwertet == 0`, Cloud eingeschaltet, **Modell
   nicht gesperrt und Profil-`revision` unverändert** (nach einer Sperre oder Preis-/Profiländerung braucht es immer ein neues
   Angebot), `os.path.realpath` des Zielprojekts weiterhin unter `os.path.realpath(studio_ordner)`; falls `ersetzt_auftrag_id` gesetzt ist, muss dieser Auftrag in `angehalten` stehen und wird in derselben Transaktion vorab auf `storniert` (`frei`) gesetzt; danach prüfen: **`reservier_betrag` ≤ „Grenze je Auftrag“ und ≤ freier Rest des Bestellmonats** (geprüft wird immer gegen
   die Obergrenze `reservier_betrag`, nie gegen den bloßen Schätzmittelwert); dann Aufträge und Buchungen
   (`reserviert` in Höhe des Einzel-`reservier_betrag`, `belegte_credits = null`, Monat = Bestellmonat) anlegen. Freier Monatsrest = Monatsgrenze
   − alle Buchungen des Monats, die `reserviert` oder `berechnet` sind.
3. Der Arbeiter benutzt ausschließlich die im Angebot gespeicherte Fassung (auch nach einem Neustart).

### C4 Zustände eines Auftrags

| Zustand | Bedeutung | Nach Neustart | Buchung |
|---|---|---|---|
| `wartet` | reserviert, noch nichts gesendet | läuft weiter | reserviert (`reservier_betrag`) |
| `hochladen` | Vorlagen werden übertragen | beginnt die Uploads neu | reserviert (`reservier_betrag`) |
| `angehalten` | Modell wegen Preisabweichung gesperrt, oder im Versandmonat fehlt Deckung | bleibt | reserviert (`reservier_betrag`) |
| `senden` | **Versandbeginn ist gespeichert**; ob die Anfrage hinausging oder ankam, ist nicht gesichert | wird `unklar` | reserviert (`reservier_betrag`, im Versandmonat) |
| `laeuft` | von kie.ai angenommen, `task_id` gespeichert, wird abgefragt | wird weiter abgefragt | bei `buchung_ab == "annahme"`: `berechnet`; bei `"abschluss"`: bleibt `reserviert` (`reservier_betrag`) |
| `offen` | automatische Abfragefrist (`frist_sekunden` des Modells) abgelaufen, Ergebnis noch nicht final | bleibt; „Stand abfragen“ (fragt dieselbe `task_id` ab, legt nie neu an) | wie `laeuft` (zählt voll gegen den Monatsrest) |
| `laden` | Erfolg (`state == "success"`) bekannt, Dateien werden geladen | lädt nur die fehlenden Dateien | `berechnet` (`creditsConsumed` falls Zahl ≥ 0, sonst `belegte_credits` falls vorhanden, sonst `reservier_betrag` als „geschätzt“) |
| `abholen` | Erfolg bekannt, Laden gescheitert | bleibt; „Datei laden“ ohne neue Kosten | `berechnet` |
| `fertig` | Dateien veröffentlicht | – | `berechnet` |
| `fehler` | kie.ai lehnt vor der Annahme eindeutig ab, oder der angenommene Auftrag endet mit `state == "fail"` | – | vor der Annahme: `frei`; nach der Annahme (sofern nicht aus unbelegtem `unklar` zugeordnet): `frei` nur wenn kie.ai für **diesen** Auftrag ausdrücklich die Zahl `creditsConsumed == 0` meldet, sonst `berechnet` (`creditsConsumed` falls Zahl > 0, bei `creditsConsumed == null` die letzte belegte Belastung `belegte_credits` falls vorhanden, und nur ohne jeden Betragsbeleg `reservier_betrag` als „geschätzt“) |
| `storniert` | vor dem Versand abgebrochen (oder `angehalten` durch Ersatz-Angebot abgelöst) | – | `frei` |
| `unklar` | gesendet oder vielleicht gesendet, keine `task_id` | bleibt | bleibt `reserviert` (`reservier_betrag`) |

- **Reihenfolge beim Versand:** erst `senden` samt Zeitpunkt dauerhaft speichern, dann `createTask` abschicken, dann die
  `task_id` sofort speichern. Ein Absturz **vor** dem Speichern von `senden` lässt den Auftrag in `wartet` (nichts ging
  hinaus). Ein Absturz **nach** dem Speichern – ob vor oder nach dem Aufruf – ergibt `unklar`.
- `createTask` läuft **nicht** über `_cloud_anfrage` aus `auswertung.py` (das wiederholt POST bei 429 und 503). Eigener
  Aufruf ohne Wiederholung. Nur eine eindeutige Ablehnung vor der Annahme (HTTP 4xx in der Fehlerform aus C0: 429, 401,
  402, 422 falscher Parameter) führt zurück nach `wartet` mit Wartezeit (bei 429) bzw. zu `fehler` (bei 401/402/422,
  Buchung `frei`); Zeitüberschreitung, Verbindungsabbruch und 5xx führen zu `unklar`.
- **Buchung:** Je lokalem Auftrag gibt es genau eine Buchung, die fortgeschrieben wird. Sie entsteht bei der Bestellung
  als `reserviert` (`reservier_betrag`) im Bestellmonat. **Beim atomaren Übergang zu `senden`** wird in derselben Transaktion geprüft, dass das Modell nicht gesperrt ist und der aktuelle Einzel-`reservier_betrag` der bestellten Stufe im Profil nicht über der bestehenden Reservierung des Auftrags liegt (ist der Profilpreis inzwischen gestiegen, etwa vor einem Dienstneustart, geht der Auftrag statt zu senden in `angehalten` und verlangt das Ersatz-Angebot aus C2); außerdem wird die Buchung **in den Monat des Versandbeginns übertragen** – reicht dort der freie Rest nicht (Bestellung am Monatsende, Versand im
  neuen, schon ausgeschöpften Monat), wird ebenfalls nicht gesendet und der Auftrag geht in `angehalten`.
  - Bei Modellen mit `buchung_ab == "annahme"` (Kling 4.0) wird die Buchung sofort mit Erhalt der `task_id` auf
    `berechnet` gesetzt (meldet kie.ai `creditsConsumed` > 0, wird dieser Wert auch in `belegte_credits` gespeichert; sonst gilt `reservier_betrag` mit Vermerk „geschätzt“). Sollte ein späteres `fail` oder `recordInfo` `creditsConsumed: null` liefern, bleibt `belegte_credits` erhalten und fällt nie auf einen niedrigeren `reservier_betrag` zurück; nur eine ausdrückliche Zahlenmeldung `creditsConsumed == 0` (Erstattung) entlastet regulär angenommene Aufträge auf `frei`.
  - Bei Modellen mit `buchung_ab == "abschluss"` (GPT Image 2.6, Nano Banana, Seedream, Seedance 2.5) ist
    `creditsConsumed` während `laeuft` und `offen` bei kie.ai noch `null` oder `0`: Die Buchung bleibt dort deshalb
    zwingend `reserviert` in Höhe von `reservier_betrag` (sie darf während `laeuft`/`offen` **niemals** mit `0`
    überschrieben werden!) und wird erst bei `state == "success"` oder `"fail"` anhand der finalen Meldung für genau
    diese `task_id` abgerechnet: bei `"success"` auf `berechnet` (`creditsConsumed` falls Zahl ≥ 0 – zugleich in `belegte_credits` vermerkt –, sonst `belegte_credits ?? reservier_betrag` „geschätzt“), wodurch bei `"bis_zu"`-Modellen die nicht verbrauchte Differenz zur Obergrenze im
    Monatsrest frei wird; bei `"fail"` nur dann auf `frei`, wenn `creditsConsumed` ausdrücklich als Zahl `0` gemeldet wird (bei `null` gilt `belegte_credits ?? reservier_betrag`).
  Die `task_id` ist in der Datenbank eindeutig und genau einem lokalen Auftrag zugeordnet. Spätere Meldungen von kie.ai
  zu diesem Auftrag (Nachholen aus `offen`, anderer Betrag, Erstattung) und eine später aus `unklar` zugeordnete
  `task_id` ändern diese eine Buchung; es entsteht nie eine zweite.
- **`unklar` wird nie unter den reservierten/verbuchten Betrag entlastet.** Zwei Wege: „`task_id` zuordnen“ und
  „Als berechnet verbuchen“ (`reservier_betrag`, Vermerk „unklar“). Da `kie.ai` bei `createTask`/`recordInfo` kein clientseitiges Idempotenz-Token je Sendeversuch zurückspiegelt (zwei gleichlautende Bestellungen können Modell, Prompt, Upload-Anzahl und Zeitfenster teilen), gilt jede manuell einem `unklar`-Auftrag zugeordnete `task_id` abrechnungstechnisch als **unbestätigte Zuordnung**: Stimmt die Modellkennung in `recordInfo` überein, darf ein fertiges Ergebnis (`success`) geladen werden, der verbuchte Betrag dieses Auftrags beträgt aber stets **`max(bisher_gebucht, reservier_betrag, belegte_credits ?? 0, creditsConsumed ?? 0)`** – eine Herabsetzung unter die bisherige Buchung oder `reservier_betrag` (auch bei `creditsConsumed: null` nach einem höheren Zwischenwert) sowie eine Freigabe auf `frei` (etwa durch `fail` mit `0` Credits einer fremden Aufgabe) sind bei `unklar` ausgeschlossen. Ohne versandspezifischen Anbieterbeleg gibt es keinen Knopf
  „Nicht ausgeführt – freigeben“. Eine neue Bestellung desselben Inhalts ist ein **neues Angebot** mit dem Hinweis, dass
  der unklare Auftrag vielleicht schon berechnet wurde.
- **Abbrechen** hängt vom Zustand ab: in `wartet`, `hochladen`, `angehalten` → `storniert`, Betrag frei, ohne
  Kostenhinweis. Ab `senden` beendet Abbrechen nur das lokale Warten (Zustand `offen`, falls `task_id` schon bekannt):
  „Der Auftrag läuft bei kie.ai weiter und wird berechnet. Das Ergebnis lässt sich später über ‚Stand abfragen‘ laden.“
- Abfragen alle 5 s (Bild) bzw. 10 s (Video) bis Erfolg, Fehler oder Ablauf der **modellabhängigen `frist_sekunden`**
  aus dem Profil (Fallback aus `config.json`: Bild 1.500 s = 25 min, Video 2.400 s = 40 min). Netzfehler beim Abfragen
  führen zu weiteren Versuchen, nie zu einem neuen `createTask`. Nach Ablauf der Frist: `offen`; „Stand abfragen“ setzt
  die Abfrage derselben `task_id` jederzeit ohne Neubestellung fort.

### C5 Netz, Schlüssel, Dateien

- **Schlüsselleser:** eigener enger Leser für `KIE_API_KEY=Wert` in der eingestellten Datei (Leerzeilen, Kommentare,
  Anführungszeichen, `export `-Vorsatz); die vorhandenen Leser passen nicht (DeepSeek erwartet `Name: Wert`, OpenRouter
  liest die ganze Datei).
- **Aufrufe mit Schlüssel** gehen nur an die zwei festen Hosts aus `config.json` (API, Upload), nur `https`;
  Weiterleitungen werden dort **abgelehnt**, nicht verfolgt.
- **Laden der Ergebnisse** ohne Schlüssel. Bei jedem Sprung (höchstens 3) muss die Adresse `https` sein und der Host in der Liste
  `ergebnis_hosts` stehen (aus C0 belegt: `tempfile.aiquickdraw.com`, konfigurierbar in `config.json`) und auf öffentliche Adressen zeigen (keine lokalen, privaten oder
  link-lokalen Adressen); sonst Abbruch. Größengrenze Bild 80 MB, Video 600 MB; Dateityp an den ersten Bytes (PNG, JPEG, WebP bzw. MP4/MOV). Abgelaufene
  Adressen werden über die `task_id` neu erfragt, nie durch eine neue Bestellung.
- **Erlaubte Vorlagen:** nur Dateien unter der wirklichen Studio-Wurzel (Bibliothek). Dateien von außerhalb legt Sascha
  zuerst im Studio ab: Die Dateiauswahl der Werkstatt merkt sich externe Pfade je Dienstlauf, nicht je Formular, und
  taugt deshalb nicht als Freigabe für einen Upload. Keine Netzpfade. Das Angebot nennt jede Datei mit Namen, Ordner
  und Größe – das ist die bewusste Auswahl. **In S3b nur PNG.**
- **Upload ohne Lücke zwischen Prüfen und Senden:** Der Arbeiter liest **alle** Vorlagen des Auftrags zuerst vollständig
  in den Arbeitsspeicher (je höchstens 30 MB, zusammen höchstens 100 MB, höchstens 4096 × 4096 Bildpunkte laut
  Dateikopf), prüft jede gegen SHA-256 und Größe aus dem Angebot und bereinigt sie. Erst wenn der ganze Satz stimmt,
  beginnt der erste Upload – gesendet werden genau die geprüften, bereinigten Bytes, die Datei wird nicht noch einmal
  geöffnet. Stimmt etwas nicht, endet der Auftrag ohne Upload (`storniert`, Betrag frei).
- **Bereinigen (PNG):** Zugelassen sind nur statische PNGs mit 8 Bit je Kanal in RGB (Farbtyp 2) oder RGBA (Farbtyp 6), ohne Zeilensprung (`interlace == 0`).
  Blocklängen, CRC-Prüfsummen und Reihenfolge werden geprüft. Besitzt ein RGB-PNG (Farbtyp 2) einen gültigen 6-Byte-`tRNS`-Block (binäre Farbtransparenz), wird es beim Neuaufbau verlustfrei nach 8-Bit-RGBA (Farbtyp 6, Alpha `0` für die Transparentfarbe, sonst `255`) gewandelt, damit sichtbare Transparenz nicht verloren geht; fehlerhafte `tRNS`-Blöcke sowie Farbpalette, Graustufen oder 16-Bit-Tiefe werden klar abgelehnt. Der Bildstrom (`IDAT`) wird mit `zlib.decompressobj()` größenbegrenzt entpackt: Geprüft wird, dass die entpackte Länge exakt `hoehe * (1 + breite * kanaele)` beträgt, `eof == True` und `unused_data == b""` gelten **und** das erste Byte jeder Bildzeile ein gültiger PNG-Filtertyp `0..4` ist; jede Abweichung führt zur Ablehnung. Danach wird der Bildstrom **neu gepackt**. Die
  gesendete Datei besteht nur aus neu geschriebenem `IHDR`, `IDAT` und `IEND`. Texte (`tEXt`, `zTXt`, `iTXt` – dort
  stehen bei Studio-PNGs Prompt, Arbeitsablauf und teils lokale Pfade), `eXIf`, Farbprofile, angehängte Bytes und alle
  übrigen Blöcke können so nicht mitwandern. Der vorhandene `png_lesen` ist für kleine Masken gedacht; hier braucht es
  einen eigenen, größenbegrenzten Weg. Name beim Anbieter: `vorlage-1.png`. JPEG und WebP kommen erst in einer späteren
  Scheibe mit eigener Regel (erlaubte Blöcke, Drehrichtung, Alpha, Dateityp, Grenzen). Hinweis im Formular: „Vorlagen
  werden zu kie.ai hochgeladen und dort einige Tage gespeichert. Keine Patientenbilder. Fotos vorher im Studio als PNG
  ablegen.“
- **Fehlertexte:** feste Codes mit deutschem Satz je Fall (Schlüssel abgelehnt, kein Guthaben, Inhalt abgelehnt,
  falscher Parameter, Netz, Frist, unbekannt). Kein `str(ex)` an die Oberfläche; im Log nur Code und Fehlerklasse, keine
  Adressen und kein Stacktrace mit Anfragedaten.

### C6 Ablage und Bibliothek

- Dateiname: bisheriges Präfix der Art mit Zusatz `-c`, dann lokale Auftragskennung und Ergebnisnummer, etwa
  `Bild-c_7f3a2c_1.png`.
- **Ziel- und Quellpfad-Prüfung gegen Verzeichnisverknüpfungen:** Vor jeder Veröffentlichung (`geplant`) und jedem Verschieben (`verschieben_geplant`) wird `os.path.realpath` des Zielordners und des Quellordners gegen `os.path.realpath(studio_ordner)` geprüft (`os.path.commonpath == real_studio_ordner`); beim Gang in den Windows-Papierkorb (`entfernen_geplant`, `winapi.in_papierkorb` erhält ausschließlich Quellpfade und überlässt das Papierkorb-Ziel Windows) wird `os.path.realpath` jeder zu entfernenden Quelldatei (Medium und Begleit-`.json`) gegen `real_studio_ordner` geprüft – ebenso bei jedem Wiederanlauf-Schritt beim Dienststart. Verweist ein Pfad über eine Windows-Verzeichnisverknüpfung (Junction/Symlink) aus der echten Studio-Wurzel hinaus, wird der Vorgang verweigert.
- **Tabelle `dateien`:** Vor jeder Veröffentlichung stehen Auftrag, Ergebnisnummer, Zielpfad und SHA-256 des geladenen
  Mediums in der Datenbank (Zustand `geplant`), danach `veroeffentlicht`. Reihenfolge auf der Platte: erst die
  Begleitdatei ausschließlich neu anlegen, dann das Medium aus einer Nebendatei an seinen Platz. **Gibt es den Namen
  schon, wird ein neuer Name gewählt – eine Kollision wird nie verschluckt und nie überschrieben.**
- **Abgleich beim Start** nur für **eigene** Einträge anhand der Tabelle `dateien` (nie anhand herumliegender Dateien), strikt getrennt nach Zustand:
  - **Nur bei `geplant`** (unvollendete Erstveröffentlichung): fehlt das Medium, wird es nachgeladen; fehlt die Begleitdatei, wird sie aus dem Auftrag ausschließlich neu angelegt.
  - **Bei `verschieben_geplant` und `entfernen_geplant` wird niemals ein Medium nachgeladen** (sonst würde ein bereits in den Papierkorb gelegtes oder verschobenes Medium wiederhergestellt!). Beide Aktionen führen in `dateien` getrennte Fortschrittsmerker für Medium (`medium_erledigt`, geprüft über gespeicherte SHA-256) und Begleit-JSON (`json_erledigt`). Beim Wiederanlauf wird ausschließlich der noch offene Teilschritt abgeschlossen; liegt am Quell- oder Zielpfad inzwischen eine fremde/neu belegte Datei (abweichende Prüfsumme bei Medium bzw. fremde Kennung in Begleit-JSON), bleibt diese unangetastet. Ist bei `verschieben_geplant` das Medium bereits verschoben (`medium_erledigt == 1`, per SHA-256 am Ziel bestätigt), aber der zugehörige `.json`-Zielname inzwischen fremd belegt, wird ein neuer freier **gemeinsamer** Zielstamm im Zielprojekt bestimmt, in `dateien` protokolliert und das bereits verschobene eigene Medium samt seiner eigenen Begleit-JSON dort unter identischem Stamm zusammengeführt (Medium und `.json` werden nie getrennt).
- **`_info`** fragt bei Dateien mit dem Zusatz `-c` die Tabelle: Eine bekannte Cloud-Datei wird auch dann als
  Cloud-Datei gezeigt, wenn ihre Begleitdatei fehlt oder defekt ist; sie wird nie als lokale Datei erschlossen.
- **Verschieben und Papierkorb** werden **vorher** in der Tabelle vermerkt (`verschieben_geplant` mit Ziel bzw.
  `entfernen_geplant`, jeweils `medium_erledigt = 0, json_erledigt = 0`), dann schrittweise für Medium und zugehörige Begleit-JSON ausgeführt und einzeln quittiert, dann abgeschlossen (neuer Pfad bzw. `entfernt`). (`verschieben` aktualisiert heute nur `self.auftraege`.)
- Begleit-JSON: wie lokal; `herkunft` bleibt die Zeichenkette `"studio"` (die Oberfläche prüft darauf). Neu:
  `anbieter: "kie.ai"`, `kosten_usd`, `cloud: { modell_id, modell, revision, stufe, task_id, credits, credits_quelle,
  hochgeladen: [{ name, sha256 }] }`. Keine Variationsnummer, wenn das Modell keine kennt.
- Bibliothek: Kachel und Großansicht zeigen Modellname, „Cloud · kie.ai“ und Credits. Der Filter „Modell“ in
  `gefiltert()` wird um Cloud-Modelle erweitert. Die Auftragsleiste (`rasterZeichnen` filtert heute nach den lokalen
  Zuständen) zeigt Cloud-Aufträge mit ihren eigenen Zuständen und Knöpfen („Stand abfragen“, „Datei laden“,
  „Zuordnen“, „Als berechnet verbuchen“, „Stornieren“).
- „Nochmal“ und „Variation“ einer Cloud-Datei rechnen nicht sofort: Sie öffnen das vorbefüllte Formular und holen ein
  frisches Angebot; Hinweis „Cloud-Modelle liefern bei Wiederholung ein anderes Bild“.
- „Mit Änderungen“ ersetzt die Vorlagen im Formular vollständig; fehlt eine Datei, steht das da, bevor ein Angebot
  geholt wird.

### C7 Oberfläche

- Im Formular bei „Neues Bild“ (später „Bearbeiten“, Videos): Auswahl **„Rechnen mit“** – „Lokal (Qwen-Image 2.1)“ als
  Standard, darunter die sichtbaren Cloud-Modelle für diese Art. Die Auswahl wird nicht gemerkt; jedes neue Formular
  beginnt lokal. Ist Cloud aus oder fehlt der Schlüssel, erscheint die Auswahl nicht.
- Bei Cloud-Wahl: lokale Schalter (Qualitätsstufe, Genauigkeit, LoRA-Häkchen, Variationsnummer) verschwinden; nicht
  unterstützte Formate sind nicht wählbar. Ein Knopf „Angebot holen“ ersetzt den Startknopf; **Strg+Enter holt nur das
  Angebot, bestellt nie**.
- Das Angebot erscheint über dem Knopf: bei Festpreis „Nano Banana Pro · 2 Bilder · 36 Credits (≈ 0,18 $)“, bei
  Token-Preis (`"bis_zu"`) „GPT Image 2.6 · 2 Bilder · geschätzt ~20 Credits, reserviert bis 40 Credits (≈ 0,20 $)“ –
  jeweils samt „lädt hoch: Teamfoto.png, Logo.png · Guthaben 1.240 · diesen Monat frei 1.690“ und bei Annahme-Buchern
  (Kling 4.0) dem Zusatz „Wird bei Annahme sofort berechnet (Abbrechen erstattet nichts)“. Der Knopf heißt dann **„Für
  36 Credits bestellen (Schätzpreis)“** bzw. bei `"bis_zu"` **„Bestellen · 40 Credits reserviert (tatsächliche Kosten können höher liegen)“** – das ist der einzige bezahlte Start. Ändert sich
  danach etwas im Formular, verfällt das Angebot sichtbar.
- **Einstellungen „Cloud“** (ein Abschnitt im Studio): „Cloud einrichten“ beim ersten Mal; ein/aus; Schlüsseldatei
  (Pfad, „gefunden“ oder „fehlt“, nie der Inhalt); Guthaben mit „Aktualisieren“; Grenze je Auftrag und je Monat mit dem
  Satz „Schätzgrenzen – hart begrenzt nur das Guthaben bei kie.ai“; Verbrauch und Reservierungen des Monats; Modelle
  (sichtbar, gesperrt, Stufen mit Preis, Preisstand, „geprüft am“); offene Aufträge mit ihren Knöpfen. Guthaben und
  Modellliste werden nur hier und beim Angebot geladen: `einstellungen()` meldet nur `cloud_verfuegbar` und die
  Modellkennungen je Art.
- Schreibende Routen hinter dem vorhandenen Schutz (Host, Origin, `X-Werkstatt: 1`), mit kleiner Körpergrenze vor dem
  Lesen.

### C8 Einstellungen in `werkstatt\config.json` → `studio.cloud.kie`

`url`, `upload_url`, `ergebnis_hosts` (`["tempfile.aiquickdraw.com"]`), `schluessel_datei`, `schluessel_name`,
`usd_je_credit` (0,005), `abfrage_sekunden` (`{"bild": 5, "video": 10}`), `frist_sekunden` (`{"bild": 1500, "video":
2400}` als Standard, überschreibbar je Modellprofil), `ergebnis_max_mb` (`{"bild": 80, "video": 600}`),
`vorlage_max_mb` (30), `gleichzeitig` (2), `angebot_minuten` (10). Start-Grenzen beim Einrichten: 100 Credits je
Auftrag, 2.000 je Monat. Cloud ist nach dem Bau **nicht eingerichtet und aus**, bis Sascha es einrichtet.

## Scheiben

| Scheibe | Inhalt | Voraussetzung |
|---|---|---|
| C0 | Technische Probe (gelaufen am 29.11.2026) & Qualitätsentscheidung | erledigt; Schätzgrenzen und Qualitätsfreigabe (Verzicht auf neuen Blindvergleich) am 01.12.2026 von Sascha erteilt |
| S3a | Geprüfte Bildmodelle für „Neues Bild“ (`nano-banana-pro` als Festpreis-Profil + `gpt-image-2-6/sunburst-text-to-image` als `bis_zu`-Profil), ein Ergebnis je Bestellung: Angebot, Bestellung, SQLite-Bestand, Arbeiter, Nachholen aus `offen`, Ablage, Bibliothek, Einstellungen, Skill-Befehle; Dienststart mit Port vor `Werkstatt(cfg)` | Alle Voraussetzungen erfüllt (APPROVED + Arbeitsstand committet + Baufreigabe Sascha am 01.12.2026) |
| S3b | „Bearbeiten“ mit PNG-Vorlagen (blockweise bereinigter Upload aus dem Arbeitsspeicher: `gpt-image-2-6/sunburst-image-to-image`, `nano-banana-pro`, `nano-banana-2-1`), Anzahl über 1 | S3a abgenommen |
| S4 | Videos (`kling-4.0/keyframe-to-video` mit `first_frame_url` und optional `last_frame_url`, geprüfte Stufen 3 s und 5 s in 1080p/720p, `buchung_ab: "annahme"`; optional `bytedance/seedance-2-5` mit `aspect_ratio: "adaptive"` bei Startbild): Maße, Dauer, Bildrate und Ton der Datei werden erfasst, lokale Folgeaktionen (Weiterführen, Hochrechnen, Gesicht) nur angeboten, wenn die Datei passt (`mp4_info` verlangt 24 Bilder/s und Ton) | S3b abgenommen, eigenes Ja |
| später | Weitere Videolängen (8/10 s nach Preisbeleg); JPEG- und WebP-Vorlagen; geführtes „Modell hinzufügen“ | Entscheidung Sascha |

Bau je Scheibe durch Codex Sol (xhigh) im eigenen Worktree, Abnahme durch Claude am echten Studio; bezahlte
Abnahmeschritte nur mit Saschas Ja.

## Tests (Standardbibliothek, ohne Netz; kie.ai als nachgebauter Testserver)

- Angebot: vollständig gespeichert (Arbeiter rechnet nach Neustart aus dem Angebot); Bindung an Eingaben, Vorlagen und
  Profil-`revision`; abgelaufen → Bestellung abgelehnt; schon bestellt → dieselben Kennungen, auch nach Ablauf und bei
  ausgeschalteter Cloud; Schätzbetrag bei Anzahl über 1.
- Grenzen: 40 Credits Monatsrest, zwei gleichzeitige Bestellungen à 36 → genau eine angenommen; Monatswechsel (Buchung
  zählt im Monat des Versandbeginns, auch wenn das Laden im Folgemonat endet); Grenze ändern während einer Bestellung →
  eine von beiden Reihenfolgen, nie ein halber Stand.
- Absturzpunkte, einzeln: unmittelbar **vor** dem Speichern von `senden` (→ `wartet`, wird gesendet); unmittelbar
  **nach** dem Speichern, vor dem Aufruf (→ `unklar`, kein Aufruf beim Wiederanlauf); nach Annahme ohne gespeicherte
  Antwort (→ `unklar`); nach Speichern der `task_id` (→ Abfragen geht weiter). Kein zweites `createTask` bei
  Netzfehlern, 5xx, Zeitüberschreitung.
- Zweiter Dienststart neben einem laufenden: kein zweiter Arbeiter, kein Wiederanlauf.
- `unklar`: bleibt reserviert; „Als berechnet verbuchen“ und spätere Zuordnung einer `task_id` ergeben zusammen genau
  eine Buchung; ohne Nachweis gibt es keinen Weg „freigeben“.
- Preisabweichung: gemeldeter Betrag über Profilpreis → Modell gesperrt, wartende Aufträge `angehalten`, kein weiterer
  Versand.
- Ein offener Auftrag ist nach 151 weiteren abgeschlossenen Aufträgen noch erreichbar.
- Zwei Ergebnisse, zweites Laden bricht ab → der nächste Versuch lädt nur das fehlende; abgelaufene Adresse → neue
  Adresse über die `task_id`, keine Bestellung.
- Abbrechen: in `wartet` und `hochladen` → `storniert` und Betrag frei; ab `senden` bleibt der Betrag.
- Sicherheit: Vorlage außerhalb der erlaubten Quellen → kein Angebot; nach dem Angebot ausgetauschte Vorlage (auch die
  zweite von zweien) → kein einziger Upload; Datei zwischen Prüfen und Senden ersetzt → gesendet werden die geprüften
  Bytes; zu große oder zu viele Bildpunkte → abgelehnt; Weiterleitung bei einem Aufruf mit Schlüssel → abgelehnt;
  Download-Ziel auf lokale oder private Adresse → keine Verbindung; fremder Host → Abbruch. Eine Studio-PNG mit Prompt,
  Arbeitsablauf und Pfad im Dateikopf: Die gesendeten Bytes enthalten nur die erlaubten Blöcke und keinen dieser Marker;
  die Bilddaten sind gleich. Der Testschlüssel kommt in keiner Antwort, keinem Log, keiner Datei unter `daten` und
  keiner Begleitdatei vor.
- Bestand: fehlende oder beschädigte Datenbank bei vorhandener Merkdatei → Bestellungen gesperrt, nichts wird neu
  angelegt. Schlüsselleser mit künstlicher Datei (Leerzeilen, Anführungszeichen).
- Ablage: Eintrag in `dateien` vor der Veröffentlichung; Namenskollision → neuer Name; fremde Begleitdatei ohne Medium
  wird beim Start nicht angefasst; Cloud-Datei ohne Begleitdatei bleibt in `_info` eine Cloud-Datei; verschobene und
  in den Papierkorb gelegte Ergebnisse werden nicht nachgeladen.
- Runde 3 + C0-Nachtrag (01.12.2026): zwei Fenster lösen dasselbe Angebot gleichzeitig ein → ein Satz Aufträge; Angebot
  nach Modellsperre oder geänderter `revision` → abgelehnt; Bestellung am Monatsletzten, Versand am Ersten bei
  ausgeschöpftem neuem Monat → `angehalten`, kein Versand; `buchung_ab == "annahme"` setzt bei `task_id` auf
  `berechnet`, `buchung_ab == "abschluss"` hält während `laeuft` und `offen` die volle Obergrenze (`reservier_betrag`)
  `reserviert` (auch wenn `recordInfo` dort `creditsConsumed: 0` oder `null` liefert!) und bucht erst bei `success` auf
  den echten `creditsConsumed`-Wert um (Differenz wird frei); bei `preis_art == "bis_zu"` (z. B. Obergrenze 20) sperren
  `7,74` oder `1,45` Credits das Modell **nicht**, `20,01` Credits sperren sofort und halten ungesendete Aufträge an;
  Nachholen aus `offen` über „Stand abfragen“ (auch nach Dienst-Neustart) fragt dieselbe `task_id` ab und sendet nie ein
  zweites `createTask`; Erstattung bzw. `fail` mit `creditsConsumed == 0` ändert genau diese Buchung; Seedance mit
  Startbild sendet `aspect_ratio: "adaptive"`; PNG mit angehängten Bytes, mit zu langem oder zu kurzem Bildstrom, mit
  16 Bit, Palette oder Zeilensprung → abgelehnt; gültige PNG → gesendete Datei enthält nur `IHDR`, `IDAT`, `IEND`,
  Bilddaten gleich; Vorlage außerhalb der Studio-Wurzel → kein Angebot; Weiterleitung auf `http` beim Laden → Abbruch;
  Absturz zwischen Verschieben bzw. Papierkorb und Datenbank → der Start schließt die Aktion getrennt nach Medium und Begleit-JSON ab, nichts wird bei `verschieben_geplant`/`entfernen_geplant` nachgeladen und neu belegte Pfade bleiben unberührt; Projektordner als Verzeichnisverknüpfung außerhalb der Studio-Wurzel → Angebot, Veröffentlichung, Verschieben und Wiederanlauf abgelehnt; Modellsperre entwertet offene Angebote dauerhaft (auch nach Entsperren bei gleicher `revision` abgelehnt), Preiserhöhung verlangt Ersatz-Angebot mit atomarer Ablösung von `angehalten`; `unklar`-Zuordnung einer fremden `task_id` mit `fail`/`0` ohne vollen Eingabebeleg entlastet die Reservierung nicht; `fail` mit `creditsConsumed: null` nach höherer Annahmebelastung behält `belegte_credits`; PNG mit ungültigem Zeilenfilter (`> 4`) oder `unused_data` → abgelehnt, RGB-PNG mit gültigem `tRNS` → verlustfrei RGBA ohne `tRNS`-Verlust; zweiter Dienststart neben einem laufenden lässt auch die lokalen Aufträge unberührt.
- Beide bestehenden Testläufe bleiben grün; lokale Aufträge erzeugen denselben Graphen wie vorher.

## Skill und Doku (Claude, fester letzter Schritt)

- `Skills\aktiv\bild-video-studio`: eigene Befehle `studio.py cloud-angebot …`, `cloud-bestellen <Kennung>`,
  `cloud-stand <Auftrag>` mit den Cloud-Zuständen (der Skill behandelt heute `laden` als beendet – die lokalen
  Wartewege werden für Cloud nicht benutzt). Regel in SKILL.md: Cloud nur nach Saschas ausdrücklichem Ja für das
  konkrete Angebot. Gegen eine Werkstatt ohne `cloud_verfuegbar` endet der Befehl mit Klartext und ohne lokalen Auftrag.
- STUDIO.md (Abschnitte 3, 9, 10, 11), PLAN.md (Probe mit Zahlen, Abnahme), AGENTS.md (ein Absatz),
  `video-regie\references\api-anbieter.md` (Verweis auf den neuen Weg).

## Grenzen für den Bau

- Keine neuen Pakete. Ausgehende Aufrufe nur an die festen kie.ai-Hosts und die freigegebenen Ergebnis-Hosts.
- Kein Schlüssel im Repository, in Tests, Logs oder Ausgaben; der Bauende liest die Schlüsseldatei nicht und macht keine
  bezahlten Aufrufe (Tests nur gegen den Nachbau).
- `werkstatt\daten` bleibt außerhalb des Repositorys. Bestehende Begleitdateien werden nie überschrieben.
- Keine Commits oder Pushes ohne Saschas Auftrag.

## Nicht Teil

- Andere Anbieter (fal, Replicate, Higgsfield), Ton- und Musikmodelle, Rückruf-Adressen, automatische Modellwahl,
  Preisvergleich, automatischer Rückfall.
- Freies Bearbeiten von Modellprofilen in der Oberfläche; mehrere Ergebnisse je Anbieter-Auftrag.
- Änderungen an `video-regie\scripts\api.mjs`.

## Abnahme (Claude, am echten Studio; bezahlte Schritte mit Saschas Ja)

- **S3a:** (1) Ein neues Bild mit dem geprüften Modell: Datei, Begleit-JSON, Buchung und Guthabenanzeige stimmen mit
  kie.ai überein. (2) Grenze je Auftrag und je Monat lehnen ab, bevor irgendein Aufruf hinausgeht. (3) Doppelklick auf
  den Preisknopf und erneutes Senden derselben Angebotskennung: ein Auftrag, eine Buchung. (4) Werkstatt während
  `laeuft` neu starten: Ergebnis kommt, eine `task_id`, eine Buchung. (5) Netz während des Wartens trennen: kein zweiter
  Auftrag. (6) ComfyUI aus: Cloud-Bild rechnet trotzdem; ein lokales Bild rechnet neben einem Cloud-Auftrag.
  (7) Suche nach dem Schlüssel in `logs`, `werkstatt\daten`, Begleitdateien und Antworten: kein Treffer.
  (8) Cloud aus: Auswahl fehlt, eine von Hand geschickte Bestellung wird abgelehnt. (9) Datenbank umbenannt:
  Bestellungen gesperrt, nichts neu angelegt. (10) Ergebnis in ein anderes Projekt verschoben und eines in den
  Papierkorb gelegt, Werkstatt neu gestartet: nichts wird nachgeladen. (11) Beide Testläufe grün.
- **S3b:** Bearbeiten mit einer Studio-PNG als Vorlage: gesendet werden nur die erlaubten Blöcke (im Test an den Bytes,
  am echten System an einer Stichprobe); Vorlage nach dem Angebot ersetzt → kein Upload; Anzahl 2 → zwei Aufträge, zwei
  Buchungen.
- **S4:** je ein Video aus Text und aus Bild; Fristen und Größengrenze greifen; Folgeaktionen erscheinen nur bei
  passender Datei.

## Entscheidungen nach den Runden

1. **Eigener Einstieg und eigener Bestand** statt eines Feldes am lokalen Auftrag.
2. **Angebot mit Kennung**, vollständig gespeichert, statt „Credits bestätigt“.
3. **Geprüfte, typisierte Modellprofile** statt frei änderbarer Eingabe-Schablonen; ein Ergebnis je Anbieter-Auftrag.
4. **Eine SQLite-Datenbank** für Einstellungen, Angebote, Aufträge, Dateien, Buchungen; nur ausdrücklich angelegt.
5. **Schätzgrenzen statt zugesagter Höchstbeträge**; hart begrenzt nur das Guthaben; Preisabweichung sperrt das Modell
   und hält wartende Aufträge an.
6. **Nie von selbst neu anlegen; `unklar` bleibt gebucht**, bis ein Beleg vorliegt.
7. **Uploads zuerst nur PNG**, blockweise bereinigt, aus dem Arbeitsspeicher gesendet.
8. **Erst ein Modell, eine Art, ein Ergebnis** (S3a), dann erweitern.

## Stand des Gegenlesens

**`VERDICT: APPROVED`** durch Astra (`gpt-6.2-astra`, `xhigh`, Thread `01a2311c-6317-7ee3-b1f3-412e53f5c934`, 01.12.2026) nach den drei Vorrunden vom 28./29.11.2026 sowie Runde 4, Runde 5 und Abschlussbestätigung am 01.12.2026. Vollständiges Protokoll in [SPEC-studio-look-cloud-REVIEW-LOG.md](SPEC-studio-look-cloud-REVIEW-LOG.md). Vor dem Baustart von S3a fehlt damit nur noch Saschas ausdrückliches Go (Qualitätsentscheidung zu den C0-/Reel-Ergebnissen) und das Festziehen des Arbeitsstands in `KI-Zentrale`.

## Risiken und offene Fragen

- **Kein klarer Gewinn in C0** für Saschas Motive: dann endet das Vorhaben dort.
- **Kein verbindlicher Höchstpreis:** siehe „Was die Grenzen leisten“. Ohne Saschas Zustimmung dazu kein Bau.
- **Unklarer Zustand** lässt sich ohne Hilfe von kie.ai nicht sicher auflösen; er kostet dann Monatsrest, nicht
  zwingend Geld. C0 prüft, ob es eine Auftragsliste gibt.
- **kie.ai ändert Modelle und Preise oft.** Jede Änderung braucht ein neues Profil mit Beleg.
- **Meldet kie.ai keine Credits je Auftrag**, bleiben Buchungen „geschätzt“, und die Preisabweichung lässt sich nur am
  Guthaben erkennen. C0 klärt das; dann entscheidet Sascha, ob das reicht.
- **Datenschutz:** Vorlagen liegen bei einem Anbieter außerhalb der EU. Auf der Workstation liegen keine Patientendaten
  (Sascha, 25.10.2026); der Hinweis im Formular bleibt.
- **Arbeitsstand:** `werkstatt\studio.py` und `werkstatt\web\studio.js` haben ungecommittete Änderungen („Gesicht
  verbessern“). Der Bau beginnt erst auf einem Stand, der diese enthält.
