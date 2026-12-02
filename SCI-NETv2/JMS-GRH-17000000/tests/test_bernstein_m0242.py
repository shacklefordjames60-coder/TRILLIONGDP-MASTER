import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from bernstein_m0242 import reconstruct, interval_mass, multiplicity_range


def moments(atoms,n):
    return [sum((w*x**k for x,w in atoms),Q(0)) for k in range(n+1)]


class BernsteinTests(unittest.TestCase):
    def test_endpoint_atoms(self):
        r=reconstruct(moments([(Q(0),Q(2)),(Q(1),Q(3))],8))
        self.assertEqual(r['weights'],(2,0,0,0,0,0,0,0,3))
        self.assertEqual(r['coupling_cost_squared'],0)

    def test_binomial_weights(self):
        r=reconstruct(moments([(Q(1,2),Q(1))],4))
        self.assertEqual(r['weights'],tuple(Q(x,16) for x in (1,4,6,4,1)))
        self.assertEqual(r['lipschitz_unit_error_squared'],Q(1,16))

    def test_refined_variance(self):
        r=reconstruct(moments([(Q(1,4),Q(2))],16))
        self.assertEqual(r['coupling_cost_squared'],Q(3,128))
        self.assertEqual(r['lipschitz_unit_error_squared'],Q(3,64))

    def test_lipschitz_bound(self):
        atoms=[(Q(1,3),Q(1,3)),(Q(1,2),Q(1,2))]; n=32
        r=reconstruct(moments(atoms,n)); g=lambda x:abs(x-Q(2,5))
        actual=sum(w*g(x) for x,w in atoms)
        approx=sum(w*g(Q(j,n)) for j,w in enumerate(r['weights']))
        self.assertLessEqual((actual-approx)**2,r['lipschitz_unit_error_squared'])

    def test_mass_bounds(self):
        m=moments([(Q(1,4),Q(1,4)),(Q(3,4),Q(3,2))],128)
        r=interval_mass(m,Q(1,2),1,Q(1,8))
        self.assertTrue(r['lower']<=Q(3,2)<=r['upper'])
        self.assertGreater(r['lower'],0)
        self.assertEqual(interval_mass(m,0,0,Q(1,8))['lower'],0)

    def test_multiplicity(self):
        m=moments([(Q(1),Q(3))],8)
        r=multiplicity_range(m,Q(3,4),1,Q(1,8),1)
        # endpoint lies outside the contracted interval: upper bound only
        self.assertTrue(r['minimum']<=3<=r['maximum'])
        m=moments([(Q(1,2),Q(1))],128)
        r=multiplicity_range(m,Q(1,4),Q(3,4),Q(1,8),1)
        self.assertTrue(r['minimum']<=2<=r['maximum'])
        self.assertFalse(r['conditional_obstruction'])
        m=moments([(Q(1,2),Q(1,10))],128)
        r=multiplicity_range(m,Q(3,8),Q(5,8),Q(1,16),1)
        self.assertEqual((r['minimum'],r['maximum']),(1,0))
        self.assertTrue(r['conditional_obstruction'])

    def test_finite_weights_not_sufficient(self):
        r=reconstruct([1,Q(1,4),Q(1,32)])
        self.assertEqual(r['weights'],(Q(17,32),Q(7,16),Q(1,32)))
        self.assertFalse(r['representing_measure_verified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_rejection(self):
        with self.assertRaises(ValueError): reconstruct([1,2,4])
        with self.assertRaises(ValueError): reconstruct([1,1])
        with self.assertRaises(TypeError): reconstruct([1,True,0])
        with self.assertRaises(ValueError): interval_mass([1,0,0],0,1,0)
        with self.assertRaises(ValueError): multiplicity_range([1,0,0],0,1,Q(1,2),1)
