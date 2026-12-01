"""Bounded exact Pade and rational identity fixtures."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from stieltjes_m0182 import pade, rational_identity as identity
from obstruction_m0181 import hidden_pair


class StieltjesTests(unittest.TestCase):
    def test_two_nodes(self):
        m=[1+2**(k+1) for k in range(7)]
        r=pade(m,2)
        self.assertEqual(r['numerator'],[3,4])
        self.assertEqual(r['denominator'],[1,3,2])
        self.assertTrue(r['extra_prefix_matches'])
        self.assertTrue(identity(r['numerator'],r['denominator'],[1,2],[1,2])['identity_verified'])

    def test_zero_node(self):
        r=pade([3,0],1)
        self.assertEqual(r['denominator'],[1])
        self.assertTrue(identity([3],[1],[0],[3])['identity_verified'])

    def test_singular(self):
        self.assertEqual(pade([1]*4,2)['predicate'],'UNRESOLVED_SINGULAR')

    def test_complex_pair(self):
        r=pade([2,0,-4,-8],2)
        self.assertEqual(r['denominator'],[1,2,2])
        self.assertFalse(identity(r['numerator'],r['denominator'],[1,2],[1,1])['identity_verified'])

    def test_prefix_not_global(self):
        m=hidden_pair(2)['moments']
        r=pade(m,2)
        self.assertEqual(r['predicate'],'EXACT_PREFIX_PADE')
        self.assertFalse(r['extra_prefix_matches'])
        self.assertFalse(r['universal_grh_verified'])

    def test_scaled_and_cancelled_identity(self):
        self.assertTrue(identity([2,2],[2,4,2],[1],[1])['identity_verified'])
        self.assertFalse(identity([2],[1,1],[1],[1])['identity_verified'])

    def test_no_promotion(self):
        r=identity([1],[1,1],[1],[1])
        for k in ('target_function_correspondence_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

    def test_invalid(self):
        for args in [([1,1],True),([1,1.0],1)]:
            with self.assertRaises(TypeError): pade(*args)
        with self.assertRaises(ValueError): pade([1],1)
        for x,w in [([-1],[1]),([1],[0]),([1,1],[1,1])]:
            with self.assertRaises(ValueError): identity([1],[1,1],x,w)
        with self.assertRaises(ValueError): identity([1],[0,1],[1],[1])

if __name__=='__main__': unittest.main()
