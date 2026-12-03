import unittest,copy
from fractions import Fraction as Q
from advance import inputs,compute,geometry,load,ratio_upper,T,K,R,P,q
from replay import check

class Test1250(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.roots,cls.residual,cls.replays=inputs(); cls.d=compute(cls.roots,cls.residual)
 def test_band_exact(self): self.assertEqual(self.d,load('results.json')['band'])
 def test_new_contour_replay(self): self.assertEqual(self.replays,load('results.json')['contours'])
 def test_winding(self): self.assertEqual(sum(r['winding'] for r in self.replays),10)
 def test_segments(self): self.assertEqual(sum(r['segments'] for r in self.replays),336)
 def test_mass(self): self.assertLess(Q(self.d['mass_upper']),Q(9,25))
 def test_damping(self): self.assertGreater(Q(self.d['damping_margin']),0)
 def test_phase_lower(self): self.assertGreater(Q(self.d['lower_beta_coefficient']),15)
 def test_phase_positive(self): self.assertLess(Q(self.d['phase_positive_squared']),P**2)
 def test_phase_negative(self): self.assertLessEqual(Q(self.d['phase_negative']),P)
 def test_ratio(self): self.assertLess(Q(self.d['tail_ratio_upper']),Q(7,1000))
 def test_geometry(self): self.assertEqual(geometry(),load('results.json')['geometry'])
 def test_synthetic_cusp(self):
  a,b=Q(73),Q(1,2);p=4*b/(a*a+b*b);z=4*a/(a*a+b*b);v=p*p+z*z
  self.assertTrue(0<p<Q(1,2592));self.assertEqual(p,v/8);self.assertGreater(z,18*v);self.assertLess(v,Q(1,18)**2)
 def test_tamper_error(self):
  d=load('slab-64-68.json');d['records'][0]['error']='0'
  with self.assertRaises(ValueError):check(d)
 def test_tamper_count(self):
  d=load('slab-68-72.json');d['winding']=4
  with self.assertRaises(ValueError):check(d)
 def test_tamper_gap(self):
  d=load('slab-64-68.json');del d['records'][0]
  with self.assertRaises(ValueError):check(d)
 def test_bad_root_count(self):
  with self.assertRaises(ValueError):compute(self.roots[:-1],self.residual)
 def test_bad_ratio_scope(self):
  with self.assertRaises(ValueError):ratio_upper(K,R,q,q)
 def test_large_mass_rejection(self):
  d=copy.deepcopy(self.residual);d['moments'][0][1]='1'
  with self.assertRaises(ValueError):compute(self.roots,d)

if __name__=='__main__':unittest.main()
