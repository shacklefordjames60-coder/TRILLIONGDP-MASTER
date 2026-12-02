import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from kernel_m0250 import analyze, compact_kernel


class KernelDiagnostics(unittest.TestCase):
    def test_beta_moments(self):
        self.assertEqual(compact_kernel(4,2),(1,Q(1,21),Q(1,126)))

    def test_fourth_order_obstruction(self):
        r=analyze(compact_kernel(4,3))
        self.assertEqual(r['power_sums'][1],Q(-1,10584))
        self.assertEqual(r['hausdorff_witness'][:2],(1,0))

    def test_sixth_order_obstruction(self):
        r=analyze(compact_kernel(2,3))
        self.assertEqual(r['power_sums'],(Q(1,20),Q(1,8400),Q(-1,252000)))
        self.assertEqual(r['hausdorff_witness'][:2],(2,0))
        self.assertLess(r['first_hankel_minor'],0)

    def test_cumulants(self):
        self.assertEqual(analyze([1,1,1,1])['cumulants'],(1,-2,16))
        self.assertEqual(analyze([1,1,3,15])['power_sums'],(Q(1,2),0,0))

    def test_minor_formula(self):
        a,b,c=compact_kernel(4,3)[1:]
        self.assertEqual(analyze([1,a,b,c])['first_hankel_minor'],
                         (3*a*c+15*a*a*b-10*b*b)/1440)

    def test_triangular_control(self):
        r=analyze(compact_kernel(1,12))
        self.assertIsNone(r['hausdorff_witness'])
        self.assertEqual(r['checked'],78)

    def test_scale_invariance(self):
        m=compact_kernel(2,5); a=analyze(m); b=analyze([v*4**n for n,v in enumerate(m)])
        self.assertEqual(b['power_sums'],tuple(v*4**n for n,v in enumerate(a['power_sums'],1)))
        self.assertEqual(a['hausdorff_witness'][:2],b['hausdorff_witness'][:2])

    def test_invalid(self):
        for m in ([],[1],[0,1],[1,-1],[1,0],[1]*34):
            with self.assertRaises(ValueError): analyze(m)
        with self.assertRaises(TypeError): analyze([1,True])
        with self.assertRaises(TypeError): compact_kernel(True,2)
        with self.assertRaises(ValueError): compact_kernel(1,33)

    def test_no_promotion(self):
        r=analyze(compact_kernel(1,4))
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertTrue(r['finite_prefix_only'])
        self.assertEqual(r['authorization'],'DISABLED')
