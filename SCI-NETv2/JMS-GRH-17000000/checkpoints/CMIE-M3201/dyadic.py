"""M0.3201: exact dyadic unit-circle probe criterion.
Conditional on the summable, conjugation-invariant inverse-zero spectrum.
No assertion of universal boundedness for Hecke-23 is made.
"""
from fractions import Fraction as Q
import unittest


def excess(a, b, m):
    a, b = Q(a), Q(b)
    if a <= 4 or abs(b) > Q(1, 2) or type(m) is not int or m < 1:
        raise ValueError('invalid node or probe')
    return 64*(16-a*a+b*b+2*m*a*b)/((a*a+b*b)**2*(m*m+1))


def witness(a, b):
    a, b = Q(a), abs(Q(b))
    if a <= 4 or not 0 < b <= Q(1, 2):
        raise ValueError('nonreal strip node required')
    m = 1
    while m*b < a:
        m *= 2
    lower = 64*a*a/((a*a+b*b)**2*(4*a*a/(b*b)+1))
    assert a <= m*b < 2*a and excess(a,b,m) > lower > 0
    return m, lower


def safe(height, m):
    t = Q(height)
    if t <= 4 or type(m) is not int or m < 1:
        raise ValueError('invalid height or probe')
    return m <= 2*t and t*t-m*t-Q(65,4) >= 0


class Tests(unittest.TestCase):
    def test_witness_grid(self):
        for a in (5, 104, 105, 1000, 10**6, Q(211,2)):
            for b in (Q(1,2), Q(1,100), Q(1,10**6)):
                m, lower = witness(a,b)
                self.assertEqual(m & (m-1),0)
                self.assertGreater(excess(a,b,m),lower)
                self.assertEqual(witness(a,-b),(m,lower))
    def test_safe_inherited(self):
        self.assertTrue(all(safe(104,2**j) for j in range(7)))
        self.assertFalse(safe(104,128))
    def test_real(self):
        self.assertLess(excess(105,0,1024),0)
    def test_invalid(self):
        for a,b in ((4,Q(1,2)),(105,0),(105,1)):
            with self.assertRaises(ValueError): witness(a,b)
    def test_orientation(self):
        self.assertGreater(excess(105,Q(1,2),256),0)
        self.assertLess(excess(105,-Q(1,2),256),0)


if __name__ == '__main__':
    unittest.main()
