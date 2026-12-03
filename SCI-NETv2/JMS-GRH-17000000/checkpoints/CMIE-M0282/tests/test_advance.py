import unittest
from fractions import Fraction as Q
from advance import inputs,phase,band,wedge,low_index_limit,run
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.L,cls.U,cls.tail=inputs()
 def test_input(self):self.assertLess(self.tail,Q(21,20))
 def test_band(self):self.assertEqual(band(self.L,self.U)['r_max'],560)
 def test_negative_phase_boundary(self):
  self.assertTrue(phase(0,560));self.assertFalse(phase(0,561))
 def test_unjustified_band(self):
  with self.assertRaises(ValueError):band(self.L,self.U,561)
 def test_wedges(self):
  for d,k,j in [(6,5,2),(8,9,4),(10,16,5),(12,32,6),(14,91,6),(15,166,7),(16,417,7)]:self.assertLess(Q(wedge(self.L,self.U,d,k,j)['boundary_ratio_upper']),1)
 def test_insufficient_wedge(self):
  with self.assertRaises(ValueError):wedge(self.L,self.U,16,416,7)
 def test_endpoint_scope(self):
  with self.assertRaises(ValueError):wedge(self.L,self.U,25,100,7)
 def test_invalid_index(self):
  with self.assertRaises(ValueError):phase(True,0)
 def test_dyadic(self):self.assertEqual([low_index_limit(m) for m in (21,24,30,36,48,60)],[1,4,15,54,667,8593])
 def test_dyadic_reject(self):
  with self.assertRaises(ValueError):low_index_limit(20)
 def test_certification_closed(self):
  x=run();self.assertEqual(x['universal'],'OPEN');self.assertEqual(x['approved_gates'],0);self.assertEqual(x['certified_artifacts'],0)
if __name__=='__main__':unittest.main()
