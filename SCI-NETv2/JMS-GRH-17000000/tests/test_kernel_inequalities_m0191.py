"""Exact synthetic tests for normalized moment inequalities and quantifiers."""
import sys
import unittest
from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from kernel_inequalities_m0191 import I, normalized_gamma, turan, cubic_discriminant, quantifier_fixture
from jensen_m0170 import root_certificate

class KernelTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalized_gamma([1,1,1]),list(map(I.point,[1,Q(1,2),Q(1,12)])))

    def test_turan_raw_equivalence(self):
        for k in range(6):
            a=[Q(1,2*j+1) for j in range(k+3)]
            r=turan(a,k)['gap'].lo
            rhs=(2*k+3)*a[k+1]**2-(2*k+1)*a[k]*a[k+2]
            self.assertEqual((r>0)-(r<0),(rhs>0)-(rhs<0))

    def test_turan_not_sufficient(self):
        a=[1,Q(1,3),Q(1,3),Q(1,3)]
        self.assertEqual(turan(a,0)['gap'],I.point(0))
        self.assertLess(cubic_discriminant(a,0)['discriminant'].hi,0)

    def test_cubic_sturm_crosscheck(self):
        for a in ([1,1,1,1],[1,Q(1,3),Q(1,3),Q(1,3)],[1,2,12,120],[1,2,3,4]):
            g=normalized_gamma(a)
            r=root_certificate([v.lo*comb(3,j) for j,v in enumerate(g)])
            c=cubic_discriminant(a,0)
            self.assertEqual(c['discriminant'].lo>=0,r['real_roots']==3)

    def test_repeated_cubic(self):
        a=[Q(factorial(2*k),factorial(k)) for k in range(4)]
        self.assertEqual(cubic_discriminant(a,0)['discriminant'],I.point(0))

    def test_interval_uncertainty(self):
        r=turan([1,I(Q(0),Q(2)),1],0)
        self.assertEqual(r['predicate'],'UNRESOLVED')

    def test_quantifier_gap(self):
        self.assertEqual(quantifier_fixture(2,0)['nonreal_roots'],2)
        for d in range(1,9):
            for n in (1,5):
                self.assertEqual(quantifier_fixture(d,n)['real_roots'],d)

    def test_no_promotion(self):
        r=cubic_discriminant([1,1,1,1],0)
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

    def test_invalid(self):
        with self.assertRaises(TypeError): turan([1,1,1],True)
        with self.assertRaises(ValueError): turan([1,1],0)
        with self.assertRaises(ValueError): normalized_gamma([0,1])
        with self.assertRaises(ValueError): cubic_discriminant([1,1,1,0],0)
        with self.assertRaises(TypeError): normalized_gamma([1,1.0])

if __name__=='__main__': unittest.main()
