"""Exact synthetic detrending regressions; no actual Mertens workload."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from detrend_m0222 import detrend, affine_energy, overlap_limits

class DetrendTests(unittest.TestCase):
    def test_constant(self):
        r=detrend([7]*4,3)
        self.assertEqual((r['mean'],r['slope'],r['energy']),(7,0,0))

    def test_ramp(self):
        r=detrend([0,1,2,3])
        self.assertEqual((r['mean'],r['slope'],r['energy']),(Q(3,2),Q(15,16),Q(5,16)))

    def test_translation(self):
        a=detrend([1,-2,3]); b=detrend([8,5,10],9)
        self.assertEqual(a['energy'],b['energy'])
        self.assertEqual(a['slope'],b['slope'])
        self.assertEqual(b['intercept'],a['intercept']+7-9*a['slope'])

    def test_direct_integration(self):
        v=[1,-2,Q(1,3),7]; start=Q(3,2)
        r=detrend(v,start)
        self.assertEqual(r['energy'],sum(affine_energy(z-r['intercept'],-r['slope'],start+j,start+j+1) for j,z in enumerate(v)))

    def test_optimality(self):
        v=[1,2,-1]; r=detrend(v)
        for a,b in ((0,0),(1,1),(-2,4),(Q(1,3),Q(2,5))):
            self.assertEqual(sum(affine_energy(z-r['intercept']-a,-r['slope']-b,j,j+1) for j,z in enumerate(v)),r['energy']+affine_energy(a,b,0,3))

    def test_overlap(self):
        v=[1,2,-1,4,3,-2]
        a=detrend(v[:4],0); b=detrend(v[2:],2)
        r=overlap_limits(2,4,a['energy'],b['energy'])
        d=a['slope']-b['slope']; c=a['intercept']-b['intercept']
        self.assertLessEqual(d*d,r['slope_gap_squared'])
        self.assertLessEqual((c+d*r['center'])**2,r['center_gap_squared'])

    def test_no_promotion(self):
        for r in (detrend([1]),overlap_limits(0,1,0,0)):
            self.assertFalse(r['universal_grh_verified'])
            self.assertFalse(r['project_certified'])
            self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        with self.assertRaises(ValueError): detrend([])
        with self.assertRaises(ValueError): detrend([0]*513)
        with self.assertRaises(TypeError): detrend([True])
        with self.assertRaises(ValueError): affine_energy(0,0,1,1)
        with self.assertRaises(ValueError): overlap_limits(0,1,-1,0)
        with self.assertRaises(TypeError): overlap_limits(0,1,0.1,0)

if __name__=='__main__': unittest.main()
