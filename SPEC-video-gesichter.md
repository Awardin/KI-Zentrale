# Probeplan: Kleine Gesichter in H3-Videos nachträglich reparieren

_Stand 26.11.2026, Claude, nach Codex-Runden 1–3 (Astra xhigh, Protokoll `SPEC-video-gesichter-REVIEW-LOG.md`;
Runde 3 ohne formales APPROVED, ihr letzter P1 und P2 wie vorgeschlagen eingearbeitet)._
Anlass: Video „How to fix Messy Faces in MiniMax H3 Videos“ (bigboss97, 26.11.2026) mit dem Workflow
`Pixelailabs/ComfyUI-H3-FaceFix-PixelAILabs` (MIT). Sascha: „Ja, Probe planen.“ Nur eine Probe, kein Einbau ins Studio.
Kein ComfyUI-Update, keine fremden Knoten, keine Downloads.

## Frage der Probe

Bei 960 × 544 zerfließen kleine Gesichter (Totale, ~30–60 px hoch). Der fremde Workflow schneidet das Gesicht über den
ganzen Clip mitlaufend aus, rechnet den Ausschnitt groß (768 × 768) mit einem Referenzporträt neu und setzt nur das
Gesicht verkleinert zurück. Lässt sich das **mit unseren Kernknoten (ComfyUI 0.37) plus eigenem Ausschneiden/Einsetzen in
Python** nachbauen, und wird das Gesicht dabei bei normaler Größe sichtbar besser als mit einer billigen Kontrolle
(lokal schärfen), ohne Nähte, Flackern oder fremdes Gesicht?

## Was übernommen wird und was nicht

| Fremder Workflow | Probe |
|---|---|
| YOLO-Gesichtserkennung + Identitätsabgleich (insightface) | SAM 3.1 (`SAM3_VideoTrack`, Text „face“, Kernknoten) liefert Masken je Bild; Rahmen, Auswahl und Plausibilität in Python |
| `H3FaceTrackCrop` / `H3FaceStitch` (Carasibana) | eigenes Skript mit denselben Grundwerten: Ausschnitt 2,5 × Gesichtshöhe, Glättung Mitte 21 / Größe 51 Bilder (Gauß, σ = Fenster/6), 768 × 768 |
| Singularity-ref2va + Pika-Flex-Turbo-8-Schritt-LoRA, euler/beta, 8 Schritte, `denoise` 0,5 | unser ref2va INT8 + PDD-8-Schritt-LoRA (`acc8`), euler, **`ManualSigmas`** (siehe „Rauschstärke“), `ModelAttentionBackend` |
| Referenzbild über `MiniMaxH3ReferenceToVideo`, leerer Prompt | gleich (Kernknoten), Video-VAE angeschlossen, damit das Porträt auch über `minimax_refs` ins Modell geht |
| Ton als festgehaltenes Ton-Latent | Ton als Führung (`MiniMaxH3AddGuide`, laut Quelltext mit Referenz verträglich); Originalton am Ende unverändert eingemuxt |
| Größen-Ausblendung: voll bis 110 px, keine ab 180 px (bei 1080p, mit Videohöhe skaliert) | gleich: bei 544 px Höhe voll bis 55 px, keine ab 91 px, dazwischen Smoothstep |
| Maske im Latent + `DifferentialDiffusion` | **nicht in dieser Probe** (H3 bündelt Bilder zeitlich 1-4-4-4-4 und räumlich 2 × 2; braucht eigene Vorarbeit) |
| VOSR2-Nachschärfen (lädt beim ersten Lauf ~7 GB selbst) | nicht Teil |

## Rauschstärke (wichtigster Stellhebel)

H3 verschiebt die Sigmas mit Faktor 12. `denoise` 0,5 bei 8 Schritten heißt deshalb Start bei σ ≈ 0,923: Vom
Ausschnitt bleiben nur ~8 % – praktisch Neurechnen nach Vorlage (wie beim Hochrechnen mit 0,909, das Gesichter jünger
machte). Die Probe setzt die Sigmas ausdrücklich (`ManualSigmas`, Ende des 16-Schritt-Plans „simple“, Verschiebung 12):

- **S92 – 8 Schritte ab 0,923:** `0.923077, 0.903403, 0.878049, 0.845375, 0.800000, 0.735333, 0.631579, 0.446545, 0.0`
  (Rest von „simple“; der fremde Workflow nimmt „beta“ mit ähnlichem Startwert, die Kurve dazwischen ist anders)
