"""Synthetic exact regression checks; no arithmetic-geometric theorem replay."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gram_bridge_m0227 import determinant as det, gram_bounds as gram, cancellation_bound as cancel

class GramBridgeTests(unittest.TestCase):
    def test_det_pivot(self):
        self.assertEqual(det([[0,2],[3,4]]),-6)
        self.assertEqual(det([[1,2],[2,4]]),0)

    def test_rectangular_gram(self):
        r=gram([[1,0],[0,1],[1,1]])
        self.assertEqual((r['determinant'],r['lower'],r['upper']),(3,1,4))

    def test_denominator_sharp(self):
        r=gram([[Q(1,3),0],[0,Q(1,3)]])
        self.assertEqual(r['determinant'],Q(1,81))
        self.assertEqual(r['lower'],r['determinant'])

    def test_basis_change(self):
        a=gram([[1,0],[0,1],[1,1]])['determinant']
        b=gram([[2,1],[0,3],[2,4]])['determinant']
        self.assertEqual(b,36*a)

    def test_rank_deficient(self):
        r=gram([[1,2],[2,4]])
        self.assertEqual(r['lower'],0)
        self.assertFalse(r['full_rank'])

    def test_cancellation(self):
        r=cancel(10,8,2,100,5,3)
        self.assertEqual(r['remainder_upper'],Q(-1,4))
        self.assertEqual(r['relaxed_upper'],Q(49,4))
        self.assertLessEqual(r['relaxed_upper'],(7*5+4*Q(3,10))/2)

    def test_full_rank_cancellation(self):
        r=cancel(10,10,2,100,5,3)
        self.assertEqual(r['remainder_upper'],Q(103,10))
        self.assertEqual(r['remainder_upper'],r['relaxed_upper'])
        self.assertFalse(r['premises_verified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ValueError): det([[1,2]])
        with self.assertRaises(ValueError): gram([[1,2],[1]])
        with self.assertRaises(TypeError): gram([[True]])
        with self.assertRaises(ValueError): cancel(2,3,1,1,1,1)
        with self.assertRaises(ValueError): cancel(2,1,0,1,1,1)
        with self.assertRaises(ValueError): cancel(2,1,1,1,-1,1)
