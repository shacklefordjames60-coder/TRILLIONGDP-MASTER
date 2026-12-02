"""Exact synthetic determinant enclosure tests."""
import sys
import unittest
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from determinant_bounds_m0192 import I, determinant_enclosure as enc
from determinants_m0184 import determinant
from total_positivity_m0190 import minor_matrix

class BoundTests(unittest.TestCase):
    def test_exact(self):
        r=enc([[1,2],[3,4]])
        self.assertEqual(r['interval'],I.point(-2))
        self.assertEqual(r['predicate'],'CONDITIONAL_NEGATIVE')

    def test_positive(self):
        r=enc([[I(Q(59,10),Q(61,10)),14],[14,36]])
        self.assertGreater(r['interval'].lo,0)
        self.assertEqual(r['error'],5)

    def test_negative(self):
        r=enc([[I(Q(19,10),Q(21,10)),Q(3,2)],[Q(3,2),Q(1,2)]])
        self.assertLess(r['interval'].hi,0)

    def test_uncertain(self):
        self.assertEqual(enc([[I(Q(-1),Q(1))]])['predicate'],'UNRESOLVED')

    def test_all_corners(self):
        a=[[I(Q(-1),Q(2)),I(Q(2),Q(3)),I(Q(0),Q(1))],
           [I(Q(1),Q(2)),I(Q(-2),Q(1)),I(Q(3),Q(4))],
           [I(Q(-3),Q(-2)),I(Q(0),Q(2)),I(Q(1),Q(4))]]
        r=enc(a)['interval']
        for p in product(*[(v.lo,v.hi) for row in a for v in row]):
            d=determinant([p[i:i+3] for i in range(0,9,3)])
            self.assertTrue(r.lo<=d<=r.hi)

    def test_toeplitz(self):
        a=minor_matrix([1,I(Q(29,10),Q(31,10)),2],[0,1],[1,2])
        r=enc(a)['interval']
        for x in (Q(29,10),Q(3),Q(31,10)):
            self.assertTrue(r.lo<=x*x-2<=r.hi)

    def test_order_33(self):
        r=enc([[int(i==j) for j in range(33)] for i in range(33)])
        self.assertEqual(r['interval'],I.point(1))

    def test_no_promotion(self):
        r=enc([[1]])
        for k in ('premises_verified','actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

    def test_invalid(self):
        for a in ([],[[1,2]],[[1]*34]*34):
            with self.assertRaises(ValueError): enc(a)
        for a in ([[True]],[[1.0]]):
            with self.assertRaises(TypeError): enc(a)

if __name__=='__main__': unittest.main()