- **S80 – 4 Schritte ab 0,80 (näher am Ausschnitt):** `0.800000, 0.735333, 0.631579, 0.446545, 0.0`

S92 und S80 sind zwei Gesamtverfahren (Startwert *und* Schrittzahl verschieden). L2 gegen L4 zeigt, welches praktisch
besser ist; der Einfluss des Startwerts allein bleibt offen.

Der Trockenlauf rechnet die Liste aus dem ComfyUI-Code nach (`BasicScheduler` 8/0,5 auf dem geladenen Modellobjekt
ohne Grafikkarte, sonst die Formel `12t/(1+11t)`) und bricht bei Abweichung > 1e-4 ab.

## Ablauf

**Stufe 1 – Gesicht finden (ComfyUI, GPU, unter 1 min):**
`LoadVideo` (`<pfad> [output]`) → `GetVideoComponents` → `CheckpointLoaderSimple` (`sam3.1_multiplex_fp16`) →
`CLIPTextEncode` „face“ → `SAM3_VideoTrack` (Schwelle 0,5, `detect_interval` 1, `max_objects` 4; bei unseren Clips mit
ein bis zwei Personen reicht das) → je Objekt `SAM3_TrackToMask` (`object_indices` „0“ … „3“) → `MaskToImage` →
`SaveImage` (PNG je Bild, Ordner `Gesicht-Test`). Wichtig aus dem Quelltext: Die Objektnummer sortiert nach Trefferwert,
nicht nach links/rechts; ein fehlender Index liefert schwarze Masken ohne Fehler.

**Stufe 2 – Spur und Ausschnitt (Python, CPU):**
- **Auswahl:** Claude wählt die Zielperson auf einem eindeutigen Bild (Index plus Ort, z. B. „Objekt 1, links“). Das
  Skript schreibt ein Spurvideo (Rohrahmen, Objektnummern, geglätteter Ausschnitt, Einsetzmaske über dem Original), das
  Claude ansieht, bevor eine Grafikkarte rechnet. Leere Spur oder Personenwechsel → Stopp.
- **Plausibilität je Bild:** Rohrahmen der Maske (Schwelle 0,5). „Unklar“, wenn die Maske leer ist, die Mitte mehr als
  0,5 Gesichtshöhen gegenüber dem Vorbild springt oder die Höhe sich um mehr als 30 % ändert.
- **Lücken:** Für den H3-Eingang braucht jedes der 124 Bilder einen Ausschnitt. Über unklare Bilder wird die
  Ausschnittbahn deshalb immer linear zwischen den bestätigten Nachbarn gefüllt (am Anfang/Ende gehalten) – sie dient
  dort nur als Eingang, eingesetzt wird nichts: **Gewicht 0 ab dem ersten unklaren Bild**; das Ein- und Ausblenden
  (über bis zu 6 Bilder) liegt nur auf bestätigten Bildern vor bzw. nach der Lücke. Sind mehr als 25 % der Bilder
  unklar oder ist eine Lücke länger als 12 Bilder, gilt der Clip für diese Probe als nicht auswertbar (Stopp vor H3).
- **Ausschnittbahn:** Mitte und Höhe der bestätigten Bilder glätten (Gauß, gespiegelter Rand, Fenster 21 bzw. 51).
  Ausschnitt quadratisch, Seite = 2,5 × geglättete Höhe (mindestens 64 px).
- **Geometrie:** eine einzige affine Abbildung Original ↔ Ausschnitt mit festgelegter Pixelmitten-Konvention
  (Pixel i liegt bei i + 0,5). Abtasten bilinear. Für den **Modelleingang** (RGB, die VAE braucht überall Farbe) wird
  außerhalb des Bildes mit dem nächsten Randpixel aufgefüllt; daneben wird eine **Gültigkeitsmaske** (1 im Bild, 0
  außerhalb) mit derselben Abbildung abgetastet und in `transform.json`/als PNG mitgeführt.
- **Gewicht je Bild:** `lo = 110 · H/1080`, `hi = 180 · H/1080`, `w = 1 − smoothstep((h − lo)/(hi − lo))` × Plausibilität.
- **Ausgabe:** Ausschnitt-Video verlustfrei, das `GetVideoComponents` liest (Originalton mit drin), `transform.json`
  (je Bild: Rohrahmen x/y/b/h, geglättete Mitte und Seite, Gewicht, unklar ja/nein, Gültigkeitsanteil) und das
  Spurvideo.
