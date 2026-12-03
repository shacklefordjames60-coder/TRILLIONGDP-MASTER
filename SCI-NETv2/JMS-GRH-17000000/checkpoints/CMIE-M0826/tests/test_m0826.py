import unittest,json,sys
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
import cheb_growth as g, improved_operator as op, refine960 as r
from dyadic import I
sys.set_int_max_str_digits(0)
def read(f):return json.loads(Path(f).read_text())
class Checks(unittest.TestCase):
 def test_root_width(self):
  d=read('deep-brackets.json');self.assertEqual(len(d['rows']),22)
  for x in d['rows']:self.assertEqual(Q(x['upper'])-Q(x['lower']),Q(3,2**960))
 def test_root_signs_and_nesting(self):
  for a,b in zip(read('parent-brackets.json')['rows'],read('deep-brackets.json')['rows']):
   self.assertTrue(Q(a['lower'])<Q(b['lower'])<Q(b['upper'])<Q(a['upper']));self.assertEqual(b['signs'],a['signs']);self.assertEqual(b['signs'][0]*b['signs'][1],-1)
   self.assertEqual([1 if Q(x)>0 else -1 if Q(y)<0 else 0 for x,y in b['enclosures']],b['signs'])
 def test_moment_overlaps(self):
  a,b=read('fresh-spectral.json'),read('fresh-320.json')
  for k,n in [('moments',145),('scaled_power_sums',144)]:
   self.assertEqual(len(a[k]),n);self.assertTrue(all(I(*x).overlap(I(*y)) for x,y in zip(a[k],b[k])))
 def test_residual_recompute(self):
  self.assertEqual(r.residual(read('fresh-320.json'),read('deep-brackets.json'),144),read('residual-moments.json'))
  self.assertEqual(r.residual(read('fresh-spectral.json'),read('deep-brackets.json'),120),read('residual-120.json'))
 def test_residual_overlap(self):
  a,b=read('parent-residual-moments.json')['moments'],read('residual-120.json')['moments'];self.assertEqual(len(a),100);self.assertTrue(all(I(*x).overlap(I(*y)) for x,y in zip(a,b)))
 def test_rank60_replay(self):
  h=[tuple(map(Q,v)) for v in read('residual-120.json')['moments']]
  for row in read('residual-rank60.json')['results']:
   v=op.verify(h,row['kind'],row['proposal']);self.assertTrue(v['conditional_pass']);self.assertEqual(v['margin_numerators'],row['margin_numerators'])
 def test_rank80_replay(self):
  h=op.enclosures(read('fresh-320.json'))
  for row in read('full-rank80.json')['results']:
   v=op.verify(h,row['kind'],row['proposal']);self.assertTrue(v['conditional_pass']);self.assertEqual(v['margin_numerators'],row['margin_numerators'])
 def test_ellipse(self):self.assertTrue(all(x>0 for x in g.geometry()));self.assertLess(g.RHO,Q(4,3))
 def test_polynomial_recurrence(self):
  for y in (Q(0),Q(1,4),Q(1,2),Q(1)):
   v=2*y-1;a,b=Q(1),v
   for n,p in enumerate(g.polys(20)):
    self.assertEqual(sum(c*y**j for j,c in enumerate(p)),a);a,b=b,2*v*b-a
 def test_growth_sweep(self):
  d=g.sweep(read('residual-moments.json'));self.assertEqual(d,read('cheb-sweep-144.json'));self.assertEqual(d['consecutive'],130);self.assertEqual(d['violations'],0)
 def test_negative_control(self):self.assertEqual(g.synthetic()['first_violation'],6)
 def test_bounds(self):
  d=read('cheb-bounds-120.json')
  for row in d['disk']:self.assertEqual(Q(row['upper']),g.bound(row['U'],120))
  for row in d['negative']:self.assertEqual(Q(row['upper']),g.bound(-row['u'],120,True))
  self.assertLess(g.bound(32,120),Q(1,10**78))
 def test_scope_reject(self):
  for u in (0,64,128):
   with self.assertRaises(ValueError):g.bound(u,120)
 def test_tail_constants(self):
  self.assertTrue(sum(Q(7**k,factorial(k)) for k in range(26))>1080)
  self.assertGreater(Q(13,10)*1080-49,1900*Q(7,10))
 def test_gen_identity(self):
  # sum_n T_n(v) z^n has recurrence denominator 1-2vz+z^2.
  for y in (Q(1,5),Q(1,2),Q(4,5)):
   a=[sum(c*y**j for j,c in enumerate(p)) for p in g.polys(12)];v=2*y-1
   self.assertEqual(a[1]-2*v*a[0],-v)
   self.assertTrue(all(a[n]-2*v*a[n-1]+a[n-2]==0 for n in range(2,13)))
if __name__=='__main__':unittest.main()
