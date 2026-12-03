import unittest
from adaptive import *
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.h,cls.m=load();cls.r=json.loads(Path(__file__).resolve().parents[1].joinpath('results.json').read_text())
 def test_exp(self):
  self.assertEqual(exp_bound(0),1);self.assertGreater(exp_bound(1),Q(2718,1000));self.assertLess(exp_bound(1),Q(2719,1000))
 def test_beta_moments(self):
  for n in (1,157,160):
   term=Q(1)
   for k in range(1,11):
    term*=Q(2*k-1,2*n+2*k-1)
    self.assertLessEqual(term/factorial(2*k),Q(1,2*(2*n+1))**k/factorial(k))
 def test_replay(self):self.assertEqual(sweep(),self.r)
 def test_continuum(self):
  self.assertEqual(continuum(self.r['rows'],self.m),self.r['continuous']);self.assertEqual(self.r['continuous']['interval'],[0,1320]);self.assertGreater(Q(self.r['continuous']['min_margin']),Q(3045443,10**8))
 def test_counts(self):self.assertEqual((self.r['passes'],self.r['inconclusive'],self.r['violations']),(18,4,0))
 def test_prior_overlap(self):
  for s in (1286,1288):
   (a,b),_,_=adaptive(s,self.m);c,d=evaluate(s,self.m);self.assertLessEqual(max(a,c),min(b,d))
 def test_geometry(self):
  for a in (Q(32),Q(33),Q(64)):
   for b in (Q(0),Q(1,2),Q(-1,2)):
    p=16*(a*a-b*b)/(a*a+b*b)**2;q=-32*a*b/(a*a+b*b)**2
    self.assertLessEqual((p-C)**2+q*q,C*C);self.assertLessEqual(q*q,4*BETA**2*(p+BETA**2))
 def test_synthetic_pole(self):
  a,b=Q(33),Q(1,2);A=(a*a-b*b)/16;B=2*a*b/16
  self.assertEqual(4*b/(a*a+b*b),Q(8,4357))
  for v in (0,1,100,10000):self.assertGreater(2*(A+v)/((A+v)**2+B*B),0)
 def test_guard(self):
  with self.assertRaises(ValueError):adaptive(1601,self.m)
if __name__=='__main__':unittest.main()
