import unittest, json,copy
from pathlib import Path
from fractions import Fraction as Q
from math import comb
from high_order import B,N,geom
from replay import check
from pole import pole,inverse,cap,bounds,result
ROOT=Path(__file__).resolve().parents[1]
class Test(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.r=json.loads((ROOT/'slab-high-order.json').read_text())
 def test_full_geometry_replay(self):self.assertEqual(check(self.r),json.loads((ROOT/'slab-replay.json').read_text()))
 def test_exact_winding(self):self.assertEqual(check(self.r)['winding'],5)
 def test_all_brackets(self):self.assertEqual(check(self.r)['valid_brackets'],5)
 def test_margin(self):self.assertGreater(Q(check(self.r)['minimum_squared_safety_ratio_floor']),Q(1839,1000))
 def test_basis(self):
  for degree in range(N+1):
   pts=[Q(j,N)**degree for j in range(N+1)]
   self.assertEqual([sum(c*v for c,v in zip(row,pts)) for row in B],[Q(comb(l,degree),comb(N,degree)) if l>=degree else Q(0) for l in range(N+1)])
 def test_constant_line(self):
  a,b=(Q(0),Q(0)),(Q(1,16),Q(0));e,d2,r,ok=geom(a,b,[(Q(2),Q(0))]*8,[Q(0)]*8,Q(1));self.assertTrue(ok);self.assertEqual(e,r)
 def test_origin_fail(self):
  a,b=(Q(0),Q(0)),(Q(1),Q(0));e,d2,r,ok=geom(a,b,[(Q(-1)+Q(2*j,7),Q(0)) for j in range(8)],[Q(0)]*8,Q(1));self.assertFalse(ok);self.assertEqual(d2,0)
 def test_tamper_error(self):
  r=copy.deepcopy(self.r);r['records'][0]['error']='0'
  with self.assertRaises(ValueError):check(r)
 def test_tamper_gap(self):
  r=copy.deepcopy(self.r);del r['records'][1]
  with self.assertRaises(ValueError):check(r)
 def test_tamper_bracket(self):
  r=copy.deepcopy(self.r);r['brackets'][0][0]['sign']*=-1
  with self.assertRaises(ValueError):check(r)
 def test_tamper_summary(self):
  r=copy.deepcopy(self.r);r['winding']=0
  with self.assertRaises(ValueError):check(r)
 def test_pole_geometry(self):self.assertEqual(result(),json.loads((ROOT/'pole-results.json').read_text()))
 def test_inverse(self):self.assertEqual(inverse(*pole(37,Q(1,2))),(37,Q(1,2)))
 def test_boundary(self):self.assertFalse(cap(*pole(36,Q(1,2)),36));self.assertFalse(cap(*pole(37,0),36))
 def test_bounds(self):self.assertEqual(bounds(36)['laplace_real_upper'],'1/648');self.assertEqual(bounds(36)['rational_probe_max'],35)
 def test_synthetic(self):self.assertEqual(result()['synthetic_nonreal_count'],4);self.assertEqual(result()['synthetic_factor_winding'],5)
