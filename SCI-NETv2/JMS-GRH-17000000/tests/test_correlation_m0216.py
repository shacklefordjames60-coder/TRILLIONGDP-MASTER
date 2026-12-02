"""Synthetic arithmetic regression for quadratic correlations and sparse runs."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from correlation_m0216 import quadratic_energy as energy, ramp_lower as ramp

class CorrelationTests(unittest.TestCase):
    def test_single(self):
        r=energy([1])
        self.assertEqual((r['energy'],r['diagonal'],r['lags']),(Q(1,2),Q(1,2),()))

    def test_cancellation(self):
        r=energy([1,-1])
        self.assertEqual((r['energy'],r['diagonal'],r['lags']),(Q(1,2),Q(5,6),(Q(-1,6),)))

    def test_all_positive(self):
        self.assertEqual(energy([1]*8)['energy'],sum(Q(n,n+1) for n in range(1,9)))

    def test_sign_invariance(self):
        self.assertEqual(energy([1,0,-1,1]),energy([-1,0,1,-1]))

    def test_ramp(self):
        for start in (2,4,8,16):
            for length in range(1,start+1):
                for initial in range(-start,start+1):
                    actual=sum(Q((initial+j+1)**2,(start+j)*(start+j+1)) for j in range(length))
                    self.assertGreaterEqual(actual,ramp(start,length))

    def test_ramp_growth(self):
        self.assertGreater(ramp(2**16,2**12),ramp(2**12,2**9))

    def test_no_promotion(self):
        r=energy([1,0,-1])
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for a in ([],[2],[0]*513):
            with self.assertRaises(ValueError): energy(a)
        with self.assertRaises(TypeError): energy([True])
        with self.assertRaises(ValueError): ramp(3,1)
        with self.assertRaises(ValueError): ramp(4,5)
        with self.assertRaises(TypeError): ramp(4,True)

if __name__=='__main__': unittest.main()
