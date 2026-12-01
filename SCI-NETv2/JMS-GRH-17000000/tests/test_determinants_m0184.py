"""Independent determinant versus formal series fixtures."""
import sys
import unittest
from fractions import Fraction as Q
from math import comb
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from determinants_m0184 import determinant, determinant_coefficients as dc
from continued_fraction_m0183 import extract, reconstruct
from obstruction_m0181 import hidden_pair


class DeterminantTests(unittest.TestCase):
    def test_pivot_and_singular(self):
        self.assertEqual(determinant([]),1)
        self.assertEqual(determinant([[0,2],[3,4]]),-6)
        self.assertEqual(determinant([[1,2],[2,4]]),0)

    def test_two_nodes(self):
        m=[1+2**(k+1) for k in range(9)]
        r=dc(m)
        self.assertEqual(r['ordinary'][:4],[1,3,2,0])
        self.assertEqual(r['shifted'][:4],[1,5,4,0])
        self.assertEqual(r['coefficients'],[Q(5,3),Q(2,15),Q(6,5)])
        self.assertEqual(r['predicate'],'UNRESOLVED_ZERO_COEFFICIENT')

    def test_catalan(self):
        m=[comb(2*k,k)//(k+1) for k in range(13)]
        r=dc(m)
        self.assertEqual(r['coefficients'],[1]*12)
        self.assertTrue(all(v==1 for v in r['ordinary']+r['shifted']))

    def test_negative(self):
        r=dc([2,Q(3,2),Q(1,2)])
        self.assertEqual(r['ordinary'][-1],Q(-5,4))
        self.assertEqual(r['coefficients'],[Q(3,4),Q(-5,12)])
        self.assertEqual(r['predicate'],'NEGATIVE_COEFFICIENT')

    def test_hidden_pair(self):
        m=hidden_pair(3)['moments']
        self.assertEqual(dc(m[:6])['predicate'],'POSITIVE_PREFIX')
        self.assertEqual(dc(m)['coefficients'],extract(m)['coefficients'])
        self.assertEqual(dc(m)['predicate'],'NEGATIVE_COEFFICIENT')

    def test_reconstruction_crosscheck(self):
        for a in ([1],[2,3],[Q(1,3),Q(2,5),Q(7,11),Q(1,2)], [1,2,3,4,5,6]):
            m=reconstruct(2,a,len(a)+1)
            self.assertEqual(dc(m)['coefficients'],extract(m)['coefficients'])
            self.assertEqual(dc(m)['coefficients'],a)

    def test_zero_and_mass(self):
        self.assertEqual(dc([0,0])['predicate'],'ZERO_MASS_PREFIX')
        self.assertEqual(dc([0,1])['predicate'],'MASS_OBSTRUCTION')
        self.assertEqual(dc([1,0,1])['predicate'],'UNRESOLVED_ZERO_COEFFICIENT')

    def test_invalid(self):
        with self.assertRaises(ValueError): determinant([[1,2]])
        with self.assertRaises(ValueError): dc([])
        with self.assertRaises(TypeError): dc([True])
        with self.assertRaises(TypeError): dc([1,1.0])

    def test_no_promotion(self):
        r=dc([1,1])
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

if __name__=='__main__': unittest.main()
