import unittest,json,copy
from fractions import Fraction as Q
from pathlib import Path
from dyadic import I
from centered import compute,bound,div,c,overlap
from precondition import verify
from coefficient_bounds import run as sweep
# Local operator module deliberately loaded by file path (avoid shadowing Python stdlib).
import importlib.util
spec=importlib.util.spec_from_file_location('spectral_operator',Path(__file__).resolve().parents[1]/'spectral_operator.py')
op=importlib.util.module_from_spec(spec);spec.loader.exec_module(op)
from recordcheck import check

def load(p):return json.loads(Path(p).read_text())
class TestAdvance(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.old=load('inherited-spectral-input.json');cls.new=load('spectral-input.json');cls.center=load('centered-fresh.json');cls.brackets=load('parent-zero-brackets.json');cls.pre=load('precondition-results.json');cls.coeff=load('coefficient-results.json')
 def test_moment_overlap(self):self.assertTrue(all(I(*x).overlap(I(*y)) for x,y in zip(self.old['moments'],self.new['moments'])))
 def test_power_overlap(self):self.assertTrue(all(I(*x).overlap(I(*y)) for x,y in zip(self.old['scaled_power_sums'],self.new['scaled_power_sums'])))
 def test_moment_scope(self):self.assertEqual(self.new['moment_orders'],list(range(0,145,2)))
 def test_cauchy_tail(self):self.assertLess(bound(72),Q(7,10**76))
 def test_centered_replay(self):self.assertEqual(compute(self.new,19),self.center)
 def test_zero_denominator(self):
  with self.assertRaises(ValueError):div(c(1),c())
 def test_invalid_normalization(self):
  j=copy.deepcopy(self.new);j['moments'][0]=['0','1']
  with self.assertRaises(ValueError):compute(j,5)
 def test_inherited_coefficients(self):
  old=load('inherited-herglotz-results.json')['moments'];self.assertTrue(all(overlap((I(*x['real']),I(*x['imag'])),(I(*y['real']),I(*y['imag']))) for x,y in zip(self.center['coefficients'],old)))
 def test_arithmetic_center(self):
  r=load('arithmetic-center-results.json');self.assertTrue(r['overlap']);self.assertTrue(I(*self.center['coefficients'][0]['real']).overlap(I(*r['dirichlet']['imag'])))
 def test_ldl_scope(self):self.assertEqual(self.center['passes'],15)
 def test_precondition_replay(self):
  p=next(r for r in self.pre if r['rank']==18);self.assertEqual(verify(self.center,[[tuple(map(Q,z)) for z in row] for row in p['proposal']]),p)
 def test_singular_preconditioner(self):
  with self.assertRaises(ValueError):verify(self.center,[[(Q(0),Q(0))]])
 def test_negative_control(self):
  j={'coefficients':[{'real':['1','1'],'imag':['0','0']},{'real':['2','2'],'imag':['0','0']}]};p=[[(Q(1),Q(0)),(Q(0),Q(0))],[(Q(0),Q(0)),(Q(1),Q(0))]];self.assertFalse(verify(j,p)['conditional_pass'])
 def test_inconclusive_rank(self):self.assertTrue(all(not r['conditional_pass'] for r in self.pre if r['rank']>=19))
 def test_coefficient_prefix(self):
  r=sweep(self.new,self.brackets,self.center,1442);self.assertEqual(r['prefix'],1441);self.assertEqual(r['rows'],self.coeff['rows'][:1442])
 def test_coefficient_summary(self):self.assertEqual(sum(x['conditional_pass'] for x in self.coeff['rows']),2480)
 def test_contour(self):self.assertEqual(check(load('contour-T28.json')),load('contour-replay.json'))
 def test_new_signs(self):
  j=load('sign-extension-results.json');self.assertFalse(j['complex_contour_complete']);last=Q(28)
  for r in j['rows']:
   a,b=Q(r['a']),Q(r['b']);self.assertTrue(last<a<b<=32);last=b
   signs=[1 if Q(lo)>0 else -1 if Q(hi)<0 else 0 for lo,hi in r['intervals']];self.assertEqual(signs,r['signs']);self.assertEqual(signs[0]*signs[1],-1)
  self.assertEqual(len(j['rows']),4)
 def test_operator_geometry(self):self.assertEqual(op.run(),load('operator-results.json'))
 def test_operator_real(self):self.assertEqual(op.norm2(op.cayley(op.node(29,0))),1)
 def test_operator_nonreal(self):self.assertGreater(op.norm2(op.cayley(op.node(29,Q(1,2)))),1)
 def test_authority(self):
  j=load('gate-contracts.json');self.assertEqual(j['open_gates'],0);self.assertEqual(j['certified_artifacts'],0);self.assertEqual(self.center['universal'],'OPEN')
if __name__=='__main__':unittest.main()
