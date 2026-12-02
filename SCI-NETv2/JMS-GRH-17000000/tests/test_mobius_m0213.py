"""Bounded arithmetic identities, not actual mollifier workloads."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from mobius_m0213 import mobius_prefix as mu, floor_identity, diagonal_local_bound as local, absolute_l2_tail_squared as tail

class MobiusTests(unittest.TestCase):
    def test_values(self):
        self.assertEqual(mu(12),[0,1,-1,-1,0,-1,1,-1,0,0,1,-1,0])

    def test_divisor_identity(self):
        a=mu(128)
        for k in range(1,129):
            self.assertEqual(sum(a[n] for n in range(1,k+1) if k%n==0),int(k==1))

    def test_floor_identity(self):
        for k in range(1,65):
            self.assertEqual(floor_identity(Q(2*k+1,2)),1)

    def test_local_bound(self):
        self.assertEqual(local(2,2)['upper'],5)
        self.assertEqual(local(8,1)['upper'],Q(1,16))

    def test_local_decay(self):
        self.assertEqual(local(32,16)['upper'],local(8,16)['upper']/16)

    def test_absolute_tail(self):
        self.assertEqual(tail(2,8),Q(1,8))
        self.assertEqual(tail(2,16),tail(2,8)/4)

    def test_no_promotion(self):
        r=local(8,16)
        for k in ('small_x_tail_verified','actual_xi_evaluated','convergence_proved','project_certified'):
            self.assertFalse(r[k])
        self.assertTrue(r['local_only'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(TypeError): mu(True)
        with self.assertRaises(ValueError): mu(513)
        with self.assertRaises(ValueError): floor_identity(Q(1,2))
        with self.assertRaises(ValueError): local(2,17)
        with self.assertRaises(TypeError): local(2,1.0)
        with self.assertRaises(ValueError): tail(0,2)

if __name__=='__main__': unittest.main()