- **Vor dem Senden:** Quelle und Ausschnitt mit PyAV wirklich dekodieren: genau 124 Bilder in Reihenfolge,
  24-fps-Zeitstempel, Maße, Ton vorhanden. Sonst Abbruch.

**Stufe 3 – Neu rechnen (ComfyUI, GPU):**
- Modell: `UNETLoader` ref2va INT8 → `SelectModelDevice` → `LoraLoaderModelOnly` (`acc8`-LoRA, 1,0) →
  `ModelAttentionBackend` (`comfy kitchen attention`). Text-Encoder wie im Studio; Kodieren mit der fp16-Video-VAE,
  Dekodieren mit der INT8-VAE (wie Hochrechnen). Alle Lader mit ausdrücklichem Gerät (`Select…Device`).
- `LoadVideo` (Ausschnitt) → `GetVideoComponents` → `VAEEncode` → `LTXVConcatAVLatent` (Video = kodierter Ausschnitt,
  Ton = leerer Tonteil aus `LTXVSeparateAVLatent` des Conditioning-Knotens).
- Conditioning **mit Referenz:** `MiniMaxH3ReferenceToVideo` (Prompt leer, 768 × 768, Länge 124,
  `ref_image_size` „match“, Eingang `ref_images.ref_image_0` = Porträt, `vae` = fp16-Video-VAE, `audio_vae`).
  **Ohne Referenz:** `MiniMaxH3ImageToVideo` (Prompt leer, ohne Startbild).
- Ton: Originalton auf die Bilddauer bringen und **am Ende mit Stille auf genau 207 × 800 = 165.600 Samples bei
  32 kHz (nach dem Umrechnen auf die Rate der Ton-VAE)** auffüllen – so viele Positionen wie das Ziel-Latent; sonst
  schneidet der VAE-Wrapper mittig und verliert ~8 ms am Anfang. Der Trockenlauf prüft Samplezahl *und* 207 Positionen.
  → `MiniMaxH3AddGuide` (`frame_idx` 0).
- `KSamplerSelect` euler, `ManualSigmas` (S92 bzw. S80), `RandomNoise` Nummer 1, `BasicGuider`,
  `SamplerCustomAdvanced` → `VAEDecode` → `SaveImage` (PNG je Bild).
- **Kontrollzweig im selben Graph:** `VAEDecode` direkt aus dem kodierten Ausschnitt (ohne Sampling) → `SaveImage`.
  Zeigt, was allein der VAE-Rundlauf ändert.

**Stufe 4 – Zurücksetzen (Python, CPU):**
- **Einsetzmaske `m`** aus dem *beobachteten* Rahmen je Bild (leicht geglättet, Fenster 5), über dieselbe Abbildung in
  den Ausschnitt übertragen; erweitert um 0,25 × Gesichtshöhe und weich (Gauß) über 0,2 × Gesichtshöhe – beides in
  Originalpixeln festgelegt, für den Ausschnitt mit `768 / Seite` umgerechnet.
- **Hauptfassung, vor der Sichtung festgelegt:** Rahmenmaske + Farbangleich „zeitlich geglättet, begrenzt“
  (Mittelwert/Streuung je Kanal im Gesichtsrahmen, über 9 Bilder geglättet, Verstärkung auf 0,8–1,25 begrenzt). Nur sie
  kommt in den verdeckten Vergleich. Nebenfassungen (nur CPU, nur Claudes Sicht): Farbangleich aus; SAM-Maske statt
  Rahmen (0,1 × Gesichtshöhe erweitert und weich).
- **Zurück ins Original:** Alpha im Ausschnitt **genau einmal** bilden: `a = m · w · gültig`. Farbe mit genau diesem
  `a` vormultiplizieren, dann `a` und `farbe·a` gemeinsam mit Antialiasing auf die Ausschnittgröße im Original bringen
  und subpixelgenau einsetzen: `neu = original · (1 − a') + (farbe·a)'` (Strich = zurückgerechnet).
- Der **VAE-Kontrollzweig** wird mit derselben Spur, Maske, Farbregel und denselben Gewichten eingesetzt.
- Außerhalb der Maske bleiben die Pixel vor dem Kodieren gleich (Prüfung im Skript, Abbruch sonst) – damit bleibt in
  Clip A auch die zweite Person unangetastet.
- **Speichern:** H.264 CRF 16, yuv420p, 24 fps, Originalton kopiert (`-c:a copy`). Danach prüfen: Bildzahl 124,
  Start-Versatz Ton/Bild und Dauer gleich wie beim Original (ffprobe) **und** MD5 der Tonpakete gleich dem Original
  (`ffmpeg -map 0:a -c copy -f md5`). Das Original wird für den Vergleich genauso neu kodiert.
