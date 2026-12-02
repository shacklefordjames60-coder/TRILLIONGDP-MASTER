import sys
import unittest
from fractions import Fraction as Q
from math import prod
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from fredholm_m0240 import disk_bound, real_interval, log_interval

class FredholmTests(unittest.TestCase):
    def test_trace(self):
        r=disk_bound(Q(1,2),Q(1,2),1,8)
        self.assertEqual((r['trace'],r['tail_trace']),(1,Q(1,256)))

    def test_signed_disk_samples(self):
        for z in (-2,-1,0,1,2):
            d=disk_bound(Q(1,2),Q(1,2),2,8)['error_upper']
            a,b=(prod((1-Q(z,2)*Q(1,2)**j for j in range(n)),start=Q(1)) for n in (8,24))
            self.assertLessEqual(abs(a-b),d)

    def test_real_product(self):
        r=real_interval(Q(1,2),Q(1,2),1,8)
        self.assertEqual(r['interval'],(r['finite']*Q(255,256),r['finite']))
        a=real_interval(Q(1,2),Q(1,2),1,32)['finite']
        self.assertTrue(r['interval'][0]<=a<=r['interval'][1])

    def test_real_nested(self):
        prev=(Q(0),Q(1))
        for n in range(1,16):
            lo,hi=real_interval(Q(1,2),Q(1,2),1,n)['interval']
            self.assertTrue(prev[0]<=lo<=hi<=prev[1]); prev=lo,hi

    def test_log_tail(self):
        for m in (1,4,8):
            lo,hi=log_interval(Q(1,2),Q(1,2),1,m)['interval']
            p=log_interval(Q(1,2),Q(1,2),1,64)['partial']
            self.assertTrue(lo<=p<=hi)
            self.assertEqual(hi-lo,Q(1,2)**(m+1)/((m+1)*(1-Q(1,2)**(m+1))*Q(1,2)))

    def test_zero(self):
        self.assertEqual(disk_bound(1,Q(1,2),0,1)['error_upper'],0)
        self.assertEqual(real_interval(1,Q(1,2),0,1)['interval'],(1,1))
        self.assertEqual(log_interval(1,Q(1,2),0,1)['interval'],(0,0))

    def test_invalid(self):
        for args in ((0,Q(1,2),1,8),(1,1,1,8),(1,Q(1,2),-1,8),(1,Q(1,2),1,True),(1,Q(1,2),1,129),(1,Q(9,10),1,1)):
            with self.assertRaises(ValueError): disk_bound(*args)
        with self.assertRaises(TypeError): disk_bound(1,0.5,1,8)
        with self.assertRaises(ValueError): log_interval(1,Q(1,2),1,8)
        with self.assertRaises(ValueError): real_interval(1,Q(1,2),1,8)

    def test_no_promotion(self):
        for r in (disk_bound(1,Q(1,2),1,8),real_interval(1,Q(1,2),0,8),log_interval(1,Q(1,2),0,8)):
            for k in ('zeta_correspondence_verified','universal_grh_verified','project_certified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')
