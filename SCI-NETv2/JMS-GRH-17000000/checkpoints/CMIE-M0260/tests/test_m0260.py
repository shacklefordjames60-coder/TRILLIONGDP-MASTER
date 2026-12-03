import unittest,json,copy
from fractions import Fraction as Q
from analytic import phase_bound,ratio,report,pair_imag,pair_formula,pick_sufficient,q,real_bounds
from verify import verify,I
from hausdorff import check
from measure import construct
from recordcheck import check as contourcheck
from audit import audit

def load(p):
    with open(p) as f:return json.load(f)
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rec=load('parent-reconciliation.json');cls.a,cls.b=(cls.rec['refined_brackets'][3][x] for x in ('a','b'));cls.s=load('spectral-input.json');cls.c=load('contour-T18.json')
    def test_phase_edge(self): self.assertEqual(phase_bound(26,519),Q(3,2))
    def test_phase_outside(self): self.assertGreater(phase_bound(26,520),Q(3,2))
    def test_invalid_indices(self):
        for k,r in [(-1,0),(0,-1),(True,0),(0,1.5)]:
            with self.assertRaises(ValueError):phase_bound(k,r)
    def test_ratio_edge(self): self.assertLess(ratio(27,143,self.a,self.b),1)
    def test_ratio_monotonic(self): self.assertEqual(ratio(28,143,self.a,self.b)/ratio(27,143,self.a,self.b),q/real_bounds(self.a,self.b)[0])
    def test_ratio_next_order(self): self.assertGreater(ratio(27,144,self.a,self.b),1)
    def test_analytic_report(self):self.assertEqual(report(self.rec),load('analytic-results.json'))
    def test_pair_identity(self):
        for A in [20,25,40]:
            for B in [Q(1,3),1]:
                for p,y in [(19,Q(1,10)),(25,2),(25,Q(99,100))]:
                    self.assertEqual(pair_imag(A,B,p,y),pair_formula(A,B,p,y))
    def test_pick_safe(self):
        self.assertTrue(pick_sufficient(19,Q(1,100)))
        self.assertTrue(pick_sufficient(25,2))
        self.assertFalse(pick_sufficient(25,Q(99,100)))
    def test_pick_countermodel(self):self.assertLess(pair_imag(25,1,25,Q(99,100)),0)
    def test_invalid_bracket(self):
        with self.assertRaises(ValueError):real_bounds(5,4)
    def test_hankel(self):self.assertEqual(verify(self.s)['passes'],32)
    def test_finite_differences(self):self.assertEqual(check(self.s)['positive'],528)
    def test_measure(self):
        m=construct(self.s);self.assertEqual(m['positive_weight_intervals'],32);self.assertEqual(m['exact_midpoint_factorial_moment_matches'],32)
    def test_invalid_interval(self):
        with self.assertRaises(ValueError):I(2,1)
    def test_unauthorized(self):
        s=copy.deepcopy(self.s);s['certified_artifacts']=1
        with self.assertRaises(ValueError):verify(s)
    def test_contour_record(self):self.assertEqual(contourcheck(self.c)['winding'],9)
    def test_missing_segment(self):
        c=copy.deepcopy(self.c);c['records'].pop(0)
        with self.assertRaises(ValueError):contourcheck(c)
    def test_audit(self):self.assertEqual(audit()['approved_gates'],0)
if __name__=='__main__':unittest.main()
