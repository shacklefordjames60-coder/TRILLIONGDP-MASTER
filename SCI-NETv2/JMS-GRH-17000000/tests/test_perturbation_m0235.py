import sys
import unittest
from fractions import Fraction as Q
from decimal import Decimal, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from perturbation_m0235 import certificate as cert

class PerturbationTests(unittest.TestCase):
    def test_zero(self):
        r=cert([[2,1],[1,2]],[[0,0],[0,0]],0)
        self.assertEqual((r['ratio'],r['log_lower'],r['log_upper']),(1,0,0))

    def test_sharp_bounds(self):
        for s in (-1,1):
            r=cert([[2,0],[0,4]],[[Q(s,2),0],[0,s]],Q(1,4))
            self.assertEqual(r['ratio'],r['ratio_lower' if s<0 else 'ratio_upper'])

    def test_trace_cancel(self):
        r=cert([[1,0],[0,1]],[[Q(1,4),0],[0,Q(-1,4)]],Q(1,4))
        self.assertEqual((r['trace'],r['trace_square'],r['ratio']),(0,Q(1,8),Q(15,16)))
        self.assertLess(r['log_upper'],0)

    def test_nondiagonal(self):
        r=cert([[2,1],[1,2]],[[0,Q(1,4)],[Q(1,4),0]],Q(1,4))
        self.assertEqual((r['trace'],r['trace_square'],r['ratio']),(Q(-1,6),Q(5,72),Q(13,16)))

    def test_congruence(self):
        r=cert([[2,1],[1,2]],[[0,Q(1,4)],[Q(1,4),0]],Q(1,4))
        s=cert([[8,6],[6,6]],[[0,Q(1,2)],[Q(1,2),Q(1,2)]],Q(1,4))
        for k in ('ratio','trace','trace_square','log_lower','log_upper'):
            self.assertEqual(r[k],s[k])

    def test_log_enclosures(self):
        with localcontext() as ctx:
            ctx.prec=60
            def dec(x): return Decimal(x.numerator)/Decimal(x.denominator)
            for v in (-7,-3,0,2,7):
                r=cert([[1]],[[Q(v,8)]],Q(7,8))
                self.assertLessEqual(dec(r['log_lower']),dec(r['ratio']).ln())
                self.assertLessEqual(dec(r['ratio']).ln(),dec(r['log_upper']))

    def test_rejection(self):
        with self.assertRaises(ValueError): cert([[1,0],[0,-1]],[[0,0],[0,0]],0)
        with self.assertRaises(ValueError): cert([[1,0],[0,1]],[[0,1],[0,0]],Q(1,2))
        with self.assertRaises(ValueError): cert([[1]],[[Q(1,2)]],Q(1,4))
        with self.assertRaises(ValueError): cert([[1]],[[0]],1)
        with self.assertRaises(TypeError): cert([[True]],[[0]],0)

    def test_no_promotion(self):
        r=cert([[1]],[[0]],0)
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
