import sys
import unittest
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from height_m0229 import factorial_valuation, log_rescaling, height_bound, _vp

class HeightTests(unittest.TestCase):
    def test_factorial(self):
        for p in (3,7,11,19):
            for n in range(1,60):
                self.assertEqual(factorial_valuation(n,p)[0],_vp(factorial(n),p))

    def test_digit_sum(self):
        self.assertEqual(factorial_valuation(80,3),(36,8))

    def test_odd_power_carry(self):
        self.assertEqual(log_rescaling(2,3)['log_coefficient_valuation'],-1)
        self.assertEqual(log_rescaling(20,3)['denominator_valuation'],4)

    def test_rescaled_coefficients(self):
        for p in (3,7,11,19,23):
            for k in range(257):
                self.assertGreaterEqual(log_rescaling(k,p)['scaled_valuation'],0)

    def test_height_improvement(self):
        self.assertEqual(height_bound(81,3)['rescaled_lower'],30)
        self.assertGreater(height_bound(81,3)['lower'],81//3)

    def test_derivatives(self):
        for p in (3,7,11,19):
            for n in range(1,100,4):
                r=height_bound(n,p)
                self.assertGreaterEqual(r['actual_valuation'],r['lower'])

    def test_zero_and_no_promotion(self):
        r=height_bound(8,3)
        self.assertIsNone(r['actual_valuation'])
        self.assertFalse(r['theta_bound_verified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for n,p in ((True,3),(0,3),(257,3),(9,5),(9,9)):
            with self.assertRaises(ValueError): height_bound(n,p)
        with self.assertRaises(ValueError): log_rescaling(-1,3)
        with self.assertRaises(ValueError): factorial_valuation(-1,3)
