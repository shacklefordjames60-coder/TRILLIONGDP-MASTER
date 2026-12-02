"""Exact synthetic tests for the positive-real germ criterion."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from positive_real_m0203 import cayley_germ as germ, caratheodory_prefix as check

class PositiveRealTests(unittest.TestCase):
    def test_boundary_zero(self):
        self.assertEqual(germ([0,1],5),[1,-2,2,-2,2])
        self.assertEqual(check(germ([0,1],12))['predicate'],'FINITE_PSD')

    def test_imaginary_pair(self):
        self.assertEqual(germ([1,0,1],5),[1,0,-2,0,2])
        self.assertEqual(check(germ([1,0,1],12))['predicate'],'FINITE_PSD')

    def test_off_axis(self):
        a=germ([Q(-1,4),0,1],8)
        self.assertEqual(a[0],Q(8,3))
        self.assertEqual(check(a)['predicate'],'FINITE_OBSTRUCTION')
        self.assertFalse(check(a)['coefficient_bound'])

    def test_constant(self):
        self.assertEqual(germ([5],4),[0]*4)
        self.assertEqual(check([0]*4)['predicate'],'FINITE_PSD')
        self.assertEqual(check([0,1])['predicate'],'FINITE_OBSTRUCTION')

    def test_finite_not_global(self):
        self.assertEqual(check([1,0,0])['predicate'],'FINITE_PSD')
        self.assertEqual(check([1,0,0,3])['predicate'],'FINITE_OBSTRUCTION')

    def test_pairwise_bound_insufficient(self):
        r=check([1,2,-2])
        self.assertTrue(r['coefficient_bound'])
        self.assertEqual(r['predicate'],'FINITE_OBSTRUCTION')

    def test_no_promotion(self):
        r=check([1,0])
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

    def test_invalid(self):
        for p in ([],[1,0],[-1,1]):
            with self.assertRaises(ValueError): germ(p,3)
        with self.assertRaises(TypeError): germ([1],True)
        with self.assertRaises(TypeError): check([1,1.0])
        with self.assertRaises(ValueError): check([1]*66)

if __name__=='__main__': unittest.main()
