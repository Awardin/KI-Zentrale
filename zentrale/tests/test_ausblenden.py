import json
import unittest
from pathlib import Path
from unittest.mock import Mock

from zentrale.server import Zentrale


class AusgeblendeteModelle(unittest.TestCase):
    def setUp(self):
        pfad = Path(__file__).resolve().parents[1] / 'config.json'
        self.konfig = json.loads(pfad.read_text(encoding='utf-8'))
        self.eintraege = {e['id']: e for e in self.konfig['eintraege']}

    def test_ausgeblendet_ist_bool_und_die_hauptmodelle_sind_sichtbar(self):
        for eintrag in self.konfig['eintraege']:
            if 'ausgeblendet' in eintrag:
                with self.subTest(eintrag=eintrag['id']):
                    self.assertIsInstance(eintrag['ausgeblendet'], bool)
        for eid in ('flash-next-strata', 'flyx-concept-27b'):
            with self.subTest(eintrag=eid):
                self.assertFalse(self.eintraege[eid].get('ausgeblendet', False))

    def test_konfig_gibt_ausgeblendet_an_die_oberflaeche_weiter(self):
        zentrale = Zentrale.__new__(Zentrale)
        zentrale.cfg = self.konfig
        zentrale.erf = Mock()
        flags = {e['id']: e['ausgeblendet'] for e in zentrale.konfig()['eintraege'] if 'ausgeblendet' in e}
        self.assertEqual(flags, {eid: e['ausgeblendet'] for eid, e in self.eintraege.items() if 'ausgeblendet' in e})
