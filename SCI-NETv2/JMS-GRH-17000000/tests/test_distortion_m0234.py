import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from distortion_m0234 import chain_distortion as chain

class DistortionTests(unittest.TestCase):
    def test_square(self):
        r=chain([[1,0],[0,1]], [[[2,0],[0,3]],[[1,1],[0,1]]], [(4,9),(Q(1,4),4)])
        self.assertEqual(r['stage_ratios'],(36,1))
        self.assertEqual(r['ratio'],36)

    def test_rectangular(self):
        r=chain([[1],[1]], [[[1,0],[0,1],[1,1]],[[1,0,0],[0,0,1]]], [(1,3),(Q(1,2),1)])
        self.assertEqual(r['stage_ratios'],(3,Q(5,6)))
        self.assertEqual(r['ratio'],Q(5,2))

    def test_ambient_singular(self):
        r=chain([[1],[0]], [[[2,0],[0,0]]], [(4,4)])
        self.assertEqual((r['lower'],r['ratio'],r['upper']),(4,4,4))

    def test_basis_invariance(self):
        t=[[[2,1],[1,2],[0,1]]]
        a=chain([[1,0],[0,1]],t,[(1,10)])
        b=chain([[2,3],[0,4]],t,[(1,10)])
        self.assertEqual(a['ratio'],b['ratio'])

    def test_rank_loss(self):
        with self.assertRaises(ValueError): chain([[1,0],[0,1]], [[[1,0]]],[(1,2)])
        with self.assertRaises(ValueError): chain([[1,1],[2,2]], [[[1,0],[0,1]]],[(1,1)])

    def test_false_gain(self):
        with self.assertRaises(ValueError): chain([[1,0],[0,1]], [[[1,1],[0,1]]],[(1,3)])
        with self.assertRaises(ValueError): chain([[1]], [[[2]]],[(1,3)])

    def test_no_promotion(self):
        r=chain([[1]], [[[1]]],[(1,1)])
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ValueError): chain([[1]], [[[1,2]]],[(1,2)])
        with self.assertRaises(ValueError): chain([[1]], [[[1]]],[(0,1)])
        with self.assertRaises(TypeError): chain([[True]], [[[1]]],[(1,1)])
        with self.assertRaises(ValueError): chain([[1]], [],[])
