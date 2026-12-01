"""CPU-Schritte für „Gesicht verbessern“. Läuft isoliert im ComfyUI-venv."""

import argparse
import hashlib
import itertools
import json
import math
import re
import shutil
import subprocess
import sys
import uuid
import wave
from contextlib import contextmanager
from fractions import Fraction
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageOps

FPS, BILDER = 24, 124
TONRATE, TON_HOP = 32000, 800
FORMAT_HINWEIS = "Bisher nur für 5-s-Videos in den Studio-Formaten."


class Fehler(Exception):
    pass


def laden(pfad):
    return json.loads(Path(pfad).read_text(encoding="utf-8"))


def schreiben(pfad, daten):
    with pfad.open("x", encoding="utf-8") as f:
        json.dump(daten, f, ensure_ascii=False, allow_nan=False)


def sha(pfad):
    with pfad.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def programm(name):
    pfad = shutil.which(name)
    if not pfad:
        raise Fehler(f"{name} fehlt im PATH.")
    return pfad


def ton_positionen(bilder=BILDER):
    # temporal_shape in nodes_minimax_h3, 40 Ton-Latent-Positionen pro Sekunde.
    ausgerichtet = max(5, bilder) + (5 - max(5, bilder)) % 17
    return round(Fraction(ausgerichtet * (TONRATE // TON_HOP), FPS))


def zeit(frame):
    if frame.pts is None or frame.time_base is None:
        raise Fehler("Ein Bild oder Tonpaket hat keinen Zeitstempel.")
    return frame.pts * frame.time_base


def videobilder(pfad, masse, rgb=True):
    with av.open(str(pfad)) as clip:
        if len(clip.streams.video) != 1 or clip.streams.video[0].average_rate != FPS:
            raise Fehler(FORMAT_HINWEIS)
        start = vorher = None
        n = 0
        for i, bild in enumerate(clip.decode(video=0)):
            if (bild.width, bild.height) != masse:
                raise Fehler(f"Bild {i}: Erwartet {masse[0]}×{masse[1]} Pixel.")
            pts = zeit(bild)
            if start is None:
                start = pts
            # Matroska rundet 1/24 s auf sein Millisekundenraster.
            toleranz = max(bild.time_base * Fraction(2, 3), Fraction(1, 1000000))
            if (vorher is not None and pts <= vorher) or abs(pts - start - Fraction(i, FPS)) > toleranz:
                raise Fehler(f"Bild {i}: Zeitstempel entspricht nicht dem 24-fps-Raster.")
            vorher = pts
            n = i + 1
            yield (bild.to_ndarray(format="rgb24") if rgb else None), pts
        if n != BILDER:
            raise Fehler(FORMAT_HINWEIS)


def decode_pruefen(pfad, masse):
    start = None
    for _, pts in videobilder(pfad, masse, rgb=False):
        if start is None:
            start = pts
    with av.open(str(pfad)) as clip:
        if len(clip.streams.audio) != 1:
            raise Fehler("Genau eine Tonspur erforderlich.")
        erstes = next(clip.decode(audio=0), None)
        if erstes is None or erstes.samples == 0:
            raise Fehler("Kein Ton dekodierbar.")
        return start, zeit(erstes)


def ff(args, daten=False):
    proc = subprocess.run([programm("ffmpeg"), "-hide_banner", "-loglevel", "error", *map(str, args)],
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode:
        raise Fehler(f"ffmpeg fehlgeschlagen (Code {proc.returncode}).")
    return proc.stdout if daten else None


def pfad_neu(pfad):
    if pfad.exists():
        raise Fehler(f"Ausgabe vorhanden: {pfad.name}. Für einen neuen Versuch einen neuen Ausgabeordner wählen.")


def fuehrungston(quelle, ziel, start, audio_start, fuehrung):
    pfad_neu(ziel)
    if fuehrung == "stille":
        with wave.open(str(ziel), "wb") as ton:
            ton.setparams((2, 3, TONRATE, 0, "NONE", "not compressed"))
            ton.writeframes(bytes(ton_positionen() * TON_HOP * 2 * 3))
        return ton_pruefen(ziel)
    offset = round((audio_start - start) * TONRATE)
    bildsamples = round(Fraction(BILDER * TONRATE, FPS))
    samples = ton_positionen() * TON_HOP
    filterkette = ["aresample=32000:resampler=soxr:precision=28"]
    if offset > 0:
        filterkette.append(f"adelay={offset}S:all=1")
    if offset < 0:
        filterkette.append(f"atrim=start_sample={-offset}")
    filterkette += [f"atrim=end_sample={bildsamples}",
                    "asetpts=N/SR/TB", f"apad=whole_len={samples}", f"atrim=end_sample={samples}"]
    ff(["-n", "-i", quelle, "-map", "0:a:0", "-af", ",".join(filterkette),
        "-map_metadata", "-1", "-ac", 2, "-c:a", "pcm_s24le", ziel])
    return ton_pruefen(ziel)


def ton_pruefen(pfad):
    with wave.open(str(pfad), "rb") as ton:
        rate, samples, kanaele = ton.getframerate(), ton.getnframes(), ton.getnchannels()
        breite = ton.getsampwidth()
        daten = ton.readframes(samples)
    erwartete = ton_positionen()
    positionen = samples // TON_HOP
    if (rate != TONRATE or samples != erwartete * TON_HOP or positionen != erwartete or
            kanaele != 2 or len(daten) != samples * kanaele * breite):
        raise Fehler("Führungston hat die falsche Länge, Rate oder Kanalzahl.")
    stille = samples - round(Fraction(BILDER * TONRATE, FPS))
    if any(daten[-stille * kanaele * breite:]):
        raise Fehler("Das Ende des Führungstons enthält keine Stille.")
    return dict(rate_hz=rate, samples=samples, positionen=positionen, kanaele=kanaele, stille_samples=stille)


@contextmanager
def video_schreiben(ziel, masse, quelle, start, verlustfrei=False):
    pfad_neu(ziel)
    temp = ziel.with_name(f".{ziel.stem}.{uuid.uuid4().hex}{ziel.suffix}")
    codecs = (["-c:v", "ffv1", "-pix_fmt", "bgr0"] if verlustfrei else
              ["-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-video_track_timescale", "24000"])
    args = ["-hide_banner", "-loglevel", "error", "-n", "-copyts",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{masse[0]}x{masse[1]}", "-r", str(FPS),
            "-i", "pipe:0", "-i", str(quelle), "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "-1",
            "-map_chapters", "-1", "-vf", f"settb=1/24000,setpts=PTS+({round(start * 24000)})",
            "-enc_time_base:v", "1:24000", *codecs, "-threads:v", "4", "-fps_mode", "passthrough", "-c:a", "copy",
            "-avoid_negative_ts", "disabled", str(temp)]
    try:
        with subprocess.Popen([programm("ffmpeg"), *args], stdin=subprocess.PIPE,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) as prozess:
            try:
                yield lambda bild: prozess.stdin.write(np.ascontiguousarray(bild, dtype=np.uint8))
                prozess.stdin.close()
                if prozess.wait():
                    raise Fehler("ffmpeg konnte das Video nicht schreiben.")
            except BaseException:
                if prozess.poll() is None:
                    prozess.kill()
                raise
        temp.rename(ziel)
    finally:
        temp.unlink(missing_ok=True)


def mux_daten(pfad):
    args = ["-v", "error", "-count_frames", "-show_entries",
            "stream=codec_type,start_pts,duration_ts,time_base,nb_read_frames", "-of", "json", str(pfad)]
    ausgabe = subprocess.run([programm("ffprobe"), *args], capture_output=True, check=True)
    streams = json.loads(ausgabe.stdout)["streams"]
    video, audio = (next(s for s in streams if s["codec_type"] == art) for art in ("video", "audio"))
    daten = {}
    for name, stream in (("video", video), ("audio", audio)):
        basis = Fraction(stream["time_base"])
        for feld in ("start_pts", "duration_ts"):
            if feld not in stream:
                raise Fehler(f"ffprobe liefert für {name} keinen Wert für {feld}.")
        daten[name] = (int(stream["start_pts"]) * basis, int(stream["duration_ts"]) * basis, basis)
    # Tondauer aus den Paketen (letzter Zeitstempel + Dauer): Der MP4-Kopf des Studios rundet sie auf 1 ms.
    pakete = subprocess.run([programm("ffprobe"), "-v", "error", "-select_streams", "a:0", "-show_entries",
                             "packet=pts,duration", "-of", "csv=p=0", str(pfad)], capture_output=True, check=True)
    zeilen = [z.split(",") for z in pakete.stdout.decode().splitlines() if z.strip()]
    werte = [(int(z[0]), int(z[1])) for z in zeilen]
    if not werte:
        raise Fehler("ffprobe liefert keine Tonpakete.")
    start, _, basis = daten["audio"]
    ende = max(pts + dauer for pts, dauer in werte) * basis
    daten["audio"] = (start, ende - start, basis)
    daten["erstes_tonpaket"] = min(pts for pts, _ in werte) * basis
    md5 = ff(["-i", pfad, "-map", "0:a", "-c", "copy", "-f", "md5", "-"], daten=True).decode().strip()
    return int(video["nb_read_frames"]), daten, md5


def mux_pruefen(pfad, original):
    anzahl, daten, md5 = mux_daten(pfad)
    _, alt, alt_md5 = original
    if anzahl != BILDER or md5 != alt_md5:
        raise Fehler("Bildzahl oder MD5 der Tonpakete weicht vom Original ab.")
    for name in ("video", "audio"):
        if abs(daten[name][1] - alt[name][1]) > max(daten[name][2], alt[name][2]):
            raise Fehler(f"{name.capitalize()}dauer weicht vom Original ab.")
    if (daten["audio"][0] != alt["audio"][0] or
            daten["erstes_tonpaket"] != alt["erstes_tonpaket"]):
        raise Fehler("Tonstart weicht vom Original ab.")
    versatz = daten["audio"][0] - daten["video"][0]
    alt_versatz = alt["audio"][0] - alt["video"][0]
    if abs(versatz - alt_versatz) > max(daten["video"][2], alt["video"][2], daten["audio"][2], alt["audio"][2]):
        raise Fehler("Startversatz zwischen Bild und Ton weicht vom Original ab.")
    return dict(bilder=anzahl, ton_md5=md5, ton_bild_versatz_s=float(versatz),
                bilddauer_s=float(daten["video"][1]), tondauer_s=float(daten["audio"][1]))


def rahmen(maske):
    y, x = np.nonzero(maske >= 0.5)
    if not x.size:
        return None
    return [int(x.min()), int(y.min()), int(x.max() - x.min() + 1), int(y.max() - y.min() + 1)]


def gauss(daten, fenster):
    halb = fenster // 2
    kernel = np.exp(-0.5 * (np.arange(-halb, halb + 1) / (fenster / 6)) ** 2)
    rand = np.pad(daten, ((halb, halb), (0, 0)), mode="reflect")
    return np.stack([np.convolve(spalte, kernel / kernel.sum(), mode="valid") for spalte in rand.T], axis=1)


def fuellen(daten, gut):
    index = np.arange(len(gut))
    return np.stack([np.interp(index, index[gut], spalte[gut]) for spalte in daten.T], axis=1)


def spur(rohdaten, wahlbild, masse, e):
    if rohdaten[wahlbild] is None:
        raise Fehler("Das gewählte Objekt fehlt im Wahlbild.")
    roh = np.array([r if r is not None else [0, 0, 0, 0] for r in rohdaten], dtype=float)
    mitte = roh[:, :2] + roh[:, 2:] / 2
    gut = np.zeros(len(roh), dtype=bool)
    vorher = None
    for i, r in enumerate(roh):
        if not r[3]:
            continue
        if vorher is not None:
            h = roh[vorher, 3]
            if np.linalg.norm(mitte[i] - mitte[vorher]) > 0.5 * h or abs(r[3] - h) > 0.30 * h:
                continue
        gut[i] = True
        vorher = i
    if not gut[wahlbild]:
        raise Fehler("Das Wahlbild gehört zu einer unklaren Spur.")
    laengste = max((sum(1 for _ in gruppe) for wert, gruppe in itertools.groupby(gut) if not wert), default=0)
    unklar = int((~gut).sum())
    if unklar > len(roh) / 4 or laengste > 12:
        raise Fehler(f"Spur nicht auswertbar: {unklar} unklare Bilder, längste Lücke {laengste}.")

    zentrum = fuellen(gauss(fuellen(mitte, gut), e["glaettung"]["mitte"]), gut)
    hoehe = fuellen(gauss(fuellen(roh[:, 3:4], gut), e["glaettung"]["hoehe"]), gut)[:, 0]
    maskenrahmen = gauss(fuellen(roh, gut), e["glaettung"]["rahmen"])
    h_lo, h_hi = (h * min(masse) / 1080 for h in e["gewicht_je_1080"])
    t = np.clip((roh[:, 3] - h_lo) / (h_hi - h_lo), 0, 1)
    gewicht = (1 - t * t * (3 - 2 * t)) * gut
    luecken = np.flatnonzero(~gut)
    if luecken.size:
        abstand = np.min(np.abs(np.arange(len(roh))[:, None] - luecken), axis=1)
        gewicht *= np.minimum(1, abstand / 6)
    return [
        dict(index=i, roh=rohdaten[i], mitte=zentrum[i].tolist(), seite=float(max(64, hoehe[i] * e["faktor"])),
             maskenrahmen=maskenrahmen[i].tolist(), gewicht=float(gewicht[i]), unklar=not gut[i])
        for i in range(len(roh))
    ]


def crop_achsen(t, ausschnitt):
    schritt = (np.arange(ausschnitt, dtype=np.float64) + 0.5) / ausschnitt - 0.5
    return tuple(m + schritt * t["seite"] for m in t["mitte"])


def linear(daten, koord, nullrand=False):
    """Erste Achse bilinear abtasten. Die Koordinaten bezeichnen Pixelmitten."""
    tief = np.floor(koord - 0.5).astype(int)
    hoch = tief + 1
    f = (koord - 0.5 - tief).astype(np.float32)
    forme = (-1,) + (1,) * (daten.ndim - 1)
    if nullrand:
        links = (1 - f) * ((tief >= 0) & (tief < len(daten)))
        rechts = f * ((hoch >= 0) & (hoch < len(daten)))
    else:
        links, rechts = 1 - f, f
    return (daten[np.clip(tief, 0, len(daten) - 1)] * links.reshape(forme) +
            daten[np.clip(hoch, 0, len(daten) - 1)] * rechts.reshape(forme))


def ausschneiden(bild, t, ausschnitt):
    x, y = crop_achsen(t, ausschnitt)
    return linear(linear(bild.swapaxes(0, 1), x).swapaxes(0, 1), y)


def gueltigkeit(t, masse, ausschnitt):
    breite, hoehe = masse
    x, y = crop_achsen(t, ausschnitt)

    def achse(koord, laenge):
        return np.clip(np.minimum(koord + 0.5, laenge + 0.5 - koord), 0, 1).astype(np.float32)

    return achse(y, hoehe)[:, None] * achse(x, breite)


def gauss_rahmen(t, ausschnitt):
    x, y = crop_achsen(t, ausschnitt)
    rx, ry, rb, rh = t["maskenrahmen"]
    radius, sigma = 0.25 * rh, 0.2 * rh

    def achse(koord, start, ende):
        grenzen = (koord - start + radius) / sigma, (koord - ende - radius) / sigma
        links, rechts = [np.clip(g, -3, 3) for g in grenzen]
        return np.fromiter((math.erf(a / math.sqrt(2)) - math.erf(b / math.sqrt(2))
                            for a, b in zip(links, rechts)), dtype=np.float32) / (2 * math.erf(3 / math.sqrt(2)))

    return achse(y, ry, ry + rh)[:, None] * achse(x, rx, rx + rb)


def flaechenfilter(daten, kanten, breite):
    """Box-Antialiasing mit Teilflächen an den Subpixelgrenzen."""
    if breite < 1:
        return linear(daten, kanten[:-1] + breite / 2, nullrand=True)
    kanten = np.clip(kanten, 0, len(daten))
    index = kanten.astype(int)
    form = (-1,) + (1,) * (daten.ndim - 1)
    prefix = np.empty((len(daten) + 1, *daten.shape[1:]), dtype=np.float64)
    prefix[0] = 0
    np.cumsum(daten, axis=0, dtype=np.float64, out=prefix[1:])
    integral = prefix[index] + (kanten - index).reshape(form) * daten[np.minimum(index, len(daten) - 1)]
    return (np.diff(integral, axis=0) / breite).astype(np.float32)


def rueckprojektion(daten, t, masse):
    breite = daten.shape[0] / t["seite"]
    links, oben = (m - t["seite"] / 2 for m in t["mitte"])
    x0, y0 = max(0, math.floor(links)), max(0, math.floor(oben))
    x1, y1 = min(masse[0], math.ceil(links + t["seite"])), min(masse[1], math.ceil(oben + t["seite"]))
    x = (np.arange(x0, x1 + 1) - links) * breite
    y = (np.arange(y0, y1 + 1) - oben) * breite
    gefiltert = flaechenfilter(flaechenfilter(daten.swapaxes(0, 1), x, breite).swapaxes(0, 1), y, breite)
    return (slice(y0, y1), slice(x0, x1)), gefiltert


def alpha_crop(t, gewicht, masse, ausschnitt):
    return gauss_rahmen(t, ausschnitt) * gewicht * gueltigkeit(t, masse, ausschnitt)


def bytebild(bild):
    return np.clip(np.rint(bild), 0, 255).astype(np.uint8)


def einsetzen(original, farbe, t):
    if not t["gewicht"]:
        return original, None, None
    masse = original.shape[1], original.shape[0]
    alpha = alpha_crop(t, t["gewicht"], masse, farbe.shape[0])
    zusammen = np.empty((*alpha.shape, 4), dtype=np.float32)
    zusammen[..., 0] = alpha
    zusammen[..., 1:] = farbe * alpha[..., None]
    roi, proj = rueckprojektion(zusammen, t, masse)
    a = proj[..., 0]
    neu = original.copy()
    vorher = original[roi]
    neu[roi] = bytebild(vorher * (1 - a[..., None]) + proj[..., 1:])
    if not np.array_equal(vorher[a == 0], neu[roi][a == 0]):
        raise Fehler(f"Bild {t['index']}: Pixel außerhalb der Maske verändert.")
    return neu, roi, a


def massen(bild, ausschnitt):
    if bild.shape != (ausschnitt, ausschnitt, 3):
        raise Fehler(f"Ein Ergebnisbild hat nicht {ausschnitt}×{ausschnitt} RGB-Pixel.")
    return bild


def png(pfad, modus):
    with Image.open(pfad) as bild:
        if bild.format != "PNG":
            raise Fehler("ComfyUI lieferte ein Bild ohne PNG-Format.")
        return np.asarray(bild.convert(modus))


def maskenbild(datei, masse):
    pic = png(datei, "L")
    if pic.shape != masse[::-1]:
        raise Fehler("Eine SAM-Maske hat andere Maße als das Video.")
    return pic.astype(np.float32) / 255


def deckungsgrad(t, roi, a):
    if t["gewicht"] < 0.5:
        return None
    x, y, b, h = t["roh"]
    x0, y0 = max(x, roi[1].start), max(y, roi[0].start)
    x1, y1 = min(x + b, roi[1].stop), min(y + h, roi[0].stop)
    if x1 <= x0 or y1 <= y0:
        return 0.0
    teil = a[y0 - roi[0].start:y1 - roi[0].start, x0 - roi[1].start:x1 - roi[1].start]
    return float(np.count_nonzero(teil >= 0.5 * t["gewicht"]) / (b * h))


def farbwerte(crop, neu, t, masse):
    x, y = crop_achsen(t, crop.shape[0])
    rx, ry, rb, rh = t["roh"]
    innen = np.ix_((y >= max(0.5, ry)) & (y < min(ry + rh, masse[1] - 0.5)),
                  (x >= max(0.5, rx)) & (x < min(rx + rb, masse[0] - 0.5)))
    alt, frisch = crop[innen], neu[innen]
    if not alt.size:
        raise Fehler(f"Bild {t['index']}: Kein gültiger Gesichtsrahmen für den Farbangleich.")
    return np.concatenate((alt.mean(axis=(0, 1)), alt.std(axis=(0, 1)),
                           frisch.mean(axis=(0, 1)), frisch.std(axis=(0, 1))))


def farbspur(crop_pfad, reihe, bahn, masse, ausschnitt, fenster):
    gut = np.array([bool(t["gewicht"]) for t in bahn])
    daten = np.zeros((BILDER, 12))
    for i, ((crop, _), pfad, t) in enumerate(zip(videobilder(crop_pfad, (ausschnitt, ausschnitt)), reihe, bahn, strict=True)):
        neu = massen(png(pfad, "RGB"), ausschnitt)
        if gut[i]:
            daten[i] = farbwerte(crop, neu, t, masse)
    alt_m, alt_s, neu_m, neu_s = np.hsplit(gauss(fuellen(daten, gut), fenster), 4)
    faktor = np.clip(alt_s / np.maximum(neu_s, 1 / 255), 0.8, 1.25)
    return zip(faktor.astype(np.float32), (alt_m - faktor * neu_m).astype(np.float32), strict=True)


def png_reihe(liste, arbeit, praefix):
    """Die vom Auftrag übergebene Reihe prüfen, ohne Dateien aus dem Ordner zu sammeln."""
    if not isinstance(liste, list) or len(liste) != BILDER:
        raise Fehler("Die PNG-Reihe hat nicht genau 124 Bilder.")
    muster = re.compile(re.escape(praefix) + r"_(\d{5,})_\.png")
    pfade, nummern = [], []
    for name in liste:
        treffer = muster.fullmatch(name) if isinstance(name, str) else None
        if not treffer:
            raise Fehler("Die PNG-Reihe enthält einen unerwarteten Dateinamen.")
        pfad = arbeit / name
        if pfad.resolve().parent != arbeit or not pfad.is_file():
            raise Fehler("Ein PNG fehlt im Versuchsordner.")
        pfade.append(pfad)
        nummern.append(int(treffer[1]))
    if nummern != list(range(nummern[0], nummern[0] + BILDER)):
        raise Fehler("Die PNGs sind nicht lückenlos in Bildreihenfolge.")
    return pfade


def nichts(grund):
    return dict(ergebnis="nichts", grund=grund)


def spur_fingerabdruck(objekt, bahn):
    daten = [objekt, [[t["roh"], [round(m, 4) for m in t["mitte"]],
                     round(t["seite"], 4), round(t["gewicht"], 4)] for t in bahn]]
    return hashlib.sha256(json.dumps(daten, separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def maske_pruefen(roi, basis, zweite):
    return not np.any((basis > 0.01) & (zweite[roi] >= 0.5))


def spur_waehlen(reihen, masse, e):
    roh = [[rahmen(maskenbild(p, masse)) for p in reihe] for reihe in reihen]
    gesichter = [i for i, r in enumerate(roh) if sum(x is not None for x in r) >= e["min_bilder_gesicht"]]
    if not gesichter:
        return nichts("Im Video wurde kein Gesicht gefunden."), None
    if len(gesichter) > 1:
        return nichts("Im Video ist mehr als ein Gesicht zu sehen – bisher geht nur eine Person."), None
    objekt, = gesichter
    wahlbild = next(i for i, r in enumerate(roh[objekt]) if r is not None)
    try:
        bahn = spur(roh[objekt], wahlbild, masse, e)
    except Fehler:
        return nichts("Das Gesicht lässt sich nicht sicher verfolgen – nichts geändert."), None
    stark = deckend = 0
    for i, t in enumerate(bahn):
        andere = [reihen[n][i] for n, r in enumerate(roh) if n != objekt and r[i] is not None]
        if andere:
            roi, basis = rueckprojektion(alpha_crop(t, 1, masse, e["ausschnitt"]), t, masse)
            if any(not maske_pruefen(roi, basis, maskenbild(p, masse)) for p in andere):
                return nichts("Ein zweites Gesicht kommt dem Gesicht zu nahe – nichts geändert."), None
        if t["gewicht"] >= 0.5:
            stark += 1
            roi, a = rueckprojektion(alpha_crop(t, t["gewicht"], masse, e["ausschnitt"]), t, masse)
            deckend += deckungsgrad(t, roi, a) >= 0.95
    sichtbar = sum(r is not None for r in roh[objekt])
    wirksamkeit = dict(sichtbar=sichtbar, gewicht_ab_halb=stark, rahmen_95_prozent=deckend,
                       auswertbar=2 * stark >= sichtbar and stark == deckend)
    if not wirksamkeit["auswertbar"]:
        null = sum(t["gewicht"] == 0 for t in bahn)
        return nichts("Das Gesicht ist groß genug – hier gibt es nichts nachzurechnen." if 2 * null > len(bahn)
                      else "Das Gesicht ist nur teilweise klein genug – nichts geändert."), None
    return dict(ergebnis="rechnen", objekt=objekt, wahlbild=wahlbild, wirksamkeit=wirksamkeit,
                spur_fingerabdruck=spur_fingerabdruck(objekt, bahn)), bahn


def startbild_beschnitt(masse, video):
    """Ganzzahliger mittiger Beschnitt wie ComfyUIs ImageScale (common_upscale)."""
    b, h = masse
    alt, neu = b / h, video[0] / video[1]
    x = round((b - b * (neu / alt)) / 2) if alt > neu else 0
    y = round((h - h * (alt / neu)) / 2) if alt < neu else 0
    return x, y, b - x, h - y


def portraet_ausschneiden(pfad, daten, video, e):
    rahmen = daten["rahmen"]
    if len(rahmen) > 1:
        return nichts("Im Porträt ist mehr als ein Gesicht – nichts geändert."), None
    if not rahmen or rahmen[0][3] < e["portraet_min_px"]:
        return nichts("Im Porträt ist kein ausreichend großes Gesicht – nichts geändert."), None
    with Image.open(pfad) as bild:
        bild = ImageOps.exif_transpose(bild).convert("RGB")
    if list(bild.size) != daten["masse"]:
        raise Fehler("Porträtgröße und Gesichtssuche passen nicht zusammen.")
    x, y, b, h = rahmen[0]
    if video is not None:
        links, oben, rechts, unten = startbild_beschnitt(bild.size, video)
        if x < links or y < oben or x + b > rechts or y + h > unten:
            return nichts("Das Gesicht im Startbild liegt außerhalb des Videobilds – nichts geändert."), None
    seite = min(round(e["faktor"] * h), *bild.size)
    links = max(0, min(round(x + b / 2 - seite / 2), bild.width - seite))
    oben = max(0, min(round(y + h / 2 - seite / 2), bild.height - seite))
    return dict(portraet_rahmen=rahmen[0]), bild.crop((links, oben, links + seite, oben + seite))


def ausschnitt(args, arbeit):
    e = laden(args.einstellungen)
    with av.open(str(args.quelle)) as clip:
        bild = next(clip.decode(video=0), None) if clip.streams.video else None
        masse = (bild.width, bild.height) if bild else ()
    if list(masse) not in e["formate"]:
        raise Fehler(FORMAT_HINWEIS)
    start, tonstart = decode_pruefen(args.quelle, masse)
    masken = laden(args.masken)
    if not isinstance(masken, list) or len(masken) != e["sam"]["max_objekte"]:
        raise Fehler("Die SAM-Maskenreihen sind unvollständig.")
    reihen = [png_reihe(r, arbeit, f"objekt-{n}") for n, r in enumerate(masken)]
    aus, bahn = spur_waehlen(reihen, masse, e)
    if bahn is None:
        return aus
    video = laden(args.startbeschnitt) if args.startbeschnitt != "-" else None
    if video is not None and video != list(masse):
        raise Fehler(FORMAT_HINWEIS)
    zusatz, bild = portraet_ausschneiden(args.portraet, laden(args.portraet_rahmen), video, e)
    if bild is None:
        return zusatz
    aus.update(zusatz)
    with (arbeit / "portraet.png").open("xb") as datei:
        bild.save(datei, format="PNG")
    aus["ton"] = fuehrungston(args.quelle, arbeit / "fuehrung.wav", start, tonstart, args.fuehrung)
    seite = e["ausschnitt"]
    crop = arbeit / "ausschnitt.mkv"
    with video_schreiben(crop, (seite, seite), args.quelle, start, verlustfrei=True) as schreiben_bild:
        for (bild, _), t in zip(videobilder(args.quelle, masse), bahn, strict=True):
            schreiben_bild(bytebild(ausschneiden(bild, t, seite)))
    decode_pruefen(crop, (seite, seite))
    schreiben(arbeit / "transform.json",
              dict(quell_sha256=sha(args.quelle), ausschnitt_sha256=sha(crop), masse=masse, ausschnitt=seite,
                   fenster_farbe=e["glaettung"]["farbe"], bilder=bahn))
    return aus


def zuruecksetzen(args, arbeit):
    ziel = args.ziel.resolve()
    if ziel.parent != arbeit or ziel.suffix != ".mp4":
        raise Fehler("Das Ziel muss eine MP4-Datei im Versuchsordner sein.")
    pfad_neu(ziel)
    reihe = png_reihe(laden(args.bilder), arbeit, "h3")
    transform = laden(arbeit / "transform.json")
    crop = arbeit / "ausschnitt.mkv"
    if sha(args.quelle) != transform["quell_sha256"] or sha(crop) != transform["ausschnitt_sha256"]:
        raise Fehler("Quelle oder Ausschnitt gehört nicht zum Transform.")
    masse, seite, bahn = tuple(transform["masse"]), transform["ausschnitt"], transform["bilder"]
    if [t["index"] for t in bahn] != list(range(BILDER)):
        raise Fehler("Der Transform enthält keine vollständige Bildfolge.")
    farben = farbspur(crop, reihe, bahn, masse, seite, transform["fenster_farbe"])
    start, _ = decode_pruefen(args.quelle, masse)
    original = mux_daten(args.quelle)
    entwurf = arbeit / ".einsetzen.mp4"
    with video_schreiben(entwurf, masse, args.quelle, start) as schreiben_bild:
        for (bild, _), t, p, (faktor, offset) in zip(videobilder(args.quelle, masse), bahn, reihe, farben, strict=True):
            if t["gewicht"]:
                farbe = np.clip(png(p, "RGB") * faktor + offset, 0, 255)
                bild, _, _ = einsetzen(bild, farbe, t)
            schreiben_bild(bild)
    mux = mux_pruefen(entwurf, original)
    entwurf.rename(ziel)
    return dict(ergebnis="fertig", mux=mux)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    befehle = parser.add_subparsers(dest="befehl", required=True)
    teil = befehle.add_parser("ausschnitt")
    einsetzen = befehle.add_parser("einsetzen")
    for befehl in (teil, einsetzen):
        for name in ("quelle", "arbeit"):
            befehl.add_argument("--" + name, required=True, type=Path)
    for name in ("masken", "portraet", "portraet-rahmen", "einstellungen"):
        teil.add_argument("--" + name, required=True, type=Path)
    teil.add_argument("--startbeschnitt", required=True)
    teil.add_argument("--fuehrung", required=True, choices=("ton", "stille"))
    for name in ("bilder", "ziel"):
        einsetzen.add_argument("--" + name, required=True, type=Path)
    args = parser.parse_args()
    try:
        for name in ("ffmpeg", "ffprobe"):
            programm(name)
        arbeit = args.arbeit.resolve(strict=True)
        ergebnis = ausschnitt(args, arbeit) if args.befehl == "ausschnitt" else zuruecksetzen(args, arbeit)
        print(json.dumps(ergebnis, ensure_ascii=True, allow_nan=False))
    except (Fehler, OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        # Keine Aufrufargumente oder vollständigen Pfade an den Werkstatt-Status geben.
        text = str(exc) if isinstance(exc, Fehler) else type(exc).__name__
        print(f"Gesicht verbessern: {text}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


