import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from interval_m0244 import supported, bernstein_coefficients, certify


def moments(atoms,n):
    return [sum((w*x**k for x,w in atoms),Q(0)) for k in range(n+1)]


class IntervalTests(unittest.TestCase):
    def test_sharp_uniform(self):
        m=[1,Q(1,2),Q(1,3)]
        y=moments([(Q(1,3),Q(3,8)),(Q(2,3),Q(3,8))],2)
        r=certify(m,Q(1,3),Q(2,3),y,[0,Q(9,2),Q(-9,2)])
        self.assertEqual((r['lower'],r['upper'],r['optimal']),(Q(3,4),Q(3,4),True))

    def test_nonoptimal(self):
        r=certify([1,Q(1,2)],Q(1,3),Q(2,3),[0,0],[1])
        self.assertEqual((r['lower'],r['upper'],r['gap'],r['optimal']),(0,1,1,False))

    def test_full_interval(self):
        self.assertTrue(certify([1,Q(1,2)],0,1,[1,Q(1,2)],[1])['optimal'])

    def test_singleton(self):
        self.assertTrue(supported([2,1,Q(1,2)],Q(1,2),Q(1,2)))
        self.assertFalse(supported([2,1,1],Q(1,2),Q(1,2)))
        self.assertTrue(certify([2,1,Q(1,2)],Q(1,2),Q(1,2),[2,1,Q(1,2)],[1])['optimal'])

    def test_affine_support(self):
        m=moments([(Q(1,3),Q(1)),(Q(2,3),Q(1))],5)
        self.assertTrue(supported(m,Q(1,3),Q(2,3)))
        self.assertFalse(supported(m,Q(2,5),Q(3,5)))

    def test_bernstein(self):
        self.assertEqual(bernstein_coefficients([0,1,-1],0,1),(0,Q(1,2),0))
        self.assertEqual(bernstein_coefficients([-1,Q(9,2),Q(-9,2)],Q(1,3),Q(2,3)),(0,Q(1,4),0))
        self.assertEqual(bernstein_coefficients([1,-2,1],1,1),(0,0,0))

    def test_infeasible_primal(self):
        with self.assertRaises(ValueError): certify([1,Q(1,2)],0,1,[2,1],[1])
        with self.assertRaises(ValueError): certify([1,Q(1,2)],0,Q(1,4),[1,Q(1,2)],[1])

    def test_bad_dual(self):
        with self.assertRaises(ValueError): certify([1,Q(1,2)],0,1,[0,0],[Q(1,2)])
        with self.assertRaises(ValueError): certify([1,Q(1,2)],Q(1,2),1,[0,0],[-1,4])

    def test_sufficient_not_necessary(self):
        # p=1+(x-1/2)^2 is a valid majorant, but its degree-2
        # Bernstein coefficient for p-1 at the middle is negative.
        with self.assertRaises(ValueError): certify([1,Q(1,2),Q(1,3)],0,1,[0,0,0],[Q(5,4),-1,1])

    def test_invalid_and_flags(self):
        with self.assertRaises(ValueError): supported([1],1,0)
        with self.assertRaises(TypeError): supported([True],0,1)
        with self.assertRaises(ValueError): certify([1],0,1,[1,1],[1])
        r=certify([0],0,1,[0],[1])
        self.assertTrue(r['optimal'])
        self.assertFalse(r['actual_xi_evaluated'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')
