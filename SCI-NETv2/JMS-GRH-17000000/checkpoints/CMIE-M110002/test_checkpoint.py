import json,unittest
from pathlib import Path
from fractions import Fraction as Q
from finite import replay
from quintic_tail import checks,poly
from quartic_bridge import overlap
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.A,cls.B=[json.loads((ROOT/f'grid{g}.json').read_text()) for g in (256,320)]
        cls.w=json.loads((ROOT/'witnesses.json').read_text())
    def test_overlap(self):self.assertEqual(overlap(self.A,self.B),32772)
    def test_primary(self):self.assertEqual([r['pass'] for r in replay(self.A,self.w).values()],[32767,32766])
    def test_alternate(self):self.assertEqual([r['pass'] for r in replay(self.B,self.w).values()],[32767,32766])
    def test_bad_scope(self):self.assertRaises(ValueError,replay,self.A,{'5':[]})
    def test_bad_witness(self):
        w=dict(self.w);w['5']=list(w['5']);w['5'][0]=[0]*6
        self.assertEqual(replay(self.A,w)['5']['failures'],[0])
    def test_constants(self):self.assertTrue(all(checks()[0].values()))
    def test_leading(self):self.assertEqual(poly(Q(2))[(5,0,0,0)],-18)
    def test_counts(self):
        self.assertEqual(83397+32767-5598+32766-5597,137735)
        self.assertEqual(262144-32767,229377)
if __name__=='__main__':unittest.main()
