"""Synthetic exact ridge and enclosure checks."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from regularized_m0212 import ridge_bounds as bounds
from gram_m0209 import minimize_gram

class RidgeTests(unittest.TestCase):
    def test_exact_candidate(self):
        r=bounds([[2]],[1],[[0]],[0],[Q(1,3)],1)
        self.assertEqual((r['lower'],r['upper']), (Q(2,3),Q(2,3)))
        self.assertEqual(r['residual_squared_upper'],0)

    def test_inexact_candidate(self):
        r=bounds([[2]],[1],[[0]],[0],[Q(1,4)],1)
        self.assertTrue(r['lower']<=Q(2,3)<=r['upper'])
        self.assertEqual(r['residual_squared_upper'],Q(1,16))

    def test_uncertain_entries(self):
        r=bounds([[2]],[1],[[Q(1,10)]],[Q(1,10)],[Q(1,3)],1)
        for m in (Q(19,10),Q(21,10)):
            for b in (Q(9,10),Q(11,10)):
                exact=1-b*b/(m+1)
                self.assertTrue(r['lower']<=exact<=r['upper'])

    def test_correlated_crosscheck(self):
        m=[[2,1],[1,2]]; b=[1,1]; eps=Q(1,2)
        r=minimize_gram([[Q(5,2),1],[1,Q(5,2)]],b,1)
        v=bounds(m,b,[[0,0],[0,0]],[0,0],r['coefficients'],eps)
        self.assertEqual(v['lower'],r['minimum'])
        self.assertEqual(v['upper'],r['minimum'])

    def test_semidefinite(self):
        r=bounds([[1,1],[1,1]],[1,1],[[0,0],[0,0]],[0,0],[Q(1,3)]*2,1)
        self.assertEqual((r['lower'],r['upper']),(Q(1,3),Q(1,3)))

    def test_zero_candidate(self):
        r=bounds([[1]],[1],[[0]],[0],[0],Q(1,2))
        self.assertEqual((r['lower'],r['upper']),(0,1))

    def test_no_promotion(self):
        r=bounds([[1]],[1],[[0]],[0],[0],1)
        for k in ('premises_verified','actual_xi_evaluated','convergence_proved','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ValueError): bounds([[1]],[1],[[0]],[0],[0],0)
        with self.assertRaises(ValueError): bounds([[1]],[1],[[-1]],[0],[0],1)
        with self.assertRaises(ValueError): bounds([[1,2],[0,1]],[1,1],[[0,0],[0,0]],[0,0],[0,0],1)
        with self.assertRaises(TypeError): bounds([[1.0]],[1],[[0]],[0],[0],1)

if __name__=='__main__': unittest.main()
