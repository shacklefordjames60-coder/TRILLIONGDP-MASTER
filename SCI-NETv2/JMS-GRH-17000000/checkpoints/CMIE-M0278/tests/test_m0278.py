import unittest,json,copy
from fractions import Fraction as Q
from math import comb
from analytic import phase,ratio,band,bounds,synthetic,run
from verify import I,verify
from measure import construct
from hausdorff import check as hcheck
from recordcheck import check
from audit import audit

def load(n):
 with open(n) as f:return json.load(f)
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.s=load('spectral-input.json');cls.roots=load('parent-reconciliation.json')['refined_brackets'];cls.L,cls.U,cls.S,_=bounds(cls.s,cls.roots)
 def test_tail(self):self.assertLess(self.S,Q(21,20))
 def test_phase_origin(self):self.assertTrue(phase(0,0))
 def test_phase_invalid(self):
  with self.assertRaises(ValueError):phase(-1,0)
 def test_band(self):self.assertEqual(band(self.L,self.U)['r_max'],273)
 def test_next_order(self):
  self.assertFalse(phase(41,274));self.assertGreater(ratio(41,274,self.L,self.U),1)
 def test_bad_bound(self):
  with self.assertRaises(ValueError):band([Q(1,100)],[Q(1,50)])
 def test_countermodel(self):self.assertLess(Q(synthetic()['pick_imag']),0)
 def test_matrices(self):self.assertEqual(verify(self.s)['passes'],40)
 def test_scope(self):
  j=copy.deepcopy(self.s);j['certified_artifacts']=1
  with self.assertRaises(ValueError):verify(j)
 def test_reversed(self):
  with self.assertRaises(ValueError):I(2,1)
 def test_hausdorff(self):self.assertEqual(hcheck(self.s)['positive'],820)
 def test_measure(self):self.assertEqual(construct(self.s)['exact_midpoint_factorial_moment_matches'],40)
 def test_diagonal_identity(self):
  # arbitrary signed sequence; identity uses no positivity assumption.
  h=[Q((-1)**i,i+1) for i in range(16)]
  def d(k,r):return sum((-1)**j*comb(r,j)*h[k+j] for j in range(r+1))
  for k in range(5):
   for r in range(5):
    m=15-k-r
    self.assertEqual(d(k,r),sum(comb(m,j)*d(k+j,r+m-j) for j in range(m+1)))
 def test_contour(self):self.assertEqual(check(load('contour-T18.json'))['winding'],9)
 def test_contour_gap(self):
  j=load('contour-T18.json');del j['records'][5]
  with self.assertRaises(ValueError):check(j)
 def test_forged_count(self):
  j=load('contour-T18.json');j['winding']=10
  with self.assertRaises(ValueError):check(j)
 def test_arithmetic_records(self):
  j=load('euler-mellin-results.json');self.assertEqual(j['passes'],3);self.assertEqual(j['local_trace_recurrences'],604)
  for row in j['rows']:
   a,b=I(*row['dirichlet_completed']),I(*row['mellin']);self.assertTrue(a.overlap(b))
 def test_audit(self):self.assertEqual(audit()['approved_gates'],0)
if __name__=='__main__':unittest.main()
