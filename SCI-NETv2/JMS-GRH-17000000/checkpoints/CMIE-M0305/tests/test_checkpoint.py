import unittest,json,copy
from fractions import Fraction as Q
from cayley import *
from recordcheck import check
class Checkpoint(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  with open('contour-T24.json') as f:cls.r=json.load(f)
  with open('arithmetic-center.json') as f:cls.a=json.load(f)
  with open('cayley-results.json') as f:cls.c=json.load(f)
 def test_count(self):self.assertEqual(check(self.r)['winding'],15)
 def test_complete(self):self.assertTrue(check(self.r)['conditional_complete'])
 def test_geometry(self):self.assertEqual(check(self.r)['segments'],4298)
 def test_tamper_gap(self):
  r=copy.deepcopy(self.r);r['records'].pop(3)
  with self.assertRaises(ValueError):check(r)
 def test_tamper_count(self):
  r=copy.deepcopy(self.r);r['winding']=16
  with self.assertRaises(ValueError):check(r)
 def test_tamper_sign(self):
  r=copy.deepcopy(self.r);r['brackets'][0][0]['sign']*=-1
  with self.assertRaises(ValueError):check(r)
 def test_unauthorized(self):
  r=copy.deepcopy(self.r);r['certified_artifacts']=30
  with self.assertRaises(ValueError):check(r)
 def test_cayley_exact(self):self.assertEqual(run(),self.c)
 def test_real_node(self):self.assertEqual(norm2(cayley((Q(1,3),Q(0)))),1)
 def test_pole(self):self.assertLess(norm2(inv(cayley(node(25,Q(1,2))))),1)
 def test_cutoff(self):self.assertEqual(cutoff(24)['probe_count'],23)
 def test_growth(self):self.assertEqual(cutoff(24)['bernstein_growth_upper'],'40321/40320')
 def test_arithmetic_overlap(self):
  for k in ('real','imag'):
   a,b=map(Q,self.a['moment'][k]);c,d=map(Q,self.a['dirichlet'][k]);self.assertLessEqual(max(a,c),min(b,d))
 def test_euler_disk(self):self.assertEqual(Q(self.c['euler_disk_parabola_margin']),Q(247,576))
if __name__=='__main__':unittest.main()
