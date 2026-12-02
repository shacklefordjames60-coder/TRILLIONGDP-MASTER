import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from jacobi_m0247 import jacobi,resolvent_bounds


def moments(atoms,n):
    return [sum((w*x**k for x,w in atoms),Q(0)) for k in range(n+1)]


class JacobiTests(unittest.TestCase):
    def test_uniform_one(self):
        r=jacobi([1,Q(1,2),Q(1,3)],1)
        self.assertEqual(r['monic_polynomial'],(Q(-1,2),1))
        self.assertEqual(r['next_norm'],Q(1,12))
        self.assertEqual(r['numerator'],(1,))

    def test_uniform_two(self):
        r=jacobi([Q(1,k+1) for k in range(5)],2)
        self.assertEqual(r['diagonal'],(Q(1,2),Q(1,2)))
        self.assertEqual(r['beta'],(Q(1,12),))
        self.assertEqual(r['monic_polynomial'],(Q(1,6),-1,1))
        self.assertEqual(r['next_norm'],Q(1,180))
        self.assertEqual(r['numerator'],(1,Q(-1,2)))

    def test_uniform_replay(self):
        m=[Q(1,k+1) for k in range(33)]
        for n in (1,2,4,8,16):
            self.assertEqual(jacobi(m,n)['replayed'],tuple(m[:2*n]))

    def test_finite_exact(self):
        atoms=[(Q(1,4),Q(2)),(Q(3,4),Q(3))]
        m=moments(atoms,4); t=Q(2,3)
        r=resolvent_bounds(m,2,t)
        exact=sum(w/(1-t*x) for x,w in atoms)
        self.assertEqual((r['lower'],r['upper']),(exact,exact))

    def test_rank_exhaustion(self):
        with self.assertRaises(ValueError): jacobi([1]*5,2)
        with self.assertRaises(ValueError): jacobi([0]*3,1)

    def test_resolvent_interval(self):
        atoms=[(Q(1,5),Q(1)),(Q(1,2),Q(2)),(Q(4,5),Q(3))]
        t=Q(3,4); exact=sum(w/(1-t*x) for x,w in atoms)
        for n in (1,2,3):
            r=resolvent_bounds(moments(atoms,2*n),n,t)
            self.assertTrue(r['quadrature']<=r['lower']<=exact<=r['upper'])

    def test_odd_prefix(self):
        atoms=[(Q(0),Q(1)),(Q(1),Q(1))]
        r=resolvent_bounds(moments(atoms,1),1,Q(1,2))
        self.assertEqual(r['quadrature'],Q(8,3))
        self.assertTrue(r['lower']<=3<=r['upper'])

    def test_zero_argument(self):
        r=resolvent_bounds([2,1],1,0)
        self.assertEqual((r['lower'],r['upper']),(2,2))

    def test_reject(self):
        for m,n in (([1,2],1),([1],1),([1,0],True),([1,0],17)):
            with self.assertRaises(ValueError): jacobi(m,n)
        with self.assertRaises(TypeError): jacobi([1,0.5],1)
        for t in (-1,1):
            with self.assertRaises(ValueError): resolvent_bounds([1,0],1,t)

    def test_no_promotion(self):
        r=resolvent_bounds([1,Q(1,2)],1,Q(1,2))
        self.assertTrue(r['finite_prefix_only'])
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
