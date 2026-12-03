import unittest,json,copy
from pathlib import Path
from fractions import Fraction as Q
from finite_operator import enclosures,verify,bounds
from centered import bound,overlap,div,c
from dyadic import I
from recordcheck import check
from scalar import run
from analytic_bounds import run as analytic

def load(f):return json.loads(Path(f).read_text())
class Audit(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.s=load('spectral-input.json');cls.b=load('refined-brackets.json');cls.c=load('centered.json');cls.p=load('support-results.json');cls.old=load('parent-spectral-input.json');cls.h=enclosures(cls.s)
 def test_scope(self):self.assertEqual(self.s['moment_orders'],list(range(0,209,2)))
 def test_raw_overlap(self):self.assertTrue(all(I(*a).overlap(I(*b)) for a,b in zip(self.s['moments'],self.old['moments'])))
 def test_power_overlap(self):self.assertTrue(all(I(*a).overlap(I(*b)) for a,b in zip(self.s['scaled_power_sums'],self.old['scaled_power_sums'])))
 def test_cayley_overlap(self):self.assertTrue(all(overlap((I(*a['real']),I(*a['imag'])),(I(*b['real']),I(*b['imag']))) for a,b in zip(self.c['coefficients'],load('parent-centered.json')['coefficients'])))
 def test_cauchy_bound(self):self.assertLess(bound(104),Q(4,10**134))
 def test_direct_rank(self):self.assertEqual(self.c['passes'],25)
 def test_precondition_result(self):self.assertTrue(all(r['conditional_pass'] and all(Q(x)>0 for x in r['dominance_margins']) for r in load('precondition-results.json')))
 def test_operator_support_replay(self):
  for r in self.p['results']:
   if r['rank']==40:self.assertEqual(verify(self.h,r['kind'],r['proposal']),r);self.assertTrue(r['conditional_pass'])
 def test_reversed_interval(self):
  with self.assertRaises(ValueError):bounds([(Q(2),Q(1)),(Q(0),Q(1))],1,'H0')
 def test_invalid_proposal(self):
  with self.assertRaises(ValueError):verify(self.h,'H0',[[0]])
 def test_negative_localizer(self):
  h=[(Q(1),Q(1)),(Q(3,4),Q(3,4))];self.assertFalse(verify(h,'5H0/8-H1',[[1<<512]])['conditional_pass'])
 def test_contour(self):self.assertEqual(check(load('contour-T32.json')),load('contour-replay.json'))
 def test_brackets(self):
  last=Q(0)
  for r,(a,b) in zip(self.b['rows'],load('contour-T32.json')['brackets']):
   l,u=Q(r['lower']),Q(r['upper']);self.assertTrue(last<l<u<32 and Q(a['t'])<=l<u<=Q(b['t']));self.assertLessEqual(u-l,Q(1,2**40));last=u
   signs=[1 if Q(x)>0 else -1 if Q(y)<0 else 0 for x,y in r['enclosures']];self.assertEqual(signs,r['signs']);self.assertEqual(signs[0]*signs[1],-1)
  self.assertEqual(len(self.b['rows']),22)
 def test_scalar_replay(self):self.assertEqual(run(self.s,self.b,self.c,8192),load('scalar-results.json'))
 def test_scalar_counts(self):
  r=load('scalar-results.json');self.assertEqual(r['prefix'],2972);self.assertEqual(r['passes'],4175)
 def test_analytic(self):self.assertEqual(analytic(self.s,self.b),load('analytic-results.json'))
 def test_authority(self):
  a=load('gate-contracts.json');self.assertEqual((a['open_gates'],a['certified_artifacts']),(0,0));self.assertEqual(self.c['universal'],'OPEN')
 def test_synthetic_perturbation(self):
  from obstruction import run as perturb
  self.assertEqual(perturb(self.s,self.p),load('finite-obstruction.json'));self.assertTrue(all(r['conditional_pass'] for r in load('finite-obstruction.json')['checks']))
 def test_zero_division(self):
  with self.assertRaises(ValueError):div(c(1),c())
if __name__=='__main__':unittest.main()
