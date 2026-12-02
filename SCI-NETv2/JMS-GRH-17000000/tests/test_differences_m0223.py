"""Synthetic exact midpoint energy regressions."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from differences_m0223 import midpoint_energy as energy, forward_projection_bound as bound
from detrend_m0222 import detrend

class DifferenceTests(unittest.TestCase):
    def test_constant(self):
        self.assertEqual(energy([5]*8)['energy'],0)

    def test_two_cells(self):
        self.assertEqual(energy([0,1])['energy'],Q(1,2))

    def test_three_cells(self):
        self.assertEqual(energy([0,1,2])['energy'],1)
        self.assertEqual(energy([1,0,1])['energy'],3)

    def test_translation_and_scale(self):
        a=[1,-2,Q(1,3),4]
        self.assertEqual(energy([3*x+7 for x in a])['energy'],9*energy(a)['energy'])

    def test_independent_midpoint_partition(self):
        a=[1,-2,3,0,2]
        # A 2x2 subdivision of each endpoint cell: evaluate the two
        # diagonal subcells at their midpoint limits, and split the
        # two others if their midpoint crosses a unit-cell boundary.
        total=Q(0)
        for i in range(2*len(a)):
            for j in range(2*len(a)):
                k=(i+j)//4
                d=a[i//2]+a[j//2]-2*a[k]
                if (i+j)%4==3:
                    e=a[i//2]+a[j//2]-2*a[k+1]
                    total+=Q(d*d+e*e,32)
                else:
                    total+=Q(d*d,16)
        self.assertEqual(energy(a)['energy'],total)

    def test_projection_upper(self):
        for a in ([1,2,3],[1,-1,2,-2],[0,1],[1,0,1], [Q(1,3),0,5]):
            self.assertLessEqual(energy(a)['energy'],bound(len(a),detrend(a)['energy']))

    def test_fixed_shift_blindness(self):
        a=[1,-1]*4
        self.assertTrue(all(a[i+4]-2*a[i+2]+a[i]==0 for i in range(4)))
        self.assertGreater(energy(a)['energy'],0)

    def test_invalid_and_no_promotion(self):
        for a in ([],[0]*513):
            with self.assertRaises(ValueError): energy(a)
        with self.assertRaises(TypeError): energy([True])
        with self.assertRaises(ValueError): bound(0,1)
        with self.assertRaises(ValueError): bound(1,-1)
        r=energy([1])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')
