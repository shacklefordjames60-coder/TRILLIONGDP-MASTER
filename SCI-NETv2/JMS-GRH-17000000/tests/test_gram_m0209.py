"""Synthetic Gram tests and exact normalized-family obstruction."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gram_m0209 import log_ratio_bounds, normalized_floor, minimize_gram

class GramTests(unittest.TestCase):
    def test_log_enclosure(self):
        a,b=log_ratio_bounds(1)
        self.assertTrue(Q(69314718055,10**11)<a<b<Q(69314718057,10**11))

    def test_positive_floor(self):
        a,b=normalized_floor()
        self.assertTrue(Q(3909397,10**8)<a<b<Q(3909398,10**8))

    def test_additive_floor(self):
        self.assertGreater(normalized_floor(8)[0],normalized_floor(1)[1])

    def test_refinement(self):
        a,b=normalized_floor(4,2)
        c,d=normalized_floor(4,8)
        self.assertTrue(a<=c<=d<=b)

    def test_exact_minimizer(self):
        r=minimize_gram([[2,1],[1,2]],[1,1],1)
        self.assertEqual(r['coefficients'],[Q(1,3)]*2)
        self.assertEqual(r['minimum'],Q(1,3))

    def test_exact_representation(self):
        self.assertEqual(minimize_gram([[2]],[2],2)['minimum'],0)

    def test_invalid_gram(self):
        for matrix,b,n in [([[1,2],[0,1]],[1,1],1), ([[1,1],[1,1]],[1,1],1), ([[1]],[2],1)]:
            with self.assertRaises(ValueError): minimize_gram(matrix,b,n)
        with self.assertRaises(TypeError): minimize_gram([[1.0]],[1],1)

    def test_no_promotion(self):
        r=minimize_gram([[1]],[1],1)
        for k in ('premises_verified','actual_xi_evaluated','convergence_proved','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

if __name__=='__main__': unittest.main()
