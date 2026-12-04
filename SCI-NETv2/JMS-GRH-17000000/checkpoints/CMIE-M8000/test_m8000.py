import copy
import json
import unittest
from pathlib import Path
from fractions import Fraction as Q
from effective import checks
from higher import gamma
from replay_higher import audit

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).parent
        cls.data=json.loads((root/'parent-moments.json').read_text())
        cls.rows=json.loads((root/'higher-results.json').read_text())
    def test_constants(self): self.assertTrue(all(checks().values()))
    def test_gamma(self): self.assertEqual(gamma([(Q(2),Q(2)),(Q(3),Q(3))]),[(Q(2),Q(2)),(Q(24),Q(24))])
    def test_bad_interval(self): self.assertRaises(ValueError,gamma,[(Q(2),Q(1))])
    def test_all(self):
        for r in audit(self.data,self.rows).values():
            self.assertEqual(r,{'cases':1265,'pass':1265,'new_outside_triangle':1130})
    def test_missing(self):
        r=copy.deepcopy(self.rows);r['moments'].pop();self.assertRaises(ValueError,audit,self.data,r)
    def test_duplicate(self):
        r=copy.deepcopy(self.rows);r['moments'][1]=r['moments'][0];self.assertRaises(ValueError,audit,self.data,r)
    def test_invalid_witness(self):
        r=copy.deepcopy(self.rows);r['moments'][0]['points']=['0']*5;self.assertRaises(ValueError,audit,self.data,r)
    def test_invalid_scope(self):
        d=copy.deepcopy(self.data);d['moments'].pop();self.assertRaises(ValueError,audit,d,self.rows)

if __name__=='__main__': unittest.main()
