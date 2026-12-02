"""Exact synthetic tests for reduced-frequency mass and separation."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from rational_m0220 import jordan_ratio as ratio, denominator_energy as energy, separated_band as band

class RationalTests(unittest.TestCase):
    def test_jordan_ratio(self):
        self.assertEqual(ratio(1),1)
        self.assertEqual(ratio(12),Q(2,3))
        self.assertEqual(ratio(25),Q(24,25))

    def test_grouped_amplitudes(self):
        r=energy([1,2])
        self.assertEqual(r['amplitudes'],(2,2))
        self.assertEqual(r['masses'],(Q(1,3),Q(1,4)))
        self.assertEqual(r['total'],Q(7,12))

    def test_frequency_cancellation(self):
        r=energy([1,-2])
        self.assertEqual(r['amplitudes'],(0,-2))
        self.assertEqual(r['total'],Q(1,4))

    def test_signed_covariance(self):
        for c in ([1,-1,1],[2,0,-3,4],[Q(1,3),Q(-2,5),0,1],[0]*8):
            r=energy(c)
            self.assertEqual(sum(r['masses']),r['total'])
            self.assertTrue(all(v>=0 for v in r['masses']))

    def test_split(self):
        r=band([1,2],1,10)
        self.assertEqual(r['low_interval_upper'],Q(11,3))
        self.assertEqual(r['high_interval_upper'],Q(7,2))

    def test_full_band(self):
        r=band([1,2],2,10)
        self.assertEqual(r['low_interval_upper'],Q(49,6))
        self.assertEqual(r['high_interval_upper'],0)

    def test_no_promotion(self):
        r=band([1],1,1)
        for k in ('full_interval_target_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for b in (0,513):
            with self.assertRaises(ValueError): ratio(b)
        with self.assertRaises(TypeError): ratio(True)
        with self.assertRaises(ValueError): energy([])
        with self.assertRaises(TypeError): energy([1.0])
        with self.assertRaises(ValueError): band([1],2,1)
        with self.assertRaises(ValueError): band([1],1,0)

if __name__=='__main__': unittest.main()
