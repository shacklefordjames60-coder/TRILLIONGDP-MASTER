import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from cm_m0228 import derivative_pair, derivative, inert_bound, quadratic_frobenius, gaussian_term

class CMTests(unittest.TestCase):
    def test_initial_derivatives(self):
        self.assertEqual([derivative(n) for n in (0,1,5,9,13)],[0,1,-12,3024,-4390848])

    def test_symmetry(self):
        for n in range(41):
            if n%4!=1: self.assertEqual(derivative(n),0)

    def test_inert_operator(self):
        for p in (3,7,11,19,23,31):
            for poly in derivative_pair(p):
                self.assertTrue(all(v%p==0 for v in poly.values()))

    def test_iterated_divisibility(self):
        for p in (3,7,11,19):
            for n in range(1,81,4):
                r=inert_bound(n,p)
                self.assertEqual(r['derivative']%p**(n//p),0)

    def test_frobenius_odd_even(self):
        for p in (3,7,11,19):
            self.assertEqual(quadratic_frobenius(2,3,1,p,1),(2%p,-3%p))
            self.assertEqual(quadratic_frobenius(2,3,1,p,2),(2%p,3%p))
        self.assertEqual(quadratic_frobenius(2,1,23,5,3),(2,4))

    def test_fock(self):
        self.assertEqual(gaussian_term(1),1)
        self.assertEqual(gaussian_term(5),Q(6,5))
        self.assertEqual(gaussian_term(6),0)

    def test_no_promotion(self):
        r=inert_bound(9,3)
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for n in (True,-1,257):
            with self.assertRaises(ValueError): derivative(n)
        for p in (2,5,9,259):
            with self.assertRaises(ValueError): inert_bound(9,p)
        with self.assertRaises(ValueError): quadratic_frobenius(1,1,1,5,1)
        with self.assertRaises(ValueError): quadratic_frobenius(1,1,1,3,0)