- **Clip A, zweite Person:** In keinem Bild darf die Einsetzmaske (`a' > 0,01`) die SAM-Gesichtsmaske der anderen Person
  berühren – sonst Stopp vor H3 (Prüfung schon nach Stufe 2 mit `w = 1`). Ist die SAM-Maske der zweiten Person in
  einem Bild leer, obwohl sie sichtbar nah am Einsetzbereich steht, bestätigt Claude dieses Bild im Spurvideo von Hand.

## Tests ohne Grafikkarte

1. **Synthetischer Geometrietest (vor allem anderen):** künstlicher Clip mit asymmetrischer Marke, Bewegung in
   Viertelpixeln, Kontakt mit dem Bildrand. Ausschneiden → unverändert zurücksetzen: Marke liegt auf ≤ 0,25 px genau,
   kein Randpixel wird eingemischt.
2. **Nulltest nach Stufe 2 (echter Clip):** unveränderten Ausschnitt zurücksetzen. Je Bild: aktive Maskenfläche > 0 in
   jedem Bild mit Gewicht > 0, mittlere Abweichung im Maskenbereich ≤ 2/255. **Jede Überschreitung ist ein Stopp** vor
   H3, bis die Ursache geklärt ist.
3. **Trockenlauf Graphen:** Sigmas (siehe oben), Tonpositionen, Knoten und Verbindungen als JSON; nichts gesendet.

## Clips und Läufe

| Lauf | Clip | Gesicht | Referenz | Sigmas | GPU |
|---|---|---|---|---|---|
| L0 | **Clip B erzeugen:** Studio „Video mit Referenz“ (Skill `bild-video-studio`), Bild 1 = `Werkstatt-Abnahme/Bild_00027_.png`, Totale, sie geht von hinten im Trainingsraum ein paar Schritte auf die Kamera zu und sagt „Schön, dass Sie heute mitmachen – bleiben Sie ganz locker.“ (m/b für Lippenschluss); 960 × 544, 5 s, 8 Schritte, feste Nummer. Gesicht anfangs ≤ 55 px, sonst einmal mit „weiter entfernt“ wiederholen | – | – | – | ~2 min |
| T | Stufe 1 für Clip A und B | – | – | – | ~2 min |
| L1 | **Clip A** `Werkstatt-Abnahme/Video_00017_.mp4` (aus Text, zwei Personen in der Totale, Gesichter ~40 px, weich) | Frau links | ohne | S92 | ~3 min |
| L2 | Clip B | Therapeutin | `Bild_00027_` | S92 | ~3 min |
| L3 | Clip B | Therapeutin | ohne | S92 | ~3 min |
| L4 | Clip B | Therapeutin | `Bild_00027_` | S80 | ~2 min |

Zusammen etwa 17 min Grafikkarte (erster Lauf mit Laden länger). Alles Weitere (S80 für Clip A, Mann in Clip A,
zweite Nummer, Maske im Latent) erst nach Ansicht und Saschas Ja. Grenze: Clip B entsteht aus demselben Porträt – der
günstige Fall; Clip A prüft den Fall ohne Porträt.

## Auswertung

Je Clip ein **Vergleichsbogen bei 1× Größe** (Video nebeneinander, Reihenfolge gemischt, Namen A–F, Schlüssel in
einer eigenen Datei), nur Hauptfassungen: Original (gleich kodiert), Original mit milder lokaler Schärfung im Gesicht
(billige Kontrolle, CPU), VAE-Rundlauf (gleich eingesetzt), L-Fassungen. Sascha wählt ohne Namen; Claude bewertet
getrennt davon ehrlich je Fassung:

1. Gesicht sauberer bei normaler Größe? (Augen, Mund, Konturen; 4×-Ausschnitte nur als Beleg)
2. L2/L4: der Frau aus `Bild_00027_` ähnlich? L1/L3: dieselbe Person wie vorher, nicht jünger oder fremd? Ob das
   Porträt etwas bringt, entscheidet **nur L2 gegen L3**.
3. Nähte, Farbpumpen, Flackern, springendes Gesicht; bei Kopfdrehung kein zweites Auge, kein Doppelmund, kein Gesicht
   auf Hand oder Hinterkopf.
