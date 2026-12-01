"""Exact synthetic identities and negative-minor witnesses."""
import sys
import unittest
from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from total_positivity_m0190 import I, vandermonde_hankel as vh, toeplitz_minor as minor, finite_scan as scan, schur_elementary as schur

class TotalPositivityTests(unittest.TestCase):
    def test_vandermonde(self):
        for x in ([1,2,3],[1,1,2],[-2,1,3],[Q(1,3),Q(2,5)]):
            for k in range(1,5):
                for s in (0,1):
                    a,b=vh(x,k,s); self.assertEqual(a,b)

    def test_shifted_sign(self):
        self.assertEqual(vh([-1,2],2,0),(-18,-18))
        self.assertEqual(vh([-1,2],2,1),(36,36))

    def test_positive_polynomial(self):
        r=scan([1,3,2,0,0,0],6,4)
        self.assertEqual(r['predicate'],'FINITE_MINORS_NONNEGATIVE')
        self.assertEqual(r['checked'],sum(comb(6,k)**2 for k in range(1,5)))
        self.assertFalse(r['universal_grh_verified'])

    def test_positive_coefficients_not_pf(self):
        r=scan([1,1,1,0,0,0],6,4)
        self.assertEqual(r['predicate'],'CONDITIONAL_NEGATIVE_MINOR')
        self.assertLess(r['interval'].hi,0)

    def test_positive_measure_not_pf(self):
        # F(z)=(2+cosh(sqrt(z)))/3; all Taylor coefficients positive.
        b=[Q(1)]+[Q(1,3*factorial(2*k)) for k in range(1,8)]
        self.assertEqual(minor(b,[0,1,2],[1,2,3]),I.point(Q(1,2160)))
        self.assertEqual(scan(b,8,4)['predicate'],'CONDITIONAL_NEGATIVE_MINOR')

    def test_interval_minor(self):
        r=minor([1,I(Q(2),Q(3)),1],[0,1],[1,2])
        self.assertTrue(r.lo<=3<=8<=r.hi)

    def test_interval_unresolved(self):
        r=scan([1,I(Q(0),Q(2)),1],3,2)
        self.assertEqual(r['predicate'],'UNRESOLVED')

    def test_schur(self):
        e=[1,3,2,0,0]
        self.assertEqual(schur(e,[1,1]),7)
        self.assertEqual(schur(e,[2,1]),6)
        self.assertEqual(schur(e,[2,2]),4)
        self.assertEqual(schur(e,[3]),0)

    def test_missing_coefficient(self):
        with self.assertRaises(ValueError): minor([1,2],[0],[2])
        with self.assertRaises(ValueError): schur([1,2],[2])

    def test_invalid(self):
        with self.assertRaises(TypeError): minor([1],[True],[0])
        with self.assertRaises(ValueError): minor([1],[0,0],[0,1])
        with self.assertRaises(ValueError): schur([1,2],[1,2])
        with self.assertRaises(TypeError): vh([1],True)

if __name__=='__main__': unittest.main()
