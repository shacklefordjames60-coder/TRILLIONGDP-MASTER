"""M0.165 bounded mathematical fixtures, not a GRH proof."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from JMS_GRH_17000000_MASTER_M0158 import (
    Interval as I, _ReferenceMath as M, ExactComplex as C,
    _image_polygon_winding as winding,
)

class MathematicalObligations(unittest.TestCase):
    def test_001_interval(self):
        a, b = I(Q(-2), Q(3)), I(Q(4), Q(5))
        self.assertEqual(a*b, I(Q(-10), Q(15)))
        self.assertEqual(a.square(), I(Q(0), Q(9)))
        with self.assertRaises(ZeroDivisionError):
            a.reciprocal()

    def test_002_bernoulli(self):
        self.assertEqual([M.bernoulli(n) for n in range(7)],
                         [Q(1), Q(-1,2), Q(1,6), Q(0), Q(-1,30), Q(0), Q(1,42)])

    def test_003_zeta(self):
        # Independent integral comparison for a positive decreasing series.
        for s in (2,3,4):
            n=100
            partial=sum((Q(1,k**s) for k in range(1,n+1)), Q(0))
            lo=partial+Q(1,(s-1)*(n+1)**(s-1))
            hi=partial+Q(1,(s-1)*n**(s-1))
            result=M.zeta_integer(s,10,3)
            self.assertLessEqual(lo,result.lo)
            self.assertLessEqual(result.hi,hi)

    def test_004_log(self):
        # Independent alternating series for log(2); even/odd partial sums.
        lo=sum((Q((-1)**(k-1),k) for k in range(1,201)),Q(0))
        hi=lo+Q(1,201)
        r=M.log_interval(Q(2),12)
        self.assertLessEqual(lo,r.lo)
        self.assertLessEqual(r.hi,hi)
        self.assertEqual(M.log_interval(Q(1),3),I.point(0))

    def test_005_prime_power(self):
        self.assertEqual([M.von_mangoldt_prime_power(n) for n in (1,2,4,8,9,12,25,27,49)],
                         [None,2,2,2,3,None,5,3,7])

    def test_006_hecke(self):
        self.assertEqual(M.hecke23_eta(100),M.hecke23_product(100))
        self.assertEqual(M.hecke23_eta(100),M.hecke23_lattice(100))

    def test_007_newton(self):
        # Elementary symmetric coefficients for nodes 1,2,3.
        p=M.newton(list(map(I.point,[1,6,11,6])))
        self.assertEqual(p[1:],list(map(I.point,[6,14,36])))

    def test_008_hankel(self):
        p=list(map(I.point,[0,6,14,36]))
        h=M.hankel(p,2)
        self.assertEqual(M.determinant(h),I.point(20))
        self.assertEqual(M.positive_ldl(h).predicate,"FINITE_POSITIVE_DEFINITE")

    def test_009_jensen(self):
        self.assertEqual(M.jensen_quadratic(I.point(1),I.point(2),I.point(3)).predicate,
                         "DISTINCT_REAL_ROOTS")
        self.assertEqual(M.jensen_quadratic(I.point(1),I.point(1),I.point(4)).predicate,
                         "NONREAL_ROOTS")

    def test_010_rouche(self):
        self.assertEqual(M.rouche_simple(Q(1),Q(0),Q(1),Q(0)).predicate,"ONE_SIMPLE_ZERO")
        self.assertEqual(M.rouche_simple(Q(1),Q(1),Q(1),Q(0)).predicate,"UNRESOLVED")

    def test_011_winding(self):
        p=tuple(C(x,y) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)])
        self.assertEqual(winding(p),1)
        self.assertEqual(winding(p[::-1]),-1)
        self.assertEqual(winding(tuple(C(x,y) for x,y in [(2,2),(3,2),(3,3),(2,3)])),0)
        with self.assertRaises(ValueError):
            winding((C(-1,0),C(1,0),C(0,1)))

    def test_012_count(self):
        self.assertTrue(M.zero_count_complete(3,[1,2]))
        self.assertFalse(M.zero_count_complete(4,[1,2]))
        with self.assertRaises(ValueError):
            M.zero_count_complete(1,[0])

    def test_013_negative_witness(self):
        a=[[I.point(1),I.point(2)],[I.point(2),I.point(1)]]
        self.assertEqual(M.negative_witness(a,[Q(1),Q(-1)]).predicate,"NEGATIVE_HANKEL_WITNESS")

    def test_014_no_promotion(self):
        r=M.rouche_simple(Q(1),Q(0),Q(1),Q(0))
        self.assertFalse(r.input_evidence_verified)
        self.assertFalse(r.project_certified)
        self.assertFalse(r.universal_grh_verified)

if __name__ == "__main__":
    unittest.main()
