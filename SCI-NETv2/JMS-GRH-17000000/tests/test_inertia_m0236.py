import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from inertia_m0236 import inertia, enclose

class InertiaTests(unittest.TestCase):
    def test_diagonal_repeated(self):
        a=[[-2,0,0],[0,3,0],[0,0,3]]
        self.assertEqual(inertia(a,3),(1,2,0))
        self.assertEqual(inertia(a,-2),(0,1,2))
        self.assertEqual(inertia(a,0),(1,0,2))

    def test_two_by_two_pivot(self):
        self.assertEqual(inertia([[0,3],[3,0]]),(1,0,1))
        self.assertEqual(inertia([[0,1,1],[1,0,1],[1,1,0]]),(2,0,1))

    def test_singular(self):
        self.assertEqual(inertia([[1,1],[1,1]]),(0,1,1))
        self.assertEqual(inertia([[0,0],[0,0]]),(0,2,0))

    def test_congruence(self):
        self.assertEqual(inertia([[2,0,0],[0,-1,0],[0,0,0]]),inertia([[8,4,2],[4,1,1],[2,1,Q(1,2)]]))

    def test_irrational_enclosure(self):
        r=enclose([[2,1],[1,4]],24)
        (a,b),(c,d)=r['intervals']
        self.assertTrue(a<=b<3<c<=d)
        self.assertGreaterEqual((3-a)**2,2)
        self.assertLessEqual((3-b)**2,2)
        self.assertLessEqual((c-3)**2,2)
        self.assertGreaterEqual((d-3)**2,2)
        self.assertLessEqual(b-a,Q(4,2**24))
        self.assertTrue(r['positive_definite'])
        self.assertEqual(r['condition_upper'],d/a)

    def test_exact_midpoint(self):
        r=enclose([[0,0,0],[0,0,0],[0,0,2]],10)
        # zero at the initial endpoint, not necessarily a midpoint
        self.assertEqual(inertia([[0,0,0],[0,0,0],[0,0,2]],0),(0,2,1))
        self.assertIsNone(r['condition_upper'])
        self.assertEqual(enclose([[2,0],[0,2]])['intervals'],((2,2),(2,2)))
        self.assertEqual(enclose([[-2,0,0],[0,0,0],[0,0,2]])['intervals'][1],(0,0))

    def test_invalid(self):
        for a in ([[1,2]],[[1,2],[0,1]],[]):
            with self.assertRaises(ValueError): inertia(a)
        with self.assertRaises(TypeError): inertia([[True]])
        with self.assertRaises(TypeError): inertia([[1]],0.1)
        with self.assertRaises(ValueError): enclose([[1]],129)

    def test_no_promotion(self):
        r=enclose([[1]])
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
