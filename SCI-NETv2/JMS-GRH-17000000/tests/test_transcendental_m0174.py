"""Exact arithmetic fixtures; no actual Xi integration or proof claim."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from transcendental_m0174 import I, outward, atan_inverse, pi_interval, exp_point, exp_interval, kernel_term_cell

class TranscendentalTests(unittest.TestCase):
    def test_rounding_signed(self):
        for x in (Q(1,3),Q(-1,3),Q(0)):
            r=outward(I.point(x))
            self.assertTrue(r.lo<=x<=r.hi)
            self.assertLessEqual(r.hi-r.lo,Q(1,2**80))

    def test_atan_brackets(self):
        self.assertEqual(atan_inverse(2,1),I(Q(11,24),Q(1,2)))
        a,b=atan_inverse(5,5),atan_inverse(5,6)
        self.assertTrue(a.lo<=b.lo<=b.hi<=a.hi)

    def test_pi(self):
        r=pi_interval()
        self.assertTrue(Q(314159265358979323846,10**20)<r.lo<=r.hi<Q(314159265358979323847,10**20))

    def test_exp_zero(self):
        self.assertEqual(exp_point(0),I.point(1))

    def test_exp_one(self):
        r=exp_point(1)
        self.assertTrue(Q(271828182845904523536,10**20)<r.lo<=r.hi<Q(271828182845904523537,10**20))

    def test_exp_reciprocal(self):
        for x in (Q(1,3),Q(3),Q(16),Q(255)):
            r=exp_point(x)*exp_point(-x)
            self.assertTrue(r.lo<=1<=r.hi)

    def test_exp_addition(self):
        a=exp_point(Q(1,3))*exp_point(Q(5,7))
        b=exp_point(Q(1,3)+Q(5,7))
        self.assertLessEqual(max(a.lo,b.lo),min(a.hi,b.hi))

    def test_negative_cutoff(self):
        self.assertEqual(exp_point(-1000),I(Q(0),Q(1,2**256)))

    def test_interval_monotonic(self):
        r=exp_interval(I(Q(-2),Q(2)))
        self.assertTrue(r.lo<=exp_point(0).lo<=r.hi)

    def test_kernel_cell(self):
        # One bounded term/cell fixture, not a coefficient computation.
        r=kernel_term_cell(1,0,Q(1,64))
        self.assertGreater(r.lo,0)
        for x in (Q(0),Q(1,128),Q(1,64)):
            p=kernel_term_cell(1,x,x)
            self.assertTrue(r.lo<=p.lo<=p.hi<=r.hi)
        self.assertLessEqual(r.hi,Q(2))

    def test_invalid(self):
        for x in (True,1.0):
            with self.assertRaises(TypeError): exp_point(x)
        with self.assertRaises(ValueError): exp_point(257)
        with self.assertRaises(ValueError): kernel_term_cell(1,1,0)
        with self.assertRaises(ValueError): kernel_term_cell(33,0,1)
        with self.assertRaises(TypeError): kernel_term_cell(True,0,1)

if __name__=='__main__': unittest.main()
