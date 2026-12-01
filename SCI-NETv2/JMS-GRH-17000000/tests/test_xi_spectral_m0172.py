"""Exact synthetic coefficient correspondence and adversarial fixtures."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from xi_spectral_m0172 import coefficient_moments as moments, shifted_stieltjes as check, product_coefficients as product, I

class XiSpectralTests(unittest.TestCase):
    def test_newton_identity(self):
        self.assertEqual(moments([1,6,11,6]),list(map(I.point,[6,14,36])))

    def test_repeated_nodes(self):
        x=[Q(1,2),Q(1,2),Q(1,3),Q(2)]
        self.assertEqual(moments(product(x)),[I.point(sum(v**k for v in x)) for k in range(1,5)])

    def test_positive_support(self):
        b=product([1,2,3,4]); r=check(b,2)
        self.assertEqual(r['predicate'],'FINITE_NECESSARY_CONDITIONS_PASS')
        self.assertFalse(r['xi_correspondence_verified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])

    def test_negative_support(self):
        # F(z)=(1+z)(1-2z); m0=p1=-1.
        self.assertEqual(check(product([1,-2]),1)['predicate'],'STIELTJES_OBSTRUCTION')

    def test_complex_conjugate_nodes(self):
        # (1+(1+i)z)(1+(1-i)z)=1+2z+2z^2.
        self.assertEqual(moments([1,2,2,0,0]),list(map(I.point,[2,0,-4,-8])))
        self.assertEqual(check([1,2,2,0,0],2)['predicate'],'STIELTJES_OBSTRUCTION')

    def test_complex_pair_hidden_at_first_dimension(self):
        # Nodes 1+i/2 and 1-i/2. p1,p2 positive, higher minor negative.
        b=[1,2,Q(5,4),0,0]
        self.assertEqual(check(b,1)['predicate'],'FINITE_NECESSARY_CONDITIONS_PASS')
        self.assertEqual(check(b,2)['predicate'],'STIELTJES_OBSTRUCTION')

    def test_interval_enclosure(self):
        b=[1,I(Q(29,10),Q(31,10)),I(Q(19,10),Q(21,10))]
        p=moments(b)
        for a in (Q(29,10),Q(3),Q(31,10)):
            for c in (Q(19,10),Q(2),Q(21,10)):
                exact=[a,a*a-2*c]
                self.assertTrue(all(v.lo<=x<=v.hi for v,x in zip(p,exact)))
        self.assertEqual(check(b,1)['predicate'],'UNRESOLVED_INTERVAL_MOMENTS')

    def test_zero_tail(self):
        self.assertEqual(moments([1,1,0,0]),[I.point(1)]*3)

    def test_invalid(self):
        for b in ([1],[2,1],[1]*66):
            with self.assertRaises(ValueError): moments(b)
        for b in ([1,True],[1,1.0]):
            with self.assertRaises(TypeError): moments(b)
        with self.assertRaises(TypeError): check([1,1,1],True)
        with self.assertRaises(ValueError): check([1,1,1],2)
        with self.assertRaises(ValueError): product([0])

if __name__=='__main__': unittest.main()
