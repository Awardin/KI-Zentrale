"""Cloud-Bestand und eigener Arbeiter für kie.ai."""
from bisect import bisect_right
from contextlib import contextmanager, nullcontext
import ctypes
from ctypes import wintypes as wt
from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_CEILING
import hashlib
import http.client
import ipaddress
from itertools import pairwise
import json
import math
import msvcrt
import os
from pathlib import Path
import re
import shutil
import socket
import sqlite3
import struct
import subprocess
import tempfile
import threading
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener
import uuid
import zlib


MB = 1024 * 1024
EINHEIT = 1_000_000
PNG = b'\x89PNG\r\n\x1a\n'
KENNUNG = re.compile(r'[A-Za-z0-9_-]{1,128}\Z')
ARTEN = {'bild': 'Bild', 'bearbeiten': 'Bearbeitet', 'video_text': 'Video', 'video_bild': 'Video'}
CLOUD_DATEINAME = re.compile(r'(?:Bild|Bearbeitet|Video)-c_[a-z0-9]+_\d+(?:_\d+)*\.(?:png|jpg|webp|mp4|mov)\Z', re.I)
UPLOAD_ABLEHNUNGEN = {401: 'schluessel_abgelehnt', 402: 'guthaben', 413: 'vorlage', 422: 'parameter'}
KONFLIKTE = {
    'nicht_eingerichtet': 'Cloud bitte zuerst einrichten.',
    'datenbank_fehler': 'Der Cloud-Bestand ist nicht verfügbar. Bestellungen sind gesperrt.',
    'ausgelastet': 'Der Cloud-Bestand ist gerade kurz belegt. Bitte erneut versuchen.',
    'aus': 'Cloud ist ausgeschaltet.',
    'schluessel_fehlt': 'Der Cloud-Schlüssel fehlt oder ist nicht lesbar.',
    'schluessel_abgelehnt': 'kie.ai hat den Schlüssel abgelehnt.',
    'guthaben': 'Das Guthaben bei kie.ai reicht nicht.',
    'parameter': 'kie.ai hat die Einstellungen des Auftrags abgelehnt.',
    'anbieter_fehler': 'kie.ai meldet, dass der Auftrag fehlgeschlagen ist.',
    'netz': 'Die Verbindung zu kie.ai ist fehlgeschlagen.',
    'unklar': 'Der Auftrag wurde möglicherweise schon bei kie.ai angelegt und berechnet.',
    'frist': 'Die Wartezeit ist abgelaufen. Der Stand kann erneut abgefragt werden.',
    'abholen': 'Das Ergebnis ist fertig. Die Datei konnte noch nicht abgeholt werden.',
    'vorlage': 'Die PNG-Vorlage fehlt, wurde geändert oder ist für Cloud nicht geeignet.',
    'pfad': 'Das Projekt oder die Datei liegt nicht im gültigen Studio-Ordner.',
    'datei': 'Die Cloud-Datei konnte nicht vollständig verarbeitet werden.',
    'modell': 'Dieses Cloud-Modell oder diese Stufe ist nicht verfügbar.',
    'gesperrt': 'Das Modell ist wegen einer Preisabweichung gesperrt.',
    'preis': 'Der Profilpreis ist gestiegen. Bitte ein Ersatz-Angebot bestätigen.',
    'profil': 'Das Profil wurde geändert. Bitte ein neues Angebot holen.',
    'ablauf': 'Das Angebot ist verfallen. Bitte ein neues Angebot holen.',
    'grenze_auftrag': 'Die Reservierung überschreitet die Grenze je Auftrag.',
    'grenze_monat': 'Für die Reservierung reicht der freie Monatsrest nicht.',
    'zustand': 'Diese Aktion ist im aktuellen Zustand nicht möglich.',
    'aufgabe': 'Diese Anbieter-Auftragsnummer passt nicht oder ist bereits zugeordnet.',
    'eingabe': 'Bitte die Angaben für den Cloud-Auftrag prüfen.',
}


