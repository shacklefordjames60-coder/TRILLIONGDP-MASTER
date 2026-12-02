"""Exact finite fixtures; no production Mertens workload."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from mertens_energy_m0215 import dyadic_blocks as blocks, weighted_prefix as prefix, conditional_tail as tail

class MertensEnergyTests(unittest.TestCase):
    def test_constant(self):
        self.assertEqual(blocks([1,0,0,0,0,0,0]),(Q(1,2),Q(1,4),Q(1,8)))

    def test_cancellation(self):
        self.assertEqual(blocks([1,-1,0]),(Q(1,2),0))

    def test_exact_cell_weights(self):
        a=blocks([1,1,1,-1,-1,0,1])
        m=0; exact=Q(0)
        for n,v in enumerate([1,1,1,-1,-1,0,1],1):
            m+=v
            exact+=Q(m*m,2)*(Q(1,n*n)-Q(1,(n+1)**2))
        r=prefix(a,1)
        self.assertLessEqual(r['lower'],exact)
        self.assertGreaterEqual(r['upper'],exact)

    def test_zero(self):
        r=prefix(blocks([0]*7),2)
        self.assertEqual((r['lower'],r['upper']),(0,0))

    def test_q_weights(self):
        r=prefix([1,1,1,1],2)
        self.assertEqual((r['lower'],r['upper']),(Q(3,2),3))

    def test_tail(self):
        self.assertEqual(tail(2,8,3)['upper'],6)
        self.assertEqual(tail(2,12,3)['upper'],3)

    def test_no_promotion(self):
        for r in (prefix([1],1),tail(1,0,1)):
            self.assertFalse(r['project_certified'])
            self.assertFalse(r['universal_grh_verified'])
            self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ValueError): blocks([1,0])
        with self.assertRaises(ValueError): blocks([2])
        with self.assertRaises(TypeError): blocks([True])
        with self.assertRaises(ValueError): prefix([-1],1)
        with self.assertRaises(TypeError): prefix([1],True)
        with self.assertRaises(ValueError): tail(0,1,1)

if __name__=='__main__': unittest.main()
