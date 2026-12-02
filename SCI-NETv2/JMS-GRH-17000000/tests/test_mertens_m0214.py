"""Bounded synthetic checks, no actual Xi or mollifier workload."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from mertens_m0214 import mertens_tail_bound as tail, mellin_energy_lower as energy


class MertensTests(unittest.TestCase):
    def test_tail_exact(self):
        r=tail(Q(1,2),1,0,2,4)
        self.assertEqual((r['cutoff'],r['upper']),(16,Q(3,2)))

    def test_tail_decay(self):
        a=tail(Q(1,2),Q(3,4),2,1,4)
        b=tail(Q(1,2),Q(3,4),2,1,8)
        self.assertEqual(b['upper'],a['upper']/2)
        self.assertEqual(b['cutoff'],4096)

    def test_tail_conjugation(self):
        self.assertEqual(tail(0,1,5,1,2),tail(0,1,-5,1,2))

    def test_zero_energy_bound(self):
        self.assertEqual(energy(Q(3,4),0,1,1)['lower'],0)

    def test_positive_energy_bound(self):
        self.assertEqual(energy(Q(3,4),1,1,Q(1,7))['lower'],Q(9,2))

    def test_near_pole_growth(self):
        a=energy(Q(3,4),1,1,Q(1,100))['lower']
        b=energy(Q(3,4),1,1,Q(1,1000))['lower']
        self.assertGreater(b,100*a)

    def test_no_promotion(self):
        for r in (tail(0,1,0,1,2),energy(Q(3,4),1,1,1)):
            for k in ('premises_verified','actual_xi_evaluated','universal_grh_verified','project_certified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ValueError): tail(1,1,0,1,2)
        with self.assertRaises(ValueError): tail(0,Q(1,65),0,1,2)
        with self.assertRaises(TypeError): tail(0,1,0,1,True)
        with self.assertRaises(ValueError): energy(Q(1,2),0,1,1)
        with self.assertRaises(ValueError): energy(Q(3,4),0,1,0)
        with self.assertRaises(TypeError): energy(0.75,0,1,1)

if __name__=='__main__': unittest.main()
