import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from truncated_m0243 import feasibility, atom_maximum


def moments(atoms,n):
    return [sum((w*x**k for x,w in atoms),Q(0)) for k in range(n+1)]


class TruncatedTests(unittest.TestCase):
    def test_parities(self):
        atoms=[(Q(0),Q(1)),(Q(1,3),Q(2)),(Q(1),Q(3))]
        for n in range(12):
            self.assertTrue(feasibility(moments(atoms,n))['feasible'])

    def test_bernstein_counterexample(self):
        r=feasibility([1,Q(1,4),Q(1,32)])
        self.assertFalse(r['feasible'])
        self.assertEqual(r['witness'],(Q(1,16),Q(-1,2),Q(1)))
        self.assertEqual(r['expectation'],Q(-1,32))

    def test_support_witness(self):
        self.assertEqual(feasibility([1,2])['witness'],(1,-1))
        self.assertEqual(feasibility([1,2,4])['expectation'],-2)
        self.assertFalse(feasibility([0,1,0])['feasible'])
        self.assertFalse(feasibility([1,0,0,Q(1,4)])['feasible'])

    def test_zero_mass(self):
        for n in range(6):
            self.assertTrue(feasibility([0]*(n+1))['feasible'])
            self.assertEqual(atom_maximum([0]*(n+1),Q(1,2))['maximum_mass'],0)

    def test_order_one(self):
        self.assertEqual(atom_maximum([1,Q(1,2)],Q(1,4))['maximum_mass'],Q(2,3))
        self.assertEqual(atom_maximum([1,Q(1,2)],0)['maximum_mass'],Q(1,2))
        self.assertEqual(atom_maximum([2],Q(1,4))['maximum_mass'],2)

    def test_uniform_moments(self):
        m=[Q(1),Q(1,2),Q(1,3)]
        r=atom_maximum(m,Q(1,2))
        self.assertEqual(r['maximum_mass'],Q(2,3))
        self.assertEqual(r['residual_moments'],(Q(1,3),Q(1,6),Q(1,6)))
        self.assertEqual(atom_maximum(m,0)['maximum_mass'],Q(1,4))

    def test_singular_exact_atoms(self):
        m=moments([(Q(1,3),Q(2)),(Q(2,3),Q(3))],4)
        for x,w in ((Q(1,3),2),(Q(2,3),3),(Q(1,2),0),(Q(0),0)):
            self.assertEqual(atom_maximum(m,x)['maximum_mass'],w)

    def test_attainment_and_sharpness(self):
        m=[Q(1,k+1) for k in range(7)]
        for x in (Q(0),Q(1,5),Q(1,2),Q(1)):
            r=atom_maximum(m,x); w=r['maximum_mass']
            self.assertTrue(feasibility(r['residual_moments'])['feasible'])
            self.assertFalse(feasibility([v-(w+Q(1,10000))*x**i for i,v in enumerate(m)])['feasible'])

    def test_monotone_bound(self):
        a=[atom_maximum([Q(1,k+1) for k in range(n+1)],Q(1,2))['maximum_mass'] for n in range(9)]
        self.assertTrue(all(x>=y for x,y in zip(a,a[1:])))

    def test_reject_and_no_promotion(self):
        for v in ([],[1]*34):
            with self.assertRaises(ValueError): feasibility(v)
        with self.assertRaises(TypeError): feasibility([True])
        with self.assertRaises(ValueError): atom_maximum([1,2],0)
        with self.assertRaises(ValueError): atom_maximum([1],2)
        r=atom_maximum([1],0)
        self.assertFalse(r['actual_xi_evaluated'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')
