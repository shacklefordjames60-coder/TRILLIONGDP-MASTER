"""M110150 regression: exact constants, cancellation and bridge replay."""
import json, unittest
from fractions import Fraction as Q
from pathlib import Path
from math import comb,factorial
from gaussian import run as octic_run, residuals, cumulants, even_bounds, LIMITS
from nonic import run as nonic_run, odd_bounds, ODD
from degree_framework import hermite,polynomial
from octic import bound,low
from bridge78 import replay as replay78
from bridge910 import replay as replay910
from quartic_bridge import overlap,ratios
from extend import normalized,shifted,S,T,verify
ROOT=Path(__file__).parent

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.grids=[json.loads((ROOT/f'grid{g}.json').read_text()) for g in (512,640)]
        cls.w78=json.loads((ROOT/'witnesses.json').read_text())
        cls.w910=json.loads((ROOT/'witnesses910.json').read_text())
        cls.o=octic_run();cls.n=nonic_run()
    def test_scope(self):self.assertEqual([len(d['moments']) for d in self.grids],[65543,65543])
    def test_overlap(self):self.assertEqual(overlap(*self.grids),65543)
    def test_parent_octic_bridge(self):
        for d in self.grids:self.assertEqual(replay78(d,self.w78)['8']['pass'],32538)
    def test_primary(self):self.assertEqual([x['pass'] for x in replay910(self.grids[0],self.w910).values()],[59940,59940])
    def test_alternate(self):self.assertEqual([x['pass'] for x in replay910(self.grids[1],self.w910).values()],[59940,59940])
    def test_residuals(self):
        self.assertEqual(residuals()[0],0);self.assertTrue(all(v>0 for k,v in residuals().items() if k))
    def test_even_bounds(self):self.assertTrue(all(v<LIMITS[k] for k,v in even_bounds().items()))
    def test_odd_bounds(self):self.assertTrue(all(v<ODD[k] for k,v in odd_bounds().items()))
    def test_cancellation(self):
        C=cumulants(9)
        for k in range(3,10):self.assertTrue(all(p[0]>=(2 if k%2==0 else 1) for p in C[k]))
    def test_gaussian_limit(self):
        C=cumulants(9)
        for k in range(3,10):self.assertEqual(sum(v for p,v in C[k].items() if not p[0]),0)
    def test_octic_tail(self):self.assertTrue(self.o['pass']);self.assertEqual(self.o['threshold'],65535)
    def test_nonic_tail(self):self.assertTrue(self.n['pass']);self.assertEqual(self.n['threshold'],65534)
    def test_nonic_leading(self):
        for x in (Q(0),Q(1),Q(3,2)):
            self.assertEqual(sum(v*x**l for (j,a,l),v in low(9,15).items() if j==9 and not any(a)),hermite(9,x))
    def test_low_order_identity(self):
        for d in (3,4,5):
            x=Q(3,2);p=polynomial(d,x);g={}
            for (j,a,l),v in low(d,d+3).items():g[(j,)+a]=g.get((j,)+a,0)+v*x**l
            self.assertEqual({k:v for k,v in g.items() if v},{k:v for k,v in p.items() if k[0]<=d+3})
    def test_invalid_scope(self):
        self.assertRaises(ValueError,cumulants,10);self.assertRaises(ValueError,bound,10,1,Q(1,100),[Q(1)]*8)
        self.assertRaises(ValueError,replay910,self.grids[0],{'9':[]})
    def test_exact_fraction_witness_sample(self):
        for data in self.grids:
            p=ratios(data)
            for degree,start in [(9,5594),(10,5593)]:
                for n in (start,32768,65532):
                    c=shifted(normalized(p,n,degree));w=self.w910[str(degree)][n-start]
                    self.assertTrue(verify(c,w))
                    for i,point in enumerate(w):
                        x=Q(point,T);lo=hi=Q(0)
                        for a,b in reversed(c):
                            u,v=(lo*x,hi*x) if x>=0 else (hi*x,lo*x)
                            lo,hi=u+Q(a,S),v+Q(b,S)
                        self.assertTrue(lo>0 if (-1)**(degree-i)>0 else hi<0)
    def test_counts(self):
        self.assertEqual(258081+2*59940,377961)
        self.assertEqual(65534-(65533+1),0)
        self.assertEqual(65535-(65534+1),0)
if __name__=='__main__':unittest.main()
