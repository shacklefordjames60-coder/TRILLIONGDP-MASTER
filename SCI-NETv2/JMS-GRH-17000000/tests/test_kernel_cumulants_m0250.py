import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from kernel_cumulants_m0250 import compact_moments, spectral_sums, fourth_order_obstruction


class KernelCumulantTests(unittest.TestCase):
    def test_exact_moments(self):
        self.assertEqual(compact_moments(3,3),(1,Q(1,15),Q(1,70),Q(1,210)))

    def test_counterexample(self):
        r=spectral_sums(compact_moments(3,2))
        self.assertEqual(r['power_sums'],(Q(1,30),Q(-1,12600)))
        self.assertEqual(r['cumulants'][1],Q(1,1050))
        self.assertEqual(r['negative_orders'],(2,))

    def test_shape_threshold(self):
        for k in range(1,129):
            self.assertEqual(fourth_order_obstruction(k)<0,k>=3)

    def test_third_order(self):
        m=compact_moments(4,3)
        p=spectral_sums(m)['power_sums'][2]
        self.assertEqual(p,(m[3]-15*m[1]*m[2]+30*m[1]**3)/240)

    def test_point_symmetric_model(self):
        r=spectral_sums([1,1,1,1])
        self.assertEqual(r['power_sums'],(Q(1,2),Q(1,6),Q(1,15)))

    def test_scale(self):
        m=compact_moments(3,8)
        r=spectral_sums(m)['power_sums']
        scaled=spectral_sums([v*Q(2,3)**(2*j) for j,v in enumerate(m)])['power_sums']
        self.assertEqual(scaled,tuple(v*Q(2,3)**(2*(j+1)) for j,v in enumerate(r)))

    def test_zero_model(self):
        self.assertEqual(spectral_sums([1,0,0,0])['power_sums'],(0,0,0))

    def test_high_order_replay(self):
        r=spectral_sums(compact_moments(5,64))
        self.assertEqual(len(r['cumulants']),64)
        self.assertIn(2,r['negative_orders'])

    def test_reject(self):
        for k,n in ((0,2),(True,2),(1,0),(1,65),(129,2)):
            with self.assertRaises(ValueError): compact_moments(k,n)
        with self.assertRaises(TypeError): spectral_sums([1,0.5])
        with self.assertRaises(TypeError): spectral_sums([1,True])
        with self.assertRaises(ValueError): spectral_sums([2,1])
        with self.assertRaises(ValueError): spectral_sums([1,-1])

    def test_flags(self):
        r=spectral_sums([1,1])
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
