"""Bounded exact fixtures, not an independent proof of GRH."""
import sys
import unittest
from fractions import Fraction as Q
from math import comb
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from moments_m0171 import psd_hankel as psd, finite_stieltjes as st, finite_hausdorff as haus, atomic_uniqueness as atom


class MomentTests(unittest.TestCase):
    def test_singular_valid(self):
        self.assertTrue(psd([1,2,4,8,16],3))

    def test_zero_pivot_nonzero_row(self):
        self.assertFalse(psd([0,1,0],2))

    def test_negative_schur(self):
        self.assertFalse(psd([1,2,1],2))

    def test_zero_measure(self):
        self.assertEqual(st([0]*6,3)['predicate'],'FINITE_NECESSARY_CONDITIONS_PASS')

    def test_negative_node(self):
        r=st([1,-1,1,-1],2)
        self.assertTrue(r['ordinary']); self.assertFalse(r['shifted'])

    def test_positive_node(self):
        r=st([2**k for k in range(6)],3)
        self.assertTrue(r['ordinary'] and r['shifted'])
        self.assertFalse(r['infinite_existence_verified'])

    def test_hausdorff(self):
        self.assertTrue(haus([Q(1,k+1) for k in range(9)]))
        self.assertFalse(haus([1,2]))

    def test_hausdorff_prefix_not_sufficient(self):
        p=[1,Q(1,2),Q(1,10)]
        self.assertTrue(haus(p)); self.assertFalse(psd(p,2))

    def test_unique_atomic(self):
        p=[1+2**k for k in range(5)]
        r=atom(p,[1,2],[1,1]); self.assertTrue(r['unique_positive_real_measure_for_prefix'])
        self.assertTrue(r['nonnegative_support']); self.assertFalse(r['universal_grh_verified'])

    def test_atomic_mismatch_and_negative_support(self):
        self.assertEqual(atom([2,3,5,9,18],[1,2],[1,1])['predicate'],'MOMENT_MISMATCH')
        self.assertFalse(atom([1,-1,1],[-1],[1])['nonnegative_support'])

    def test_prefix_nonuniqueness(self):
        # Alternating binomial weights cancel every polynomial of degree < n.
        n=6
        a=[sum(Q(comb(n,j))*Q(j,n)**k for j in range(0,n+1,2)) for k in range(n+1)]
        b=[sum(Q(comb(n,j))*Q(j,n)**k for j in range(1,n+1,2)) for k in range(n+1)]
        self.assertEqual(a[:n],b[:n]); self.assertNotEqual(a[n],b[n])

    def test_invalid(self):
        with self.assertRaises(TypeError): psd([True],1)
        with self.assertRaises(ValueError): psd([1],2)
        with self.assertRaises(ValueError): atom([1,1],[1],[1])
        with self.assertRaises(ValueError): atom([1]*5,[1,1],[1,1])
        with self.assertRaises(ValueError): atom([1]*3,[1],[0])


if __name__=='__main__': unittest.main()
