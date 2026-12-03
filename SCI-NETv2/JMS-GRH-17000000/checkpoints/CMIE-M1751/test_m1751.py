import unittest,json
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
from saddle1751 import certificate,examples,ceil_log2,ceil_sqrt,floor_sqrt
from occupancy1751 import certify
from negative_control import evaluate

class Saddle(unittest.TestCase):
    def test_log_bound(self):
        for a in range(1,40):
            for b in range(1,a+1):
                x=Q(a,b);h=ceil_log2(x)
                self.assertLessEqual(x,2**h)
                if h:self.assertGreater(x,2**(h-1))
    def test_square_rounding(self):
        for a in range(100):
            x=Q(a,7);l=floor_sqrt(x);u=ceil_sqrt(x)
            self.assertLessEqual(l*l,x);self.assertGreater((l+1)**2,x)
            self.assertGreaterEqual(u*u,x)
            if u:self.assertLess((u-1)**2,x)
    def test_examples(self):
        self.assertEqual(examples(),json.loads(Path('saddle-results.json').read_text()))
        self.assertTrue(all(x['arithmetic_sufficient'] for x in examples()))
    def test_witness_geometry(self):
        for row in examples():
            lo,hi=row['witness_interval'];v=Q(row['v0']);d=Q(row['delta'])
            self.assertGreater(lo,row['T'])
            self.assertLessEqual(Q(16,lo*lo),v*(1+d/4))
            self.assertGreaterEqual(16/(hi*hi+Q(1,4)),v*(1-d/4))
    def test_phase_and_decay(self):
        for row in examples():
            self.assertLessEqual(Q(row['phase_squared_upper']),Q(1,4))
            self.assertGreater(Q(row['tail_decay_lower']),row['h'])
    def test_large_index_interior(self):
        for r in (10**18,10**30,10**60):
            top=isqrt(r//(9*r.bit_length()))
            for j in range(1,11):
                self.assertTrue(certificate(top*j//10,r)['arithmetic_sufficient'])
    def test_insufficient_window(self):
        self.assertEqual(certificate(1,100)['classification'],'INCONCLUSIVE')
        self.assertFalse(certificate(641,10**8,m=10000)['arithmetic_sufficient'])
    def test_phase_failure(self):
        self.assertFalse(certificate(10000,10**8,m=2)['checks']['phase'])
    def test_bad_domain(self):
        for k,r in [(0,10),(-1,2),(2,0),(True,4)]:
            with self.assertRaises(ValueError):certificate(k,r)
    def test_occupancy_not_claimed(self):
        self.assertTrue(all(x['classification']=='CONDITIONAL_ON_LOCAL_OCCUPANCY' for x in examples()))
    def test_count_conditional(self):
        self.assertEqual(certify(1490,1688,-2,10,1000)['classification'],'CONDITIONAL_ON_COUNT_CONSTANTS')
    def test_count_rejections(self):
        self.assertEqual(certify(1490,1688,-2,40,1000)['classification'],'INCONCLUSIVE')
        self.assertEqual(certify(1490,1688,-2,10,2000)['classification'],'INCONCLUSIVE')
        self.assertEqual(certify(1490,1688,-20,10,1000)['classification'],'INCONCLUSIVE')
    def test_count_strict_margin(self):
        self.assertFalse(certify(1000,1060,-1,10,100)['checks']['error_domination'])
    def test_negative_control(self):
        self.assertEqual(evaluate(),json.loads(Path('negative-results.json').read_text()))
        self.assertTrue(evaluate()['negative'])

if __name__=='__main__':unittest.main()
