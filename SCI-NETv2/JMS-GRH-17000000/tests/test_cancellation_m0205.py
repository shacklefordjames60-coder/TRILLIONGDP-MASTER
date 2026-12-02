"""Synthetic finite exponential-sum block fixtures."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from cancellation_m0205 import block_witness as witness


class CancellationTests(unittest.TestCase):
    def test_one_node(self):
        r=witness([(2,0)],[(3,0)],0,4)
        self.assertEqual(r['energy'],2304)
        self.assertEqual(r['lower'],2304)

    def test_conjugate_cancellation(self):
        r=witness([(0,2),(0,-2)],[(1,0),(1,0)],0,3)
        self.assertEqual(r['samples'],[(0,0),(32,0)])
        self.assertEqual(r['energy'],1024)
        self.assertEqual(r['lower'],Q(1024,5))

    def test_growth(self):
        q=[(0,2),(0,-2)]
        b=[(1,0),(1,0)]
        self.assertEqual(witness(q,b,0,11)['lower'],4**8*witness(q,b,0,3)['lower'])

    def test_complex_weights(self):
        q=[(Q(1,3),Q(2,3)),(2,1),(0,-1)]
        b=[(1,2),(3,-1),(2,0)]
        for k in range(3):
            r=witness(q,b,k,5)
            self.assertGreater(r['lower'],0)
            self.assertGreaterEqual(r['energy'],r['lower'])

    def test_no_promotion(self):
        r=witness([(1,0)],[(1,0)],0,0)
        for key in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[key])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for q,b in [([(1,0),(1,0)],[(1,0),(1,0)]), ([(0,0)],[(1,0)]), ([(1,0)],[(0,0)])]:
            with self.assertRaises(ValueError): witness(q,b,0,0)
        with self.assertRaises(TypeError): witness([(1,0)],[(1,0)],True,0)
        with self.assertRaises(TypeError): witness([(1.0,0)],[(1,0)],0,0)
        with self.assertRaises(ValueError): witness([(1,0)],[(1,0)],0,129)

if __name__=='__main__': unittest.main()
