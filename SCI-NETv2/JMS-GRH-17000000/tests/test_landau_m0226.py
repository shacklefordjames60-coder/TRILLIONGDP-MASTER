"""Bounded synthetic tests; no L-function zeros or theorem kernel checked."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from landau_m0226 import pole_residue as residue, exponent_margin as margin, prime_power_weight as weight

class LandauTests(unittest.TestCase):
    def test_real_residue(self):
        self.assertEqual(residue(Q(3,4),0,3,0,4)['real'],4)
        self.assertEqual(residue(Q(3,4),0,0,3,4)['real'],-4)

    def test_complex_residue(self):
        r=residue(Q(3,4),1,1,0,1)
        self.assertEqual((r['real'],r['imag']),(Q(304,425),Q(128,425)))

    def test_conjugation(self):
        a=residue(Q(3,4),2,3,1,5); b=residue(Q(3,4),-2,3,1,5)
        self.assertEqual((a['real'],a['imag']),(b['real'],-b['imag']))

    def test_pole_cancellation(self):
        r=residue(Q(3,4),7,2,2,4)
        self.assertEqual((r['real'],r['imag'],r['pole']),(0,0,False))

    def test_weight(self):
        for h in range(1,10):
            self.assertEqual(weight(1,h),0)
            self.assertEqual(weight(0,h),1)
            self.assertEqual(weight(-1,h),2 if h%2 else 0)

    def test_exponent_budget(self):
        self.assertEqual(margin(Q(1,10),Q(1,200))['margin'],Q(7,100))
        self.assertFalse(margin(Q(3,100),Q(1,200))['strict_margin'])
        self.assertFalse(margin(Q(1,100),Q(1,200))['strict_margin'])

    def test_no_promotion(self):
        for r in (residue(Q(3,4),0,1,0,1),margin(1,Q(1,200))):
            for k in ('premises_verified','project_certified','universal_grh_verified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ValueError): residue(1,0,1,0,1)
        with self.assertRaises(ValueError): residue(Q(3,4),0,-1,0,1)
        with self.assertRaises(TypeError): residue(Q(3,4),0,True,0,1)
        with self.assertRaises(ValueError): margin(1,Q(1,100))
        with self.assertRaises(ValueError): weight(2,1)
        with self.assertRaises(TypeError): weight(-1,True)
