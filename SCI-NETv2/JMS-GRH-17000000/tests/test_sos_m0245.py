import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from sos_m0245 import gram_squares, positivity, certify


class SOSTests(unittest.TestCase):
    def test_weighted_square(self):
        self.assertEqual(gram_squares([[2,-1],[-1,Q(1,2)]],2),((2,(1,Q(-1,2))),))

    def test_even(self):
        self.assertTrue(positivity([0,1,-1],0,1,([[0,0],[0,0]],[[1]])))

    def test_odd(self):
        self.assertTrue(positivity([0,1,0,0],0,1,([[1,0],[0,0]],[[0,0],[0,0]])))

    def test_bernstein_gap(self):
        p=[Q(1,4),-1,1]
        self.assertTrue(positivity(p,0,1,([[Q(1,4),Q(-1,2)],[Q(-1,2),1]],[[0]])))

    def test_sharp_interval(self):
        m=[1,Q(1,2),Q(1,3)]; y=[Q(3,4),Q(3,8),Q(5,24)]
        r=certify(m,Q(1,3),Q(2,3),y,[0,Q(9,2),Q(-9,2)],
                  ([[0,0],[0,0]],[[Q(9,2)]]),([[0,0],[0,0]],[[Q(9,2)]]))
        self.assertEqual((r['lower'],r['upper'],r['optimal']),(Q(3,4),Q(3,4),True))

    def test_singleton(self):
        self.assertEqual(positivity([-1,2],Q(1,2),Q(1,2),None),())
        with self.assertRaises(ValueError): positivity([-1],0,0,None)

    def test_indefinite(self):
        for a in ([[0,1],[1,0]],[[1,2],[2,1]],[[-1,0],[0,1]]):
            with self.assertRaises(ValueError): gram_squares(a,2)

    def test_identity(self):
        with self.assertRaises(ValueError): positivity([1,0,0],0,1,([[0,0],[0,0]],[[0]]))
        with self.assertRaises(ValueError): gram_squares([[1,1],[0,1]],2)
        with self.assertRaises(TypeError): gram_squares([[True]],1)

    def test_constant_and_zero(self):
        self.assertTrue(positivity([2],0,1,([[2]],[])))
        self.assertEqual(gram_squares([[0,0],[0,0]],2),())
        with self.assertRaises(ValueError): positivity([1],0,1,([[1]],[[0]]))

    def test_certify_nonoptimal(self):
        r=certify([1,Q(1,2),Q(1,3)],0,1,[0,0,0],[Q(5,4),-1,1],
                  ([[Q(5,4),Q(-1,2)],[Q(-1,2),1]],[[0]]),
                  ([[Q(1,4),Q(-1,2)],[Q(-1,2),1]],[[0]]))
        self.assertEqual((r['lower'],r['upper'],r['optimal']),(0,1,False))
        self.assertFalse(r['project_certified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertEqual(r['authorization'],'DISABLED')
