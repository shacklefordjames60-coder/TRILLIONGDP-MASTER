"""Exact synthetic S-fraction regressions."""
import sys
import unittest
from fractions import Fraction as Q
from math import comb
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from continued_fraction_m0183 import extract, reconstruct
from obstruction_m0181 import hidden_pair


class ContinuedFractionTests(unittest.TestCase):
    def test_two_nodes(self):
        m=[1+2**(k+1) for k in range(9)]
        r=extract(m)
        self.assertEqual(r['coefficients'],[Q(5,3),Q(2,15),Q(6,5)])
        self.assertEqual(r['predicate'],'TERMINATION_COMPATIBLE_PREFIX')
        self.assertEqual(reconstruct(r['mass'],r['coefficients'],9),m)

    def test_catalan(self):
        m=[comb(2*k,k)//(k+1) for k in range(13)]
        r=extract(m)
        self.assertEqual(r['coefficients'],[1]*12)
        self.assertEqual(r['predicate'],'POSITIVE_PREFIX')

    def test_negative(self):
        r=extract([2,Q(3,2),Q(1,2)])
        self.assertEqual(r['coefficients'],[Q(3,4),Q(-5,12)])
        self.assertEqual(r['predicate'],'NEGATIVE_COEFFICIENT')

    def test_zero_pivot(self):
        self.assertEqual(extract([1,0,1])['predicate'],'UNRESOLVED_ZERO_PIVOT')
        self.assertEqual(extract([3,0,0])['predicate'],'TERMINATION_COMPATIBLE_PREFIX')

    def test_mass(self):
        self.assertEqual(extract([0,0])['predicate'],'ZERO_PREFIX')
        for m in ([0,1],[-1,0]):
            self.assertEqual(extract(m)['predicate'],'MASS_OBSTRUCTION')

    def test_hidden_pair(self):
        m=hidden_pair(3)['moments']
        self.assertEqual(extract(m[:6])['predicate'],'POSITIVE_PREFIX')
        self.assertEqual(extract(m)['predicate'],'NEGATIVE_COEFFICIENT')

    def test_roundtrip(self):
        a=[Q(1,3),Q(2,5),Q(7,11),Q(1,2)]
        r=extract(reconstruct(2,a,10))
        self.assertEqual(r['coefficients'],a)

    def test_no_promotion(self):
        r=extract([1,1])
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for m in ([],[1]*66):
            with self.assertRaises(ValueError): extract(m)
        for m in ([True],[1,1.0]):
            with self.assertRaises(TypeError): extract(m)
        with self.assertRaises(TypeError): reconstruct(1,[1],True)
        with self.assertRaises(ValueError): reconstruct(1,[1],66)

if __name__=='__main__': unittest.main()
