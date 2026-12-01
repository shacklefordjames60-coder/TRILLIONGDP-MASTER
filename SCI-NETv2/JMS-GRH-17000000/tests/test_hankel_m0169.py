"""Exact bounded mathematical fixtures, not a universal theorem proof."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from hankel_m0169 import hankel_certificate as cert, tail_adjusted_certificate as tail


class HankelTests(unittest.TestCase):
    def test_two_nodes(self):
        r = cert([0,6,14,36],2)
        self.assertEqual(r['leading_minors'],[6,20])
        self.assertEqual(r['eigenvalue_lower'],Q(10,21))

    def test_three_nodes_vandermonde(self):
        p = [sum(x**k for x in (1,2,3)) for k in range(6)]
        r = cert(p,3)
        self.assertEqual(r['determinant'],24)
        self.assertGreater(r['eigenvalue_lower'],0)

    def test_singular(self):
        self.assertEqual(cert([1,2,4],2,0)['predicate'],'UNRESOLVED')

    def test_indefinite(self):
        r = cert([1,2,1],2,0)
        self.assertEqual(r['leading_minors'],[1,-3])
        self.assertIsNone(r['eigenvalue_lower'])

    def test_zero_pivot(self):
        self.assertEqual(cert([0,1,0],2,0)['predicate'],'UNRESOLVED')

    def test_singleton(self):
        self.assertEqual(cert([0,Q(3,7)],1)['eigenvalue_lower'],Q(3,7))

    def test_tail(self):
        r = tail([0,6,14,36],2,1,Q(1,10),Q(1,2))
        self.assertEqual(r['margin'],Q(10,21)-Q(1,8))
        self.assertEqual(r['predicate'],'CONDITIONAL_FINITE_POSITIVITY')
        self.assertEqual(tail([0,6,14,36],2,1,1,1)['predicate'],'UNRESOLVED')
        for k in ('premises_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

    def test_invalid(self):
        for args in [([1,2,3],True,0),([1,2,3],1,False),([1.0],1,0),([True],1,0)]:
            with self.assertRaises(TypeError): cert(*args)
        for args in [([1],2,0),([1],0,0),([1],33,0),([1],1,-1)]:
            with self.assertRaises(ValueError): cert(*args)

    def test_finite_not_universal(self):
        p = [1+2**k+Q(1,1000)*(-4)**k for k in range(12)]
        self.assertEqual(cert(p,2)['predicate'],'EXACT_FINITE_POSITIVE_DEFINITE')
        self.assertEqual(cert(p,1,11)['predicate'],'UNRESOLVED')


if __name__ == '__main__': unittest.main()