4. **Lippenschluss:** Vor L2–L4 markiert Claude im Original von Clip B einen sichtbaren Lippenschluss (m/b) mit
   Bildnummer (in `lauf.json`). Fehlt er oder liegt er in einem Bild mit Gewicht < 0,5, ist die Synchronprobe nicht
   auswertbar. Liegt er im Ergebnis mehr als ±1 Bild daneben, ist diese Fassung von der Freigabe ausgeschlossen.
5. **Wirksamkeit:** Mindestens die Hälfte der Bilder mit sichtbarem Zielgesicht hat `w ≥ 0,5`, und dort deckt `a'` den
   beobachteten Gesichtsrahmen zu ≥ 95 % mit mindestens `0,5 · w`. Sonst „nicht auswertbar“ statt „kein Gewinn“.
6. Je Stufe Zeit (kalt/warm getrennt, Wartezeit getrennt) und Spitzenspeicher je Karte; je Lauf eine `lauf.json`
   (Quell-SHA-256, Graph, Nummer, Sigmas, Transform-Datei, markiertes Lippenbild).

**Einbau-Spec nur, wenn** L2 oder L4 bei 1× klar besser ist als Original, Schärfungs-Kontrolle **und VAE-Rundlauf**,
erkennbar die Frau aus dem Porträt, ohne sichtbare Nähte oder Flackern, Punkt 5 erfüllt ist, **der vorab markierte
Lippenschluss im Original bei `w ≥ 0,5` liegt und im Ergebnis innerhalb von ±1 Bild sichtbar ist** (eine nicht
auswertbare Synchronprobe reicht nicht), und ein Gesicht in 5 s vom Finden bis zur fertigen Datei nicht länger als
~5 min (warm) braucht. Eine Nummer belegt nur diesen Fall; vor
einem Einbau käme eine zweite. Sonst Befund in PLAN.md, nicht einbauen.

## Rahmen

- **Bauen:** Codex Sol xhigh (Skill `codex-build`) schreibt `gesicht_probe.py` mit den Befehlen `geometrietest`,
  `finden` (Stufe 1), `ausschnitt`, `nulltest`, `trocken`, `rechnen` (Stufe 3), `zuruecksetzen`, `vergleich`. Läuft im
  Python des ComfyUI-venv (torch, numpy, PIL, av) mit dem ffmpeg aus WinGet. Graph-Hilfen aus `werkstatt\studio.py`
  importieren statt kopieren; `studio.py` bleibt unverändert. Claude liest den Code, macht die Tests ohne Grafikkarte und
  startet die GPU-Läufe selbst.
- **Platz (AGENTS.md):** nur wenn keine Transkription und kein Sprachmodell auf den Karten liegt und die Werkstatt auf
  Prozess 1 weder rechnet noch eine Anmeldung hält (vorher `/api/platz` lesen). Dann wie die Werkstatt: Anmeldung unter
  dem Schlüssel von Prozess 1 („bild-video“) auch ohne Zusatzbedarf, `bedarf_mib` je Karte, Puls alle 20 s
  (`/api/platz/halten`), eigene Prompt-ID; bei Zeitüberschreitung oder Abbruch halten, bis ComfyUI bestätigt steht, dann
  freigeben. Bedarfe sind **Gesamtbedarfe**: Sie gehen als `bedarf` in `platz_fehlt` (`werkstatt\studio.py`), das den
  schon von ComfyUI belegten Speicher abzieht; angemeldet wird nur dessen `zusatz`, bei `fehlend` oder HTTP 409 wird
  gewartet. Stufe 1: SAM rechnet auf der Standardkarte von Prozess 1 → Bedarf dort. Stufe 3: Verteilung wie beim
  Hochrechnen (Modell auf der FE, Text-Encoder und VAEs auf der Suprim, Gesamtbedarf haupt 22.528 / neben 9.216 MiB als
  vorsichtige Obergrenze); die erste echte Belegung wird gemessen und für die folgenden Läufe vermerkt.
  L0 läuft normal über das Studio.
- **Ablage:** alles in `Arbeitsmaterial\Studio\Gesicht-Test\`. Originale bleiben unverändert, keine Begleitdateien
  überschreiben. Skript während der Probe im Scratchpad; wenn sie trägt, bleibt es als `SPEC-video-gesichter-probe.py`
  im Repository als Beleg (wie bei Test A).
- **Nicht Teil:** Studio-Art, Oberfläche, Skill, ComfyUI-Update, fremde Knotenpakete, YOLO-, Pika- oder
  Singularity-Wechsel, Maske im Latent, mehrere Gesichter in einem Lauf, Szenenschnitte.
