"""Exact local integration and coherent-band obstruction tests."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from interference_m0221 import local_energy as energy, coherent_band_lower as lower
from rational_m0220 import denominator_energy

class InterferenceTests(unittest.TestCase):
    def test_single_period(self):
        self.assertEqual(energy([1],0,1)['energy'],Q(1,12))

    def test_fractional_interval(self):
        self.assertEqual(energy([1],Q(1,4),Q(3,4))['energy'],Q(1,96))

    def test_jump(self):
        self.assertEqual(energy([1],Q(3,4),Q(5,4))['energy'],Q(7,96))

    def test_period_crosscheck(self):
        for c in ([1,2], [1,-2,3], [Q(1,3),0,-1,2]):
            self.assertEqual(energy(c,0,12)['energy'],12*denominator_energy(c)['total'])

    def test_additivity(self):
        c=[1,-2,Q(1,3)]
        a,b,d=Q(1,3),Q(7,2),Q(19,3)
        self.assertEqual(energy(c,a,d)['energy'],energy(c,a,b)['energy']+energy(c,b,d)['energy'])

    def test_coherent_band(self):
        for q in (16,32,64):
            c=[0]*(7*q//8)+[1]*(q//8)
            self.assertGreaterEqual(energy(c,q,2*q)['energy'],lower(q))
            self.assertGreaterEqual(energy(c,q,Q(17*q,16))['energy'],lower(q))

    def test_zero_and_no_promotion(self):
        r=energy([0,0],0,2)
        self.assertEqual(r['energy'],0)
        self.assertFalse(r['project_certified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for c,a,b in (([],0,1),([1],1,1),([1],-1,1),([1],0,513),([0]*65,0,1)):
            with self.assertRaises(ValueError): energy(c,a,b)
        with self.assertRaises(TypeError): energy([1.0],0,1)
        with self.assertRaises(TypeError): lower(True)
        with self.assertRaises(ValueError): lower(17)

if __name__=='__main__': unittest.main()
