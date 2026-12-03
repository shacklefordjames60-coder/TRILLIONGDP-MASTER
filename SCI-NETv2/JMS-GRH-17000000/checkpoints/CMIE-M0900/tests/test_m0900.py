import unittest,json
from pathlib import Path
from fractions import Fraction as Q
from fast_sweep import *
from cosine import residual,tail,eval_at,continuous
from synthetic import synthetic
from dyadic import I
P=Path(__file__).resolve().parents[1]
def read(n):return json.loads((P/n).read_text())
class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full=read('fresh-320.json');cls.br=read('deep-brackets.json');cls.res=read('results.json');cls.cos=read('cosine-results.json');cls.h=residual(cls.full,cls.br)
    def test_parent_exact_replay(self):self.assertEqual(sweep(self.full,self.br,64),read('parent-results.json')['sweep'])
    def test_scale_32(self):self.assertEqual(sweep(self.full,self.br,32),self.res['scales']['32']['sweep'])
    def test_scale_16(self):self.assertEqual(sweep(self.full,self.br,16),self.res['scales']['16']['sweep'])
    def test_scale_8(self):self.assertEqual(sweep(self.full,self.br,8),self.res['scales']['8']['sweep'])
    def test_counts(self):
        for L,n in [(32,152),(16,159),(8,159)]:
            r=self.res['scales'][str(L)]['sweep'];self.assertEqual(r['consecutive'],n);self.assertEqual(r['passes'],n);self.assertEqual(r['violations'],0)
    def test_geometry(self):
        for L in (8,16,32):
            g=geometry(L);self.assertEqual(g,self.res['scales'][str(L)]['geometry']);R=Q(g['rho_upper']);A=(R+1/R)/2;C=16*L
            for a in (Q(32),Q(65,2),Q(64),Q(512)):
                for b in (Q(0),Q(1,8),Q(1,2)):
                    s=a*a+b*b;self.assertGreater(A*s-C,0);self.assertGreaterEqual((A*s-C)**2,(s-C)**2+4*C*b*b)
    def test_fixed_point(self):
        for a in (Q(-7,3),Q(1,7),Q(4)):
            for b in (Q(-3,8),Q(2,5),Q(9)):
                x,y=rnd(a),rnd(b);u,v=I.rounded(a,a),I.rounded(b,b)
                self.assertEqual(encode(mul(x,y)),(u*v).enc());self.assertEqual(encode(add(x,y)),(u+v).enc())
    def test_cosine_replay(self):self.assertEqual([eval_at(s,self.h) for s in range(2,513,2)],self.cos['rows'])
    def test_continuous(self):self.assertEqual(continuous(self.h,self.cos['rows']),self.cos['continuous'])
    def test_tail(self):self.assertEqual(tail(512,159),Q(self.cos['tail512']));self.assertLess(tail(512,159),Q(1,10**86));self.assertEqual(tail(0,159),0)
    def test_mass(self):self.assertEqual(encode(self.h[0]),self.cos['mass']);self.assertGreater(Q(self.h[0][0],S),0)
    def test_synthetic(self):self.assertEqual(synthetic(),read('synthetic-results.json'))
    def test_scope(self):
        for L in (0,64,128):
            with self.assertRaises(ValueError):geometry(L)
        with self.assertRaises(ValueError):eval_at(513,self.h)
if __name__=='__main__':unittest.main()
