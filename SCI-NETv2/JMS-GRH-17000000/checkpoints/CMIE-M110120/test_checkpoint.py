import json, unittest
from pathlib import Path
from fractions import Fraction as Q
from grouped import coefficients,box
from degree_framework import polynomial
from octic import low,bound,run as octic
from septic_tail import run as septic
from tail import caps,checks8
from bridge78 import replay
from quartic_bridge import overlap
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.A,cls.B=[json.loads((ROOT/f'grid{g}.json').read_text()) for g in (512,640)]
        cls.w=json.loads((ROOT/'witnesses.json').read_text())
    def test_scope(self):self.assertEqual([len(d['moments']) for d in (self.A,self.B)],[65543,65543])
    def test_overlap(self):self.assertEqual(overlap(self.A,self.B),65543)
    def test_primary(self):self.assertEqual([v['pass'] for v in replay(self.A,self.w).values()],[32538,32538])
    def test_alternate(self):self.assertEqual([v['pass'] for v in replay(self.B,self.w).values()],[32538,32538])
    def test_missing(self):self.assertRaises(ValueError,replay,self.A,{'7':[]})
    def test_septic(self):self.assertTrue(septic()['pass'])
    def test_eighth(self):self.assertTrue(all(checks8().values()))
    def test_octic(self):self.assertTrue(octic()['pass'])
    def test_counts(self):
        self.assertEqual(193005+2*32538,258081)
        self.assertEqual(450000-65535,384465)
    def test_grouped_expansion(self):
        for d in range(2,6):
            x=Q(3,2);p=polynomial(d,x);g=coefficients(d,x)
            self.assertEqual({(j+d,)+a:v for a,h in g.items() for j,v in h.items() if v},p)
    def test_truncated_expansion(self):
        for d in range(2,6):
            x=Q(-3,2);p=polynomial(d,x);g={}
            for (j,a,l),v in low(d,d+3).items():g[(j,)+a]=g.get((j,)+a,0)+v*x**l
            self.assertEqual({k:v for k,v in g.items() if v},{k:v for k,v in p.items() if k[0]<=d+3})
    def test_interval_sample(self):
        for d in (3,4,5):
            x=Q(3,2);B=[Q(1,3)]*(d-2);s=Q(1,100);p=polynomial(d,x)
            exact=sum(v*s**(k[0]-d)*Q(1,4)**sum(k[1:]) for k,v in p.items())
            lo,hi=box(d,x,s,B);self.assertLessEqual(lo,exact);self.assertLessEqual(exact,hi)
            lo,hi,t=bound(d,x,s,B,d+2);self.assertLessEqual(lo,exact);self.assertLessEqual(exact,hi)
    def test_invalid_scope(self):
        self.assertRaises(ValueError,caps,9,65536,9,Q(3,4))
        self.assertRaises(ValueError,box,3,1,Q(1,10),[])
        self.assertRaises(ValueError,bound,3,1,Q(1,10),[],6)
if __name__=='__main__':unittest.main()
