"""Verify both APIs after preserving concurrent upstream source."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from detrend_m0222 import affine_fit, detrend, overlap_bounds, overlap_limits

class CompatibilityTests(unittest.TestCase):
    def test_projection_parity(self):
        for v in ([1],[0,1,2,3],[1,-2,Q(1,3),7]):
            a,b=affine_fit(v,2),detrend(v,2)
            self.assertEqual((a['intercept'],a['slope'],a['residual']),(b['intercept'],b['slope'],b['energy']))

    def test_overlap_parity(self):
        a,b=overlap_bounds(2,4,1,3),overlap_limits(2,4,1,3)
        self.assertEqual(a['slope_difference_squared'],b['slope_gap_squared'])
        self.assertEqual(a['intercept_difference_squared'],b['center_gap_squared']+b['center']**2*b['slope_gap_squared'])
