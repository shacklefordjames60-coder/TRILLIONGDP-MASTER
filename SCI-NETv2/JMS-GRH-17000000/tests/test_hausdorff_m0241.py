import sys
import unittest
from fractions import Fraction as Q
from math import comb
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from hausdorff_m0241 import moments, scan


def poly(nodes,order):
    f=[Q(1)]
    for x in nodes:
        f=[a-x*b for a,b in zip(f+[Q(0)],[Q(0)]+f)]
    return f+[Q(0)]*(order+1-len(f))


class HausdorffTests(unittest.TestCase):
    def test_newton(self):
        nodes=(Q(1,2),Q(1,3),Q(1,3))
        self.assertEqual(moments(poly(nodes,12)),tuple(sum(x**m for x in nodes) for m in range(1,13)))

    def test_positive(self):
        r=scan(poly((Q(1,2),Q(1,3)),16),1)
        self.assertIsNone(r['witness'])
        self.assertEqual(r['checked'],136)

    def test_boundary_atom(self):
        self.assertIsNone(scan(poly((Q(1),Q(1)),10),1)['witness'])

    def test_wrong_ceiling(self):
        self.assertIsNotNone(scan(poly((Q(2),),5),1)['witness'])

    def test_negative_node(self):
        self.assertIsNotNone(scan(poly((Q(-1),),6),1)['witness'])

    def test_complex_pair(self):
        r=scan([1,Q(-1,2),Q(1,8)]+[0]*30,1)
        self.assertIsNotNone(r['witness'])
        n,k,v=r['witness']; p=r['moments']
        self.assertEqual(v,sum((-1)**j*comb(k,j)*p[n+j] for j in range(k+1)))

    def test_no_promotion(self):
        r=scan([1,-1,0,0],1)
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for f,c in (([1],1),([2,1],1),([1,-1],0),([1,-1],-1),([1]+[0]*129,1)):
            with self.assertRaises(ValueError): scan(f,c)
        with self.assertRaises(TypeError): scan([1,True],1)
        with self.assertRaises(TypeError): scan([1,-1],1.0)
