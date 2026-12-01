"""Adversarial fixtures for finite Hankel inference."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from obstruction_m0181 import hidden_pair
from moments_m0171 import finite_stieltjes
from completion_m0180 import interval_hankel


class ObstructionTests(unittest.TestCase):
    def test_hidden_pair(self):
        for d in (1,2,3,4,6,8):
            r=hidden_pair(d)
            self.assertGreater(r['pair_imag'],0)
            for m in range(1,d+1):
                check=finite_stieltjes(r['moments'],m)
                self.assertTrue(check['ordinary'] and check['shifted'])

    def test_exact_perturbation_bound(self):
        for d in (1,3,6):
            r=hidden_pair(d)
            self.assertLessEqual(r['perturbation_upper'],r['base_lower']/2)

    def test_negative_witness(self):
        for d in (1,2,4,6):
            r=hidden_pair(d)
            self.assertEqual(r['witness_form'],-2*r['pair_real'])
            self.assertEqual(interval_hankel(r['moments'],d+2,witness=r['witness']), 'CONDITIONAL_OBSTRUCTION')

    def test_no_promotion(self):
        r=hidden_pair(2)
        self.assertFalse(r['universal_grh_verified'])
        self.assertFalse(r['project_certified'])

    def test_invalid(self):
        for d in (True,1.0,Q(1)):
            with self.assertRaises(TypeError): hidden_pair(d)
        for d in (0,13):
            with self.assertRaises(ValueError): hidden_pair(d)

if __name__=='__main__': unittest.main()