class CloudFehler(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(KONFLIKTE[code])


class _DateiInformation(ctypes.Structure):
    _fields_ = [('attribute', wt.DWORD), ('erstellt', wt.FILETIME), ('zugriff', wt.FILETIME),
                ('geaendert', wt.FILETIME), ('volume', wt.DWORD), ('groesse_hi', wt.DWORD),
                ('groesse_lo', wt.DWORD), ('links', wt.DWORD), ('index_hi', wt.DWORD), ('index_lo', wt.DWORD)]


class _DateiRenameInfo(ctypes.Structure):
    _fields_ = [('ReplaceIfExists', wt.BOOL), ('RootDirectory', wt.HANDLE),
                ('FileNameLength', wt.DWORD), ('FileName', wt.WCHAR * 1)]


def _rename_puffer(name, *, root_handle):
    if not name or ':' in name or '/' in name or '\\' in name or name in ('.', '..'):
        raise CloudFehler('pfad')
    name = name.encode('utf-16-le')
    offset = _DateiRenameInfo.FileName.offset
    puffer = ctypes.create_string_buffer(max(ctypes.sizeof(_DateiRenameInfo), offset + len(name) + 2))
    kopf = _DateiRenameInfo.from_buffer(puffer)
    kopf.RootDirectory = root_handle
    kopf.FileNameLength = len(name)
    ctypes.memmove(ctypes.addressof(puffer) + offset, name, len(name))
    return puffer


_KERNEL = ctypes.WinDLL('kernel32', use_last_error=True)
_KERNEL.CreateFileW.argtypes = [wt.LPCWSTR, wt.DWORD, wt.DWORD, wt.LPVOID, wt.DWORD, wt.DWORD, wt.HANDLE]
_KERNEL.CreateFileW.restype = wt.HANDLE
_KERNEL.CloseHandle.argtypes = [wt.HANDLE]
_KERNEL.CloseHandle.restype = wt.BOOL
_KERNEL.GetFileInformationByHandle.argtypes = [wt.HANDLE, ctypes.POINTER(_DateiInformation)]
_KERNEL.GetFileInformationByHandle.restype = wt.BOOL
_KERNEL.GetFinalPathNameByHandleW.argtypes = [wt.HANDLE, wt.LPWSTR, wt.DWORD, wt.DWORD]
_KERNEL.GetFinalPathNameByHandleW.restype = wt.DWORD
_KERNEL.ReadFile.argtypes = [wt.HANDLE, wt.LPVOID, wt.DWORD, ctypes.POINTER(wt.DWORD), wt.LPVOID]
_KERNEL.ReadFile.restype = wt.BOOL
_KERNEL.WriteFile.argtypes = [wt.HANDLE, wt.LPCVOID, wt.DWORD, ctypes.POINTER(wt.DWORD), wt.LPVOID]
_KERNEL.WriteFile.restype = wt.BOOL
_KERNEL.FlushFileBuffers.argtypes = [wt.HANDLE]
_KERNEL.FlushFileBuffers.restype = wt.BOOL
_KERNEL.SetFilePointerEx.argtypes = [wt.HANDLE, ctypes.c_longlong, wt.LPVOID, wt.DWORD]
_KERNEL.SetFilePointerEx.restype = wt.BOOL
_KERNEL.SetFileInformationByHandle.argtypes = [wt.HANDLE, ctypes.c_int, wt.LPVOID, wt.DWORD]
_KERNEL.SetFileInformationByHandle.restype = wt.BOOL
_KERNEL.LocalFree.argtypes = [wt.LPVOID]
_KERNEL.LocalFree.restype = wt.LPVOID
_KERNEL.CreateJobObjectW.argtypes = [wt.LPVOID, wt.LPCWSTR]
_KERNEL.CreateJobObjectW.restype = wt.HANDLE
_KERNEL.SetInformationJobObject.argtypes = [wt.HANDLE, ctypes.c_int, wt.LPVOID, wt.DWORD]
_KERNEL.SetInformationJobObject.restype = wt.BOOL
_KERNEL.AssignProcessToJobObject.argtypes = [wt.HANDLE, wt.HANDLE]
_KERNEL.AssignProcessToJobObject.restype = wt.BOOL


class _JobIoZaehler(ctypes.Structure):
    _fields_ = [(n, ctypes.c_ulonglong) for n in ('lesen', 'schreiben', 'sonst', 'lese_bytes', 'schreib_bytes', 'sonst_bytes')]


class _JobGrundgrenzen(ctypes.Structure):
    _fields_ = [('nutzerzeit_prozess', ctypes.c_longlong), ('nutzerzeit_job', ctypes.c_longlong),
                ('flags', wt.DWORD), ('min_ws', ctypes.c_size_t), ('max_ws', ctypes.c_size_t),
                ('aktive_prozesse', wt.DWORD), ('affinitaet', ctypes.c_size_t),
                ('prioritaet', wt.DWORD), ('scheduling', wt.DWORD)]


class _JobSpeichergrenzen(ctypes.Structure):
    _fields_ = [('grund', _JobGrundgrenzen), ('io', _JobIoZaehler),
                ('prozess_speicher', ctypes.c_size_t), ('job_speicher', ctypes.c_size_t),
                ('spitze_prozess', ctypes.c_size_t), ('spitze_job', ctypes.c_size_t)]


class _IoStatusBlock(ctypes.Structure):
    _fields_ = [('status_oder_zeiger', wt.LPVOID), ('information', ctypes.c_size_t)]


_NTDLL = ctypes.WinDLL('ntdll')
_NTDLL.NtSetInformationFile.argtypes = [wt.HANDLE, ctypes.POINTER(_IoStatusBlock), wt.LPVOID, wt.ULONG, ctypes.c_int]
_NTDLL.NtSetInformationFile.restype = wt.LONG
_NTDLL.RtlNtStatusToDosError.argtypes = [wt.LONG]
_NTDLL.RtlNtStatusToDosError.restype = wt.ULONG
_NTDLL.NtResumeProcess.argtypes = [wt.HANDLE]
_NTDLL.NtResumeProcess.restype = wt.LONG


class _Trustee(ctypes.Structure):
    _fields_ = [('mehrfach', wt.LPVOID), ('operation', ctypes.c_int), ('form', ctypes.c_int),
                ('art', ctypes.c_int), ('name', wt.LPVOID)]


class _AclEintrag(ctypes.Structure):
    _fields_ = [('rechte', wt.DWORD), ('modus', ctypes.c_int), ('vererbung', wt.DWORD), ('trustee', _Trustee)]


_ADVAPI = ctypes.WinDLL('advapi32', use_last_error=True)
_ADVAPI.GetSecurityInfo.argtypes = [wt.HANDLE, ctypes.c_int, wt.DWORD] + [ctypes.POINTER(wt.LPVOID)] * 5
_ADVAPI.GetSecurityInfo.restype = wt.DWORD
_ADVAPI.ConvertStringSidToSidW.argtypes = [wt.LPCWSTR, ctypes.POINTER(wt.LPVOID)]
_ADVAPI.ConvertStringSidToSidW.restype = wt.BOOL
_ADVAPI.SetEntriesInAclW.argtypes = [wt.ULONG, ctypes.POINTER(_AclEintrag), wt.LPVOID, ctypes.POINTER(wt.LPVOID)]
_ADVAPI.SetEntriesInAclW.restype = wt.DWORD
_ADVAPI.SetSecurityInfo.argtypes = [wt.HANDLE, ctypes.c_int, wt.DWORD] + [wt.LPVOID] * 4
_ADVAPI.SetSecurityInfo.restype = wt.DWORD


class _CloudHandle:
    ist_ordner = False

    def __init__(self, pfad, zugriff, freigabe, flags, anlegen=3):
        self.handle = _KERNEL.CreateFileW(pfad, zugriff, freigabe, None, anlegen, flags, None)
        if self.handle == ctypes.c_void_p(-1).value:
            code = ctypes.get_last_error()
            if code in (2, 3):
                raise FileNotFoundError(pfad)
            if anlegen == 1 and code in (80, 183):
                raise FileExistsError(pfad)
            raise ctypes.WinError(code)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        _KERNEL.CloseHandle(self.handle)

    def finaler_pfad(self):
        info = _DateiInformation()
        if not _KERNEL.GetFileInformationByHandle(self.handle, ctypes.byref(info)):
            raise ctypes.WinError(ctypes.get_last_error())
        if info.attribute & 0x400 or bool(info.attribute & 0x10) != self.ist_ordner:
            raise CloudFehler('pfad')
        puffer = ctypes.create_unicode_buffer(32768)
        n = _KERNEL.GetFinalPathNameByHandleW(self.handle, puffer, len(puffer), 0)
        if not n:
            raise ctypes.WinError(ctypes.get_last_error())
        if n >= len(puffer):
            raise CloudFehler('pfad')
        return puffer.value.removeprefix('\\\\?\\')


class _CloudOrdner(_CloudHandle):
    ist_ordner = True

    def __init__(self, pfad, dacl=False, einlegen=True):
        # GENERIC_READ, FILE_TRAVERSE, FILE_ADD_FILE und fürs Staging optional READ_CONTROL, WRITE_DAC.
        zugriff = 0x80000000 | 0x0020 | (0x0002 if einlegen else 0) | (0x00060000 if dacl else 0)
        super().__init__(pfad, zugriff, 1 | 2, 0x02000000 | 0x00200000)

    def _dacl_setzen(self, dacl):
        # SE_FILE_OBJECT, DACL_SECURITY_INFORMATION
        fehler = _ADVAPI.SetSecurityInfo(self.handle, 1, 4, None, None, dacl, None)
        if fehler:
            raise ctypes.WinError(fehler)

    @contextmanager
    def keine_neuanlage(self):
        alt, neu, sid, descriptor = (wt.LPVOID() for _ in range(4))
        try:
            fehler = _ADVAPI.GetSecurityInfo(self.handle, 1, 4, None, None, ctypes.byref(alt), None,
                                            ctypes.byref(descriptor))
            if fehler:
                raise ctypes.WinError(fehler)
            if not _ADVAPI.ConvertStringSidToSidW('S-1-1-0', ctypes.byref(sid)):
                raise ctypes.WinError(ctypes.get_last_error())
            # Everyone als SID, DENY_ACCESS, nur Neuanlage im Ordner selbst.
            eintrag = _AclEintrag(0x0002 | 0x0004, 3, 0, _Trustee(None, 0, 0, 5, sid))
            fehler = _ADVAPI.SetEntriesInAclW(1, ctypes.byref(eintrag), alt, ctypes.byref(neu))
            if fehler:
                raise ctypes.WinError(fehler)
            self._dacl_setzen(neu)
            try:
                yield
            finally:
                self._dacl_setzen(alt)
        finally:
            for block in (neu, sid, descriptor):
                if block:
                    _KERNEL.LocalFree(block)


class _CloudDatei(_CloudHandle):
    """Lesen und Ändern derselben Datei. Die Shell darf ein Staging-Medium verschieben."""

    def __init__(self, pfad, aendern=False, shell=False, *, neu=False):
        if neu:
            # Exklusives Handle (keine Freigabe) mit Lese-, Schreib- und Löschrecht, CREATE_NEW.
            super().__init__(pfad, 0x80000000 | 0x40000000 | 0x00010000, 0, 0x80 | 0x00200000, anlegen=1)
        else:
            zugriff = 0x80000000 | (0x00010000 if aendern else 0)  # GENERIC_READ, DELETE
            freigabe = 1 | (4 if shell else 0)  # FILE_SHARE_READ, ggf. FILE_SHARE_DELETE
            super().__init__(pfad, zugriff, freigabe, 0x00200000)  # FILE_FLAG_OPEN_REPARSE_POINT

    def seek(self, offset, whence=os.SEEK_SET):
        position = ctypes.c_longlong()
        if not _KERNEL.SetFilePointerEx(self.handle, offset, ctypes.byref(position), whence):
            raise ctypes.WinError(ctypes.get_last_error())
        return position.value

    def anfang(self):
        self.seek(0)

    def lesen(self, n):
        puffer = ctypes.create_string_buffer(n)
        gelesen = wt.DWORD()
        if not _KERNEL.ReadFile(self.handle, puffer, n, ctypes.byref(gelesen), None):
            raise ctypes.WinError(ctypes.get_last_error())
        return puffer[:gelesen.value]

    def read(self, n):
        return self.lesen(n)

    def write(self, daten):
        ansicht = memoryview(daten)
        pos = 0
        while pos < len(ansicht):
            block = bytes(ansicht[pos:pos + MB])
            geschrieben = wt.DWORD()
            if not _KERNEL.WriteFile(self.handle, block, len(block), ctypes.byref(geschrieben), None):
                raise ctypes.WinError(ctypes.get_last_error())
            if not geschrieben.value:
                raise OSError('Schreibfortschritt fehlgeschlagen.')
            pos += geschrieben.value
        return len(ansicht)

    def leeren(self):
        if not _KERNEL.FlushFileBuffers(self.handle):
            raise ctypes.WinError(ctypes.get_last_error())

    def verschieben(self, ziel, ordner):
        puffer = _rename_puffer(os.path.basename(ziel), root_handle=ordner.handle)
        if _KERNEL.SetFileInformationByHandle(self.handle, 3, puffer, len(puffer)):
            return
        code = ctypes.get_last_error()
        if code == 87:  # Die Win32-Funktion kann ein gesetztes RootDirectory ablehnen.
            status = _NTDLL.NtSetInformationFile(self.handle, ctypes.byref(_IoStatusBlock()), puffer,
                                                len(puffer), 10)  # FileRenameInformation
            if status >= 0:
                return
            code = _NTDLL.RtlNtStatusToDosError(status)
        if code in (80, 183) or (code == 5 and os.path.lexists(ziel)):
            raise FileExistsError(ziel)
        raise ctypes.WinError(code)

    def entfernen(self):
        loeschen = wt.BOOL(True)
        if not _KERNEL.SetFileInformationByHandle(self.handle, 4, ctypes.byref(loeschen), ctypes.sizeof(loeschen)):
            raise ctypes.WinError(ctypes.get_last_error())


def ist_cloud_datei(pfad):
    return bool(CLOUD_DATEINAME.fullmatch(os.path.basename(pfad)))


def _studio_sicher(reale_wurzel, pfad, *, unterordner=False):
    if os.fspath(pfad).startswith(('\\\\', '//')):
        raise CloudFehler('pfad')
    real = os.path.realpath(pfad)
    wurzel, ziel = map(os.path.normcase, (reale_wurzel, real))
    try:
        if (not real.startswith(('\\\\', '//')) and os.path.commonpath((wurzel, ziel)) == wurzel
                and (not unterordner or ziel != wurzel)):
            return real
    except ValueError:
        pass
    raise CloudFehler('pfad')


def _studiomedienpfad(reale_wurzel, pfad):
    ordner = _studio_sicher(reale_wurzel, os.path.dirname(pfad))
    ziel = os.path.join(ordner, os.path.basename(pfad))
    real = _studio_sicher(reale_wurzel, ziel, unterordner=True)
    if os.path.normcase(real) != os.path.normcase(ziel):
        raise CloudFehler('pfad')
    return ziel


@contextmanager
def _studiomedienhandle(reale_wurzel, pfad, *, aendern=False, shell=False):
    ziel = _studiomedienpfad(reale_wurzel, pfad)
    try:
        datei = _CloudDatei(ziel, aendern, shell)
    except FileNotFoundError:
        yield None
        return
    with datei:
        real = datei.finaler_pfad()
        if (not os.path.isabs(real) or os.path.normcase(real) != os.path.normcase(ziel)
                or os.path.normcase(real) != os.path.normcase(_studiomedienpfad(reale_wurzel, pfad))):
            raise CloudFehler('pfad')
        _studio_sicher(reale_wurzel, real, unterordner=True)
        yield datei


def sichere_studiomediendatei(wurzel, pfad, *, reale_wurzel=None, shell=False):
    """Lesendes Handle auf eine echte Datei innerhalb der Studio-Wurzel."""
    wurzel = os.path.abspath(wurzel)
    if wurzel.startswith(('\\\\', '//')):
        raise CloudFehler('pfad')
    if reale_wurzel is None:
        reale_wurzel = os.path.realpath(wurzel)
    if os.fspath(reale_wurzel).startswith(('\\\\', '//')):
        raise CloudFehler('pfad')
    return _studiomedienhandle(reale_wurzel, pfad, shell=shell)


class _VideoBoxen:
    """ISO-BMFF-Metadaten lesen und Mediennutzdaten überspringen."""

    def __init__(self, datei, max_bytes=None):
        self.datei = datei
        self.ende = datei.seek(0, os.SEEK_END)
        if max_bytes is not None and self.ende > max_bytes:
            raise ValueError('Videodatei zu groß')
        self.rest_boxen = 4096
        self.rest_eintraege = 200_000
        self._kinder = {}
        self._beschreibungen = {}
        self._mdat = {b[1]: b[2] for b in self.kinder() if b[0] == b'mdat'}
        self._mdat_start = tuple(self._mdat)

    def _lesen(self, pos, n):
        self.datei.seek(pos)
        daten = self.datei.read(n)
        if len(daten) != n:
            raise ValueError('abgeschnittene MP4-Struktur')
        return daten

    def boxen(self, pos, ende):
        while pos < ende:
            if ende - pos < 8 or not self.rest_boxen:
                raise ValueError('abgeschnittene MP4-Struktur oder zu viele Boxen')
            self.rest_boxen -= 1
            groesse, typ = struct.unpack('>I4s', self._lesen(pos, 8))
            kopf = 8
            if groesse == 1:
                kopf = 16
                if ende - pos < kopf:
                    raise ValueError('abgeschnittene MP4-Boxgröße')
                groesse, = struct.unpack('>Q', self._lesen(pos + 8, 8))
            elif groesse == 0:
                groesse = ende - pos
            if not kopf <= groesse <= ende - pos:
                raise ValueError('ungültige MP4-Boxgröße')
            yield typ, pos + kopf, pos + groesse, pos
            pos += groesse

    def kinder(self, box=None):
        if box not in self._kinder:
            self._kinder[box] = tuple(self.boxen(*(box[1:3] if box else (0, self.ende))))
        return self._kinder[box]

    def kind(self, box, *pfad):
        for typ in pfad:
            box = next((b for b in self.kinder(box) if b[0] == typ), None)
            if box is None:
                break
        return box

    def lesen(self, box, n, offset=0):
        if box is None or n + offset > box[2] - box[1]:
            raise ValueError('abgeschnittene oder fehlende MP4-Box')
        return self._lesen(box[1] + offset, n)

    def _exakt(self, box, n, offset=0):
        if n + offset != box[2] - box[1]:
            raise ValueError('falsche MP4-Tabellenlänge')
        return self.lesen(box, n, offset)

    def _eintraege(self, anzahl, max_eintraege=200_000):
        if anzahl > min(max_eintraege, self.rest_eintraege):
            raise ValueError('ungültige oder zu große MP4-Tabelle')
        self.rest_eintraege -= anzahl

    def _tabelle(self, box, formate, max_eintraege=200_000):
        version_flags, anzahl = struct.unpack('>II', self.lesen(box, 8))
        format_eintrag = formate.get(version_flags >> 24)
        if version_flags & 0xFFFFFF or format_eintrag is None:
            raise ValueError('ungültige MP4-Tabelle')
        self._eintraege(anzahl, max_eintraege)
        daten = self._exakt(box, anzahl * struct.calcsize(format_eintrag), 8)
        return struct.iter_unpack(format_eintrag, daten)

    def stts(self, box):
        eintraege = list(self._tabelle(box, {0: '>II'}, 100_000))
        if any(not n or not delta for n, delta in eintraege):
            raise ValueError('ungültige MP4-Zeittabelle')
        return eintraege

    def elst(self, trak):
        box = self.kind(trak, b'edts', b'elst')
        if box is None:
            return []
        eintraege = list(self._tabelle(box, {0: '>IiI', 1: '>QqI'}, 1024))
        if any(zeit < -1 for _, zeit, _ in eintraege):
            raise ValueError('ungültige MP4-Edit-List')
        return eintraege

    def zeitmass(self, box):
        version = self.lesen(box, 1)[0]
        if version == 0:
            return struct.unpack('>II', self.lesen(box, 8, 12))
        if version == 1:
            return struct.unpack('>IQ', self.lesen(box, 12, 20))
        raise ValueError('unbekannte MP4-Zeitkopfversion')

    def spur_kopf(self, trak):
        tkhd = self.kind(trak, b'tkhd')
        version_flags = struct.unpack('>I', self.lesen(tkhd, 4))[0]
        version, flags = version_flags >> 24, version_flags & 0xFFFFFF
        if version not in (0, 1):
            raise ValueError('unbekannte MP4-Spurkopfversion')
        track_id = struct.unpack('>I', self.lesen(tkhd, 4, 12 if version == 0 else 20))[0]
        return track_id, bool(flags & 1)

    def track_id(self, trak):
        return self.spur_kopf(trak)[0]

    def stsd(self, stbl):
        if stbl not in self._beschreibungen:
            stsd = self.kind(stbl, b'stsd') if stbl else None
            flags, anzahl = struct.unpack('>II', self.lesen(stsd, 8))
            if flags or not 1 <= anzahl <= 256:
                raise ValueError('ungültige MP4-Samplebeschreibung')
            eintraege = tuple(self.boxen(stsd[1] + 8, stsd[2]))
            if len(eintraege) != anzahl:
                raise ValueError('unvollständige MP4-Samplebeschreibung')
            self._beschreibungen[stbl] = eintraege
        return self._beschreibungen[stbl]

    def ton_kanaele(self, stbl):
        for eintrag in self.stsd(stbl):
            if eintrag[2] - eintrag[1] >= 18:
                kanaele, = struct.unpack('>H', self.lesen(eintrag, 2, 16))
                if kanaele:
                    return kanaele
        return 1

    def masse_details(self, trak, stbl):
        tkhd = self.kind(trak, b'tkhd')
        version = self.lesen(tkhd, 1)[0]
        if version not in (0, 1):
            raise ValueError('unbekannte MP4-Spurkopfversion')
        matrix = struct.unpack('>9i', self.lesen(tkhd, 36, 40 if version == 0 else 52))
        a, b_m, u, c_m, d_m, v, _, _, w = matrix
        eins = 65536
        drehung = 0
        matrix_anamorph = False
        if any((a, b_m, u, c_m, d_m, v, w)):
            if u != 0 or v != 0 or w not in (0, 0x40000000):
                matrix_anamorph = True
            elif (a, b_m, c_m, d_m) == (eins, 0, 0, eins):
                drehung = 0
            elif (a, b_m, c_m, d_m) == (-eins, 0, 0, -eins):
                drehung = 180
            elif (a, b_m, c_m, d_m) == (0, eins, -eins, 0):
                drehung = 90
            elif (a, b_m, c_m, d_m) == (0, -eins, eins, 0):
                drehung = 270
            else:
                matrix_anamorph = True
        tk_b, tk_h = (x >> 16 for x in struct.unpack('>II', self.lesen(tkhd, 8, 76 if version == 0 else 88)))
        stsd_b = stsd_h = 0
        pasp_anamorph = False
        for eintrag in self.stsd(stbl):
            if eintrag[2] - eintrag[1] >= 28:
                b, h = struct.unpack('>HH', self.lesen(eintrag, 4, 24))
                if b and h and not (stsd_b and stsd_h):
                    stsd_b, stsd_h = b, h
            if eintrag[2] - eintrag[1] >= 86:
                for kind in self.boxen(eintrag[1] + 78, eintrag[2]):
                    if kind[0] == b'pasp':
                        hs, vs = struct.unpack('>II', self._exakt(kind, 8))
                        if not hs or not vs:
                            raise ValueError('ungültiges MP4-Pixel-Seitenverhältnis')
                        if abs(hs / vs - 1.0) > 0.02:
                            pasp_anamorph = True
        cod_b, cod_h = (stsd_b, stsd_h) if stsd_b and stsd_h else (tk_b, tk_h)
        if not (cod_b and cod_h):
            raise ValueError('MP4-Bildmaße fehlen')
        anamorph = matrix_anamorph or pasp_anamorph or bool(
            stsd_b and stsd_h and tk_b and tk_h and (abs(tk_b - stsd_b) > 1 or abs(tk_h - stsd_h) > 1))
        orient_b, orient_h = (cod_h, cod_b) if drehung in (90, 270) else (cod_b, cod_h)
        return cod_b, cod_h, orient_b, orient_h, drehung, anamorph

    def masse_und_anamorph(self, trak, stbl):
        cod_b, cod_h, _, _, drehung, anamorph = self.masse_details(trak, stbl)
        return cod_b, cod_h, anamorph, drehung

    def masse(self, trak, stbl):
        _, _, orient_b, orient_h, _, _ = self.masse_details(trak, stbl)
        return orient_b, orient_h

    def _nutzdaten_pruefen(self, start, groesse):
        index = bisect_right(self._mdat_start, start) - 1
        if index < 0 or groesse <= 0 or start + groesse > self._mdat[self._mdat_start[index]]:
            raise ValueError('MP4-Samples liegen außerhalb der Nutzdaten')

    def _tabellenwahl(self, stbl, typ_a, typ_b):
        tabellen = [b for b in self.kinder(stbl) if b[0] in (typ_a, typ_b)]
        if len(tabellen) != 1:
            raise ValueError('fehlende oder doppelte MP4-Sampletabelle')
        return tabellen[0]

    def _samplegroessen(self, stbl, samples):
        box = self._tabellenwahl(stbl, b'stsz', b'stz2')
        flags, feld, anzahl = struct.unpack('>III', self.lesen(box, 12))
        if flags or anzahl != samples:
            raise ValueError('MP4-Sampleanzahl passt nicht zur Zeittabelle')
        if box[0] == b'stsz' and feld:
            self._exakt(box, 0, 12)
            return feld, ()
        self._eintraege(anzahl)
        if box[0] == b'stsz':
            groessen = [n for n, in struct.iter_unpack('>I', self._exakt(box, 4 * anzahl, 12))]
        elif feld == 4:
            daten = self._exakt(box, (anzahl + 1) // 2, 12)
            groessen = [(daten[i // 2] & 15) if i % 2 else daten[i // 2] >> 4 for i in range(anzahl)]
        elif feld == 8:
            groessen = self._exakt(box, anzahl, 12)
        elif feld == 16:
            groessen = [n for n, in struct.iter_unpack('>H', self._exakt(box, 2 * anzahl, 12))]
        else:
            raise ValueError('unbekannte MP4-Samplegrößenbreite')
        if not all(groessen):
            raise ValueError('leeres MP4-Sample')
        return 0, groessen

    def chunks_pruefen(self, stbl, samples, beschreibungen):
        fest, groessen = self._samplegroessen(stbl, samples)
        box = self._tabellenwahl(stbl, b'stco', b'co64')
        offsets = [n for n, in self._tabelle(box, {0: '>I' if box[0] == b'stco' else '>Q'})]
        bereiche = list(self._tabelle(self.kind(stbl, b'stsc'), {0: '>III'}))
        if not samples and not offsets and not bereiche:
            return
        if not offsets or not bereiche or bereiche[0][0] != 1:
            raise ValueError('MP4-Chunk-Tabelle fehlt')
        pos = 0
        for (start, anzahl, beschreibung), (ende, _, _) in pairwise([*bereiche, (len(offsets) + 1, 0, 0)]):
            if (not 1 <= start < ende <= len(offsets) + 1 or not anzahl or not 1 <= beschreibung <= beschreibungen
                    or pos + (ende - start) * anzahl > samples):
                raise ValueError('ungültige MP4-Chunk-Tabelle')
            for i in range(start - 1, ende - 1):
                groesse = fest * anzahl if fest else sum(groessen[pos:pos + anzahl])
                self._nutzdaten_pruefen(offsets[i], groesse)
                pos += anzahl
        if pos != samples:
            raise ValueError('MP4-Chunk-Tabelle deckt nicht alle Samples ab')

    def trex(self, moov):
        mvex = self.kind(moov, b'mvex')
        vorgaben = {}
        for box in self.kinder(mvex) if mvex else ():
            if box[0] != b'trex':
                continue
            flags, track_id, beschreibung, dauer, groesse, _ = struct.unpack('>6I', self._exakt(box, 24))
            if flags or not track_id or track_id in vorgaben:
                raise ValueError('ungültige MP4-Fragmentvorgaben')
            vorgaben[track_id] = (beschreibung, dauer, groesse)
        return vorgaben

    def _tfhd(self, box, vorgaben, moof_start, letztes_ende):
        flags, track_id = struct.unpack('>II', self.lesen(box, 8))
        if flags & ~0x03003B or not track_id:
            raise ValueError('ungültiger MP4-Fragmentkopf')
        pos = 8
        basis = moof_start if flags & 0x020000 or letztes_ende is None else letztes_ende
        if flags & 1:
            basis, = struct.unpack('>Q', self.lesen(box, 8, pos))
            pos += 8
        werte = [*vorgaben.get(track_id, (1, 0, 0)), 0]
        for i, feld in enumerate((2, 8, 16, 32)):
            if flags & feld:
                werte[i], = struct.unpack('>I', self.lesen(box, 4, pos))
                pos += 4
        self._exakt(box, 0, pos)
        return track_id, basis, *werte[:3], bool(flags & 0x010000)

    def _trun(self, box, basis, start, dauer, groesse):
        version_flags, anzahl = struct.unpack('>II', self.lesen(box, 8))
        flags = version_flags & 0xFFFFFF
        if version_flags >> 24 not in (0, 1) or flags & ~0xF05:
            raise ValueError('ungültige MP4-Fragmenttabelle')
        self._eintraege(anzahl)
        pos = 8
        if flags & 1:
            offset, = struct.unpack('>i', self.lesen(box, 4, pos))
            start = basis + offset
            pos += 4
        if flags & 4:
            pos += 4
        felder = tuple(bit for bit in (0x100, 0x200, 0x400, 0x800) if flags & bit)
        daten = self._exakt(box, 4 * len(felder) * anzahl, pos)
        ticks = bytes_ = 0
        if anzahl and ((not flags & 0x100 and not dauer) or (not flags & 0x200 and not groesse)):
            raise ValueError('MP4-Fragment ohne Samplegröße oder -dauer')
        if flags & 0x300:
            for werte in struct.iter_unpack('>' + 'I' * len(felder), daten):
                d = werte[0] if flags & 0x100 else dauer
                g = werte[int(bool(flags & 0x100))] if flags & 0x200 else groesse
                if not d or not g:
                    raise ValueError('MP4-Fragment ohne Samplegröße oder -dauer')
                ticks += d
                bytes_ += g
        else:
            ticks, bytes_ = anzahl * dauer, anzahl * groesse
        if anzahl:
            self._nutzdaten_pruefen(start, bytes_)
        return anzahl, ticks, start + bytes_

    def _fragmentzeit_pruefen(self, traf, spur, ticks):
        erwartet = spur.get('erwartet_dts', spur['ticks'])
        tfdt = self.kind(traf, b'tfdt')
        if tfdt:
            flags, = struct.unpack('>I', self.lesen(tfdt, 4))
            if flags not in (0, 1 << 24):
                raise ValueError('ungültiger MP4-Fragmentzeitkopf')
            start, = struct.unpack('>Q' if flags else '>I', self._exakt(tfdt, 8 if flags else 4, 4))
            zeitmass = spur['zeitmass']
            if not spur['samples'] and start <= zeitmass:
                erwartet = start
            elif (not spur['samples'] or abs(start - erwartet) > max(1, zeitmass // 20)):
                raise ValueError('MP4-Fragmentlücke in den Zeitstempeln')
        spur['erwartet_dts'] = erwartet + ticks

    def fragmente_zaehlen(self, moov, spuren):
        vorgaben = self.trex(moov)
        erwartet = None
        for moof in (b for b in self.kinder() if b[0] == b'moof'):
            mfhd = self.kind(moof, b'mfhd')
            if mfhd:
                flags, nr = struct.unpack('>II', self._exakt(mfhd, 8))
                if flags or not nr or (erwartet is not None and nr != erwartet):
                    raise ValueError('MP4-Fragmentnummern lückenhaft')
                erwartet = nr
            if erwartet is not None:
                erwartet += 1
            trafs = [b for b in self.kinder(moof) if b[0] == b'traf']
            if not trafs:
                raise ValueError('MP4-Fragment ohne Spuren')
            letztes_ende = None
            for traf in trafs:
                kinder = self.kinder(traf)
                koepfe = [b for b in kinder if b[0] == b'tfhd']
                if len(koepfe) != 1:
                    raise ValueError('fehlender oder doppelter MP4-Fragmentkopf')
                track_id, basis, beschreibung, dauer, groesse, leer = self._tfhd(
                    koepfe[0], vorgaben, moof[3], letztes_ende)
                spur = spuren.get(track_id)
                if spur is None:
                    raise ValueError('MP4-Fragment verweist auf unbekannte Spur')
                letztes_ende = basis
                samples = laufzeit = 0
                for trun in (b for b in kinder if b[0] == b'trun'):
                    n, ticks, letztes_ende = self._trun(trun, basis, letztes_ende, dauer, groesse)
                    if n and (leer or not 1 <= beschreibung <= len(self.stsd(spur['stbl']))):
                        raise ValueError('ungültige MP4-Fragment-Samplebeschreibung')
                    samples += n
                    laufzeit += ticks
                if samples:
                    self._fragmentzeit_pruefen(traf, spur, laufzeit)
                    spur['samples'] += samples
                    spur['ticks'] += laufzeit

    def fragmentiert(self, moov):
        return self.kind(moov, b'mvex') is not None or any(b[0] == b'moof' for b in self.kinder())


def _bildpraesentation(bild, film_zeitmass):
    bilder = bild['samples']
    bilddauer = bild['ticks'] / bild['zeitmass']
    fps = bilder / bilddauer
    edits = bild['edits']
    if not edits or not film_zeitmass:
        return bilder, fps, bilddauer
    # Eine Hybriddatei kann im Filmkopf eine Edit-List für genau den unfragmentierten Anfang tragen.
    anfang = bild['moov_ticks']
    if 0 < anfang < bild['ticks'] and len(edits) == 1:
        d, t, rate = edits[0]
        if d > 0 and 0 <= t < anfang and rate == 65536:
            ende = t * film_zeitmass + d * bild['zeitmass']
            if abs(ende - anfang * film_zeitmass) <= bild['zeitmass']:
                return bilder, fps, bilddauer
    if any(r <= 0 for _, t, r in edits if t >= 0):
        raise ValueError('ungültige MP4-Abspielrate in Edit-List')
    aktiv = 0.0
    vorlauf = min(0.25, bilddauer)
    for d, t, _ in edits:
        if 0 <= t < bild['ticks']:
            verfuegbar = min(bilddauer, (bild['ticks'] - t) / bild['zeitmass'] + min(vorlauf, t / bild['zeitmass']))
            aktiv += verfuegbar if d == 0 else min(verfuegbar, d / film_zeitmass)
    aktiv = min(bilddauer, aktiv)
    if aktiv <= 0:
        raise ValueError('keine sichtbaren Bilder in Edit-List')
    if len(edits) > 1 or edits[0][1] == -1 or aktiv < bilddauer - 0.5 / fps:
        bilder = min(bilder, max(1, round(aktiv * fps)))
    return bilder, fps, aktiv


def _ton_aktiv(spur, film_zeitmass):
    if spur['art'] != b'soun' or not spur['samples'] or spur['ticks'] <= 0:
        return False
    edits = spur['edits']
    if not edits or not film_zeitmass:
        return True
    anfang = spur['moov_ticks']
    if 0 < anfang < spur['ticks'] and len(edits) == 1:
        d, t, rate = edits[0]
        if d > 0 and 0 <= t < anfang and rate == 65536:
            ende = t * film_zeitmass + d * spur['zeitmass']
            if abs(ende - anfang * film_zeitmass) <= spur['zeitmass']:
                return True
    if any(r <= 0 for _, t, r in edits if t >= 0):
        raise ValueError('ungültige MP4-Abspielrate in Edit-List')
    aktiv = 0.0
    for d, t, _ in edits:
        if 0 <= t < spur['ticks']:
            verfuegbar = (spur['ticks'] - t) / spur['zeitmass']
            aktiv += verfuegbar if d == 0 else min(verfuegbar, d / film_zeitmass)
    return aktiv >= 0.05


def _video_datei_analyse(datei_oder_pfad, *, max_bytes=4096 * MB):
    """Wiedergabespuren, orientierte Maße, Zeit und Ton aus den Spur-Tabellen eines MP4/MOV bestimmen."""
    if isinstance(datei_oder_pfad, (str, bytes, os.PathLike)):
        quelle = open(datei_oder_pfad, 'rb')
    else:
        quelle = nullcontext(datei_oder_pfad)
    with quelle as datei:
        boxen = _VideoBoxen(datei, max_bytes)
        ftyp = boxen.kind(None, b'ftyp')
        if ftyp and (ftyp[2] - ftyp[1] < 8 or (ftyp[2] - ftyp[1]) % 4):
            raise ValueError('ungültiger MP4-Dateikopf')
        moov = boxen.kind(None, b'moov')
        if moov is None:
            raise ValueError('MP4-Filmkopf fehlt')
        mvhd = boxen.kind(moov, b'mvhd')
        film_zeitmass = boxen.zeitmass(mvhd)[0] if mvhd else 0
        fragmentiert = boxen.fragmentiert(moov)
        spuren = {}
        zaehler = {b'vide': 0, b'soun': 0}
        for trak in (b for b in boxen.kinder(moov) if b[0] == b'trak'):
            hdlr = boxen.kind(trak, b'mdia', b'hdlr')
            art = boxen.lesen(hdlr, 4, 8) if hdlr else None
            stbl = boxen.kind(trak, b'mdia', b'minf', b'stbl')
            if art not in (b'vide', b'soun') and not fragmentiert:
                continue
            track_id, standard = boxen.spur_kopf(trak)
            if not track_id or track_id in spuren:
                raise ValueError('fehlende oder doppelte MP4-Spurnummer')
            zeitmass, _ = boxen.zeitmass(boxen.kind(trak, b'mdia', b'mdhd'))
            if not zeitmass:
                raise ValueError('MP4-Spur ohne Zeitmaß')
            ist_av = art in (b'vide', b'soun')
            if ist_av and stbl is None:
                raise ValueError('MP4-Spur ohne Sampletabellen')
            stts = boxen.kind(stbl, b'stts') if stbl else None
            eintraege = boxen.stts(stts) if ist_av or stts else []
            samples = sum(n for n, _ in eintraege)
            ticks = sum(n * d for n, d in eintraege)
            if ist_av:
                boxen.chunks_pruefen(stbl, samples, len(boxen.stsd(stbl)))
            typ_index = zaehler.get(art, 0)
            if ist_av:
                zaehler[art] = typ_index + 1
            spuren[track_id] = dict(
                trak=trak, art=art, stbl=stbl, samples=samples, ticks=ticks, moov_ticks=ticks,
                zeitmass=zeitmass, edits=boxen.elst(trak) if ist_av else [], standard=standard,
                typ_index=typ_index, kanaele=boxen.ton_kanaele(stbl) if art == b'soun' else 0)
        if fragmentiert:
            boxen.fragmente_zaehlen(moov, spuren)
        vide_spuren = [s for s in spuren.values() if s['art'] == b'vide' and s['samples']]
        if not vide_spuren:
            raise ValueError('keine lesbare MP4-Bildspur')
        for s in vide_spuren:
            s['masse'] = boxen.masse_details(s['trak'], s['stbl'])
        vide_kandidaten = [s for s in vide_spuren if s['standard']] or vide_spuren
        if any(s['standard'] for s in vide_spuren):
            bild = max(vide_kandidaten, key=lambda s: (s['masse'][2] * s['masse'][3], -s['typ_index']))
        else:
            bild = vide_kandidaten[0]
        cod_b, cod_h, breite, hoehe, drehung, anamorph = bild['masse']
        bilder, fps, dauer_s = _bildpraesentation(bild, film_zeitmass)
        fps, dauer_s = round(fps, 3), round(dauer_s, 3)
        if not fps or not dauer_s:
            raise ValueError('keine lesbare MP4-Bildspur')
        soun_spuren = [s for s in spuren.values() if s['art'] == b'soun' and s['samples']]
        ton = None
        if soun_spuren:
            soun_kandidaten = [s for s in soun_spuren if s['standard']] or soun_spuren
            if any(s['standard'] for s in soun_spuren):
                ton = max(soun_kandidaten, key=lambda s: (s['kanaele'], -s['typ_index']))
            else:
                ton = soun_kandidaten[0]
        hat_ton = bool(ton and _ton_aktiv(ton, film_zeitmass))
        info = dict(breite=breite, hoehe=hoehe, laenge_bilder=bilder, fps=fps, dauer_s=dauer_s, hat_ton=hat_ton)
        details = dict(vide_index=bild['typ_index'], soun_index=ton['typ_index'] if hat_ton else None,
                       codierte_breite=cod_b, codierte_hoehe=cod_h, drehung=drehung, anamorph=anamorph)
        return info, details


def video_datei_info(datei_oder_pfad, *, max_bytes=4096 * MB):
    """Maße, Zeit und Ton aus den Spur-Tabellen eines MP4/MOV lesen."""
    return _video_datei_analyse(datei_oder_pfad, max_bytes=max_bytes)[0]


VIDEO_STUFEN_HOEHE = {'720p': 720, '1080p': 1080}
FFMPEG_SPEICHER_LIMIT = 512 * MB
FFMPEG_PIXEL_STANDARD = 2_600_000


def _video_seitenverhaeltnis_pruefen(breite, hoehe, verhaeltnis, vorlagen=None):
    ist = breite / hoehe
    if verhaeltnis is None:
        return ist
    if verhaeltnis == 'adaptive':
        if not 0.35 <= ist <= 2.85:
            raise ValueError('Seitenverhältnis außerhalb des zulässigen Bereichs')
        start = next((v for v in (vorlagen or ()) if isinstance(v, dict) and v.get('breite') and v.get('hoehe')), None)
        if start is None:
            return ist
        soll = min(2.4, max(1 / 2.4, float(start['breite']) / float(start['hoehe'])))
        if abs(ist - soll) / soll > 0.08:
            raise ValueError('Seitenverhältnis weicht vom Startbild ab')
        return soll
    m = re.fullmatch(r'(\d+):(\d+)', str(verhaeltnis))
    if not m or not int(m.group(1)) or not int(m.group(2)):
        raise ValueError('unbekanntes Seitenverhältnis')
    soll = int(m.group(1)) / int(m.group(2))
    if abs(ist - soll) / soll > 0.05:
        raise ValueError('Seitenverhältnis weicht vom bestellten Format ab')
    return soll


def _video_aufloesung_pruefen(breite, hoehe, aufloesung, soll_verhaeltnis=None):
    flaeche = breite * hoehe
    kurz, lang = min(breite, hoehe), max(breite, hoehe)
    if aufloesung is None:
        if kurz < 480 or flaeche > 4_194_304:
            raise ValueError('Videomaße außerhalb des zulässigen Bereichs')
        return 4_194_304
    h_nenn = VIDEO_STUFEN_HOEHE.get(str(aufloesung).lower())
    if h_nenn is None:
        raise ValueError('unbekannte Videoauflösung')
    r = soll_verhaeltnis if soll_verhaeltnis else (breite / hoehe)
    ar = max(r, 1.0 / r)
    ziel_flaeche = h_nenn * h_nenn * min(ar, 16.0 / 9.0)
    max_flaeche = round(h_nenn * h_nenn * max(ar, 16.0 / 9.0) * 1.15)
    min_kurz = round(math.sqrt(ziel_flaeche / ar) * 0.94)
    min_lang = round(math.sqrt(ziel_flaeche * ar) * 0.94)
    if not (ziel_flaeche * 0.88 <= flaeche <= max_flaeche and kurz >= min_kurz and lang >= min_lang):
        raise ValueError('Videomaße passen nicht zur bestellten Auflösung')
    return max_flaeche


@contextmanager
def _job_speichergrenze(bytes_limit):
    job = _KERNEL.CreateJobObjectW(None, None)
    if not job:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        lim = _JobSpeichergrenzen()
        lim.grund.flags = 0x00000100 | 0x00002000  # JOB_OBJECT_LIMIT_PROCESS_MEMORY | JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        lim.prozess_speicher = bytes_limit
        if not _KERNEL.SetInformationJobObject(job, 9, ctypes.byref(lim), ctypes.sizeof(lim)):
            raise ctypes.WinError(ctypes.get_last_error())
        yield job
    finally:
        _KERNEL.CloseHandle(job)


def _job_ausfuehren(befehl, speicher_limit, timeout=25):
    flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0) | 0x00000004  # CREATE_SUSPENDED
    with _job_speichergrenze(speicher_limit) as job:
        proc = subprocess.Popen(befehl, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                creationflags=flags)
        try:
            handle = wt.HANDLE(int(proc._handle))
            if not _KERNEL.AssignProcessToJobObject(job, handle):
                raise ctypes.WinError(ctypes.get_last_error())
            if _NTDLL.NtResumeProcess(handle) < 0:
                raise OSError('Medienprüfprozess konnte nicht gestartet werden')
            stdout, stderr = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired as ex:
            proc.kill()
            proc.communicate()
            raise ValueError('Videoprüfung hat zu lange gedauert') from ex
        except BaseException:
            proc.kill()
            proc.communicate()
            raise
    return proc.returncode, stdout, stderr


def _video_dekodieren(pfad, info, *, max_pixels=FFMPEG_PIXEL_STANDARD, speicher_limit=FFMPEG_SPEICHER_LIMIT,
                      vide_index=0, soun_index=None, codierte_masse=None):
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        raise ValueError('ffmpeg fehlt zur Videoprüfung')
    ffprobe = shutil.which('ffprobe') or os.path.join(
        os.path.dirname(ffmpeg), 'ffprobe.exe' if os.name == 'nt' else 'ffprobe')
    if not ffprobe or not os.path.isfile(ffprobe):
        raise ValueError('ffprobe fehlt zur Videoprüfung')
    # 1. Native Maße und Pixel-Seitenverhältnis jedes einzelnen dekodierten Frames bis zum letzten Bild prüfen.
    rc_p, out_p, err_p = _job_ausfuehren([
        ffprobe, '-v', 'error', '-protocol_whitelist', 'file', '-threads', '1', '-max_pixels', str(max_pixels),
        '-select_streams', f'v:{vide_index}', '-show_entries', 'frame=width,height,sample_aspect_ratio',
        '-of', 'csv=p=0', os.fspath(pfad),
    ], speicher_limit)
    if rc_p != 0 or err_p.strip():
        raise ValueError('Videodaten lassen sich nicht vollständig dekodieren')
    frame_zeilen = [z for z in out_p.splitlines() if z.strip()]
    if not frame_zeilen:
        raise ValueError('Keine dekodierbaren Einzelbilder gefunden')
    erwartet_nativ = codierte_masse
    for zeile in frame_zeilen:
        teile = zeile.decode('ascii', 'replace').rstrip(',').split(',')
        if len(teile) < 2:
            raise ValueError('Ungültige Frame-Maßangabe')
        fw, fh = int(teile[0]), int(teile[1])
        if fw <= 0 or fh <= 0 or fw * fh > max_pixels:
            raise ValueError('Frame-Maße außerhalb der Stufengrenze')
        if erwartet_nativ is None:
            if (fw, fh) not in {(info['breite'], info['hoehe']), (info['hoehe'], info['breite'])}:
                raise ValueError('Native Bildmaße weichen vom Containerkopf ab')
            erwartet_nativ = (fw, fh)
        elif (fw, fh) != erwartet_nativ:
            raise ValueError('Auflösungswechsel innerhalb der Videospur')
        if len(teile) >= 3:
            m_sar = re.fullmatch(r'(\d+):(\d+)', teile[2].strip())
            if m_sar and int(m_sar.group(1)) and int(m_sar.group(2)):
                if abs(int(m_sar.group(1)) / int(m_sar.group(2)) - 1.0) > 0.02:
                    raise ValueError('Anamorphes Video wird für Cloud-Downloads nicht akzeptiert')

    # 2. Automatische Standardwiedergabe der Bildspur in FFmpeg separat messen (ohne Überlagerung durch nachlaufenden Ton).
    pruefe_ton = bool(info.get('hat_ton'))
    with tempfile.TemporaryDirectory() as tmp:
        y4m_pfad = os.path.join(tmp, 'kopf.y4m')
        pcm_pfad = os.path.join(tmp, 'ton.pcm')
        befehl = [
            ffmpeg, '-nostdin', '-hide_banner', '-loglevel', 'error', '-xerror', '-protocol_whitelist', 'file',
            '-threads', '1', '-max_pixels', str(max_pixels), '-y', '-i', os.fspath(pfad),
            '-an', '-sn', '-dn', '-progress', 'pipe:1', '-f', 'null', '-',
            '-an', '-sn', '-dn', '-frames:v', '1', '-pix_fmt', 'yuv420p', '-f', 'yuv4mpegpipe', y4m_pfad,
        ]
        rc, stdout, stderr = _job_ausfuehren(befehl, speicher_limit)
        stand = {}
        for zeile in stdout.splitlines():
            name, _, wert = zeile.partition(b'=')
            if name == b'progress' and wert != b'end':
                stand.clear()
            else:
                stand[name] = wert
        if rc != 0 or stderr.strip() or stand.get(b'progress') != b'end':
            raise ValueError('Videodaten lassen sich nicht vollständig dekodieren')
        bilder = int(stand.get(b'frame', b'0'))
        if bilder < 1 or abs(bilder - info['laenge_bilder']) > 2 or abs(bilder / info['fps'] - info['dauer_s']) > 0.25:
            raise ValueError('Dekodierte Bildzahl oder Bilddauer weicht von der Videospur ab')
        zeit = stand.get(b'out_time_us')
        if zeit not in (None, b'N/A'):
            sekunden = int(zeit) / 1_000_000
            if sekunden >= 0 and abs(sekunden - info['dauer_s']) > 0.35:
                raise ValueError('Dekodierte Laufzeit weicht von der Videospur ab')
        if not os.path.isfile(y4m_pfad):
            raise ValueError('Dekodierter Bildkopf fehlt')
        with open(y4m_pfad, 'rb') as y4m:
            kopf = y4m.readline(256).decode('ascii', 'replace')
        m_w, m_h = re.search(r'\bW(\d+)\b', kopf), re.search(r'\bH(\d+)\b', kopf)
        if not kopf.startswith('YUV4MPEG2 ') or not m_w or not m_h:
            raise ValueError('Ungültiger dekodierter Bildkopf')
        dek_b, dek_h = int(m_w.group(1)), int(m_h.group(1))
        if dek_b <= 0 or dek_h <= 0 or dek_b * dek_h > max_pixels or (dek_b, dek_h) != (info['breite'], info['hoehe']):
            raise ValueError('Dekodierte Bildmaße weichen vom Containerkopf ab')
        m_sar = re.search(r'\bA(\d+):(\d+)\b', kopf)
        if m_sar and int(m_sar.group(1)) and int(m_sar.group(2)):
            if abs(int(m_sar.group(1)) / int(m_sar.group(2)) - 1.0) > 0.02:
                raise ValueError('Anamorphes Video wird für Cloud-Downloads nicht akzeptiert')
        if pruefe_ton:
            rc_a, _, err_a = _job_ausfuehren([
                ffmpeg, '-nostdin', '-hide_banner', '-loglevel', 'error', '-xerror', '-protocol_whitelist', 'file',
                '-threads', '1', '-y', '-i', os.fspath(pfad),
                '-vn', '-sn', '-dn', '-c:a', 'pcm_u8', '-ac', '1', '-ar', '1000', '-f', 'u8', pcm_pfad,
            ], speicher_limit)
            if rc_a != 0 or err_a.strip():
                raise ValueError('Audiodaten lassen sich nicht vollständig dekodieren')
            pcm_groesse = os.path.getsize(pcm_pfad) if os.path.isfile(pcm_pfad) else 0
            if pcm_groesse < 50:
                info['hat_ton'] = False


def _json(wert):
    return json.dumps(wert, ensure_ascii=False, allow_nan=False, separators=(',', ':'))


def _credits(wert):
    # SQLite summiert ganze Einheiten. Anbieterangaben mit höherer Genauigkeit werden nach oben gerundet.
    if type(wert) not in (int, float, Decimal):
        raise ValueError
    try:
        zahl = Decimal(str(wert))
        if zahl.is_finite() and 0 <= zahl <= 1_000_000_000:
            return int((zahl * EINHEIT).to_integral_value(rounding=ROUND_CEILING))
    except InvalidOperation:
        pass
    raise ValueError


def _belegt(wert):
    try:
        return _credits(wert)
    except ValueError:
        return None


def _anzeige(wert):
    return None if wert is None else wert / EINHEIT


def schluessel_lesen(pfad, name='KIE_API_KEY'):
    muster = re.compile(r'''\s*(?:export[ \t]+)?''' + re.escape(name)
                        + r'''\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s#'"]+))\s*(?:#.*)?\Z''')
    try:
        with open(pfad, encoding='utf-8-sig') as datei:
            inhalt = datei.read(65537)
        if len(inhalt) <= 65536:
            for zeile in inhalt.splitlines():
                match = muster.fullmatch(zeile)
                if match:
                    wert = next(x for x in match.groups() if x is not None)
                    if re.fullmatch(r'[!-~]{1,4096}', wert):
                        return wert
    except (OSError, ValueError):
        pass
    return None


def _paeth(a, b, c):
    p = a + b - c
    da, db, dc = abs(p - a), abs(p - b), abs(p - c)
    return a if da <= db and da <= dc else b if db <= dc else c


def _rgba(strom, breite, hoehe, transparent):
    schritt = 3 * breite + 1
    vorher = bytearray(schritt - 1)
    ausgabe = bytearray(hoehe * (1 + 4 * breite))
    for zeile in range(hoehe):
        start = zeile * schritt
        art = strom[start]
        rgb = bytearray(strom[start + 1:start + schritt])
        if art:
            for i, wert in enumerate(rgb):
                links = rgb[i - 3] if i >= 3 else 0
                oben = vorher[i]
                ecke = vorher[i - 3] if i >= 3 else 0
                zusatz = (links if art == 1 else oben if art == 2 else
                          (links + oben) // 2 if art == 3 else _paeth(links, oben, ecke))
                rgb[i] = (wert + zusatz) & 255
        ziel = zeile * (1 + 4 * breite) + 1
        for i in range(0, len(rgb), 3):
            farbe = rgb[i:i + 3]
            ausgabe[ziel:ziel + 3] = farbe
            ausgabe[ziel + 3] = 0 if farbe == transparent else 255
            ziel += 4
        vorher = rgb
    return ausgabe


def _png_block(art, inhalt):
    return struct.pack('>I', len(inhalt)) + art + inhalt + struct.pack('>I', zlib.crc32(inhalt, zlib.crc32(art)))


def png_bereinigen(daten):
    """Validiert statisches 8-Bit-RGB(A) und kodiert ausschließlich die geprüften Bilddaten neu."""
    fehler = CloudFehler('vorlage')
    if not daten.startswith(PNG):
        raise fehler
    pos, kopf, transparent, palette = len(PNG), None, None, False
    idat, idat_gesehen, idat_zu, ende = bytearray(), False, False, False
    while pos + 12 <= len(daten):
        laenge, art = struct.unpack_from('>I4s', daten, pos)
        bis = pos + 8 + laenge
        if bis + 4 > len(daten) or not re.fullmatch(rb'[A-Za-z]{2}[A-Z][A-Za-z]', art):
            raise fehler
        block = memoryview(daten)[pos + 8:bis]
        if zlib.crc32(block, zlib.crc32(art)) != struct.unpack_from('>I', daten, bis)[0]:
            raise fehler
        pos = bis + 4
        if kopf is None:
            if art != b'IHDR' or laenge != 13:
                raise fehler
            breite, hoehe, tiefe, farbtyp, kompression, filterart, interlace = struct.unpack('>IIBBBBB', block)
            if not (1 <= breite <= 4096 and 1 <= hoehe <= 4096 and tiefe == 8
                    and farbtyp in (2, 6) and kompression == filterart == interlace == 0):
                raise fehler
            kopf = bytes(block)
            continue
        if art == b'IDAT':
            if idat_zu:
                raise fehler
            idat_gesehen = True
            idat.extend(block)
            continue
        if idat_gesehen:
            idat_zu = True
        if art == b'IEND':
            ende = laenge == 0 and pos == len(daten)
            break
        if art == b'tRNS':
            if farbtyp != 2 or transparent is not None or idat_gesehen or laenge != 6:
                raise fehler
            farbe = struct.unpack('>3H', block)
            if max(farbe) > 255:
                raise fehler
            transparent = bytes(farbe)
        elif art == b'PLTE':
            if palette or idat_gesehen or transparent is not None or not 0 < laenge <= 768 or laenge % 3:
                raise fehler
            palette = True
        elif art[:1].isupper() or art in (b'acTL', b'fcTL', b'fdAT'):
            raise fehler
    if not ende or not idat:
        raise fehler
    stride = 1 + breite * (3 if farbtyp == 2 else 4)
    laenge = hoehe * stride
    try:
        dekompressor = zlib.decompressobj()
        strom = dekompressor.decompress(idat, laenge + 1)
    except zlib.error:
        raise fehler from None
    if (len(strom) != laenge or not dekompressor.eof or dekompressor.unused_data
            or dekompressor.unconsumed_tail or any(f > 4 for f in strom[::stride])):
        raise fehler
    if transparent is not None:
        strom = _rgba(strom, breite, hoehe, transparent)
        kopf = kopf[:9] + b'\x06' + kopf[10:]
    return PNG + _png_block(b'IHDR', kopf) + _png_block(b'IDAT', zlib.compress(strom)) + _png_block(b'IEND', b'')


def _endung(kopf, video):
    if video and len(kopf) >= 12 and kopf[4:8] == b'ftyp':
        return '.mov' if kopf[8:12] == b'qt  ' else '.mp4'
    if not video:
        if kopf.startswith(PNG):
            return '.png'
        if kopf.startswith(b'\xff\xd8\xff'):
            return '.jpg'
        if kopf.startswith(b'RIFF') and kopf[8:12] == b'WEBP':
            return '.webp'
    raise CloudFehler('datei')


def _https(url):
    try:
        teile = urlsplit(url)
        if (teile.scheme == 'https' and teile.hostname and teile.port in (None, 443)
                and teile.username is None and teile.password is None and not teile.fragment
                and not re.search(r'[\x00-\x20\x7f\\]', url)):
            return teile
    except (TypeError, ValueError):
        pass
    raise CloudFehler('netz')


class KeineWeiterleitung(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _oeffentliche_adressen(host):
    antwort = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM, proto=socket.IPPROTO_TCP)
    if not antwort:
        raise CloudFehler('netz')
    for _, _, _, _, adresse in antwort:
        ip = ipaddress.ip_address(adresse[0])
        if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped:
            ip = ip.ipv4_mapped
        if (not ip.is_global or ip.is_private or ip.is_loopback or ip.is_link_local
                or ip.is_reserved or ip.is_multicast or ip.is_unspecified):
            raise CloudFehler('netz')
    return antwort


class _ErgebnisVerbindung(http.client.HTTPSConnection):
    def __init__(self, host, adressen):
        super().__init__(host, 443, timeout=30)
        self.adressen = adressen
        self._create_connection = self._verbinden

    def _verbinden(self, *_):
        # DNS nur einmal auswerten. TLS prüft weiterhin den freigegebenen Hostnamen.
        for familie, typ, protokoll, _, adresse in self.adressen:
            sock = socket.socket(familie, typ, protokoll)
            try:
                sock.settimeout(self.timeout)
                sock.connect(adresse)
                return sock
            except OSError:
                sock.close()
        raise CloudFehler('netz')


class Kie:
    def __init__(self, cfg):
        self.cfg = cfg
        self.opener = build_opener(ProxyHandler({}), KeineWeiterleitung())

    def schluessel(self):
        return schluessel_lesen(self.cfg['schluessel_datei'], self.cfg['schluessel_name'])

    def _anfrage(self, url, daten=None, typ='application/json', *, schluessel=None):
        if (_https(url).hostname not in (_https(self.cfg['url']).hostname, _https(self.cfg['upload_url']).hostname)):
            raise CloudFehler('netz')
        key = schluessel if schluessel is not None else self.schluessel()
        if not key:
            raise CloudFehler('schluessel_fehlt')
        req = Request(url, data=daten, headers={'Authorization': f'Bearer {key}', 'Content-Type': typ})
        try:
            with self.opener.open(req, timeout=30) as antwort:
                status, inhalt = antwort.status, antwort.read(MB + 1)
        except HTTPError as ex:
            with ex:
                status = ex.code
                try:
                    inhalt = ex.read(MB + 1)
                except (OSError, http.client.HTTPException):
                    inhalt = b''
        if len(inhalt) <= MB:
            try:
                d = json.loads(inhalt, parse_float=Decimal)
                if isinstance(d, dict):
                    return status, d
            except (ValueError, RecursionError):
                pass
        return status, {}

    def _api(self, pfad, daten=None, **kw):
        basis = self.cfg['url'].rstrip('/')
        if not basis.endswith('/api/v1'):
            basis += '/api/v1'
        return self._anfrage(basis + '/' + pfad,
                             _json(daten).encode() if daten is not None else None, **kw)

    def bestellen(self, modell, eingabe, key):
        status, d = self._api('jobs/createTask', {'model': modell, 'input': eingabe}, schluessel=key)
        daten = d.get('data')
        code = d.get('code')
        if status == 200 and code == 200 and isinstance(daten, dict):
            task = daten.get('taskId')
            if isinstance(task, str) and KENNUNG.fullmatch(task) and key not in task:
                return task, _belegt(daten.get('creditsConsumed'))
        # Nur die belegte Ablehnungsform ohne Auftrags-ID gestattet eine weitere Bestellung oder Freigabe.
        if ('data' in d and type(code) is int and code in (401, 402, 422, 429) and status == code
                and (daten is None or daten == {}) and isinstance(d.get('msg'), str) and d['msg'].strip()):
            return code, None
        raise CloudFehler('unklar')

    def stand(self, task):
        key = self.schluessel()
        if not key:
            raise CloudFehler('schluessel_fehlt')
        try:
            status, d = self._api('jobs/recordInfo?' + urlencode({'taskId': task}), schluessel=key)
        except (OSError, http.client.HTTPException, ValueError):
            raise CloudFehler('netz') from None
        code = d.get('code')
        daten = d.get('data')
        if status == 401 or code == 401:
            raise CloudFehler('schluessel_abgelehnt')
        if status in (400, 404, 422) or (status == 200 and (
                code != 200 or not isinstance(daten, dict) or daten.get('taskId') != task)):
            raise CloudFehler('aufgabe')
        if status != 200:
            raise CloudFehler('netz')
        status = daten.get('state')
        adresse = None
        if status == 'success':
            try:
                result = json.loads(daten.get('resultJson') or '{}')
                urls = result.get('resultUrls') if isinstance(result, dict) else None
                if (isinstance(urls, list) and len(urls) == 1 and isinstance(urls[0], str)
                        and key not in urls[0]):
                    adresse = urls[0]
            except (TypeError, ValueError, RecursionError):
                pass
        return status, _belegt(daten.get('creditsConsumed')), daten.get('model'), adresse

    def guthaben(self):
        status, d = self._api('chat/credit')
        betrag = _belegt(d.get('data'))
        if status != 200 or d.get('code') != 200 or betrag is None:
            raise CloudFehler({401: 'schluessel_abgelehnt', 402: 'guthaben'}.get(status, 'netz'))
        return _anzeige(betrag)

    def hochladen(self, png, position):
        trenn = uuid.uuid4().hex
        name = f'vorlage-{position}.png'
        kopf = (f'--{trenn}\r\nContent-Disposition: form-data; name="uploadPath"\r\n\r\nwerkstatt\r\n'
                f'--{trenn}\r\nContent-Disposition: form-data; name="fileName"\r\n\r\n{name}\r\n'
                f'--{trenn}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
                'Content-Type: image/png\r\n\r\n').encode()
        key = self.schluessel()
        if not key:
            raise CloudFehler('schluessel_fehlt')
        try:
            status, d = self._anfrage(self.cfg['upload_url'], kopf + png + f'\r\n--{trenn}--\r\n'.encode(),
                                      f'multipart/form-data; boundary={trenn}', schluessel=key)
        except (OSError, http.client.HTTPException, ValueError):
            raise CloudFehler('netz') from None
        code = d.get('code')
        ablehnung = code if status == 200 else status
        if type(ablehnung) is int and ablehnung in UPLOAD_ABLEHNUNGEN:
            raise CloudFehler(UPLOAD_ABLEHNUNGEN[ablehnung])
        info = d.get('data')
        url = (info.get('downloadUrl') or info.get('fileUrl')) if isinstance(info, dict) else None
        if status != 200 or code != 200 or not isinstance(url, str) or key in url:
            raise CloudFehler('netz')
        _https(url)
        return url

    def laden(self, url, datei, video):
        grenze = self.cfg['ergebnis_max_mb']['video' if video else 'bild'] * MB
        for sprung in range(4):
            teile = _https(url)
            if teile.hostname not in self.cfg['ergebnis_hosts']:
                raise CloudFehler('netz')
            verbindung = _ErgebnisVerbindung(teile.hostname, _oeffentliche_adressen(teile.hostname))
            try:
                ziel = teile.path or '/'
                verbindung.request('GET', ziel + ('?' + teile.query if teile.query else ''))
                with verbindung.getresponse() as r:
                    if r.status in (301, 302, 303, 307, 308) and sprung < 3 and r.getheader('Location'):
                        url = urljoin(url, r.getheader('Location'))
                        continue
                    if r.status != 200 or (r.length is not None and r.length > grenze):
                        raise CloudFehler('datei')
                    laenge = r.length
                    kopf = r.read(16)
                    endung = _endung(kopf, video)
                    sha = hashlib.sha256()
                    gelesen, block = 0, kopf
                    while block:
                        gelesen += len(block)
                        if gelesen > grenze:
                            raise CloudFehler('datei')
                        datei.write(block)
                        sha.update(block)
                        block = r.read(min(MB, grenze - gelesen + 1))
                    if laenge is not None and laenge != gelesen:
                        raise CloudFehler('datei')
                    return endung, sha.hexdigest()
            finally:
                verbindung.close()
        raise CloudFehler('datei')


def _text(wert, max_laenge=160, *, leer=False):
    if not isinstance(wert, str) or len(wert) > max_laenge or '\0' in wert:
        raise ValueError
    wert = wert.strip()
    if not wert and not leer:
        raise ValueError
    return wert


def _id(wert):
    if not isinstance(wert, str) or not KENNUNG.fullmatch(wert):
        raise ValueError
    return wert


def _zahl(wert, min_wert, max_wert):
    if type(wert) is not int or not min_wert <= wert <= max_wert:
        raise ValueError
    return wert


def _felder(d):
    if not isinstance(d, dict) or any(not KENNUNG.fullmatch(k) or type(v) not in (str, bool, int, float)
                                      for k, v in d.items()):
        raise ValueError
    _json(d)
    return dict(d)


def profile_lesen(datei):
    modelle = {}
    with open(datei, encoding='utf-8') as f:
        profile = json.load(f)
    if not isinstance(profile, list) or not profile:
        raise ValueError
    for roh in profile:
        p = dict(roh)
        mid = _id(p['id'])
        if mid in modelle or p['buchung_ab'] not in ('annahme', 'abschluss'):
            raise ValueError
        _zahl(p['revision'], 1, 1_000_000)
        _text(p['name'])
        arten = p['arten']
        if not isinstance(arten, dict) or not arten or set(arten) - ARTEN.keys():
            raise ValueError
        for art, kennung in arten.items():
            if not isinstance(kennung, str) or not re.fullmatch(r'[A-Za-z0-9._/-]{1,200}', kennung):
                raise ValueError
        video = bool(arten.keys() & {'video_text', 'video_bild'})
        if 'frist_sekunden' in p:
            _zahl(p['frist_sekunden'], 2400 if video else 1200, 86400)
        reserviert = [_id(p['prompt_feld']), _id(p['format_feld'])]
        max_vorlagen = _zahl(p.get('max_vorlagen', 0), 0, 10)
        if max_vorlagen:
            if 'vorlagen_feld' in p:
                reserviert.append(_id(p['vorlagen_feld']))
            else:
                p['startbild_feld'] = _id(p.get('startbild_feld', 'first_frame_url'))
                reserviert.append(p['startbild_feld'])
                if max_vorlagen == 2:
                    p['endbild_feld'] = _id(p.get('endbild_feld', 'last_frame_url'))
                    reserviert.append(p['endbild_feld'])
                elif max_vorlagen != 1:
                    raise ValueError
        if 'format_mit_startbild' in p:
            _text(p['format_mit_startbild'])
        if len(set(reserviert)) != len(reserviert):
            raise ValueError
        feste = _felder(p.get('feste_felder', {}))
        formate = _felder(p['formate'])
        if not formate or any(not isinstance(v, str) or not v for v in formate.values()):
            raise ValueError
        stufen = {}
        for stufe, profil in p['stufen'].items():
            _id(stufe)
            _text(profil['name'])
            _text(profil['preis_stand'])
            _text(profil['geprueft']['datum'])
            _id(profil['geprueft']['task_id'])
            felder = _felder(profil['felder'])
            if set(reserviert) & (feste.keys() | felder.keys()) or feste.keys() & felder.keys():
                raise ValueError
            art = profil['preis_art']
            if art == 'fest':
                schaetzung = reserve = _credits(profil['preis_credits'])
            elif art == 'bis_zu':
                schaetzung = _credits(profil['schaetzung_credits'])
                reserve = _credits(profil['obergrenze_credits'])
            else:
                raise ValueError
            if not 0 < schaetzung <= reserve:
                raise ValueError
            stufen[stufe] = dict(profil, schaetzung_betrag=schaetzung, reservier_betrag=reserve, sperr_credits=reserve)
        if not stufen:
            raise ValueError
        modelle[mid] = dict(p, stufen=stufen, max_vorlagen=max_vorlagen,
                            anzahl_max=_zahl(p.get('anzahl_max', 1), 1, 1 if video else 4))
    return modelle


SCHEMA = """
CREATE TABLE einstellungen (
    id INTEGER PRIMARY KEY CHECK(id=1), aktiv INTEGER NOT NULL CHECK(aktiv IN (0,1)),
    grenze_auftrag INTEGER NOT NULL, grenze_monat INTEGER NOT NULL
);
INSERT INTO einstellungen VALUES (1, 0, 100000000, 2000000000);
CREATE TABLE modelle_status (
    id TEXT PRIMARY KEY, sichtbar INTEGER NOT NULL DEFAULT 1,
    gesperrt INTEGER NOT NULL DEFAULT 0, standard TEXT
);
CREATE TABLE angebote (
    id TEXT PRIMARY KEY, modell_id TEXT NOT NULL, revision INTEGER NOT NULL,
    ablauf REAL NOT NULL, entwertet INTEGER NOT NULL DEFAULT 0, ersetzt_auftrag_id TEXT,
    daten TEXT NOT NULL
);
CREATE TABLE auftraege (
    id TEXT PRIMARY KEY, angebot TEXT NOT NULL REFERENCES angebote(id), position INTEGER NOT NULL,
    modell_id TEXT NOT NULL, zustand TEXT NOT NULL, erstellt REAL NOT NULL,
    naechste REAL NOT NULL DEFAULT 0, senden_zeit REAL, frist REAL, task_id TEXT UNIQUE,
    unbestaetigt INTEGER NOT NULL DEFAULT 0, pause INTEGER NOT NULL DEFAULT 0, meldung TEXT,
    UNIQUE(angebot, position)
);
CREATE INDEX cloud_faellig ON auftraege(zustand, naechste);
CREATE TABLE buchungen (
    auftrag_id TEXT PRIMARY KEY REFERENCES auftraege(id), monat TEXT NOT NULL,
    zustand TEXT NOT NULL, betrag INTEGER NOT NULL, quelle TEXT NOT NULL, belegte_credits INTEGER
);
CREATE INDEX cloud_buchungsmonat ON buchungen(monat, zustand);
CREATE TABLE dateien (
    auftrag_id TEXT NOT NULL REFERENCES auftraege(id), position INTEGER NOT NULL,
    pfad TEXT NOT NULL COLLATE NOCASE, sha256 TEXT NOT NULL, zustand TEXT NOT NULL,
    ziel TEXT COLLATE NOCASE, quelle_json TEXT COLLATE NOCASE,
    medium_erledigt INTEGER NOT NULL DEFAULT 0, json_erledigt INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (auftrag_id, position)
);
CREATE UNIQUE INDEX cloud_pfad ON dateien(pfad) WHERE zustand != 'entfernt';
PRAGMA user_version=1;
"""
TABELLEN = {'einstellungen', 'modelle_status', 'angebote', 'auftraege', 'buchungen', 'dateien'}
AUFTRAG = """SELECT a.*, o.daten, o.ersetzt_auftrag_id, b.monat, b.zustand AS buchung, b.betrag,
    b.belegte_credits, b.quelle FROM auftraege a
    JOIN angebote o ON a.angebot=o.id JOIN buchungen b ON b.auftrag_id=a.id"""
NETZFEHLER = (CloudFehler, OSError, URLError, http.client.HTTPException, ValueError)


class Cloud:
    def __init__(self, cfg, daten_ordner, wurzel, log, papierkorb, *,
                 profile=None, netz=None, uhr=time.time, arbeiter=True, reservierte_projekte=()):
        self.cfg = cfg
        self.netz = Kie(cfg) if netz is None else netz
        self.uhr = uhr
        self.log = log
        self.papierkorb = papierkorb
        self.wurzel = os.path.abspath(wurzel)
        self.reale_wurzel = os.path.realpath(self.wurzel)
        self.reservierte_projekte = {name.casefold() for name in reservierte_projekte if name}
        self.daten = Path(daten_ordner).absolute()
        self.sqlite = self.daten / 'studio_cloud.sqlite'
        self.merkdatei = self.daten / 'studio_cloud.angelegt'
        self._dateisperre = None
        self._datei_id = None
        self._defekt = False
        self._mutex = threading.RLock()
        self._dateien_mutex = threading.RLock()
        self._aktiv = set()
        self._wecker = threading.Event()
        self._guthaben = (None, None)
        self._arbeiter_starten = arbeiter
        self._wiederanlauf_offen = False
        self.gleichzeitig = max(1, min(2, cfg['gleichzeitig']))
        try:
            self.modelle = profile_lesen(profile or Path(__file__).with_name('studio_cloud_modelle.json'))
            if self.merkdatei.exists() or self.sqlite.exists():
                self._prozess_sperren()
                try:
                    self._wiederanlauf()
                except (CloudFehler, sqlite3.OperationalError) as ex:
                    belegt = ex.code == 'ausgelastet' if isinstance(ex, CloudFehler) else self._db_belegt(ex)
                    if not belegt:
                        raise
                    self._wiederanlauf_offen = True
                self._arbeiter()
        except (OSError, sqlite3.Error, CloudFehler, ValueError, KeyError, TypeError, AttributeError) as ex:
            self._datenbank_fehler(ex)

    def _arbeiter(self):
        if self._arbeiter_starten:
            for _ in range(self.gleichzeitig):
                threading.Thread(target=self._schleife, daemon=True, name='Studio-Cloud').start()
            self._arbeiter_starten = False

    def _prozess_sperren(self):
        if not self._dateisperre:
            self.daten.mkdir(parents=True, exist_ok=True)
            self._dateisperre = self._sperren()
            if not self._dateisperre:
                raise CloudFehler('datenbank_fehler')

    def _sperren(self):
        datei = open(self.daten / 'studio_cloud.sperre', 'a+b', buffering=0)
        try:
            datei.seek(0)
            msvcrt.locking(datei.fileno(), msvcrt.LK_NBLCK, 1)
            return datei
        except OSError:
            datei.close()
            return None

    def _datenbank_fehler(self, ex):
        self._defekt = True
        self.log(f'Studio Cloud: datenbank_fehler ({type(ex).__name__})')

    @staticmethod
    def _db_belegt(ex):
        return isinstance(ex, sqlite3.OperationalError) and any(
            grund in str(ex).lower() for grund in ('locked', 'busy'))

    def _db_fehler_werfen(self, ex):
        if self._db_belegt(ex):
            raise CloudFehler('ausgelastet') from None
        self._datenbank_fehler(ex)
        raise CloudFehler('datenbank_fehler') from None

    @staticmethod
    def _rollback(db):
        try:
            if db.in_transaction:
                db.rollback()
        except sqlite3.Error:
            pass

    @contextmanager
    def _db(self, schreiben=False):
        with self._mutex:
            if self._defekt:
                raise CloudFehler('datenbank_fehler')
            if not self.merkdatei.is_file():
                if self.sqlite.exists():
                    raise CloudFehler('datenbank_fehler')
                raise CloudFehler('nicht_eingerichtet')
            if not self._dateisperre:
                raise CloudFehler('datenbank_fehler')
        db = None
        try:
            try:
                stat = self.sqlite.stat()
                identitaet = (stat.st_dev, stat.st_ino)
                db = sqlite3.connect(self.sqlite.as_uri() + '?mode=rw', uri=True, isolation_level=None, timeout=15.0)
                db.row_factory = sqlite3.Row
                db.execute('PRAGMA foreign_keys=ON')
                db.execute('PRAGMA synchronous=FULL')
                db.execute('BEGIN IMMEDIATE' if schreiben else 'BEGIN')
                if identitaet != self._datei_id:
                    if self._datei_id is not None:
                        raise sqlite3.DatabaseError
                    self._bestand_pruefen(db)
                    self._datei_id = identitaet
            except (OSError, sqlite3.DatabaseError) as ex:
                self._db_fehler_werfen(ex)
            try:
                yield db
            except BaseException:
                self._rollback(db)
                raise
            try:
                db.commit()
            except (OSError, sqlite3.DatabaseError) as ex:
                self._rollback(db)
                self._db_fehler_werfen(ex)
        finally:
            if db is not None:
                db.close()

    def _bestand_pruefen(self, db):
        tabellen = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if (not TABELLEN <= tabellen or db.execute('PRAGMA user_version').fetchone()[0] != 1
                or [r[0] for r in db.execute('PRAGMA integrity_check')] != ['ok']
                or db.execute('PRAGMA foreign_key_check').fetchone()
                or not db.execute('SELECT aktiv, grenze_auftrag, grenze_monat FROM einstellungen WHERE id=1').fetchone()
                or db.execute("""SELECT 1 FROM auftraege a
                    WHERE NOT EXISTS (SELECT 1 FROM buchungen WHERE auftrag_id=a.id) LIMIT 1""").fetchone()):
            raise sqlite3.DatabaseError
        erwartung = sqlite3.connect(':memory:')
        try:
            erwartung.executescript(SCHEMA)
            for name, sql in erwartung.execute("SELECT name, sql FROM sqlite_master WHERE sql IS NOT NULL"):
                zeile = db.execute('SELECT sql FROM sqlite_master WHERE name=?', (name,)).fetchone()
                if not zeile or zeile['sql'] != sql:
                    raise sqlite3.DatabaseError
        finally:
            erwartung.close()

    def einrichten(self):
        if self._defekt:
            raise CloudFehler('datenbank_fehler')
        with self._mutex:
            self._prozess_sperren()
            if self.merkdatei.exists() or self.sqlite.exists():
                with self._db():
                    return
            angelegt = []
            try:
                # Die Merkdatei kommt zuerst. Ein unterbrochener Aufbau scheitert geschlossen.
                with self.merkdatei.open('xb') as f:
                    angelegt.append(self.merkdatei)
                    f.write(b'Studio Cloud 1\n')
                    f.flush()
                    os.fsync(f.fileno())
                with self.sqlite.open('xb'):
                    angelegt.append(self.sqlite)
                self._nach_db_sperre(self._schema_anlegen)
            except BaseException as ex:
                try:
                    for pfad in reversed(angelegt):
                        pfad.unlink(missing_ok=True)
                except OSError as aufraeumfehler:
                    self._datenbank_fehler(aufraeumfehler)
                if isinstance(ex, (OSError, sqlite3.Error)):
                    self._db_fehler_werfen(ex)
                raise
            self._arbeiter()

    def _schema_anlegen(self):
        db = sqlite3.connect(self.sqlite.as_uri() + '?mode=rw', uri=True, timeout=15.0)
        try:
            db.executescript('BEGIN IMMEDIATE;\n' + SCHEMA)
            db.commit()
        finally:
            db.close()

    def _monat(self, zeit=None):
        return datetime.fromtimestamp(self.uhr() if zeit is None else zeit).strftime('%Y-%m')

    def _rest(self, db, monat, ohne=None):
        grenze = db.execute('SELECT grenze_monat FROM einstellungen').fetchone()[0]
        verbrauch = db.execute("""SELECT COALESCE(SUM(betrag),0) FROM buchungen
            WHERE monat=? AND zustand IN ('reserviert','berechnet') AND auftrag_id!=?""",
                               (monat, ohne or '')).fetchone()[0]
        return grenze - verbrauch

    def _modellstatus(self, db, mid):
        r = db.execute('SELECT sichtbar, gesperrt, standard FROM modelle_status WHERE id=?', (mid,)).fetchone()
        return dict(r) if r else {'sichtbar': 1, 'gesperrt': 0, 'standard': None}

    def _modelle_anzeige(self, db=None, details=False):
        ausgabe = []
        for p in getattr(self, 'modelle', {}).values():
            status = self._modellstatus(db, p['id']) if db is not None else {
                'sichtbar': 1, 'gesperrt': 0, 'standard': None}
            standard = status['standard'] if status['standard'] in p['stufen'] else next(iter(p['stufen']))
            stufen = []
            for sid, s in p['stufen'].items():
                stufe = dict(id=sid, name=s['name'])
                if details:
                    stufe.update(preis_art=s['preis_art'], schaetzung_betrag=_anzeige(s['schaetzung_betrag']),
                                 reservier_betrag=_anzeige(s['reservier_betrag']), preis_stand=s['preis_stand'],
                                 geprueft=s['geprueft']['datum'])
                stufen.append(stufe)
            ausgabe.append(dict(id=p['id'], name=p['name'], arten=list(p['arten']), formate=list(p['formate']),
                                max_vorlagen=p['max_vorlagen'], anzahl_max=p['anzahl_max'],
                                format_mit_startbild=p.get('format_mit_startbild'),
                                sichtbar=bool(status['sichtbar']), gesperrt=bool(status['gesperrt']),
                                standard=standard, stufen=stufen))
        return ausgabe

    def _zustand(self, db, key=None):
        if not db.execute('SELECT aktiv FROM einstellungen').fetchone()[0]:
            return 'aus'
        return 'bereit' if (self.netz.schluessel() if key is None else key) else 'schluessel_fehlt'

    def einstellungen(self):
        try:
            with self._db() as db:
                zustand = self._zustand(db)
                modelle = self._modelle_anzeige(db)
        except CloudFehler as ex:
            zustand, modelle = ex.code, self._modelle_anzeige()
        return dict(cloud_zustand=zustand, cloud_verfuegbar=zustand == 'bereit', cloud_modelle=modelle)

    def _projekt(self, name):
        if (not isinstance(name, str) or len(name) > 160 or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)
                or (name and (name[0] in '._ ' or name[-1] in ' .')) or name.casefold() in self.reservierte_projekte):
            raise CloudFehler('pfad')
        pfad = os.path.join(self.wurzel, name)
        if not os.path.isdir(self._sicher(pfad, unterordner=bool(name))):
            raise CloudFehler('pfad')
        return pfad

    def _sicher(self, pfad, *, unterordner=False):
        return _studio_sicher(self.reale_wurzel, pfad, unterordner=unterordner)

    @staticmethod
    def _bibliotheks_png(rel):
        teile = rel.split('/')
        if (len(teile) not in (1, 2) or any(t in ('.', '..', '') for t in teile)
                or teile[-1].startswith(('.', '_')) or not teile[-1].lower().endswith('.png')
                or (len(teile) == 2 and teile[0].startswith(('.', '_')))):
            raise CloudFehler('vorlage')

    def _vorlage_pfad(self, rel):
        if not isinstance(rel, str) or os.path.isabs(rel) or re.search(r'[<>:"|?*\x00-\x1f]', rel):
            raise CloudFehler('vorlage')
        rel = rel.replace('\\', '/')
        self._bibliotheks_png(rel)
        return self._datei_pfad(os.path.join(self.wurzel, rel))

    def _vorlage_lesen(self, pfad, grenze):
        try:
            with self._datei_handle(pfad) as datei:
                if datei is None:
                    raise CloudFehler('vorlage')
                rel = self._kanonische_vorlage(datei.finaler_pfad())
                daten = datei.lesen(grenze + 1)
        except OSError:
            raise CloudFehler('vorlage') from None
        if not daten or len(daten) > grenze:
            raise CloudFehler('vorlage')
        return daten, rel

    def _kanonische_vorlage(self, real):
        rel = os.path.relpath(real, self.reale_wurzel).replace(os.sep, '/')
        self._bibliotheks_png(rel)
        # Auch ein sichtbarer Zielordner der internen Gesichtsablage fehlt in Studio._ordner().
        gesicht = os.path.realpath(os.path.join(self.reale_wurzel, '_gesicht'))
        if '/' in rel and Path(real).is_relative_to(gesicht):
            raise CloudFehler('vorlage')
        return rel

    def vorlagen_pruefen(self, pfade):
        if self._defekt:
            raise CloudFehler('datenbank_fehler')
        if not isinstance(pfade, list) or not 1 <= len(pfade) <= 64:
            raise ValueError
        aus = {}
        for roh in pfade:
            if not isinstance(roh, str) or len(roh) > 400 or '\0' in roh:
                raise ValueError
            try:
                with self._datei_handle(self._vorlage_pfad(roh)) as datei:
                    aus[roh] = self._kanonische_vorlage(datei.finaler_pfad()) if datei is not None else None
            except (CloudFehler, OSError):
                aus[roh] = None
        return {'pfade': aus}

    def _vorlagen(self, roh, p, art):
        if not isinstance(roh, list) or len(roh) > (0 if art in ('bild', 'video_text') else p['max_vorlagen']):
            raise CloudFehler('vorlage')
        if art in ('bearbeiten', 'video_bild') and not roh:
            raise CloudFehler('vorlage')
        vorlagen, rest = [], 100 * MB
        for n, v in enumerate(roh):
            if not isinstance(v, dict) or v.get('art') != 'bibliothek':
                raise CloudFehler('vorlage')
            rolle = ('start' if n == 0 else 'ende') if art == 'video_bild' else 'vorlage'
            if art == 'video_bild' and v.get('rolle') not in (None, rolle):
                raise CloudFehler('vorlage')
            pfad = self._vorlage_pfad(v.get('pfad'))
            daten, rel = self._vorlage_lesen(pfad, min(rest, self.cfg['vorlage_max_mb'] * MB))
            bereinigt = png_bereinigen(daten)
            v_breite, v_hoehe = struct.unpack('>II', bereinigt[16:24])
            rest -= len(daten)
            vorlagen.append(dict(rel=rel, pfad=os.path.normpath(os.path.join(self.reale_wurzel, rel)),
                                 name=rel.rsplit('/', 1)[-1], rolle=rolle, breite=v_breite, hoehe=v_hoehe,
                                 groesse=len(daten), sha256=hashlib.sha256(daten).hexdigest()))
        return vorlagen

    def _upload_bytes(self, vorlagen):
        ausgewaehlt = []
        for v in vorlagen:
            pfad = self._vorlage_pfad(v['rel'])
            daten, rel = self._vorlage_lesen(pfad, v['groesse'])
            if (os.path.normcase(os.path.join(self.reale_wurzel, rel)) != os.path.normcase(v['pfad'])
                    or len(daten) != v['groesse'] or hashlib.sha256(daten).hexdigest() != v['sha256']):
                raise CloudFehler('vorlage')
            ausgewaehlt.append(png_bereinigen(daten))
        return ausgewaehlt

    def _auftrag(self, db, aid):
        zeile = db.execute(AUFTRAG + ' WHERE a.id=?', (aid,)).fetchone()
        if not zeile:
            raise CloudFehler('zustand')
        return zeile

    def _profil(self, d):
        p = self.modelle.get(d['modell_id'])
        if p and d['art'] in p['arten']:
            return p, p['stufen'].get(d['stufe'])
        return None, None

    def _angebot_daten(self, db, d):
        ersetzt = d.get('ersetzt_auftrag_id')
        if ersetzt is not None:
            a = self._auftrag(db, _id(ersetzt))
            if a['zustand'] != 'angehalten':
                raise CloudFehler('zustand')
            alt = json.loads(a['daten'])
            d = dict(alt, vorlagen=[dict(art='bibliothek', pfad=v['rel'], rolle=v.get('rolle'))
                                    for v in alt['vorlagen']], anzahl=1)
        mid, art = _id(d.get('modell_id')), _id(d.get('art'))
        p = self.modelle.get(mid)
        if not p or art not in p['arten']:
            raise CloudFehler('modell')
        status = self._modellstatus(db, mid)
        if status['gesperrt']:
            raise CloudFehler('gesperrt')
        if not status['sichtbar'] and ersetzt is None:
            raise CloudFehler('modell')
        sid = d.get('stufe') or (status['standard'] if status['standard'] in p['stufen'] else next(iter(p['stufen'])))
        stufe = p['stufen'].get(_id(sid))
        if not stufe:
            raise CloudFehler('modell')
        format_id = _id(d.get('format'))
        if format_id not in p['formate']:
            raise CloudFehler('eingabe')
        projekt = d.get('projekt', '')
        self._projekt(projekt)
        prompt = _text(d.get('prompt'), 8000)
        zusatz = _text(d.get('zusatz', ''), 4000, leer=True)
        text = f'{prompt}\n\n{zusatz}' if zusatz else prompt
        anzahl = _zahl(d.get('anzahl', 1), 1, p['anzahl_max'])
        vorlagen = self._vorlagen(d.get('vorlagen', []), p, art)
        format_wert = p['formate'][format_id]
        if art == 'video_bild' and vorlagen and p.get('format_mit_startbild'):
            format_wert = p['format_mit_startbild']
        eingabe = dict(p.get('feste_felder', {}), **stufe['felder'])
        eingabe.update({p['prompt_feld']: text, p['format_feld']: format_wert})
        return dict(modell_id=mid, modell=p['name'], anbieter_modell=p['arten'][art], revision=p['revision'],
                    stufe=sid, art=art, projekt=projekt, format=format_id, prompt=prompt, zusatz=zusatz,
                    anbieter_text=text, eingabe=eingabe, anzahl=anzahl, vorlagen=vorlagen,
                    vorlagen_feld=p.get('vorlagen_feld'), startbild_feld=p.get('startbild_feld'),
                    endbild_feld=p.get('endbild_feld'), buchung_ab=p['buchung_ab'],
                    frist_sekunden=p.get('frist_sekunden', self.cfg['frist_sekunden'][self._medium(art)]),
                    **{k: stufe[k] for k in ('preis_art', 'schaetzung_betrag', 'reservier_betrag', 'sperr_credits')})

    def _kauf_bereit(self, db):
        zustand = self._zustand(db)
        if zustand != 'bereit':
            raise CloudFehler(zustand)

    def angebot(self, eingabe):
        with self._db(True) as db:
            self._kauf_bereit(db)
            d = self._angebot_daten(db, eingabe)
            angebot = uuid.uuid4().hex
            ablauf = self.uhr() + self.cfg['angebot_minuten'] * 60
            ersetzt = eingabe.get('ersetzt_auftrag_id')
            db.execute('INSERT INTO angebote VALUES (?,?,?,?,0,?,?)',
                       (angebot, d['modell_id'], d['revision'], ablauf, ersetzt, _json(d)))
            rest = self._rest(db, self._monat(), ersetzt)
            auftragsgrenze = db.execute('SELECT grenze_auftrag FROM einstellungen').fetchone()[0]
            andere = db.execute(AUFTRAG + " WHERE a.unbestaetigt=1 OR a.zustand='unklar'").fetchall()
            vergleich = ('modell_id', 'art', 'eingabe')
            pruefsummen = [v['sha256'] for v in d['vorlagen']]
            wiederholung = any(
                all(alt.get(k) == d[k] for k in vergleich)
                and [v['sha256'] for v in alt.get('vorlagen', [])] == pruefsummen
                for alt in (json.loads(a['daten']) for a in andere)
            )
        if d['reservier_betrag'] * d['anzahl'] <= min(rest, auftragsgrenze):
            self._guthaben_aktualisieren()
        return dict(id=angebot, ablauf=ablauf, modell=d['modell'], art=d['art'], anzahl=d['anzahl'],
                    preis_art=d['preis_art'], schaetzung_betrag=_anzeige(d['schaetzung_betrag'] * d['anzahl']),
                    reservier_betrag=_anzeige(d['reservier_betrag'] * d['anzahl']),
                    usd_je_credit=self.cfg['usd_je_credit'], hinweis_annahme=d['buchung_ab'] == 'annahme',
                    unklarer_vorgaenger=wiederholung, freier_monatsrest=_anzeige(rest),
                    vorlagen=[dict(name=v['name'], ordner=os.path.dirname(v['rel']), groesse=v['groesse'])
                              for v in d['vorlagen']], **self._guthaben_anzeige())

    def bestellen(self, angebot_id):
        with self._db(True) as db:
            ids = [r[0] for r in db.execute('SELECT id FROM auftraege WHERE angebot=? ORDER BY position', (angebot_id,))]
            if ids:
                return {'auftraege': ids}
            o = db.execute('SELECT * FROM angebote WHERE id=?', (angebot_id,)).fetchone()
            if not o or o['entwertet'] or o['ablauf'] <= self.uhr():
                raise CloudFehler('ablauf')
            self._kauf_bereit(db)
            d = json.loads(o['daten'])
            p, stufe = self._profil(d)
            if not stufe or p['revision'] != o['revision']:
                raise CloudFehler('profil')
            if self._modellstatus(db, p['id'])['gesperrt']:
                raise CloudFehler('gesperrt')
            self._projekt(d['projekt'])
            if o['ersetzt_auftrag_id']:
                alt = self._auftrag(db, o['ersetzt_auftrag_id'])
                if alt['zustand'] != 'angehalten':
                    raise CloudFehler('zustand')
                self._stornieren(db, alt['id'])
            zeit = self.uhr()
            monat = self._monat(zeit)
            betrag = d['reservier_betrag'] * d['anzahl']
            if betrag > db.execute('SELECT grenze_auftrag FROM einstellungen').fetchone()[0]:
                raise CloudFehler('grenze_auftrag')
            if betrag > self._rest(db, monat):
                raise CloudFehler('grenze_monat')
            for position in range(1, d['anzahl'] + 1):
                aid = uuid.uuid4().hex
                db.execute("""INSERT INTO auftraege (id, angebot, position, modell_id, zustand, erstellt)
                    VALUES (?,?,?,?,'wartet',?)""", (aid, angebot_id, position, d['modell_id'], zeit))
                db.execute("INSERT INTO buchungen VALUES (?,?,'reserviert',?,'Profil',NULL)",
                           (aid, monat, d['reservier_betrag']))
                ids.append(aid)
        self._wecker.set()
        return {'auftraege': ids}

    def angebot_stand(self, angebot_id):
        with self._db() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM auftraege WHERE angebot=? ORDER BY position', (angebot_id,))]
            if ids:
                return {'bestellt': True, 'auftraege': ids, 'gueltig': False}
            o = db.execute('SELECT ablauf, entwertet, revision, daten FROM angebote WHERE id=?', (angebot_id,)).fetchone()
            gueltig = False
            if o and not o['entwertet'] and o['ablauf'] > self.uhr() and self._zustand(db) == 'bereit':
                p, stufe = self._profil(json.loads(o['daten']))
                gueltig = bool(stufe and p['revision'] == o['revision'] and not self._modellstatus(db, p['id'])['gesperrt'])
            return {'bestellt': False, 'auftraege': [], 'gueltig': gueltig}

    def _guthaben_aktualisieren(self, *, direkt=False):
        wert, zeit = self._guthaben
        if not direkt and zeit is not None and self.uhr() - zeit < 60:
            return
        try:
            self._guthaben = (self.netz.guthaben(), self.uhr())
        except NETZFEHLER as ex:
            if direkt:
                raise CloudFehler(ex.code if isinstance(ex, CloudFehler) else 'netz') from None

    def _guthaben_anzeige(self):
        wert, zeit = self._guthaben
        return dict(guthaben=wert, guthaben_zeit=zeit)

    def _auftragsanzeige(self, db, a):
        d = json.loads(a['daten'])
        p, stufe = self._profil(d)
        dateien = [self._rel(f[0]) for f in db.execute(
            "SELECT pfad FROM dateien WHERE auftrag_id=? AND zustand='veroeffentlicht'", (a['id'],))]
        ersatz = stufe is not None and stufe['reservier_betrag'] > d['reservier_betrag']
        gesperrt = bool(self._modellstatus(db, a['modell_id'])['gesperrt'])
        return dict(id=a['id'], zustand=a['zustand'], erstellt=a['erstellt'], art=d['art'],
                    modell_id=d['modell_id'], modell=d['modell'], projekt=d['projekt'], dateien=dateien,
                    buchung=a['buchung'], credits=_anzeige(a['betrag']), credits_quelle=a['quelle'],
                    meldung=KONFLIKTE.get(a['meldung']), ersatz_noetig=ersatz, modell_gesperrt=gesperrt,
                    fortsetzbar=bool(p and stufe and not ersatz and not gesperrt),
                    manuell_verbucht=a['quelle'] == 'unklar' and a['buchung'] == 'berechnet')

    def stand(self, aid=None):
        try:
            with self._db() as db:
                if aid is not None:
                    return self._auftragsanzeige(db, self._auftrag(db, aid))
                e = dict(db.execute('SELECT aktiv, grenze_auftrag, grenze_monat FROM einstellungen').fetchone())
                monat = self._monat()
                betraege = dict(db.execute('SELECT zustand, SUM(betrag) FROM buchungen WHERE monat=? GROUP BY zustand',
                                           (monat,)).fetchall())
                # Erledigte Aufträge bleiben einzeln abrufbar. Die Leiste zeigt alle offenen und die jüngsten erledigten.
                auftraege = db.execute(AUFTRAG + """ WHERE a.zustand NOT IN ('fertig','fehler','storniert')
                    OR a.id IN (SELECT id FROM auftraege WHERE zustand IN ('fertig','fehler','storniert')
                    ORDER BY erstellt DESC LIMIT 20) ORDER BY a.erstellt DESC""").fetchall()
                key = self.netz.schluessel()
                return dict(zustand=self._zustand(db, key or ''), aktiv=bool(e['aktiv']), schluessel=bool(key),
                            schluessel_datei=self.cfg['schluessel_datei'], monat=monat, eingerichtet=True,
                            grenze_auftrag=_anzeige(e['grenze_auftrag']), grenze_monat=_anzeige(e['grenze_monat']),
                            reserviert=_anzeige(betraege.get('reserviert', 0)),
                            verbrauch=_anzeige(betraege.get('berechnet', 0)), modelle=self._modelle_anzeige(db, True),
                            auftraege=[self._auftragsanzeige(db, a) for a in auftraege], **self._guthaben_anzeige())
        except CloudFehler as ex:
            if aid is not None:
                raise
            return dict(zustand=ex.code, eingerichtet=False, meldung=str(ex), auftraege=[],
                        schluessel_datei=self.cfg['schluessel_datei'], modelle=self._modelle_anzeige(details=True))

    def _einstellungen_aendern(self, d):
        with self._db(True) as db:
            e = dict(db.execute('SELECT aktiv, grenze_auftrag, grenze_monat FROM einstellungen').fetchone())
            if 'aktiv' in d:
                if not isinstance(d['aktiv'], bool):
                    raise ValueError
                e['aktiv'] = int(d['aktiv'])
            for name in ('grenze_auftrag', 'grenze_monat'):
                if name in d:
                    e[name] = _credits(d[name])
            db.execute('UPDATE einstellungen SET aktiv=:aktiv, grenze_auftrag=:grenze_auftrag, grenze_monat=:grenze_monat', e)
        self._wecker.set()

    def _modell_aendern(self, d):
        mid = _id(d.get('modell_id'))
        if mid not in self.modelle:
            raise CloudFehler('modell')
        with self._db(True) as db:
            s = self._modellstatus(db, mid)
            if 'sichtbar' in d:
                if not isinstance(d['sichtbar'], bool):
                    raise ValueError
                s['sichtbar'] = int(d['sichtbar'])
            if 'standard' in d:
                standard = _id(d['standard'])
                if standard not in self.modelle[mid]['stufen']:
                    raise CloudFehler('modell')
                s['standard'] = standard
            if d.get('aktion') == 'entsperren':
                s['gesperrt'] = 0
            db.execute('INSERT OR REPLACE INTO modelle_status VALUES (?,?,?,?)',
                       (mid, s['sichtbar'], s['gesperrt'], s['standard']))

    def _sperre_modell(self, db, mid):
        db.execute("""INSERT INTO modelle_status (id, gesperrt) VALUES (?,1)
            ON CONFLICT(id) DO UPDATE SET gesperrt=1""", (mid,))
        db.execute("""UPDATE angebote SET entwertet=1 WHERE modell_id=?
            AND NOT EXISTS (SELECT 1 FROM auftraege WHERE angebot=angebote.id)""", (mid,))
        db.execute("""UPDATE auftraege SET zustand='angehalten', meldung='gesperrt'
            WHERE modell_id=? AND zustand IN ('wartet','hochladen')""", (mid,))

    @staticmethod
    def _medium(art):
        return 'video' if art.startswith('video_') else 'bild'

    def _stornieren(self, db, aid, meldung=None):
        db.execute("UPDATE auftraege SET zustand='storniert', meldung=? WHERE id=?", (meldung, aid))
        self._buchung_freigeben(db, aid)

    @staticmethod
    def _buchung_freigeben(db, aid):
        db.execute("UPDATE buchungen SET zustand='frei', betrag=0, quelle='frei' WHERE auftrag_id=?", (aid,))

    def _versand_pruefen(self, db, a, d, monat):
        if self._modellstatus(db, a['modell_id'])['gesperrt']:
            return 'gesperrt'
        _, stufe = self._profil(d)
        if not stufe:
            return 'profil'
        if stufe['reservier_betrag'] > d['reservier_betrag']:
            return 'preis'
        if d['reservier_betrag'] > db.execute('SELECT grenze_auftrag FROM einstellungen').fetchone()[0]:
            return 'grenze_auftrag'
        if d['reservier_betrag'] > self._rest(db, monat, a['id']):
            return 'grenze_monat'
        return None

    def _auftrag_aktion(self, aktion, aid, d):
        with self._db(True) as db:
            a = self._auftrag(db, aid)
            angebot = json.loads(a['daten'])
            zustand = a['zustand']
            if aktion == 'stornieren' and zustand in ('wartet', 'hochladen', 'angehalten'):
                self._stornieren(db, aid)
            elif aktion in ('stornieren', 'warten_beenden') and zustand in ('senden', 'laeuft'):
                if zustand == 'senden':
                    db.execute('UPDATE auftraege SET pause=1 WHERE id=?', (aid,))
                else:
                    db.execute("UPDATE auftraege SET zustand='offen', meldung=NULL WHERE id=?", (aid,))
            elif aktion == 'fortsetzen' and zustand == 'angehalten':
                self._kauf_bereit(db)
                if grund := self._versand_pruefen(db, a, angebot, self._monat()):
                    raise CloudFehler(grund)
                db.execute("UPDATE auftraege SET zustand='wartet', naechste=0, meldung=NULL WHERE id=?", (aid,))
            elif aktion == 'stand_abfragen' and zustand == 'offen' and a['task_id']:
                self._abfrage_starten(db, aid, angebot)
            elif aktion == 'datei_laden' and zustand == 'abholen':
                db.execute("UPDATE auftraege SET zustand='laden', naechste=0, meldung=NULL WHERE id=?", (aid,))
            elif aktion == 'verbuchen' and zustand == 'unklar':
                self._buchung(db, a, angebot, None, 'unklar')
            else:
                raise CloudFehler('zustand')
        self._wecker.set()
        return self.stand(aid)

    def _zuordnen(self, aid, task):
        with self._db() as db:
            a = self._auftrag(db, aid)
            if a['zustand'] != 'unklar':
                raise CloudFehler('zustand')
            key = self.netz.schluessel()
            if not key:
                raise CloudFehler('schluessel_fehlt')
            if key in task or db.execute('SELECT 1 FROM auftraege WHERE task_id=?', (task,)).fetchone():
                raise CloudFehler('aufgabe')
            angebot = json.loads(a['daten'])
        del key
        try:
            status, credits, modell, _ = self.netz.stand(task)
        except CloudFehler:
            raise
        except NETZFEHLER:
            raise CloudFehler('netz') from None
        if modell != angebot['anbieter_modell'] or status not in ('waiting', 'queuing', 'generating', 'success', 'fail'):
            raise CloudFehler('aufgabe')
        with self._db(True) as db:
            a = self._auftrag(db, aid)
            if a['zustand'] != 'unklar':
                raise CloudFehler('zustand')
            if db.execute('SELECT 1 FROM auftraege WHERE task_id=?', (task,)).fetchone():
                raise CloudFehler('aufgabe')
            db.execute('UPDATE auftraege SET task_id=?, unbestaetigt=1 WHERE id=?', (task, aid))
            self._buchung(db, a, angebot, credits, 'unklar')
            self._abfrage_starten(db, aid, angebot)
        self._wecker.set()
        return self.stand(aid)

    def _abfrage_starten(self, db, aid, d):
        db.execute("""UPDATE auftraege SET zustand='laeuft', naechste=0, frist=?, meldung=NULL WHERE id=?""",
                   (self.uhr() + d['frist_sekunden'], aid))

    def api(self, d=None, aid=None):
        try:
            if d is None:
                antwort = self.stand(_id(aid) if aid is not None else None)
            else:
                aktion = d.get('aktion')
                if aktion == 'angebot':
                    antwort = self.angebot(d)
                elif aktion == 'bestellen':
                    antwort = self.bestellen(_id(d.get('angebot_id')))
                elif aktion == 'angebot_stand':
                    antwort = self.angebot_stand(_id(d.get('angebot_id')))
                elif aktion == 'vorlagen_pruefen':
                    antwort = self.vorlagen_pruefen(d.get('pfade'))
                elif aktion == 'zuordnen':
                    antwort = self._zuordnen(_id(d.get('id')), _id(d.get('task_id')))
                elif aktion == 'einrichten':
                    self.einrichten()
                    antwort = {'ok': True}
                elif aktion == 'einstellungen':
                    self._einstellungen_aendern(d)
                    antwort = {'ok': True}
                elif aktion in ('modell', 'entsperren'):
                    self._modell_aendern(d)
                    antwort = {'ok': True}
                elif aktion == 'guthaben':
                    with self._db():
                        pass
                    self._guthaben_aktualisieren(direkt=True)
                    antwort = self._guthaben_anzeige()
                elif aktion == 'ersatz_angebot':
                    antwort = self.angebot({'ersetzt_auftrag_id': _id(d.get('id'))})
                else:
                    antwort = self._auftrag_aktion(aktion, _id(d.get('id')), d)
            return 200, antwort
        except CloudFehler as ex:
            return (503 if ex.code == 'ausgelastet' else 409), {'code': ex.code, 'fehler': str(ex)}
        except (ValueError, TypeError):
            return 400, {'code': 'eingabe', 'fehler': KONFLIKTE['eingabe']}
        except Exception as ex:
            self.log(f'Studio Cloud: interner_fehler ({type(ex).__name__})')
            return 500, {'fehler': 'Die Cloud-Anfrage konnte nicht verarbeitet werden.'}

    def _versandbeginn(self, aid, erwartet):
        with self._db(True) as db:
            a = self._auftrag(db, aid)
            if a['zustand'] != erwartet:
                return False
            if not db.execute('SELECT aktiv FROM einstellungen').fetchone()[0]:
                db.execute("UPDATE auftraege SET zustand='wartet' WHERE id=?", (aid,))
                return False
            if self._ausgelastet(db, ohne=aid):
                db.execute("UPDATE auftraege SET zustand='wartet', naechste=? WHERE id=?", (self.uhr() + 1, aid))
                return False
            d = json.loads(a['daten'])
            zeit = self.uhr()
            monat = self._monat(zeit)
            if grund := self._versand_pruefen(db, a, d, monat):
                db.execute("UPDATE auftraege SET zustand='angehalten', meldung=? WHERE id=?", (grund, aid))
                return False
            try:
                self._projekt(d['projekt'])
            except CloudFehler:
                db.execute("UPDATE auftraege SET zustand='angehalten', meldung='pfad' WHERE id=?", (aid,))
                return False
            db.execute('UPDATE buchungen SET monat=? WHERE auftrag_id=?', (monat, aid))
            db.execute("UPDATE auftraege SET zustand='senden', senden_zeit=?, meldung=NULL WHERE id=?", (zeit, aid))
            return True

    def _buchung(self, db, a, d, neu, phase):
        alt = a['belegte_credits']
        if neu is not None and neu > d['sperr_credits']:
            self._sperre_modell(db, a['modell_id'])
        unbestaetigt = a['unbestaetigt'] or phase == 'unklar'
        belegt = alt
        if neu is not None:
            belegt = max(alt or 0, neu) if unbestaetigt else neu
        if unbestaetigt:
            zustand, quelle = 'berechnet', 'unklar'
            betrag = max(a['betrag'], d['reservier_betrag'], belegt or 0, neu or 0)
        elif phase == 'fail' and neu == 0:
            zustand, quelle, betrag = 'frei', 'frei', 0
        elif phase in ('success', 'fail') or d['buchung_ab'] == 'annahme':
            zustand = 'berechnet'
            betrag, quelle = ((belegt, 'kie.ai') if belegt is not None
                              else (d['reservier_betrag'], 'geschaetzt'))
        else:
            zustand, quelle, betrag = 'reserviert', 'Profil', d['reservier_betrag']
        db.execute('UPDATE buchungen SET zustand=?, betrag=?, quelle=?, belegte_credits=? WHERE auftrag_id=?',
                   (zustand, betrag, quelle, belegt, a['id']))

    def _sendeantwort(self, aid, task=None, credits=None):
        with self._db(True) as db:
            a = self._auftrag(db, aid)
            if a['zustand'] != 'senden':
                return
            if task == 429:
                if a['pause']:
                    self._stornieren(db, aid)
                else:
                    db.execute("""UPDATE auftraege SET zustand='wartet', senden_zeit=NULL, naechste=?, meldung=NULL
                        WHERE id=?""", (self.uhr() + 30, aid))
            elif type(task) is int:
                meldung = {401: 'schluessel_abgelehnt', 402: 'guthaben', 422: 'parameter'}[task]
                db.execute("UPDATE auftraege SET zustand='fehler', meldung=? WHERE id=?", (meldung, aid))
                db.execute("UPDATE buchungen SET zustand='frei', betrag=0, quelle='frei' WHERE auftrag_id=?", (aid,))
            elif task and not db.execute('SELECT 1 FROM auftraege WHERE task_id=?', (task,)).fetchone():
                d = json.loads(a['daten'])
                self._buchung(db, a, d, credits if credits else None, 'annahme')
                db.execute("""UPDATE auftraege SET zustand=?, task_id=?, frist=?, naechste=?
                    WHERE id=?""", ('offen' if a['pause'] else 'laeuft', task,
                                    self.uhr() + d['frist_sekunden'],
                                    self.uhr() + self.cfg['abfrage_sekunden'][self._medium(d['art'])], aid))
            else:
                db.execute("UPDATE auftraege SET zustand='unklar', meldung='unklar' WHERE id=?", (aid,))

    def _versand_ohne_bestellung(self, aid, erwartet, zustand, meldung):
        with self._db(True) as db:
            naechste = self.uhr() + 30 if zustand == 'wartet' else 0
            geaendert = db.execute("""UPDATE auftraege SET zustand=?, meldung=?, naechste=?
                WHERE id=? AND zustand=?""", (zustand, meldung, naechste, aid, erwartet)).rowcount
            if geaendert and zustand != 'wartet':
                self._buchung_freigeben(db, aid)

    def _upload_noch_bereit(self, aid, erwartet):
        with self._db() as db:
            return self._auftrag(db, aid)['zustand'] == erwartet and self._zustand(db) == 'bereit'

    def _senden(self, a, d):
        aid = a['id']
        erwartet = 'wartet'
        if d['vorlagen']:
            with self._db(True) as db:
                if not db.execute("""UPDATE auftraege SET zustand='hochladen'
                    WHERE id=? AND zustand='wartet'""", (aid,)).rowcount:
                    return
            erwartet = 'hochladen'
            try:
                vorlagen = self._upload_bytes(d['vorlagen'])
            except CloudFehler:
                self._nach_db_sperre(self._versand_ohne_bestellung, aid, erwartet, 'storniert', 'vorlage')
                return
        else:
            vorlagen = []
        eingabe = dict(d['eingabe'])
        uploads = []
        meldung = 'netz'
        for position, png in enumerate(vorlagen, 1):
            if not self._nach_db_sperre(self._upload_noch_bereit, aid, erwartet):
                break
            try:
                uploads.append(self.netz.hochladen(png, position))
            except NETZFEHLER as ex:
                if isinstance(ex, CloudFehler) and ex.code in UPLOAD_ABLEHNUNGEN.values():
                    self._nach_db_sperre(self._versand_ohne_bestellung, aid, erwartet, 'fehler', ex.code)
                    return
                if isinstance(ex, CloudFehler) and ex.code == 'schluessel_fehlt':
                    meldung = ex.code
                break
        key = self.netz.schluessel()
        if not key or len(uploads) != len(vorlagen):
            self._nach_db_sperre(self._versand_ohne_bestellung, aid, erwartet, 'wartet',
                                 meldung if key else 'schluessel_fehlt')
            return
        if uploads:
            if d['vorlagen_feld']:
                eingabe[d['vorlagen_feld']] = uploads
            else:
                eingabe[d['startbild_feld']] = uploads[0]
                if len(uploads) > 1:
                    eingabe[d['endbild_feld']] = uploads[1]
        if not self._nach_db_sperre(self._versandbeginn, aid, erwartet):
            return
        try:
            task, credits = self.netz.bestellen(d['anbieter_modell'], eingabe, key)
        except NETZFEHLER:
            task, credits = None, None
        # Bei einer vorübergehenden Dateisperre nur die erhaltene Antwort erneut speichern.
        self._nach_db_sperre(self._sendeantwort, aid, task, credits)

    def _nach_db_sperre(self, schreiben, *args):
        while True:
            try:
                return schreiben(*args)
            except CloudFehler as ex:
                if ex.code != 'ausgelastet':
                    raise
            except sqlite3.OperationalError as ex:
                if not self._db_belegt(ex):
                    raise
            time.sleep(1)

    def _abfragen(self, a, d):
        if self.uhr() >= a['frist']:
            self._nach_db_sperre(self._abfragefrist_beenden, a)
            return
        try:
            status, credits, modell, url = self.netz.stand(a['task_id'])
        except NETZFEHLER:
            status, credits, modell, url = None, None, None, None
        if modell != d['anbieter_modell'] and (modell is not None or a['unbestaetigt']):
            status, credits, url = None, None, None
        naechster = self._nach_db_sperre(self._abfrage_speichern, a['id'], d, status, credits)
        if naechster == 'laden':
            self._laden(a, d, url)

    def _abfragefrist_beenden(self, a):
        with self._db(True) as db:
            db.execute("""UPDATE auftraege SET zustand='offen', meldung='frist'
                WHERE id=? AND zustand='laeuft' AND frist=?""", (a['id'], a['frist']))

    def _abfrage_speichern(self, aid, d, status, credits):
        with self._db(True) as db:
            aktuell = self._auftrag(db, aid)
            if aktuell['zustand'] not in ('laeuft', 'offen'):
                return
            if credits or status in ('success', 'fail'):
                self._buchung(db, aktuell, d, credits, status)
            if status in ('success', 'fail'):
                naechster = 'fehler' if status == 'fail' else 'laden' if aktuell['zustand'] == 'laeuft' else 'abholen'
                db.execute('UPDATE auftraege SET zustand=?, naechste=0, meldung=? WHERE id=?',
                           (naechster, 'anbieter_fehler' if status == 'fail' else None, aid))
                return naechster
            db.execute('UPDATE auftraege SET naechste=? WHERE id=?',
                       (self.uhr() + self.cfg['abfrage_sekunden'][self._medium(d['art'])], aid))

    def _ausgelastet(self, db, ohne=''):
        belegt = db.execute("""SELECT COUNT(*) FROM auftraege WHERE id!=?
            AND zustand IN ('hochladen','senden','laeuft','laden')""", (ohne,)).fetchone()[0]
        return belegt >= self.gleichzeitig

    def _arbeiter_fehler_zustand(self, aid):
        with self._db(True) as db:
            db.execute("UPDATE auftraege SET zustand='unklar', meldung='unklar' WHERE id=? AND zustand='senden'", (aid,))
            db.execute("UPDATE auftraege SET zustand='wartet', meldung='netz' WHERE id=? AND zustand='hochladen'", (aid,))
            db.execute("UPDATE auftraege SET zustand='abholen', meldung='abholen' WHERE id=? AND zustand='laden'", (aid,))
            db.execute("""UPDATE auftraege SET naechste=? WHERE id=? AND zustand IN ('laeuft','wartet')""",
                       (self.uhr() + 30, aid))

    def _schritt(self):
        with self._mutex:
            if self._wiederanlauf_offen:
                self._wiederanlauf()
                self._wiederanlauf_offen = False
            with self._db() as db:
                zeilen = db.execute(AUFTRAG + """ WHERE a.naechste<=? AND
                    (a.zustand IN ('laeuft','laden') OR
                     (a.zustand='wartet' AND ? AND (SELECT aktiv FROM einstellungen)=1))
                    ORDER BY a.zustand='wartet', a.naechste, a.erstellt LIMIT 3""",
                                    (self.uhr(), not self._ausgelastet(db))).fetchall()
                a = next((zeile for zeile in zeilen if zeile['id'] not in self._aktiv), None)
            if a is None:
                return False
            self._aktiv.add(a['id'])
        try:
            d = json.loads(a['daten'])
            if a['zustand'] == 'wartet':
                self._senden(a, d)
            elif a['zustand'] == 'laeuft':
                self._abfragen(a, d)
            else:
                self._laden(a, d)
        except CloudFehler:
            raise
        except Exception as ex:
            self.log(f'Studio Cloud: arbeiter_fehler ({type(ex).__name__})')
            self._nach_db_sperre(self._arbeiter_fehler_zustand, a['id'])
        finally:
            with self._mutex:
                self._aktiv.discard(a['id'])
        return True

    def _schleife(self):
        while True:
            try:
                if self._schritt():
                    continue
            except CloudFehler as ex:
                if ex.code == 'datenbank_fehler':
                    return
                if ex.code != 'nicht_eingerichtet':
                    self.log(f'Studio Cloud: {ex.code}')
            except Exception as ex:
                self.log(f'Studio Cloud: arbeiter_fehler ({type(ex).__name__})')
            self._wecker.wait(1)
            self._wecker.clear()

    def _rel(self, pfad):
        pfad = os.path.abspath(pfad)
        for basis in (self.wurzel, self.reale_wurzel):
            try:
                if os.path.commonpath((os.path.normcase(basis), os.path.normcase(pfad))) == os.path.normcase(basis):
                    rel = os.path.relpath(pfad, basis).replace(os.sep, '/')
                    return '' if rel == '.' else rel
            except ValueError:
                continue
        raise CloudFehler('pfad')

    def _datei_pfad(self, pfad):
        return _studiomedienpfad(self.reale_wurzel, pfad)

    def _datei_handle(self, pfad, *, aendern=False, shell=False):
        return _studiomedienhandle(self.reale_wurzel, pfad, aendern=aendern, shell=shell)

    @contextmanager
    def _ordner_handle(self, pfad, *, dacl=False, einlegen=True):
        ziel = self._sicher(pfad)
        with _CloudOrdner(ziel, dacl, einlegen) as ordner:
            real = ordner.finaler_pfad()
            if not os.path.isabs(real) or os.path.normcase(real) != os.path.normcase(ziel):
                raise CloudFehler('pfad')
            self._sicher(real)
            yield ordner

    @staticmethod
    def _medium_passt(datei, f):
        if datei is None:
            return False
        datei.anfang()
        sha = hashlib.sha256()
        while block := datei.lesen(MB):
            sha.update(block)
        return sha.hexdigest() == f['sha256']

    def _medium_eigen(self, pfad, f):
        with self._datei_handle(pfad) as datei:
            return self._medium_passt(datei, f)

    @staticmethod
    def _json_passt(datei, f):
        if datei is None:
            return False
        try:
            datei.anfang()
            inhalt = datei.lesen(128 * 1024 + 1)
            if len(inhalt) > 128 * 1024:
                return False
            info = json.loads(inhalt.decode('utf-8'))
        except (ValueError, RecursionError):
            return False
        c = info.get('cloud') if isinstance(info, dict) else None
        return (isinstance(c, dict) and info.get('anbieter') == 'kie.ai' and info.get('auftrag') == f['auftrag_id']
                and c.get('position') == f['position'])

    def _json_eigen(self, pfad, f):
        try:
            with self._datei_handle(pfad) as datei:
                return self._json_passt(datei, f)
        except (OSError, ValueError, RecursionError):
            return False

    def _eigene_datei_verschieben(self, quelle, ziel, f, passt, *, ordner=None):
        with self._datei_handle(quelle, aendern=True) as datei:
            if not passt(datei, f):
                return False
            ziel = self._datei_pfad(ziel)
            zielordner = os.path.dirname(ziel)
            with (self._ordner_handle(zielordner) if ordner is None else nullcontext(ordner)) as offen:
                if os.path.normcase(offen.finaler_pfad()) != os.path.normcase(zielordner):
                    raise CloudFehler('pfad')
                datei.verschieben(ziel, offen)
            return True

    def _frei(self, db, ordner, name):
        stamm, endung = os.path.splitext(name)
        for nr in range(1000):
            pfad = os.path.join(ordner, name if not nr else f'{stamm}_{nr}{endung}')
            kanonisch = self._datei_pfad(pfad)
            if (not os.path.lexists(kanonisch) and not os.path.lexists(self._datei_pfad(pfad + '.json'))
                    and self._datei_suchen(db, kanonisch) is None):
                return pfad
        raise CloudFehler('datei')

    def _dateieintrag(self, db, aid, position=1):
        return db.execute('SELECT * FROM dateien WHERE auftrag_id=? AND position=?', (aid, position)).fetchone()

    def _datei_update(self, f, abschnitt, *werte):
        with self._db(True) as db:
            db.execute(f'UPDATE dateien SET {abschnitt} WHERE auftrag_id=? AND position=?',
                       (*werte, f['auftrag_id'], f['position']))
            return self._dateieintrag(db, f['auftrag_id'], f['position'])

    def _meta(self, a, f, pfad, video_info=None):
        d = json.loads(a['daten'])
        credits = _anzeige(a['betrag'])
        uploads = [dict(pfad=v['rel'].replace('\\', '/'), name=v['name'], sha256=v['sha256']) for v in d['vorlagen']]
        vorlagen = [dict(art='bibliothek', pfad=upload['pfad'],
                         rolle=v.get('rolle') or (('start' if n == 0 else 'ende') if d['art'] == 'video_bild' else 'vorlage'))
                    for n, (upload, v) in enumerate(zip(uploads, d['vorlagen']))]
        if self._medium(d['art']) == 'video' and video_info is None:
            try:
                with self._datei_handle(pfad) as datei:
                    if datei is not None:
                        video_info = video_datei_info(datei)
                if video_info is not None:
                    with self._datei_handle(pfad + '.json') as meta_datei:
                        if self._json_passt(meta_datei, f):
                            meta_datei.anfang()
                            gespeichert = json.loads(meta_datei.lesen(128 * 1024).decode('utf-8'))
                            if gespeichert.get('hat_ton') is False:
                                video_info['hat_ton'] = False
            except (OSError, CloudFehler, ValueError, RecursionError, struct.error):
                pass
        return dict(format='werkstatt-studio/1', herkunft='studio', anbieter='kie.ai', art=d['art'],
                    prompt=d['prompt'], zusatz=d['zusatz'], modell=d['modell'], auftrag=a['id'],
                    datei=os.path.basename(pfad), erstellt=datetime.fromtimestamp(a['erstellt']).isoformat(timespec='seconds'),
                    projekt=os.path.dirname(self._rel(pfad)), bildformat=d['format'], kosten_usd=credits * self.cfg['usd_je_credit'],
                    vorlagen=vorlagen, **(video_info or {}),
                    cloud=dict(modell_id=d['modell_id'], modell=d['modell'], revision=d['revision'], stufe=d['stufe'],
                               task_id=a['task_id'], credits=credits, credits_quelle=a['quelle'], position=f['position'],
                               hochgeladen=uploads))

    def _meta_datei(self, f, pfad, *, ordner=None, video_info=None):
        with self._db() as db:
            a = self._auftrag(db, f['auftrag_id'])
        inhalt = _json(self._meta(a, f, pfad, video_info)).encode()
        schreiben = lambda datei: datei.write(inhalt)
        if ordner is None:
            self._neu_schreiben(pfad + '.json', schreiben)
        else:
            self._neu_schreiben(pfad + '.json', schreiben, ordner=ordner)

    def _neu_schreiben(self, pfad, schreiben, *, ordner=None):
        ziel = self._datei_pfad(pfad)
        zielordner = os.path.dirname(ziel)
        with (self._ordner_handle(zielordner) if ordner is None else nullcontext(ordner)) as offen:
            if os.path.normcase(offen.finaler_pfad()) != os.path.normcase(zielordner):
                raise CloudFehler('pfad')
            for _ in range(32):
                tmp = os.path.join(zielordner, f'.studio-cloud-{uuid.uuid4().hex}.tmp')
                try:
                    neu = _CloudDatei(tmp, neu=True)
                    break
                except FileExistsError:
                    continue
            else:
                raise CloudFehler('datei')
            verschoben = False
            with neu:
                try:
                    real = neu.finaler_pfad()
                    if os.path.normcase(os.path.dirname(real)) != os.path.normcase(zielordner):
                        raise CloudFehler('pfad')
                    self._sicher(real, unterordner=True)
                    schreiben(neu)
                    neu.leeren()
                    neu.verschieben(ziel, offen)
                    verschoben = True
                finally:
                    if not verschoben:
                        try:
                            neu.entfernen()
                        except OSError:
                            pass

    def _planen(self, a, d, endung, sha, position=1):
        with self._db(True) as db:
            f = self._dateieintrag(db, a['id'], position)
            if f:
                if f['zustand'] == 'geplant' and f['sha256'] != sha:
                    raise CloudFehler('datei')
                return f
            ordner = self._projekt(d['projekt'])
            name = f"{ARTEN[d['art']]}-c_{a['id']}_{position}{endung}"
            pfad = self._frei(db, ordner, name)
            db.execute("""INSERT INTO dateien (auftrag_id, position, pfad, sha256, zustand)
                VALUES (?,?,?,?,'geplant')""", (a['id'], position, pfad, sha))
            return self._dateieintrag(db, a['id'], position)

    def _veroeffentlichen(self, f, daten=None, *, video_info=None):
        while f['zustand'] == 'geplant':
            if alt_json := f['quelle_json']:
                with self._datei_handle(alt_json, aendern=True) as datei:
                    if self._json_passt(datei, f):
                        datei.entfernen()
                f = self._datei_update(f, 'quelle_json=NULL')
            pfad = f['pfad']
            medium = self._medium_eigen(pfad, f)
            meta = self._json_eigen(pfad + '.json', f)
            if (not medium and os.path.lexists(self._datei_pfad(pfad))
                    or not meta and os.path.lexists(self._datei_pfad(pfad + '.json'))):
                if medium:
                    # Nach Veröffentlichung des Mediums darf eine fremde JSON das Paar nicht trennen.
                    with self._db(True) as db:
                        ziel = self._frei(db, os.path.dirname(pfad), os.path.basename(pfad))
                        db.execute("""UPDATE dateien SET zustand='verschieben_geplant', ziel=?, quelle_json=?,
                            medium_erledigt=0, json_erledigt=0 WHERE auftrag_id=? AND position=?""",
                                   (ziel, pfad + '.json', f['auftrag_id'], f['position']))
                        f = self._dateieintrag(db, f['auftrag_id'], f['position'])
                    self._verschieben_abschliessen(f)
                    return True
                with self._db(True) as db:
                    neu = self._frei(db, os.path.dirname(pfad), os.path.basename(pfad))
                    # Falls unsere JSON vor einer späteren Medien-Kollision entstand, bleibt die Fremddatei unberührt.
                    db.execute('UPDATE dateien SET pfad=?, quelle_json=? WHERE auftrag_id=? AND position=?',
                               (neu, pfad + '.json' if meta else None, f['auftrag_id'], f['position']))
                    f = self._dateieintrag(db, f['auftrag_id'], f['position'])
                continue
            try:
                if not meta:
                    if video_info is not None:
                        self._meta_datei(f, pfad, video_info=video_info)
                    elif medium or daten is not None or not pfad.lower().endswith(('.mp4', '.mov')):
                        self._meta_datei(f, pfad)
                    else:
                        return False
                with self._datei_handle(pfad + '.json') as metadata:
                    if not self._json_passt(metadata, f):
                        continue
                    if not medium:
                        if daten is None:
                            return False
                        daten.seek(0)
                        self._neu_schreiben(pfad, lambda ziel: shutil.copyfileobj(daten, ziel, MB))
                    if self._dateipaar_veroeffentlichen(f, pfad, metadata,
                                                       "zustand='veroeffentlicht', medium_erledigt=1, json_erledigt=1"):
                        return True
            except FileExistsError:
                continue
        return True

    def _dateipaar_veroeffentlichen(self, f, pfad, metadata, aenderung):
        with self._datei_handle(pfad) as medium:
            if not self._medium_passt(medium, f) or not self._json_passt(metadata, f):
                return False
            # Beide Handles verweigern fremde Änderungen bis zum SQLite-Commit.
            self._nach_db_sperre(self._datei_update, f, aenderung)
            return True

    def _fertig(self, aid):
        with self._db(True) as db:
            if (db.execute("SELECT 1 FROM dateien WHERE auftrag_id=? AND zustand='veroeffentlicht'", (aid,)).fetchone()
                    and not db.execute("SELECT 1 FROM dateien WHERE auftrag_id=? AND zustand='geplant'", (aid,)).fetchone()):
                db.execute("UPDATE auftraege SET zustand='fertig', meldung=NULL WHERE id=? AND zustand IN ('laden','abholen')",
                           (aid,))
                return True
        return False

    @contextmanager
    def _ergebnisdatei(self, video):
        if not video:
            with tempfile.TemporaryFile(dir=self.daten) as datei:
                yield datei
            return
        # FFmpeg öffnet den Clip lesend, während dieses Handle für die Veröffentlichung offen bleibt.
        datei = tempfile.NamedTemporaryFile(dir=self.daten, prefix='.studio-cloud-download-', suffix='.mp4', delete=False)
        try:
            with datei:
                yield datei
        finally:
            os.unlink(datei.name)

    def _video_download_pruefen(self, datei, endung, d):
        try:
            if endung not in ('.mp4', '.mov'):
                raise ValueError('falsches Videoformat')
            datei.flush()
            info, details = _video_datei_analyse(datei, max_bytes=self.cfg['ergebnis_max_mb']['video'] * MB)
            if details['anamorph']:
                raise ValueError('Anamorphes Video wird für Cloud-Downloads nicht akzeptiert')
            eingabe = d.get('eingabe') or {}
            dauer = info['dauer_s']
            if not 0 < dauer <= 120:
                raise ValueError('ungültige Videolaufzeit')
            if eingabe.get('duration') is not None:
                soll = float(eingabe['duration'])
                if not math.isfinite(soll) or abs(dauer - soll) > max(0.4, soll * 0.1):
                    raise ValueError('Videolaufzeit weicht von bestellter Dauer ab')
            soll_r = _video_seitenverhaeltnis_pruefen(info['breite'], info['hoehe'], eingabe.get('aspect_ratio'),
                                                     d.get('vorlagen'))
            max_pixels = _video_aufloesung_pruefen(info['breite'], info['hoehe'], eingabe.get('resolution'), soll_r)
            if details['codierte_breite'] * details['codierte_hoehe'] > max_pixels:
                raise ValueError('Codierte Videomaße überschreiten die Stufengrenze')
            if eingabe.get('generate_audio') is True and info['hat_ton'] is not True:
                raise ValueError('bestellte Tonspur fehlt')
            _video_dekodieren(datei.name, info, max_pixels=max_pixels,
                              vide_index=details['vide_index'], soun_index=details['soun_index'],
                              codierte_masse=(details['codierte_breite'], details['codierte_hoehe']))
            if eingabe.get('generate_audio') is True and info['hat_ton'] is not True:
                raise ValueError('bestellte Tonspur liefert keinen wiedergegebenen Ton')
            return info
        except (OSError, ValueError, TypeError, struct.error) as ex:
            raise CloudFehler('datei') from ex

    def _laden(self, a, d, url=None):
        aid = a['id']
        try:
            with self._dateien_mutex:
                with self._db() as db:
                    f = self._dateieintrag(db, aid)
                if f:
                    if f['zustand'] == 'verschieben_geplant':
                        self._verschieben_abschliessen(f)
                        return
                    if f['zustand'] == 'entfernen_geplant':
                        self._entfernen_abschliessen(f)
                    if f['zustand'] in ('entfernt', 'entfernen_geplant'):
                        with self._db(True) as db:
                            db.execute("UPDATE auftraege SET zustand='fertig' WHERE id=? AND zustand='laden'", (aid,))
                        return
                    if self._veroeffentlichen(f) and self._fertig(aid):
                        return
                self._projekt(d['projekt'])
            if not url:
                status, credits, modell, url = self.netz.stand(a['task_id'])
                if modell != d['anbieter_modell'] and (modell is not None or a['unbestaetigt']):
                    raise CloudFehler('abholen')
                if status in ('success', 'fail'):
                    self._nach_db_sperre(self._nachlade_stand_speichern, aid, d, status, credits)
                    if status == 'fail':
                        return
                if status != 'success':
                    raise CloudFehler('abholen')
            if not url:
                raise CloudFehler('abholen')
            # Erst nach der Prüfung kann der Download in die Bibliothek gelangen.
            video = self._medium(d['art']) == 'video'
            with self._ergebnisdatei(video) as datei:
                endung, sha = self.netz.laden(url, datei, video)
                video_info = self._video_download_pruefen(datei, endung, d) if video else None
                with self._dateien_mutex:
                    f = self._planen(a, d, endung, sha)
                    if video_info is None:
                        self._veroeffentlichen(f, datei)
                    else:
                        self._veroeffentlichen(f, datei, video_info=video_info)
                    self._fertig(aid)
        except NETZFEHLER as ex:
            if isinstance(ex, CloudFehler) and ex.code in ('datenbank_fehler', 'ausgelastet'):
                raise
            with self._db(True) as db:
                db.execute("UPDATE auftraege SET zustand='abholen', meldung=? WHERE id=? AND zustand='laden'",
                           ('pfad' if isinstance(ex, CloudFehler) and ex.code == 'pfad' else 'abholen', aid))

    def _nachlade_stand_speichern(self, aid, d, status, credits):
        with self._db(True) as db:
            self._buchung(db, self._auftrag(db, aid), d, credits, status)
            if status == 'fail':
                db.execute("UPDATE auftraege SET zustand='fehler', meldung='anbieter_fehler' WHERE id=?", (aid,))

    def _datei_suchen(self, db, pfad):
        kanonisch = self._datei_pfad(pfad)
        direkt = db.execute("""SELECT * FROM dateien WHERE zustand!='entfernt'
            AND (pfad IN (?,?) OR ziel IN (?,?)) ORDER BY zustand='veroeffentlicht' DESC LIMIT 1""",
                            (pfad, kanonisch, pfad, kanonisch)).fetchone()
        if direkt:
            return direkt
        # Das Journal kann einen Projektalias enthalten, während Aufrufer den aufgelösten Pfad verwenden.
        name = os.path.normcase(os.path.basename(kanonisch))
        endung = os.sep + name
        ziel = os.path.normcase(kanonisch)
        zeilen = db.execute("""SELECT * FROM dateien WHERE zustand!='entfernt'
            AND (substr(pfad, -length(?)) = ? COLLATE NOCASE OR substr(ziel, -length(?)) = ? COLLATE NOCASE)
            ORDER BY zustand='veroeffentlicht' DESC""", (endung, endung, endung, endung))
        for zeile in zeilen:
            for kandidat in (zeile['pfad'], zeile['ziel']):
                if not kandidat or os.path.normcase(os.path.basename(kandidat)) != name:
                    continue
                try:
                    if os.path.normcase(self._datei_pfad(kandidat)) == ziel:
                        return zeile
                except (OSError, CloudFehler):
                    continue
        return None

    def info(self, pfad):
        try:
            kanonisch = self._datei_pfad(os.path.abspath(pfad))
            with self._db() as db:
                f = self._datei_suchen(db, kanonisch)
                a = self._auftrag(db, f['auftrag_id']) if f else None
            if a and self._medium_eigen(kanonisch, f):
                return self._meta(a, f, f['pfad'])
        except (CloudFehler, OSError):
            pass
        return None

    def datei_aktion(self, pfad, projekt=None):
        with self._dateien_mutex:
            kanonisch = self._datei_pfad(os.path.abspath(pfad))
            with self._db(True) as db:
                f = self._datei_suchen(db, kanonisch)
                if not f or f['zustand'] != 'veroeffentlicht' or not self._medium_eigen(f['pfad'], f):
                    raise CloudFehler('datei')
                quelle_json = f['pfad'] + '.json'
                self._datei_pfad(quelle_json)
                ziel = None
                if projekt is not None:
                    ordner = self._projekt(projekt)
                    if os.path.normcase(self._sicher(ordner)) == os.path.normcase(self._sicher(os.path.dirname(f['pfad']))):
                        return self._rel(f['pfad'])
                    ziel = self._frei(db, ordner, os.path.basename(f['pfad']))
                zustand = 'entfernen_geplant' if ziel is None else 'verschieben_geplant'
                db.execute("""UPDATE dateien SET zustand=?, ziel=?, quelle_json=?, medium_erledigt=0, json_erledigt=0
                    WHERE auftrag_id=? AND position=?""", (zustand, ziel, quelle_json, f['auftrag_id'], f['position']))
                f = self._dateieintrag(db, f['auftrag_id'], f['position'])
            if ziel is None:
                self._entfernen_abschliessen(f)
                return None
            return self._rel(self._verschieben_abschliessen(f))

    def _verschieben_abschliessen(self, f):
        zielordner = os.path.dirname(self._datei_pfad(f['ziel']))
        # Dasselbe Zielordner-Handle bleibt auch über Kollisions-Wiederholungen bis zum SQLite-Commit offen.
        with self._ordner_handle(zielordner) as ziel_ordner:
            while True:
                quelle = self._datei_pfad(f['pfad'])
                quelle_json = self._datei_pfad(f['quelle_json'])
                ziel = self._datei_pfad(f['ziel'])
                ziel_json = self._datei_pfad(f['ziel'] + '.json')
                if os.path.normcase(os.path.dirname(ziel)) != os.path.normcase(ziel_ordner.finaler_pfad()):
                    raise CloudFehler('pfad')
                medium_da = self._medium_eigen(ziel, f) and (
                    f['medium_erledigt'] == 1 or not self._medium_eigen(quelle, f))
                json_da = self._json_eigen(ziel_json, f)
                if os.path.lexists(ziel) and not medium_da or os.path.lexists(ziel_json) and not json_da:
                    f = self._nach_db_sperre(self._verschieben_neu_planen, f, medium_da, json_da)
                    continue
                try:
                    if not medium_da:
                        if not self._eigene_datei_verschieben(
                                quelle, ziel, f, self._medium_passt, ordner=ziel_ordner):
                            raise CloudFehler('datei')
                    if f['medium_erledigt'] != 1:
                        f = self._nach_db_sperre(self._datei_update, f, 'medium_erledigt=1')
                    if not json_da:
                        if not self._eigene_datei_verschieben(
                                quelle_json, ziel_json, f, self._json_passt, ordner=ziel_ordner):
                            self._meta_datei(f, f['ziel'], ordner=ziel_ordner)
                    if f['json_erledigt'] != 1:
                        f = self._nach_db_sperre(self._datei_update, f, 'json_erledigt=1')
                except FileExistsError:
                    continue
                with self._datei_handle(ziel_json) as metadata:
                    if not self._dateipaar_veroeffentlichen(
                            f, ziel, metadata, "pfad=ziel, ziel=NULL, quelle_json=NULL, zustand='veroeffentlicht'"):
                        continue
                break
        self._nach_db_sperre(self._fertig, f['auftrag_id'])
        return f['ziel']

    def _verschieben_neu_planen(self, f, medium_da, json_da):
        with self._db(True) as db:
            neu = self._frei(db, os.path.dirname(f['ziel']), os.path.basename(f['pfad']))
            db.execute("""UPDATE dateien SET pfad=?, quelle_json=?, ziel=?, medium_erledigt=0, json_erledigt=0
                WHERE auftrag_id=? AND position=?""",
                       (f['ziel'] if medium_da else f['pfad'],
                        f['ziel'] + '.json' if json_da else f['quelle_json'], neu, f['auftrag_id'], f['position']))
            return self._dateieintrag(db, f['auftrag_id'], f['position'])

    def _entfernen_abschliessen(self, f):
        medium = self._datei_pfad(f['pfad'])
        meta = self._datei_pfad(f['quelle_json'])
        ablage = os.path.join(os.path.dirname(medium), f'.studio-cloud-weg-{f["auftrag_id"]}-{f["position"]}')
        for merkmal, pfad, passt in (('medium_erledigt', medium, self._medium_passt),
                                     ('json_erledigt', meta, self._json_passt)):
            if f[merkmal] == 1:
                continue
            # Nach einem Prozessabbruch kann ein leerer Staging-Ordner noch die temporäre DACL tragen.
            self._leere_ablage_entfernen(ablage)
            os.makedirs(self._datei_pfad(ablage), exist_ok=True)
            bereit = self._datei_pfad(os.path.join(ablage, os.path.basename(pfad)))
            schon_staged = os.path.lexists(bereit)
            with self._ordner_handle(ablage, dacl=True, einlegen=not schon_staged) as ordner:
                vorhanden = schon_staged or self._eigene_datei_verschieben(pfad, bereit, f, passt, ordner=ordner)
                if not vorhanden:
                    if f[merkmal] < 0:
                        raise CloudFehler('datei')
                else:
                    with ordner.keine_neuanlage(), self._datei_handle(bereit, shell=True) as datei:
                        if not passt(datei, f):
                            f = self._nach_db_sperre(self._datei_update, f, f'{merkmal}=-1')
                            raise CloudFehler('datei')
                        if not self.papierkorb([bereit]) or os.path.lexists(bereit):
                            f = self._nach_db_sperre(self._datei_update, f, f'{merkmal}=-1')
                            raise CloudFehler('datei')
            f = self._nach_db_sperre(self._datei_update, f, f'{merkmal}=1')
        self._leere_ablage_entfernen(ablage)
        self._nach_db_sperre(self._datei_update, f, "zustand='entfernt', quelle_json=NULL")

    def _leere_ablage_entfernen(self, ablage):
        try:
            os.rmdir(self._datei_pfad(ablage))
        except OSError:
            pass

    def _wiederanlauf(self):
        with self._db(True) as db:
            db.execute("UPDATE auftraege SET zustand='unklar', meldung='unklar' WHERE zustand='senden'")
            db.execute("UPDATE auftraege SET zustand='wartet' WHERE zustand='hochladen'")
            dateien = db.execute("""SELECT * FROM dateien
                WHERE zustand IN ('geplant','verschieben_geplant','entfernen_geplant')""").fetchall()
        for f in dateien:
            try:
                if f['zustand'] == 'geplant':
                    if self._veroeffentlichen(f):
                        self._fertig(f['auftrag_id'])
                    else:
                        with self._db(True) as db:
                            db.execute("""UPDATE auftraege SET zustand='laden', naechste=0
                                WHERE id=? AND zustand IN ('laden','abholen','fertig')""", (f['auftrag_id'],))
                elif f['zustand'] == 'verschieben_geplant':
                    self._verschieben_abschliessen(f)
                else:
                    self._entfernen_abschliessen(f)
            except (OSError, CloudFehler, RecursionError) as ex:
                if isinstance(ex, CloudFehler) and ex.code == 'ausgelastet':
                    raise
                code = ex.code if isinstance(ex, CloudFehler) else 'datei'
                self.log(f'Studio Cloud: {code} ({type(ex).__name__})')
