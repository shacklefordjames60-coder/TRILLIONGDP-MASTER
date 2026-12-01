"""Synthetic exact integration tests; no Xi coefficient workload."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from quadrature_m0175 import I, adaptive_moment as quad, add_xi_tails


class AdaptiveTests(unittest.TestCase):
    def test_constant(self):
        r=quad(lambda a,b:I.point(3),2,2,Q(1,100))
        self.assertEqual(r['integral'],I.point(Q(96,5)))
        self.assertEqual((r['cells'],r['calls']),(1,1))

    def test_linear(self):
        r=quad(lambda a,b:I(a,b),0,1,Q(1,64),64)
        self.assertEqual(r['predicate'],'CONDITIONAL_TOLERANCE_MET')
        self.assertEqual(r['integral'],I(Q(63,128),Q(65,128)))
        self.assertEqual(r['calls'],127)

    def test_weighted_quadratic(self):
        r=quad(lambda a,b:I(a*a,b*b),1,1,Q(1,32),256)
        self.assertEqual(r['predicate'],'CONDITIONAL_TOLERANCE_MET')
        self.assertTrue(r['integral'].lo<=Q(1,5)<=r['integral'].hi)

    def test_budget(self):
        r=quad(lambda a,b:I(a,b),0,1,Q(1,100),4)
        self.assertEqual(r['predicate'],'UNRESOLVED_CELL_BUDGET')
        self.assertEqual((r['cells'],r['calls']),(4,7))
        self.assertTrue(r['integral'].lo<=Q(1,2)<=r['integral'].hi)

    def test_inconsistent_child(self):
        def provider(a,b):
            return I(Q(0),Q(1)) if b-a==1 else I.point(2)
        r=quad(provider,0,1,Q(1,10))
        self.assertEqual(r['predicate'],'UNRESOLVED_PROVIDER')
        self.assertEqual(r['integral'],I(Q(0),Q(1)))

    def test_provider_error(self):
        def fail(a,b): raise RuntimeError('fixture failure')
        r=quad(fail,0,1,Q(1,10))
        self.assertIsNone(r['integral'])
        self.assertEqual(r['predicate'],'UNRESOLVED_PROVIDER')

    def test_negative_or_wrong_type(self):
        for provider in (lambda a,b:I.point(-1),lambda a,b:1):
            self.assertEqual(quad(provider,0,1,1)['predicate'],'UNRESOLVED_PROVIDER')

    def test_no_promotion(self):
        r=quad(lambda a,b:I.point(1),0,1,1)
        for k in ('premises_verified','project_certified','universal_grh_verified'):
            self.assertFalse(r[k])

    def test_tail_arithmetic(self):
        self.assertEqual(add_xi_tails(0,1,1,I.point(2)),I(Q(2),Q(16,5)))

    def test_invalid(self):
        f=lambda a,b:I.point(1)
        for args in [(True,1,1),(0,1.0,1),(0,1,True)]:
            with self.assertRaises(TypeError): quad(f,*args)
        for args in [(-1,1,1),(0,5,1),(0,1,0),(0,1,1,4097)]:
            with self.assertRaises(ValueError): quad(f,*args)

if __name__=='__main__': unittest.main()
