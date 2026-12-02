"""Exact bounded synthetic fixtures for sliding-window energy."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from fejer_m0218 import window_energy as energy, local_energy_upper as arc, perturbation_energy_upper as perturb

class FejerTests(unittest.TestCase):
    def test_unit_width(self):
        r=energy([1,-1,Q(1,2)],1)
        self.assertEqual(r['energy'],Q(9,4))
        self.assertEqual(r['off_diagonal'],0)

    def test_boundary_padding(self):
        r=energy([1,-1],2)
        self.assertEqual(r['windows'],(1,0,-1))
        self.assertEqual(r['energy'],2)

    def test_width_exceeds_support(self):
        self.assertEqual(energy([1,1],4)['windows'],(1,2,2,2,1))
        self.assertEqual(energy([1,1],4)['energy'],14)

    def test_direct_crosscheck(self):
        a=[1,0,-1,1,-1,1]
        for h in range(1,10):
            direct=sum(sum(a[i] for i in range(max(0,m),min(len(a),m+h)))**2
                       for m in range(1-h,len(a)))
            self.assertEqual(energy(a,h)['energy'],direct)

    def test_full_width_prefix(self):
        a=[1,1,-1,1]
        r=energy(a,len(a))
        self.assertGreaterEqual(r['energy'],sum(sum(a[:j])**2 for j in range(1,len(a)+1)))

    def test_arc_bound(self):
        self.assertEqual(arc(4,16)['upper'],Q(5,2))
        self.assertFalse(arc(4,16)['premises_verified'])

    def test_sparse_perturbation(self):
        a=[(-1)**i for i in range(32)]
        b=a[:]
        b[7:14]=[1]*7
        k=sum(x!=y for x,y in zip(a,b))
        for h in range(1,10):
            self.assertLessEqual(energy(b,h)['energy'],perturb(h,k,energy(a,h)['energy']))

    def test_invalid_and_no_promotion(self):
        with self.assertRaises(ValueError): energy([],1)
        with self.assertRaises(TypeError): energy([1],True)
        with self.assertRaises(TypeError): energy([0.5],1)
        with self.assertRaises(ValueError): arc(0,1)
        with self.assertRaises(ValueError): perturb(1,-1,1)
        r=energy([1],1)
        self.assertFalse(r['project_certified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertEqual(r['authorization'],'DISABLED')

if __name__=='__main__': unittest.main()
