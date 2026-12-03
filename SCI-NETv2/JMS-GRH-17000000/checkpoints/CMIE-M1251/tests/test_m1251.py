import unittest,copy
from fractions import Fraction as Q
import next_band as n
from replay import check
class Test1251(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.roots,cls.residual,cls.replays=n.inputs();cls.band=n.compute(cls.roots,cls.residual);cls.saved=n.load('results.json')
 def test_exact_band(self):self.assertEqual(self.band,self.saved['band'])
 def test_exact_contours(self):self.assertEqual(self.replays,self.saved['contours'])
 def test_scope(self):self.assertEqual((len(self.roots),self.band['height'],self.band['r_max']),(74,76,43110))
 def test_segments(self):self.assertEqual(sum(r['segments'] for r in self.replays),352)
 def test_winding(self):self.assertEqual(sum(r['winding'] for r in self.replays),5)
 def test_mass(self):self.assertLess(Q(self.band['mass_upper']),Q(17,50))
 def test_damping(self):self.assertGreater(Q(self.band['damping_margin']),0)
 def test_lower_phase(self):self.assertGreater(Q(self.band['lower_beta_coefficient']),15)
 def test_positive_phase(self):self.assertLess(Q(self.band['phase_positive_squared']),n.P*n.P)
 def test_negative_phase(self):self.assertEqual(Q(self.band['phase_negative']),n.P)
 def test_boundary_ratio(self):self.assertLess(Q(self.band['tail_ratio_upper']),Q(2237,10**13))
 def test_geometry(self):self.assertEqual(n.geometry(),self.saved['geometry'])
 def test_synthetic_nonreal(self):
  a,b=Q(77),Q(1,2);p=4*b/(a*a+b*b);q=4*a/(a*a+b*b);v=p*p+q*q
  self.assertTrue(0<p<Q(1,2888));self.assertEqual(p,v/8);self.assertGreater(q,19*v);self.assertLess(v,Q(1,19)**2)
 def test_tamper_count(self):
  d=n.load('slab-74-76.json');d['winding']=1
  with self.assertRaises(ValueError):check(d)
 def test_tamper_error(self):
  d=n.load('slab-72-74.json');d['records'][0]['error']='0'
  with self.assertRaises(ValueError):check(d)
 def test_tamper_gap(self):
  d=n.load('slab-72-74.json');del d['records'][0]
  with self.assertRaises(ValueError):check(d)
 def test_wrong_root_count(self):
  with self.assertRaises(ValueError):n.compute(self.roots[:-1],self.residual)
 def test_bad_mass(self):
  d=copy.deepcopy(self.residual);d['moments'][0][1]='1'
  with self.assertRaises(ValueError):n.compute(self.roots,d)
if __name__=='__main__':unittest.main()
