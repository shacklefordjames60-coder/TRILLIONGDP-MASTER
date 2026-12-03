import json, unittest, copy
from fractions import Fraction as Q
from pathlib import Path
import improved_operator as op
import toeplitz as tp
import bounds,witness
from dyadic import I,powers

def load(p): return json.loads(Path(p).read_text())
class Audit(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.s=load('fresh-spectral.json');cls.old=load('spectral-input.json');cls.h=op.enclosures(cls.s);cls.c=load('fresh-centered.json');cls.r=load('fresh-rank-results.json');cls.t=load('tight-results.json')
 def test_moment_scope(self):self.assertEqual(self.s['moment_orders'],list(range(0,241,2)));self.assertEqual(len(self.h),120)
 def test_inherited_moments(self):self.assertTrue(all(I(*a).overlap(I(*b)) for a,b in zip(self.s['moments'],self.old['moments'])))
 def test_inherited_power_sums(self):self.assertTrue(all(I(*a).overlap(I(*b)) for a,b in zip(self.s['scaled_power_sums'],self.old['scaled_power_sums'])))
 def test_newton_replay(self):self.assertTrue(all(a.overlap(I(*b)) for a,b in zip(powers([I(*x) for x in self.s['moments']],60),self.s['scaled_power_sums'])))
 def test_crosscheck(self):
  r=load('crosscheck-results.json');self.assertEqual(r['matches'],8)
  for row in r['rows']:self.assertTrue(I(*row['enclosure']).overlap(I(*self.s['moments'][row['order']//2])))
 def test_legacy_failure(self):self.assertTrue(all(not x['conditional_pass'] for x in load('rank-results.json')))
 def test_new_matrix_summary(self):self.assertEqual(len(self.r),15);self.assertTrue(all(x['conditional_pass'] and min(map(int,x['margin_numerators']))>0 for x in self.r))
 def test_rank60_replay(self):
  for r in self.r:
   if r['rank']==60:self.assertEqual(op.verify(self.h,r['kind'],r['proposal']),r)
 def test_tight_support(self):
  r=self.t[-1];self.assertEqual(r['rank'],60);self.assertTrue(r['conditional_pass']);self.assertEqual(op.verify(self.h,r['kind'],r['proposal']),r)
 def test_invalid_proposal(self):
  with self.assertRaises(ValueError):op.verify(self.h,'H0',[[0]])
 def test_negative_support(self):self.assertFalse(op.verify([(Q(1),Q(1)),(Q(3,4),Q(3,4))],'611383H0/1000000-H1',[[1<<op.PBITS]])['conditional_pass'])
 def test_toeplitz_replay(self):
  r=load('toeplitz-rank39.json')[0];got=tp.verify(self.c,r['proposal']);got=json.loads(json.dumps(got));self.assertEqual(got,r);self.assertTrue(r['conditional_pass'])
 def test_toeplitz_inconclusive(self):self.assertFalse(load('toeplitz-results.json')[-1]['conditional_pass'])
 def test_toeplitz_bad_diagonal(self):
  r=copy.deepcopy(self.c);r['coefficients'][0]['imag']=['1','1']
  with self.assertRaises(ValueError):tp.verify(r,[[(1,0)]])
 def test_bound_replay(self):self.assertEqual(bounds.run(load('refined-brackets.json'),self.old,self.s),load('bounds-results.json'))
 def test_bound_domain(self):
  with self.assertRaises(ValueError):bounds.error(60,Q(1),Q(1))
 def test_bound_improvement(self):self.assertLess(Q(load('bounds-results.json')['error_bounds'][0]['error_upper']),Q(3,10**42))
 def test_count(self):self.assertEqual(load('bounds-results.json')['finite_inequalities'],7260)
 def test_witness(self):self.assertEqual(witness.run(),load('witness-results.json'));self.assertLess(Q(witness.run()['negative_upper_bound']),0)
 def test_witness_real_coeffs(self):self.assertEqual(load('witness-results.json')['interpolation_values'],[['0','0'],['0','0'],['0','1'],['0','-1']])
 def test_scope_authority(self):
  g=load('gate-contracts.json');self.assertEqual((g['open_gates'],g['certified_artifacts']),(0,0));self.assertEqual(self.s['universal'],'OPEN')
if __name__=='__main__':unittest.main()
