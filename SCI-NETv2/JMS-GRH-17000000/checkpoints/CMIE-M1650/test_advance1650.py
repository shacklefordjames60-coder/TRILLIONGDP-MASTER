import json
import os
from fractions import Fraction as Q
from pathlib import Path
import unittest
from advance1650 import run

PARENT=Path(os.environ.get('CMIE_PARENT','../CMIE-M1501'))
SLAB=Path('contour_attempt/slab-102-104.json')

class Advance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saved=json.loads(Path('new-contour-results.json').read_text())
    def test_exact_replay(self):
        self.assertEqual(run(PARENT,SLAB),self.saved)
    def test_finite_band(self):
        self.assertEqual(self.saved['band']['r_max'],110889)
        self.assertLess(Q(self.saved['band']['tail_ratio_upper']),1)
    def test_wedge(self):
        w=self.saved['wedge']
        self.assertEqual(w['slope'],520)
        self.assertLessEqual(w['slope']*(w['threshold']-1),self.saved['band']['r_max'])
        self.assertLess(Q(w['tail_ratio_upper']),1)
    def test_count_and_mass(self):
        self.assertEqual(self.saved['known_nodes'],112)
        self.assertEqual(self.saved['replay']['winding'],3)
        self.assertLess(Q(self.saved['mass_upper']),Q(263,1000))
    def test_tamper(self):
        import tempfile
        d=json.loads(SLAB.read_text());d['records'][0]['error']='0'
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'bad.json';p.write_text(json.dumps(d))
            with self.assertRaises(ValueError):run(PARENT,p)

if __name__=='__main__':unittest.main()
