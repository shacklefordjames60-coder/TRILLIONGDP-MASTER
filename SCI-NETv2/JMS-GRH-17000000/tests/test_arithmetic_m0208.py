"""Bounded rational reference fixtures; no zeta derivative workload."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from arithmetic_m0208 import fractional_energy as energy, hypothetical_zero_lower as witness


class ArithmeticTests(unittest.TestCase):
    def test_zero(self):
        r=energy([0],4)
        self.assertEqual((r['lower'],r['upper'],r['normalization']),(0,0,0))

    def test_linear_cell(self):
        r=energy([0,2],2)
        self.assertEqual((r['lower'],r['truncated_upper'],r['tail_upper']),(1,1,2))
        self.assertTrue(r['normalized'])

    def test_quadratic_cell(self):
        r=energy([1],2)
        self.assertEqual((r['lower'],r['truncated_upper'],r['tail_upper']),(Q(1,12),Q(1,3),Q(1,2)))

    def test_refinement(self):
        a=energy([2,-2],8,1)
        b=energy([2,-2],8,4)
        self.assertTrue(a['normalized'] and b['normalized'])
        self.assertLessEqual(a['lower'],b['lower'])
        self.assertGreaterEqual(a['upper'],b['upper'])

    def test_scaling(self):
        a,b=energy([1,-1],8),energy([3,-3],8)
        for k in ('lower','upper','tail_upper'):
            self.assertEqual(b[k],9*a[k])
        self.assertEqual(b['normalization'],3*a['normalization'])

    def test_witness(self):
        r=witness(Q(1,4),1)
        self.assertEqual(r['lower'],Q(8,17))
        self.assertFalse(r['zero_premise_verified'])

    def test_no_promotion(self):
        for r in (energy([1],2),witness(Q(1,4),1)):
            for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(TypeError): energy([True],2)
        with self.assertRaises(TypeError): energy([1],True)
        with self.assertRaises(ValueError): energy([],2)
        with self.assertRaises(ValueError): energy([1],513)
        with self.assertRaises(ValueError): witness(0,1)
        with self.assertRaises(ValueError): witness(Q(1,2),1)

if __name__=='__main__': unittest.main()
