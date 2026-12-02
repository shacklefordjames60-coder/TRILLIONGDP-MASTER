import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from pencil_m0237 import pencil_inertia as inertia, enclose_pencil as enclose

class PencilTests(unittest.TestCase):
    def test_weighted_diagonal(self):
        a=[[2,0],[0,12]]; b=[[2,0],[0,3]]
        self.assertEqual(inertia(a,b,1),(0,1,1))
        self.assertEqual(inertia(a,b,4),(1,1,0))
        self.assertEqual(enclose(a,b)['determinant_ratio'],4)

    def test_repeated(self):
        b=[[2,1],[1,2]]; a=[[6,3],[3,6]]
        self.assertEqual(inertia(a,b,3),(0,2,0))

    def test_irrational(self):
        r=enclose([[2,1],[1,2]],[[1,0],[0,2]],32)
        (a,b),(c,d)=r['intervals']
        # 2 lambda^2 - 6 lambda + 3 = 0
        f=lambda x:2*x*x-6*x+3
        self.assertTrue(a<=b<Q(3,2)<c<=d)
        self.assertGreaterEqual(f(a),0); self.assertLessEqual(f(b),0)
        self.assertLessEqual(f(c),0); self.assertGreaterEqual(f(d),0)
        self.assertLessEqual(b-a,2*r['initial_radius']/2**32)
        self.assertEqual(r['determinant_ratio'],Q(3,2))

    def test_congruence(self):
        a=[[1,0],[0,4]]; b=[[1,0],[0,2]]
        c=[[4,2],[2,5]]; d=[[4,2],[2,3]]
        for t in (0,1,Q(3,2),2,3): self.assertEqual(inertia(a,b,t),inertia(c,d,t))
        self.assertEqual(enclose(a,b)['determinant_ratio'],enclose(c,d)['determinant_ratio'])

    def test_indefinite_and_singular_a(self):
        b=[[1,0],[0,1]]
        r=enclose([[0,1],[1,0]],b)
        self.assertEqual(r['determinant_enclosure'],(-1,-1))
        self.assertFalse(r['positive_definite']); self.assertIsNone(r['weighted_condition_upper'])
        self.assertEqual(inertia([[1,1],[1,1]],b),(0,1,1))

    def test_metric_floor(self):
        r=enclose([[1,0],[0,1]],[[2,1],[1,2]])
        self.assertEqual(r['metric_floor'],Q(3,4))
        self.assertGreaterEqual(r['weighted_condition_upper'],3)

    def test_invalid(self):
        for b in ([[1,1],[1,1]],[[1,0],[0,-1]],[[1]],[[1,1],[0,1]]):
            with self.assertRaises(ValueError): inertia([[1,0],[0,1]],b)
        with self.assertRaises(TypeError): inertia([[1]],[[1]],0.1)
        with self.assertRaises(ValueError): enclose([[1]],[[1]],True)

    def test_no_promotion(self):
        r=enclose([[1]],[[1]],0)
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
