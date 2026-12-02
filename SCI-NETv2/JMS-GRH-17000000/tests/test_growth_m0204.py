"""Synthetic bound fixtures only; no actual xi coefficient evaluation."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from growth_m0204 import radius_squared_lower as radius, growth_upper as growth, cayley_radius_squared as cayley, normalized_derivative_tail as tail

class GrowthTests(unittest.TestCase):
    def test_verified_height_arithmetic(self):
        t=3*10**12
        self.assertEqual(radius(t),1-Q(2,t*t))
        self.assertEqual(growth(t),1+Q(2,t*t))

    def test_rational_majorant(self):
        for t in (2,3,10,3*10**12):
            self.assertGreaterEqual(growth(t)**2*radius(t),1)

    def test_hypothetical_off_axis(self):
        for t in (2,10,3*10**12):
            for d in (Q(1,10),Q(49,100)):
                r=cayley(d,t+1)
                self.assertTrue(radius(t)<r<1)

    def test_axis_and_left(self):
        self.assertEqual(cayley(0,3),1)
        self.assertGreater(cayley(Q(-1,2),3),1)
        self.assertEqual(cayley(1,0),0)

    def test_zero_order_tail(self):
        self.assertEqual(tail(0,1),1)
        self.assertEqual(tail(0,10),Q(1,512))

    def test_first_second_order_tail(self):
        self.assertEqual(tail(1,2),3)
        self.assertEqual(tail(2,4),Q(13,2))

    def test_tail_decay(self):
        for j in range(6):
            self.assertLess(tail(j,100),tail(j,max(1,2*j)))

    def test_invalid(self):
        with self.assertRaises(ValueError): radius(1)
        with self.assertRaises(TypeError): growth(True)
        with self.assertRaises(ValueError): cayley(-1,0)
        with self.assertRaises(TypeError): tail(True,2)
        with self.assertRaises(ValueError): tail(3,5)
        with self.assertRaises(ValueError): tail(65,200)

if __name__=='__main__': unittest.main()
