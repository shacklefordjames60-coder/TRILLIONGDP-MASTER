import unittest,json
from pathlib import Path
from fractions import Fraction as Q
from dyadic import I
from chebyshev import *
import improved_operator as op
import residual

def read(p):return json.loads(Path(p).read_text())
class TestCheckpoint(unittest.TestCase):
 def test_root_width(self):
  a=read('deep-brackets.json');self.assertEqual(len(a['rows']),22)
  for r in a['rows']:self.assertEqual(Q(r['upper'])-Q(r['lower']),Q(3,2**640))
 def test_root_nesting(self):
  for a,b in zip(read('parent-brackets.json')['rows'],read('deep-brackets.json')['rows']):
   self.assertTrue(Q(a['lower'])<Q(b['lower'])<Q(b['upper'])<Q(a['upper']));self.assertEqual(a['signs'],b['signs'])
 def test_endpoint_signs(self):
  for r in read('deep-brackets.json')['rows']:
   signs=[1 if Q(a)>0 else -1 if Q(b)<0 else 0 for a,b in r['enclosures']];self.assertEqual(signs,r['signs']);self.assertEqual(signs[0]*signs[1],-1)
 def test_residual_recompute(self):
  self.assertEqual(residual.residual(read('fresh-spectral.json'),read('deep-brackets.json'),100),read('residual-moments.json'))
 def test_overlap(self):
  a,b=read('parent-residual-moments.json')['moments'],read('residual-moments.json')['moments'];self.assertEqual(len(a),60);self.assertTrue(all(I(*x).overlap(I(*y)) for x,y in zip(a,b)))
 def test_width(self):
  a,b=[I(*read(f)['moments'][39]) for f in ('parent-residual-moments.json','residual-moments.json')];self.assertLess((b.hi-b.lo)*10**95,a.hi-a.lo)
 def test_rank41_replay(self):
  h=[tuple(map(Q,v)) for v in read('residual-moments.json')['moments']];rows=read('residual-rank41.json')['results'];self.assertEqual([r['kind'] for r in rows],['H0','H1','H0-H1'])
  for row in rows:
   v=op.verify(h,row['kind'],row['proposal']);self.assertTrue(v['conditional_pass']);self.assertEqual(v['margin_numerators'],row['margin_numerators'])
 def test_rank42_replay(self):
  h=[tuple(map(Q,v)) for v in read('residual-moments.json')['moments']];rows=read('residual-rank42.json')['results'];self.assertTrue(rows[0]['conditional_pass']);self.assertFalse(rows[1]['conditional_pass'])
  for row in rows:self.assertEqual(op.verify(h,row['kind'],row['proposal'])['margin_numerators'],row['margin_numerators'])
 def test_ellipse(self):self.assertEqual(ELLIPSE_MARGIN,Q(3979,122500));self.assertGreater(ELLIPSE_MARGIN,0)
 def test_sqrt_lower(self):
  for a in (Q(3),Q(5,4),Q(128,60)-1):
   w=lower_w(a);self.assertGreater(w,a);self.assertLessEqual((w-a)**2,a*a-1)
 def test_polynomial_residual(self):
  # exact rational identity, numerator divisible by 1-v*y at y=1/v
  for u in (Q(8),Q(32),Q(-64)):
   a=128/u-1
   for N in range(1,8):
    self.assertEqual(T(N,a)/T(N,a),1)
    for y in (Q(0),Q(1,3),Q(1)):
     t=2*y-1; den=1-u*y/64; approx=(1-T(N,t)/T(N,a))/den
     self.assertEqual(1/den-approx,T(N,t)/(T(N,a)*den))
 def test_chebyshev_bound(self):
  for u in (8,16,32,48,56,60):self.assertLess(disk_bound(u,82),geometric(u,82))
  self.assertLess(disk_bound(32,82),Q(1,10**51))
 def test_negative_axis(self):self.assertLess(negative_real_bound(512,82),Q(1,10**13))
 def test_scope_reject(self):
  for u in (0,64,100):
   with self.assertRaises(ValueError):disk_bound(u,82)
  with self.assertRaises(ValueError):negative_real_bound(3072,82)
 def test_recompute_bounds(self):self.assertEqual(run(82),read('chebyshev-rank41.json'))
if __name__=='__main__':unittest.main()
