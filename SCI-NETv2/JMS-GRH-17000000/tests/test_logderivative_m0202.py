"""Exact synthetic checks of local logarithmic derivative geometry."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
from logderivative_m0202 import pair_real_part as pair, integrated_pair_units_pi as mass, local_negative_witness as witness


class LogDerivativeTests(unittest.TestCase):
    def test_direct_sum(self):
        for h in (Q(1,8), Q(1,4), Q(3,8), Q(1)):
            for d in (Q(0), Q(1,3)):
                for v in (Q(0), Q(1,8), Q(-2)):
                    direct = (h-d)/((h-d)**2+v*v)+(h+d)/((h+d)**2+v*v)
                    self.assertEqual(pair(h,d,v),direct)

    def test_negative_and_positive(self):
        self.assertEqual(pair(Q(1,4),Q(1,3),0),Q(-72,7))
        self.assertGreater(pair(Q(1,4),Q(1,3),1),0)

    def test_boundary(self):
        self.assertEqual(pair(Q(3,16),Q(5,16),Q(1,4)),0)

    def test_average_can_hide_negative(self):
        self.assertEqual(mass(Q(1,4),Q(1,3)),0)
        self.assertEqual(mass(Q(3,4),Q(1,3)),2)
        self.assertLess(pair(Q(1,4),Q(1,3),0),0)
        self.assertGreater(pair(Q(1,4),Q(1,3),2),0)

    def test_local_witness(self):
        for m in (1,2,10):
            for b in (0,1,1000):
                r=witness(Q(1,3),Q(1,8),m,b)
                self.assertTrue(0<r['h']<Q(1,3))
                self.assertLess(r['step'],Q(1,8))
                self.assertLess(r['real_part_upper'],0)
                self.assertEqual(r['real_part_upper'],-m/r['step']+b)

    def test_no_promotion(self):
        r=witness(Q(1,3),Q(1,8),1,1)
        for k in ('premises_verified','actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ZeroDivisionError): pair(1,1,0)
        with self.assertRaises(ValueError): mass(1,1)
        with self.assertRaises(TypeError): pair(True,0,0)
        with self.assertRaises(TypeError): witness(Q(1,3),1,True,1)
        with self.assertRaises(ValueError): witness(Q(1,2),1,1,1)
        with self.assertRaises(ValueError): witness(Q(1,3),1,1,-1)

if __name__=='__main__': unittest.main()
