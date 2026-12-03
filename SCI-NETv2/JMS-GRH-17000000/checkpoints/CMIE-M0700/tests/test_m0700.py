import json, unittest
from fractions import Fraction as Q
from pathlib import Path
import residual, bounds, reconcile, improved_operator as o, toeplitz
from dyadic import I

def load(name):return json.loads(Path(name).read_text())
class Verification(unittest.TestCase):
 def test_overlap(self):
  r=reconcile.run();self.assertEqual(r['moments'],{'matched':121,'inherited':121});self.assertEqual(r['scaled_power_sums'],{'matched':120,'inherited':120})
 def test_fresh_scope(self):
  s=load('fresh-spectral.json');self.assertEqual(s['moment_orders'],list(range(0,289,2)));self.assertEqual(len(s['scaled_power_sums']),144);self.assertEqual(s['dps'],480)
 def test_brackets(self):
  p=load('refined-brackets.json')['rows'];r=load('deep-brackets.json')['rows'];self.assertEqual(len(r),22)
  for a,b in zip(p,r):
   l,u=Q(b['lower']),Q(b['upper']);self.assertTrue(Q(a['lower'])<l<u<Q(a['upper']));self.assertEqual(u-l,Q(3,2**320));self.assertEqual(a['signs'],b['signs'])
   for s,(v,w) in zip(b['signs'],b['enclosures']):self.assertTrue(Q(v)>0 if s==1 else Q(w)<0)
 def test_residual_replay(self):self.assertEqual(residual.residual(load('fresh-spectral.json'),load('deep-brackets.json'),60),load('residual-moments.json'))
 def test_scaling(self):
  # For one node x=1/2, scale-32 power sums are 1, so 64^k h_k=32^k/2.
  for k in range(12):self.assertEqual(Q(64)**k*Q(1,2)**(k+1),Q(2)**(5*k-1))
 def test_residual_certificate(self):
  h=[tuple(map(Q,v)) for v in load('residual-moments.json')['moments']]
  for r in load('residual-rank20.json')['results']:
   v=o.verify(h,r['kind'],r['proposal']);self.assertTrue(v['conditional_pass']);self.assertEqual(v['margin_numerators'],r['margin_numerators'])
 def test_residual_mass(self):
  a,b=map(Q,load('residual-moments.json')['moments'][0]);self.assertTrue(0<a<=b<Q(7,10))
 def test_full_certificates_record(self):
  r=load('hankel-rank72.json')['results'];self.assertEqual([x['kind'] for x in r],['H0','H1','611383H0/1000000-H1']);self.assertTrue(all(x['rank']==72 and x['conditional_pass'] and min(map(int,x['margin_numerators']))>0 for x in r))
 def test_disk_bound(self):
  self.assertLess(bounds.disk_bound(32),Q(234,10**21));self.assertLess(bounds.disk_bound(16),Q(297,10**36));self.assertEqual(bounds.run(),load('residual-bounds.json'))
  with self.assertRaises(ValueError):bounds.disk_bound(64)
 def test_unknown_disk_geometry(self):
  self.assertEqual(1/bounds.B,Q(4095,64));self.assertGreater(bounds.B,Q(1,64))
 def test_invalid_proposal(self):
  with self.assertRaises(ValueError):o.verify([(Q(1),Q(1))]*4,'H0',[[0]])
 def test_toeplitz_record(self):
  r=load('toeplitz-new.json');self.assertEqual(r[0]['rank'],54);self.assertTrue(r[0]['conditional_pass']);self.assertTrue(all(int(v)>0 for v in r[0]['margin_numerators']))
 def test_rank55_record(self):
  v=load('toeplitz-rank55.json')[0];self.assertEqual(v['rank'],55);self.assertTrue(v['conditional_pass']);self.assertTrue(all(int(x)>0 for x in v['margin_numerators']))
 def test_authority(self):
  s=load('parent-checkpoint.json');self.assertEqual(s['approved_gates'],0);self.assertEqual(s['certified_artifacts'],0);self.assertFalse(s['production_authorized'])
if __name__=='__main__':unittest.main()
