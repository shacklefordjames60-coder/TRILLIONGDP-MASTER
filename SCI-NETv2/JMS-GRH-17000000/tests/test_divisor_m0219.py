"""Bounded divisor and covariance checks; not a production workload."""
import sys
import unittest
from fractions import Fraction as Q
from math import isqrt,lcm
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from divisor_m0219 import divisor_decomposition as decomp, periodic_covariance as cov, period_variance as var

class DivisorTests(unittest.TestCase):
    def test_general_decomposition(self):
        for x in range(1,30):
            for u in (1,isqrt(x),x):
                for v in (1,isqrt(x),x):
                    r=decomp(x,u,v)
                    self.assertEqual(r['total'],r['small']-r['type_i']+r['type_ii'])

    def test_hyperbola(self):
        for x in range(1,129):
            self.assertEqual(decomp(x,isqrt(x),isqrt(x))['type_ii'],0)

    def test_nonzero_type_ii(self):
        self.assertEqual(decomp(4,1,1)['type_ii'],1)

    def test_covariance_quadrature(self):
        for q,r in ((1,1),(2,3),(4,6),(5,7),(8,8)):
            p=lcm(q,r)
            total=Q(0)
            for k in range(p):
                def f(t):
                    return (t/q-k//q-Q(1,2))*(t/r-k//r-Q(1,2))
                total+=(f(Q(k))+4*f(Q(2*k+1,2))+f(Q(k+1)))/6
            self.assertEqual(total/p,cov(q,r))

    def test_variance(self):
        self.assertEqual(var([1])['variance'],Q(1,12))
        self.assertEqual(var([1,-1])['variance'],Q(1,12))
        self.assertEqual(var([0,0])['variance'],0)

    def test_period_upper(self):
        for n in (1,4,16,32,64):
            r=var([1]*n)
            self.assertLessEqual(r['variance'],r['upper'])

    def test_no_promotion(self):
        r=var([1,2])
        for k in ('local_interval_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(TypeError): decomp(True,1,1)
        with self.assertRaises(ValueError): decomp(129,1,1)
        with self.assertRaises(TypeError): cov(1,True)
        with self.assertRaises(ValueError): cov(0,1)
        with self.assertRaises(ValueError): var([])
        with self.assertRaises(TypeError): var([1.0])

if __name__=='__main__': unittest.main()
