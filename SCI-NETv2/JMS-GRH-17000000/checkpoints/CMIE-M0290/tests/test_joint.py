import unittest
from fractions import Fraction as Q
from advance import inputs
from joint import damping,wedge,low_constants,low_limit,polynomial_checks,run
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.L,cls.U,_=inputs()
 def test_damping(self): self.assertGreater(damping(),0)
 def test_wedges(self):
  for a,b,K in [(17,1,600),(35,2,1200),(179,10,10000),(359,20,100000)]: self.assertLess(Q(wedge(self.L,self.U,a,b,K)['log_ratio_power_upper']),0)
 def test_insufficient_wedge(self):
  with self.assertRaises(ValueError):wedge(self.L,self.U,359,20,1)
 def test_scope(self):
  with self.assertRaises(ValueError):wedge(self.L,self.U,20,1,100000)
 def test_low(self):self.assertTrue(all(low_constants().values()))
 def test_dyadic(self):self.assertEqual([low_limit(m) for m in (21,24,30,36,48,60)],[15,31,127,511,8191,131071])
 def test_dyadic_invalid(self):
  with self.assertRaises(ValueError):low_limit(20)
 def test_synthetic(self):
  r=polynomial_checks();self.assertEqual(r['identity_degrees'],list(range(13)));self.assertLess(r['synthetic_negative_approx'],0);self.assertTrue(r['not_hecke'])
 def test_gates(self):
  r=run();self.assertEqual((r['universal'],r['approved_gates'],r['certified_artifacts']),('OPEN',0,0))
if __name__=='__main__':unittest.main()
