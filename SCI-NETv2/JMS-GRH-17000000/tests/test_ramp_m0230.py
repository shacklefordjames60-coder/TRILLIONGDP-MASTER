import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from ramp_m0230 import ramp, balanced_weights

class RampTests(unittest.TestCase):
    def test_zero_weights(self):
        r=ramp(8,3,5,1,{1:0,2:0,3:0,4:0})
        self.assertEqual(r['exact'],3)
        self.assertEqual(r['upper'],3)

    def test_positive_weights(self):
        self.assertEqual(ramp(81,3,5,1,{1:1,2:1,3:1,4:1})['exact'],28)

    def test_mixed_cycle(self):
        # Partners 2,3 alternate for p=3 modulo 5.
        r=ramp(3,3,5,1,{1:1,2:0,3:1,4:1})
        self.assertEqual(r['exact'],Q(81,80))
        self.assertEqual(r['period'],2)

    def test_prefix_enclosure(self):
        w={1:0,2:1,3:2,4:0}
        prev=None
        for j in range(8):
            r=ramp(100,3,5,1,w,j)
            self.assertEqual(r['upper']-r['lower'],Q(300,8*9**j))
            if prev is not None:
                self.assertEqual(r['exact'],prev['exact'])
                self.assertGreaterEqual(r['lower'],prev['lower'])
                self.assertLessEqual(r['upper'],prev['upper'])
            prev=r

    def test_balanced_optimal(self):
        def total(w): return sum(ramp(81,3,5,t,w)['exact'] for t in w)
        b=balanced_weights(5,5)
        self.assertEqual(sum(b.values()),5)
        for i in range(6):
            for j in range(6-i):
                for k in range(6-i-j):
                    self.assertLessEqual(total(b),total(dict(zip((1,2,3,4),(i,j,k,5-i-j-k)))))

    def test_conservation(self):
        w={1:0,2:1,3:2,4:4}
        s=sum(ramp(81,3,5,t,w)['exact'] for t in w)
        self.assertGreaterEqual(s, max(0,Q(4*81,3)-sum(w.values())))
        self.assertLessEqual(s,Q(4*81*3,8))

    def test_no_promotion(self):
        r=ramp(0,3,5,1,balanced_weights(5,0))
        self.assertEqual(r['exact'],0)
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        w=balanced_weights(5,4)
        for a,p,q,t in ((True,3,5,1),(1,5,5,1),(1,9,5,1),(1,3,5,0)):
            with self.assertRaises(ValueError): ramp(a,p,q,t,w)
        with self.assertRaises(ValueError): ramp(1,3,5,1,{1:0})
        with self.assertRaises(ValueError): ramp(1,3,5,1,w,129)
        with self.assertRaises(ValueError): balanced_weights(5,-1)
