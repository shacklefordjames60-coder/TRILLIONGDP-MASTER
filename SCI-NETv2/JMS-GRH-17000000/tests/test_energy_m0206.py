"""Exact synthetic energy and meromorphic-pole checks."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from energy_m0206 import weighted_prefix as prefix, pole_circle_energy as circle, pole_annulus_lower as annulus

class EnergyTests(unittest.TestCase):
    def test_constant(self):
        self.assertEqual(prefix([3],0)['upper'],Q(9,2))

    def test_telescoping(self):
        for n in (1,2,8,65):
            r=prefix([1]*n,1)
            self.assertEqual(r['lower'],1-Q(1,n+1))
            self.assertEqual(r['upper'],1)

    def test_positive_real_bound(self):
        r=prefix([3],6)
        self.assertEqual(r['upper'],Q(45,2))
        self.assertFalse(r['tail_premise_verified'])

    def test_prefix_without_tail(self):
        self.assertIsNone(prefix([1,2,3])['upper'])

    def test_circle_inside_and_outside(self):
        p=Q(1,2)
        self.assertEqual(circle(p,Q(1,4)),Q(16,3))
        self.assertEqual(circle(p,Q(3,4)),Q(16,5))
        self.assertLess(circle(p,Q(99,100)),2)
        # Taylor coefficients still give unbounded energy outside the pole.
        self.assertGreater(prefix([-2**(k+1) for k in range(20)])['lower'],1000000)

    def test_annulus_growth(self):
        a=annulus(Q(1,2),1,1,Q(1,4),1)
        b=annulus(Q(1,2),1,1,Q(1,4),100)
        self.assertEqual(a['lower'],Q(7,64))
        self.assertEqual(b['lower'],100*a['lower'])
        self.assertFalse(b['premises_verified'])

    def test_no_promotion(self):
        for r in (prefix([1],1),annulus(0,1,0,Q(1,2),1)):
            for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for a in ([],[1]*66):
            with self.assertRaises(ValueError): prefix(a)
        with self.assertRaises(TypeError): prefix([True])
        with self.assertRaises(ValueError): prefix([1],-1)
        with self.assertRaises(ValueError): circle(Q(1,2),Q(1,2))
        with self.assertRaises(ValueError): annulus(Q(1,2),1,3,Q(1,4),1)
        with self.assertRaises(TypeError): annulus(0,1,0,Q(1,2),True)

if __name__=='__main__': unittest.main()
