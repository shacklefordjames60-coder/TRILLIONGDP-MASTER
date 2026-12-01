"""Exact synthetic root-count regression, not a proof of GRH."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from jensen_m0170 import root_certificate as roots, jensen_certificate as jensen


class JensenTests(unittest.TestCase):
    def test_three_real(self):
        r=roots([-6,11,-6,1])
        self.assertEqual((r['real_roots'],r['distinct_real_roots']), (3,3))

    def test_repeated_real(self):
        r=roots([1,-4,6,-4,1])
        self.assertEqual((r['real_roots'],r['distinct_real_roots']), (4,1))

    def test_nonreal_pair(self):
        self.assertEqual(roots([1,0,1])['nonreal_roots'],2)

    def test_repeated_nonreal(self):
        self.assertEqual(roots([1,0,2,0,1])['nonreal_roots'],4)

    def test_mixed_repeated(self):
        r=roots([1,-2,2,-2,1])
        self.assertEqual((r['real_roots'],r['distinct_real_roots'],r['nonreal_roots']), (2,1,2))

    def test_zero_root(self):
        self.assertEqual(roots([0,0,1])['real_roots'],2)

    def test_constant_and_trim(self):
        self.assertEqual(roots([2])['degree'],0)
        self.assertEqual(roots([1,1,0])['degree'],1)

    def test_jensen_hyperbolic(self):
        r=jensen([1,1,Q(1,2),Q(1,6)],3)
        self.assertEqual(r['coefficients'],[1,3,3,1])
        self.assertEqual(r['real_roots'],3)
        for k in ('premises_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

    def test_jensen_nonreal(self):
        self.assertEqual(jensen([1,1,1],2)['nonreal_roots'],2)

    def test_shift(self):
        self.assertEqual(jensen([99,1,Q(1,2),Q(1,6)],2,1)['coefficients'],[1,2,1])

    def test_invalid(self):
        for p in ([],[0],[0]*34):
            with self.assertRaises(ValueError): roots(p)
        for p in ([True,1],[1,0.5]):
            with self.assertRaises(TypeError): roots(p)
        for args in [([1,1],True,0),([1,1],1,False)]:
            with self.assertRaises(TypeError): jensen(*args)
        for args in [([1,0],1,0),([1],2,0),([1,1],0,0)]:
            with self.assertRaises(ValueError): jensen(*args)


if __name__ == '__main__': unittest.main()
