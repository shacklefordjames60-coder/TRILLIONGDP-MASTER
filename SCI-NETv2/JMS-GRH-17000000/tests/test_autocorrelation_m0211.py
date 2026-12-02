"""Small reference fixtures, not a production Gram-matrix workload."""
import sys
import unittest
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from autocorrelation_m0211 import periodic_mean as mean, cell_mass, gram_enclosure as enclose


class AutocorrelationTests(unittest.TestCase):
    def test_periodic_mean(self):
        for m,n in ((1,1),(2,3),(4,6),(3,5),(4,4)):
            p=lcm(m,n)
            exact=sum(cell_mass(m,n,k,Q(k),Q(k+1)) for k in range(p))/p
            self.assertEqual(mean(m,n),exact)

    def test_symmetry(self):
        self.assertEqual(enclose(2,3,8,2),enclose(3,2,8,2))

    def test_initial_cell(self):
        r=enclose(1,1,1)
        self.assertEqual(r['lower'],Q(7,6))
        self.assertEqual(r['upper'],Q(5,3))

    def test_refinement(self):
        a,b=enclose(2,3,8,1),enclose(2,3,8,4)
        self.assertTrue(a['lower']<=b['lower']<=b['upper']<=a['upper'])

    def test_tail_improvement(self):
        r=enclose(2,3,24)
        self.assertTrue(0<r['tail_lower']<=r['tail_upper']<Q(1,24))

    def test_dilation_mean(self):
        self.assertEqual(mean(2,3),mean(4,6))

    def test_no_promotion(self):
        r=enclose(1,2,3)
        self.assertFalse(r['universal_convergence_proved'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for args in ((0,1,2),(1,1,0),(1,33,2),(1,1,513),(1,1,2,17)):
            with self.assertRaises(ValueError): enclose(*args)
        with self.assertRaises(TypeError): enclose(True,1,2)
        with self.assertRaises(TypeError): enclose(1,1,2,True)

if __name__=='__main__': unittest.main()
