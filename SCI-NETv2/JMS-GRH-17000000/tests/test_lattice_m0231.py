"""Exact bounded integer lattice index regressions."""
import sys
import unittest
from itertools import product
from math import lcm
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from lattice_m0231 import smith_invariants as smith, congruence_index as index


class LatticeTests(unittest.TestCase):
    def test_smith(self):
        self.assertEqual(smith([[2,4],[6,8]]),(2,4))
        self.assertEqual(smith([[2,4,6],[1,2,3]]),(1,))
        self.assertEqual(smith([[0,0]]),())

    def test_prime_power(self):
        self.assertEqual(index([[2,4],[6,8]],[8,8])['index'],8)
        self.assertEqual(index([[3,0],[0,9]],[27,27])['index'],27)

    def test_duplicate_constraints(self):
        self.assertEqual(index([[1],[1]],[8,8])['index'],8)
        self.assertEqual(index([[1],[1]],[4,8])['index'],8)

    def test_crt(self):
        a=[[2,1],[1,2]]
        self.assertEqual(index(a,[12,12])['index'],index(a,[4,4])['index']*index(a,[3,3])['index'])
        self.assertEqual(index([[1],[1]],[4,9])['index'],36)

    def test_mixed_moduli(self):
        for a,m in (([[1,1],[1,-1]],[4,6]),([[2,0],[1,3]],[6,4]),([[2,2],[4,4]],[4,8]),([[0,1],[1,0]],[3,4])):
            q=lcm(*m)
            image={tuple(sum(x*y for x,y in zip(row,v))%mod for row,mod in zip(a,m)) for v in product(range(q),repeat=2)}
            self.assertEqual(index(a,m)['index'],len(image))

    def test_gram_cost(self):
        r=index([[1,1],[1,-1]],[4,4])
        self.assertEqual((r['index'],r['cokernel_size'],r['gram_multiplier']),(8,2,64))

    def test_no_promotion(self):
        r=index([[0]],[1])
        self.assertEqual(r['index'],1)
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for a,m in (([],[]),([[True]],[2]),([[1],[1,2]],[2,2]),([[1]],[0]),([[1]],[True]),([[1]],[2,3])):
            with self.assertRaises(ValueError): index(a,m)
