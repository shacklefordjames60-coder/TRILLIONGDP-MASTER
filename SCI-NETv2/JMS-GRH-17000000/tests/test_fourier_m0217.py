"""Exact synthetic Fourier-energy fixtures."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from fourier_m0217 import abel_energy as energy, high_arc_bound as high, localized_bound as local


class FourierTests(unittest.TestCase):
    def test_single_step(self):
        r=energy([1],Q(1,2))
        self.assertEqual((r['prefix'],r['constant_tail'],r['energy']),(Q(1,4),Q(1,12),Q(1,3)))

    def test_cancellation(self):
        r=energy([1,-1],Q(1,2))
        self.assertEqual((r['constant_tail'],r['energy']),(0,Q(1,4)))

    def test_signed_fixture(self):
        r=energy([1,1,-1,0],Q(1,2))
        self.assertEqual(r['energy'],Q(25,48))
        self.assertEqual(energy([-1,-1,1,0],Q(1,2)),r)

    def test_zero(self):
        self.assertEqual(energy([1,1],0)['energy'],0)
        self.assertEqual(energy([0]*8,Q(3,4))['energy'],0)

    def test_high_arc(self):
        self.assertEqual(high(Q(3,4),Q(1,4)),Q(3,7))
        self.assertEqual(high(Q(3,4),Q(1,16)),Q(12,7))

    def test_local_scaling(self):
        for r in (Q(3,4),Q(7,8),Q(99,100)):
            self.assertLessEqual(local(r)['high_arc_upper'],1/(8*(1-r)**2))

    def test_no_promotion(self):
        r=local(Q(3,4))
        for k in ('low_arc_verified','actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for steps,r in (([],0),([2],0),([1],1),([0]*129,0)):
            with self.assertRaises(ValueError): energy(steps,r)
        with self.assertRaises(TypeError): energy([True],0)
        with self.assertRaises(TypeError): energy([1],0.5)
        with self.assertRaises(ValueError): high(Q(1,2),0)
        with self.assertRaises(ValueError): local(Q(1,2))

if __name__=='__main__': unittest.main()
