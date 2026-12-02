import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from cumulant_m0250 import analyze, tent_power


class CumulantTests(unittest.TestCase):
    def test_symmetric_two_point(self):
        r=analyze([1]*5)
        self.assertEqual(r['cumulants'][:3],(1,-2,16))
        self.assertEqual(r['spectral_moments'][:3],(Q(1,2),Q(1,6),Q(1,15)))
        self.assertTrue(r['truncated_feasible'])

    def test_log_concave_counterexample(self):
        m=tent_power(3,3)
        self.assertEqual(m[:3],(1,Q(1,15),Q(1,70)))
        r=analyze(m)
        self.assertEqual(r['cumulants'][1],Q(1,1050))
        self.assertEqual(r['spectral_moments'][1],Q(-1,12600))
        self.assertFalse(r['truncated_feasible'])
        self.assertIsNotNone(r['hausdorff_witness'])

    def test_family_threshold(self):
        for k in range(1,12):
            p=analyze(tent_power(k,2))['spectral_moments'][1]
            self.assertEqual(p<0,k>=3)

    def test_scale_covariance(self):
        m=tent_power(3,5)
        r=analyze(m); s=analyze([v*4**i for i,v in enumerate(m)])
        self.assertEqual(s['spectral_moments'],tuple(v*4**(i+1) for i,v in enumerate(r['spectral_moments'])))
        self.assertEqual(r['truncated_feasible'],s['truncated_feasible'])

    def test_gaussian_formal_prefix(self):
        r=analyze([1,1,3,15,105])
        self.assertEqual(r['spectral_moments'],(Q(1,2),0,0,0))
        self.assertTrue(r['truncated_feasible'])

    def test_first_moment_only(self):
        self.assertEqual(analyze([1,2])['spectral_moments'],(1,))

    def test_invalid(self):
        for m in ([],[1],[0,1],[1,0],[1,1,-1],[1]*34):
            with self.assertRaises(ValueError): analyze(m)
        with self.assertRaises(TypeError): analyze([1,True])
        with self.assertRaises(ValueError): tent_power(True,2)

    def test_no_promotion(self):
        r=analyze([1]*3)
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
