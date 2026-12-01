"""Exact synthetic fixtures for M0.168; not an independent proof."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from spectral_m0168 import zero_count_complete_strict as count, spectral_tail_bound as bound, conditional_margin as margin


class StrictCount(unittest.TestCase):
    def test_boolean(self):
        for upper, counts in [(True,[1]), (1,[True])]:
            with self.assertRaises(TypeError): count(upper,counts)

    def test_float(self):
        for upper, counts in [(1.0,[1]), (1,[1.0]), (Q(1),[1]), (1,[Q(1)])]:
            with self.assertRaises(TypeError): count(upper,counts)

    def test_valid(self):
        self.assertTrue(count(3,[1,2]))
        self.assertTrue(count(0,[]))
        self.assertFalse(count(4,[1,2]))

    def test_invalid(self):
        for upper, counts in [(-1,[]),(1,[0]),(1,[-1])]:
            with self.assertRaises(ValueError): count(upper,counts)

    def test_one_pass_iterator(self):
        self.assertTrue(count(3,iter([1,2])))


class SpectralTail(unittest.TestCase):
    def test_exact_geometric(self):
        self.assertEqual(bound(3,Q(1,10),Q(1,2)),Q(21,160))
        self.assertEqual(bound(4,2,1),8)
        self.assertEqual(bound(2,0,3),0)

    def test_finite_signed_tail(self):
        nodes=[(Q(1,3),Q(1,2)),(Q(1,5),Q(-1,4))]
        mass=sum(w*abs(x) for w,x in nodes)
        b=bound(3,mass,Q(1,2))
        for v in [(1,0,0),(1,-2,3),(0,1,1),(-3,4,2)]:
            form=sum(w*x*sum(v[i]*x**i for i in range(3))**2 for w,x in nodes)
            self.assertLessEqual(abs(form),b*sum(t*t for t in v))

    def test_geometric_infinite_tail(self):
        # x_j=2^-j, w_j=1, shift=1: sum j>=N+1 x_j = 2^-N.
        for n in (1,4,8):
            self.assertEqual(bound(2,Q(1,2**n),Q(1,2**(n+1))), Q(1,2**n)*(1+Q(1,2**(2*n+2))))
        self.assertLess(bound(2,Q(1,256),Q(1,512)),bound(2,Q(1,16),Q(1,32)))

    def test_margin_and_no_promotion(self):
        r=margin(3,Q(1,2),Q(1,10),Q(1,2))
        self.assertEqual(r['margin'],Q(59,160))
        self.assertEqual(r['predicate'],'CONDITIONAL_FINITE_POSITIVITY')
        for k in ('premises_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(margin(1,1,1,1)['predicate'],'UNRESOLVED')

    def test_invalid_bounds(self):
        for args in [(True,1,1),(1,0.1,1),(1,1,True)]:
            with self.assertRaises(TypeError): bound(*args)
        for args in [(0,1,1),(257,1,1),(1,-1,1),(1,1,-1)]:
            with self.assertRaises(ValueError): bound(*args)


if __name__=='__main__': unittest.main()
