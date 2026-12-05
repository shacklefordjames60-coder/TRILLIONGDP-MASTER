import json,unittest
from pathlib import Path
from fractions import Fraction as Q
from sharpen import run as sextic
from septic import run as septic
from finite78 import replay
from quartic_bridge import overlap,ratios
from extend import S,T,normalized,shifted,verify
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.A,cls.B=[json.loads((ROOT/f'grid{g}.json').read_text()) for g in (256,320)]
        cls.w=json.loads((ROOT/'witnesses.json').read_text())
        cls.s6=sextic();cls.s7=septic()
    def test_sextic(self):self.assertTrue(self.s6['pass']);self.assertEqual(self.s6['threshold'],32999)
    def test_septic(self):self.assertTrue(self.s7['pass']);self.assertEqual(self.s7['threshold'],131072)
    def test_constant_count(self):self.assertEqual(len(self.s6['checks']),37);self.assertEqual(len(self.s7['checks']),18)
    def test_scope(self):self.assertEqual([len(x['moments']) for x in (self.A,self.B)],[33005,33005])
    def test_overlap(self):self.assertEqual(overlap(self.A,self.B),33005)
    def test_primary(self):self.assertEqual([r['pass'] for r in replay(self.A,self.w).values()],[32998,32997])
    def test_alternate(self):self.assertEqual([r['pass'] for r in replay(self.B,self.w).values()],[32998,32997])
    def test_bad_scope(self):self.assertRaises(ValueError,replay,self.A,{'7':[]})
    def test_bad_witness(self):self.assertFalse(verify(shifted(normalized(ratios(self.A),0,7)),[0]*8))
    def test_counts(self):
        self.assertEqual(32998+32997-5596-5595,54804)
        self.assertEqual(138201+54804,193005)
        self.assertEqual(131072-32998,98074)
    def test_fraction_replay_sample(self):
        # Alternate exact Horner interval replay at representative shifts.
        p=ratios(self.A)
        for d in (7,8):
            for n in (0,31,5595,32996):
                c=shifted(normalized(p,n,d))
                for i,w in enumerate(self.w[str(d)][n]):
                    x=Q(w,T);lo=hi=Q(0)
                    for l,h in reversed(c):
                        u,v=(lo*x,hi*x) if x>=0 else (hi*x,lo*x)
                        lo,hi=u+Q(l,S),v+Q(h,S)
                    self.assertTrue(lo>0 if (-1)**(d-i)>0 else hi<0)
if __name__=='__main__':unittest.main()
