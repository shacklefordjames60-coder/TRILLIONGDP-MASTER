import unittest
from fractions import Fraction as Q
from asymptotic_audit import gaps, diagnose, audit
import json
from pathlib import Path
import os

class Tests(unittest.TestCase):
    def test_bad_interval(self):
        with self.assertRaises(ValueError): gaps([(Q(2),Q(1))])
    def test_constant_moments(self):
        self.assertEqual(gaps([(Q(1),Q(1))]*3),[(Q(2,3),Q(2,3))])
    def test_gap_margin(self):
        self.assertTrue(all(x['pass'] for x in diagnose([(Q(1),Q(1))]*20)))
    def test_reject_zero_gap(self):
        with self.assertRaises(ValueError): diagnose([(Q(1),Q(1)),(Q(1),Q(1)),(Q(3),Q(3)),(Q(1),Q(1))])
    def test_parent_replay(self):
        path=Path(os.environ.get('CMIE_PARENT_RESULTS','../CMIE-M7672/results.json'))
        d=audit(json.loads(path.read_text()))
        self.assertEqual([x['cases'] for x in d.values()],[256,256])
        self.assertEqual([x['pass'] for x in d.values()],[256,256])
if __name__=='__main__': unittest.main()
