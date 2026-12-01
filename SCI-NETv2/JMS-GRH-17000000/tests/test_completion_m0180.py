"""Exact synthetic tests for the consolidated M0.180 reference."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from completion_m0180 import I, sharp_tails, interval_hankel, synthetic_pipeline
from xi_enclosure_m0173 import tail_bounds
from quadrature_m0175 import adaptive_moment

class CompletionTests(unittest.TestCase):
    def test_series_exact(self):
        self.assertEqual(sharp_tails(0,1,1)[0],Q(256,2047))

    def test_tail_decreases(self):
        a,b=sharp_tails(2,4,2)
        c,d=sharp_tails(2,5,3)
        self.assertLess(c,a); self.assertLess(d,b)

    def test_sharper_at_reference_cutoff(self):
        for k in range(5):
            a,b=sharp_tails(k,4,4)
            c,d=tail_bounds(k,4,4)
            self.assertLess(a,c); self.assertLess(b,d)

    def test_interval_positive(self):
        self.assertEqual(interval_hankel([I(Q(59,10),Q(61,10)),14,36],2),'CONDITIONAL_PD')

    def test_interval_negative(self):
        self.assertEqual(interval_hankel([I(Q(19,10),Q(21,10)),Q(3,2),Q(1,2)],2,witness=[1,-3]),'CONDITIONAL_OBSTRUCTION')

    def test_singular_exact(self):
        self.assertEqual(interval_hankel([1,2,4],2),'CONDITIONAL_PSD')

    def test_uncertain(self):
        self.assertEqual(interval_hankel([I(Q(-1),Q(1))],1),'UNRESOLVED')

    def test_negative_pivot(self):
        self.assertEqual(interval_hankel([I(Q(-2),Q(-1))],1),'CONDITIONAL_OBSTRUCTION')

    def test_synthetic_pipeline(self):
        r=synthetic_pipeline([I.point(1),I.point(6),I.point(48),I.point(0),I.point(0)],2)
        self.assertEqual(r['power_sums'],list(map(I.point,[3,5,9,17])))
        self.assertEqual((r['ordinary'],r['shifted']),('CONDITIONAL_PSD','CONDITIONAL_PSD'))
        for k in ('premises_verified','actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])

    def test_end_to_end_constant_kernel(self):
        # Synthetic F(z)=sinh(sqrt(z))/sqrt(z); not the Xi kernel.
        integrals=[adaptive_moment(lambda a,b:I.point(1),k,1,Q(1,100))['integral'] for k in range(5)]
        r=synthetic_pipeline(integrals,2)
        self.assertEqual(r['coefficients'],list(map(I.point,[1,Q(1,6),Q(1,120),Q(1,5040),Q(1,362880)])))
        self.assertEqual(r['power_sums'][:2],list(map(I.point,[Q(1,6),Q(1,90)])))
        self.assertEqual((r['ordinary'],r['shifted']),('CONDITIONAL_PSD','CONDITIONAL_PSD'))

    def test_invalid(self):
        with self.assertRaises(ValueError): sharp_tails(0,1,5)
        with self.assertRaises(TypeError): interval_hankel([1],True)
        with self.assertRaises(ValueError): interval_hankel([1],2)
        with self.assertRaises(ValueError): interval_hankel([1],1,witness=[0])

if __name__=='__main__': unittest.main()
