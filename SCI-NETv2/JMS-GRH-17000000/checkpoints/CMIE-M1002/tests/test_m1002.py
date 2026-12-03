import unittest
from verify import *

class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.r=json.loads(Path(__file__).resolve().parents[1].joinpath('results.json').read_text()); cls.m,cls.old=direct_shift()
 def test_replay(self):self.assertEqual(run(),self.r)
 def test_nested(self):
  self.assertEqual(len(self.m),160)
  self.assertTrue(all(c<=a<=b<=d for (a,b),(c,d) in zip(self.m,self.old)))
  self.assertEqual(sum(b-a<d-c for (a,b),(c,d) in zip(self.m,self.old)),159)
 def test_mass(self):self.assertGreater(Q(self.m[0][0],S),Q(673,1000))
 def test_second_moment(self):self.assertLess(Q(self.r['absolute_second_moment_bound']),Q(3010301,10**9))
 def test_extension(self):self.assertEqual(self.r['conditional_continuous_end'],1328);self.assertEqual(self.r['first_inconclusive_sample'],1330)
 def test_margin(self):
  for row in self.r['interpolation'][:4]:self.assertGreater(Q(row['margin']),Q(24968,10**6))
 def test_counts(self):self.assertEqual([x['status'] for x in self.r['rows']],['PASS']*5+['INCONCLUSIVE']*3)
 def test_caps(self):
  for a in (33,64,128,1024):
   p,q=pole(a,Q(1,2));self.assertEqual(p,(p*p+q*q)/8);self.assertTrue(cap(p,-q));self.assertLessEqual(p,cusp_bound(q))
 def test_inverse(self):
  p,q=pole(33,Q(1,2));self.assertEqual(4*q/(p*p+q*q),33);self.assertEqual(4*p/(p*p+q*q),Q(1,2))
 def test_guard(self):
  for a,b in ((32,Q(1,2)),(33,0),(33,1)):
   with self.assertRaises(ValueError):pole(a,b)
 def test_residue_normalization(self):
  # synthetic w0=4i/t; x=-w0^2; residue J=x/2.
  from cheb_growth import cm,cs
  p,q=pole(33,Q(1,2));w2=cm((p,q),(p,q));x=cs(w2,-1);res=cs(x,Q(1,2))
  self.assertEqual(cs(res,-2),w2)
if __name__=='__main__':unittest.main()
