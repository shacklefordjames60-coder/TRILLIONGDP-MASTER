"""Finite exact checks for the explicit midpoint coercivity proof."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from coercivity_m0224 import hinge_residual, hinge_hs_squared, rational_constants, polynomial_k as k, polynomial_norm_squared as norm
from differences_m0223 import midpoint_energy
from detrend_m0222 import detrend

class CoercivityTests(unittest.TestCase):
    def test_hinge(self):
        self.assertEqual(hinge_residual(Q(1,2)),Q(1,192))
        self.assertEqual(hinge_residual(0),0)
        self.assertEqual(hinge_residual(1),0)
        for i in range(17):
            t=Q(i,16)
            self.assertEqual(hinge_residual(t),hinge_residual(1-t))

    def test_hilbert_schmidt(self):
        self.assertEqual(hinge_hs_squared(),Q(1,420))

    def test_constants(self):
        r=rational_constants()
        self.assertEqual(r['operator_gap_lower'],Q(9,400))
        self.assertEqual(r['energy_lower'],Q(9,1600))
        self.assertEqual(r['energy_upper'],6)

    def test_polynomial_operator(self):
        self.assertEqual(k([1]),(2,))
        self.assertEqual(k([0,1]),(Q(1,2),1))
        self.assertEqual(k([0,0,1]),(Q(1,6),Q(1,2),Q(1,2)))

    def test_k_squared_derivative_bound(self):
        for p in ([1],[1,2],[0,0,1],[1,-3,2,4],[0]*8+[1]):
            a=k(k(p))
            second=[a[i]*i*(i-1) for i in range(2,len(a))] or [0]
            self.assertLessEqual(norm(second),64*norm(p))

    def test_quadratic_trial(self):
        self.assertEqual(norm([Q(1,6),-1,1]),Q(1,180))
        self.assertEqual(Q(1,60)/norm([Q(1,6),-1,1]),3)

    def test_step_energy_comparison(self):
        r=rational_constants()
        for v in ([1,0],[0,1,2],[1,-1,2,-2],[Q(1,3),0,5],[7]*4):
            d=detrend(v)['energy']*len(v)
            a=midpoint_energy(v)['energy']
            self.assertLessEqual(r['energy_lower']*d,a)
            self.assertLessEqual(a,r['energy_upper']*d)

    def test_invalid_and_no_promotion(self):
        with self.assertRaises(ValueError): hinge_residual(-1)
        with self.assertRaises(TypeError): hinge_residual(0.5)
        with self.assertRaises(ValueError): k([])
        with self.assertRaises(TypeError): norm([True])
        r=rational_constants()
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')
