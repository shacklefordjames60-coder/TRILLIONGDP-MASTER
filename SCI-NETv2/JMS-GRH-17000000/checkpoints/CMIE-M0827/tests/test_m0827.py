import unittest,json,sys
from fractions import Fraction as Q
from pathlib import Path
from advance import ellipse,sqrt_upper,disk_bound,height_from_rate,sweep
sys.set_int_max_str_digits(0)
def read(p):return json.loads(Path(p).read_text())
class Checks(unittest.TestCase):
 def test_sqrt(self):
  for q in (Q(0),Q(1),Q(2),Q(1,3),Q(16385,16)):
   u=sqrt_upper(q);self.assertGreater(u*u,q);self.assertLessEqual((u-Q(1,2**128))**2,q)
 def test_sharp_bound(self):
  d=ellipse(32);r=Q(d['rho_upper']);s=(r+1/r)/2
  self.assertGreater(s,Q(d['S_upper']));self.assertLess(r,Q(641,500))
  prev=r-Q(1,10**9);sp=(prev+1/prev)/2;C=Q(1024);b=Q(1,4)
  self.assertLess((sp*(C+b)-C)**2,b*b+4*C*b)
 def test_height_monotone(self):
  a=[Q(ellipse(t)['rho_upper']) for t in (32,64,128,256,1024)];self.assertTrue(all(x>y for x,y in zip(a,a[1:])))
 def test_containment_samples(self):
  for T in (32,64,128):
   C=Q(T*T);r=Q(ellipse(T)['rho_upper']);S=(r+1/r)/2
   for a in (Q(T),Q(T)+Q(1,10),Q(T*2),Q(T*10)):
    for b in (Q(0),Q(1,8),Q(1,4),Q(1,2)):
     s=a*a+b*b;u=S*s-C;self.assertGreater(u,0);self.assertGreaterEqual(u*u,(s-C)**2+4*C*b*b)
 def test_disk_bounds(self):
  for v in read('results.json')['bounds']:
   self.assertEqual(Q(v['upper']),disk_bound(v['U'],120,Q(ellipse()['rho_upper'])))
   self.assertLess(Q(v['upper']),disk_bound(v['U'],120,Q(641,500)))
 def test_rate(self):
  self.assertEqual(height_from_rate(Q(11,10)),220);self.assertEqual(height_from_rate(Q(101,100)),20200)
 def test_scope(self):
  for f,args in [(ellipse,(0,)),(height_from_rate,(1,)),(disk_bound,(64,120,Q(641,500)))]:
   with self.assertRaises(ValueError):f(*args)
 def test_sweep_replay(self):
  a=sweep(read('fresh-320.json'),read('deep-brackets.json'));self.assertEqual(a,read('results.json')['sweep']);self.assertEqual(a['consecutive'],131);self.assertEqual(a['violations'],0)
 def test_parent_overlap(self):
  for a,b in zip(read('results.json')['sweep']['rows'],read('parent-cheb-sweep.json')['rows']):
   lo,hi=map(Q,b['interval']);self.assertLessEqual(max(lo,Q(a['lo'])),min(hi,Q(a['hi'])))
if __name__=='__main__':unittest.main()
