import unittest,json,sys
from fractions import Fraction as Q
from pathlib import Path
import band,inertia,wedges

class Verification(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.L,cls.U,cls.tail=band.inputs();cls.b=band.run();cls.w=wedges.run();cls.i=inertia.run()
 def test_tail_mass(self):self.assertLess(self.tail,Q(7,10))
 def test_node_count(self):self.assertEqual(len(self.L),22)
 def test_bounds(self):self.assertTrue(all(band.q<l<=u<1 for l,u in zip(self.L,self.U)))
 def test_damping(self):self.assertGreater(2*(1-Q(1,2048)-band.c)-(1-band.c**2)*band.q,0)
 def test_phase_uniform(self):self.assertLess(Q(16*3200,1008)-1,32*band.P)
 def test_phase_monotonic(self):
  for k in range(128):
   seen=False
   for r in range(3201):
    ok=band.phase(k,r)
    self.assertFalse(seen and not ok);seen|=ok
 def test_boundary_count(self):self.assertEqual(sum(x['tail'] is not None for x in self.b['phase_rows'])+1,79)
 def test_worst(self):self.assertLess(Q(self.b['worst']['ratio_upper_1e12']),Q(1,20000))
 def test_band_replay(self):self.assertEqual(self.b,json.loads(Path('band-results.json').read_text()))
 def test_wedge_replay(self):self.assertEqual(self.w,json.loads(Path('wedge-results.json').read_text()))
 def test_unsupported_wedge(self):
  with self.assertRaises(ValueError):wedges.wedge(61,7000,self.L,self.U)
 def test_invalid_wedge(self):
  with self.assertRaises(ValueError):wedges.wedge(0,1,self.L,self.U)
 def test_max_wedge(self):self.assertEqual(self.w['wedges'][-1]['slope'],60)
 def test_inertia_replay(self):self.assertEqual(self.i,json.loads(Path('inertia-results.json').read_text()))
 def test_negative_pivots(self):self.assertEqual([r['rank'] for r in self.i['rows'] if r['pivot_sign']<0],[13,15])
 def test_positive_determinant_indefinite(self):self.assertTrue(all(r['determinant_sign']==1 and r['negative_inertia']==2 and not r['positive_definite'] for r in self.i['rows'][14:]))
 def test_real_only(self):self.assertTrue(all(p>0 for p in inertia.pivots(inertia.moments(15,()),8)))
 def test_singular_no_verdict(self):
  with self.assertRaises(ValueError):inertia.pivots([Q(1),Q(1),Q(1)],2)
 def test_scope_rejection(self):
  with self.assertRaises(ValueError):inertia.pivots([Q(1)],2)
 def test_certification(self):self.assertTrue(all(r['certified_artifacts']==0 for r in (self.b,self.w,self.i)))
 def test_deflation(self):
  import deflate
  r=deflate.run();self.assertEqual(r,json.loads(Path("deflation-results.json").read_text()));self.assertEqual(r["rows"][-1]["negative_pivot_ranks"],[5,6])
 def test_filter_reject(self):
  import deflate
  with self.assertRaises(ValueError):deflate.filter_moments([Q(1)],[Q(1),Q(1)],1)
if __name__=='__main__':unittest.main()
