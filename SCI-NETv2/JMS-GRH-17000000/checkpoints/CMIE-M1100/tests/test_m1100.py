import copy,json,unittest
from pathlib import Path
from fractions import Fraction as Q
import high_order as ho, replay, residual48 as r, improved_operator as op, cosine48 as c, analytic_bounds as ab
P=Path(__file__).resolve().parents[1]
def load(f):return json.loads((P/f).read_text())
class Checkpoint(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.slabs=[load('slab-40-44.json'),load('slab-44-48.json')];cls.results=load('residual48-results.json');cls.h=[tuple(map(Q,a)) for a in cls.results['moments']];cls.cos=load('cosine48-results.json');cls.ref=load('refined-48.json')
 def test_parent_height(self):self.assertEqual(load('parent-checkpoint.json')['conditional_complete_height'],40)
 def test_first_slab(self):
  d=replay.check(self.slabs[0]);self.assertEqual((d['segments'],d['failed'],d['winding'],d['valid_brackets']),(80,0,4,4));self.assertTrue(d['conditional_complete'])
 def test_second_slab(self):
  d=replay.check(self.slabs[1]);self.assertEqual((d['segments'],d['failed'],d['winding'],d['valid_brackets']),(80,0,5,5));self.assertTrue(d['conditional_complete'])
 def test_gap_rejected(self):
  d=copy.deepcopy(self.slabs[0]);d['records'].pop(1)
  with self.assertRaises(ValueError):replay.check(d)
 def test_wrong_winding_rejected(self):
  d=copy.deepcopy(self.slabs[1]);d['winding']=4
  with self.assertRaises(ValueError):replay.check(d)
 def test_tampered_error_rejected(self):
  d=copy.deepcopy(self.slabs[0]);d['records'][0]['error']='0'
  with self.assertRaises(ValueError):replay.check(d)
 def test_new_brackets(self):
  parent=load('new-brackets.json')['rows']+[dict(lower=a['t'],upper=b['t'],signs=[a['sign'],b['sign']]) for slab in self.slabs for a,b in slab['brackets']]
  self.assertEqual(len(self.ref['rows']),18);self.assertEqual(self.ref['bits'],960)
  for j,(row,p) in enumerate(zip(self.ref['rows'],parent),23):
   l,u=Q(row['lower']),Q(row['upper']);self.assertEqual(row['index'],j);self.assertEqual(u-l,Q(3,2**960));self.assertTrue(Q(p['lower'])<l<u<Q(p['upper']));self.assertEqual(row['signs'],p['signs'])
   for s,(a,b) in zip(row['signs'],row['enclosures']):self.assertTrue(Q(a)>0 if s==1 else Q(b)<0)
 def test_moments(self):
  h,m=r.build(load('fresh-320.json'),load('deep-brackets.json'),self.ref);self.assertEqual(h,self.h);self.assertEqual(m,Q(self.results['mass_upper']));self.assertLess(m,Q(487,1000))
 def test_rank54(self):
  rows=[a for a in self.results['results'] if a['rank']==54];self.assertEqual(len(rows),3)
  for row in rows:
   v=op.verify(self.h,row['kind'],row['proposal']);self.assertTrue(v['conditional_pass']);self.assertEqual(v['margin_numerators'],row['margin_numerators'])
 def test_higher_inconclusive(self):
  rows=[a for a in self.results['results'] if a['rank']>54];self.assertEqual(len(rows),9);self.assertFalse(any(a['conditional_pass'] for a in rows))
 def test_cosine_samples(self):
  m=c.shift([r.outward(a,b) for a,b in self.h]);rows={a['s']:a for a in self.cos['rows']}
  for s in (2,4,128,512,1000,1328,1604,1606,1608,1628):
   (a,b),n=c.evaluate(s,m);self.assertEqual([str(Q(a,r.S)),str(Q(b,r.S))],rows[s]['interval']);self.assertEqual(n,rows[s]['N'])
 def test_continuous_replay(self):
  m=Q(self.results['mass_upper']);r0=self.h[0][0];abs2=self.h[1][1]/144*Q(1152,1151);self.assertEqual(abs2,Q(self.cos['absolute_second_moment_bound']));self.assertTrue(self.h[1][0]/144>c.MASS/144*(c.cosh_upper(Q(1,6))-1) and r0>c.MASS*(c.cosh_upper(Q(1,6))-1))
  end=2;prev=None;minimum=None
  for row in self.cos['rows']:
   s=row['s'];b=max(map(abs,map(Q,row['interval'])));self.assertEqual(row['status'],'PASS' if b<r0 else 'INCONCLUSIVE')
   if prev is not None:
    margin=r0-max(prev,b)-abs2*c.cosh_upper(c.BETA*s)/2;self.assertEqual(margin,Q(row['margin']))
    if end==s-2 and margin>0:end=s;minimum=margin if minimum is None else min(minimum,margin)
   prev=b
  self.assertEqual(end,1606);self.assertEqual(minimum,Q(self.cos['minimum_margin']));self.assertEqual(sum(a['status']=='PASS' for a in self.cos['rows']),803)
 def test_geometry_resolvent(self):self.assertEqual(ab.run(self.results),load('analytic-results.json'))
 def test_exact_synthetic_nonreal_pole(self):
  a,b=Q(49),Q(1,2);p,q=4*b/(a*a+b*b),4*a/(a*a+b*b);self.assertGreater(p,0);self.assertLess(p,Q(1,1152));self.assertEqual(p/(p*p+q*q),b/4)
 def test_malformed_root_rejected(self):
  d=copy.deepcopy(self.ref);d['rows'][0]['signs'][0]*=-1
  with self.assertRaises(ValueError):r.build(load('fresh-320.json'),load('deep-brackets.json'),d)
if __name__=='__main__':unittest.main()
