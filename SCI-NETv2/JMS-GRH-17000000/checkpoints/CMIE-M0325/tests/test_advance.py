import unittest,json
from fractions import Fraction as Q
from herglotz import polynomial,enclose,run,ld,Z,O,J,pmul
from parent_verify import add,mul,scale,inv,conj,norm2,power
from geometry import pole,limits,run as geo
from dyadic import I
from recordcheck import check

def load(p):
    with open(p) as f:return json.load(f)
def exact_b(x,n):
    c=mul(add(O,mul(J,x)),inv(add(O,scale(mul(J,x),-1))))
    return mul(mul(power(x,2),inv(add(O,power(x,2)))),power(c,n))
class TestAdvance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=load('herglotz-results.json');cls.c=load('contour-T28.json')
    def test_geometry(self):self.assertEqual(geo()['geometry_checks'],24)
    def test_height(self):self.assertEqual(limits(28)['probes'],27)
    def test_synthetic_pole(self):self.assertLess(norm2(pole(29,Q(1,2))),1)
    def test_boundary_node(self):self.assertEqual(norm2(pole(29,0)),1)
    def test_contour(self):self.assertEqual(check(self.c),{'segments':7792,'failed':0,'winding':18,'brackets':18,'conditional_complete':True,'certified_artifacts':0})
    def test_brackets(self):self.assertEqual(len(self.c['brackets']),18)
    def test_first15(self):
        prior=load('parent-zero-brackets.json');print('parent bracket keys:',list(prior)) if False else None
        p=prior['rows']
        # parent schema handled explicitly below
        self.assertEqual(len(p),15)
        for a,b in zip(p,self.c['brackets']):
            if isinstance(a,list): lo,hi=Q(a[0]['t']),Q(a[1]['t'])
            else:lo,hi=Q(a['lower']),Q(a['upper'])
            self.assertLessEqual(max(lo,Q(b[0]['t'])),min(hi,Q(b[1]['t'])))
    def test_matrices(self):self.assertEqual(self.r['passes'],5)
    def test_inconclusive(self):self.assertFalse(self.r['matrices'][5]['conditional_pass'])
    def test_scope(self):self.assertEqual(self.r['universal'],'OPEN');self.assertEqual(self.r['certified_artifacts'],0)
    def test_positive_real_nodes(self):
        xs=[(Q(1,2),Q(0)),(Q(1,4),Q(0)),(Q(1,8),Q(0))]
        v=[]
        for n in range(3):
            z=Z
            for x in xs:z=add(z,exact_b(x,n))
            v.append((I(z[0]),I(z[1])))
        self.assertTrue(ld(v,3)['conditional_pass'])
    def test_nonreal_pair(self):
        x=inv(scale(power((Q(29),Q(1,2)),2),Q(1,16)));y=conj(x)
        b0=add(exact_b(x,0),exact_b(y,0));b1=add(exact_b(x,1),exact_b(y,1));self.assertGreater(norm2(b1),b0[0]**2)
        self.assertFalse(ld([(I(b0[0]),I(0)),(I(b1[0]),I(b1[1]))],2)['conditional_pass'])
    def test_polynomial_enclosure(self):
        xs=[(Q(16,25),Q(0)),(Q(1,4),Q(0))];x=inv(scale(power((Q(29),Q(1,2)),2),Q(1,16)));xs += [x,conj(x)]
        h=[]
        for k in range(1,41):
            v=Z
            for x in xs:v=add(v,power(x,k))
            self.assertEqual(v[1],0);h.append((v[0],v[0]))
        for n in range(10):
            p,e=polynomial(n);v=enclose(p,h,e);actual=Z
            for x in xs:actual=add(actual,exact_b(x,n))
            self.assertLessEqual(v[0].lo,actual[0]);self.assertGreaterEqual(v[0].hi,actual[0])
            if n:self.assertLessEqual(v[1].lo,actual[1]);self.assertGreaterEqual(v[1].hi,actual[1])
    def test_arithmetic_center(self):
        a=load('parent-arithmetic-center.json')['dirichlet']['imag']; b=self.r['moments'][0]['real'];self.assertLessEqual(max(Q(a[0]),Q(b[0])),min(Q(a[1]),Q(b[1])))
if __name__=='__main__':unittest.main()
