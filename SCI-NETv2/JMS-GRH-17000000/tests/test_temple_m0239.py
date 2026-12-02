import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from temple_m0239 import temple, compression

I=[[1,0],[0,1]]
A=[[1,0],[0,4]]

class TempleTests(unittest.TestCase):
    def test_exact(self):
        r=temple(A,I,[1,0],0,4)
        self.assertEqual(r['interval'],(1,1))
        self.assertEqual(r['residual_squared'],0)

    def test_quadratic(self):
        r=temple(A,I,[10,1],0,4)
        self.assertEqual(r['rayleigh'],Q(104,101))
        self.assertEqual(r['residual_squared'],Q(900,10201))
        self.assertEqual(r['interval'],(1,Q(29,26)))
        self.assertLess(r['interval'][1]-r['interval'][0],Q(1,8))

    def test_weighted(self):
        a=[[2,0],[0,12]]; b=[[2,0],[0,3]]
        r=temple(a,b,[10,1],0,4)
        self.assertEqual(r['interval'][0],1)
        self.assertGreaterEqual(r['interval'][1],1)
        self.assertEqual(r,temple(a,b,[20,2],0,4))

    def test_endpoints_and_rejection(self):
        r=temple(A,I,[0,1],1,5)
        self.assertEqual((r['target_index'],r['interval']),(2,(4,4)))
        for l,u in ((0,5),(1,4),(4,5),(2,5)):
            with self.assertRaises(ValueError): temple(A,I,[1,0],l,u)
        with self.assertRaises(ValueError): temple([[1,0],[0,1]],I,[1,0],0,2)
        with self.assertRaises(ValueError): temple(A,I,[0,0],0,4)

    def test_compression(self):
        r=compression([[3,0,0],[0,2,0],[0,0,Q(1,8)]],2,16)
        self.assertEqual(r['tail_norm_upper'],Q(1,8))
        self.assertEqual(r['omitted_eigenvalue_upper'],Q(1,8))
        for (lo,hi),x in zip(r['intervals'],(3,2)):
            self.assertTrue(lo<=x<=hi)

    def test_coupling(self):
        r=compression([[2,Q(1,4)],[Q(1,4),1]],1)
        self.assertEqual(r['tail_norm_upper'],Q(5,4))
        self.assertEqual(r['intervals'],((2,Q(13,4)),))
        self.assertFalse(r['infinite_operator_verified'])

    def test_full_rank_and_invalid(self):
        r=compression(A,2)
        self.assertEqual(r['tail_norm_upper'],0)
        self.assertIsNone(r['omitted_eigenvalue_upper'])
        with self.assertRaises(ValueError): compression([[0,1],[1,0]],1)
        with self.assertRaises(ValueError): compression(A,True)
        with self.assertRaises(ValueError): compression(A,3)

    def test_no_promotion(self):
        for r in (temple(A,I,[1,0],0,4),compression(A,1)):
            for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')
