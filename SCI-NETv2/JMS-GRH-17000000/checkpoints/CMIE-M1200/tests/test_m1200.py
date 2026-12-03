import copy,json,unittest,sys
from pathlib import Path
from fractions import Fraction as Q
import high_order as ho,replay,residual64 as r,improved_operator as op,cosine64 as c,band64,analytic_bounds as ab
P=Path(__file__).resolve().parents[1]
def load(f):return json.loads((P/f).read_text())
class Checkpoint(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.slabs=[load(f'slab-{a}-{a+4}.json') for a in (48,52,56,60)];cls.res=load('residual64-results.json');cls.h=[tuple(map(Q,a)) for a in cls.res['moments']];cls.cos=load('cosine64-results.json');cls.ref=load('refined-64.json');cls.old=load('deep-brackets.json');cls.middle=load('refined-48.json');cls.roots=cls.old['rows']+cls.middle['rows']+cls.ref['rows']
 def test_parent_height(self):self.assertEqual(load('parent-checkpoint.json')['conditional_complete_height'],48)
 def test_four_slabs(self):
  for s,n,w in zip(self.slabs,(92,160,160,164),(4,5,5,5)):
   d=replay.check(s);self.assertEqual((d['segments'],d['failed'],d['winding'],d['valid_brackets']),(n,0,w,w));self.assertTrue(d['conditional_complete'])
 def test_gap(self):
  s=copy.deepcopy(self.slabs[0]);s['records'].pop(1)
  with self.assertRaises(ValueError):replay.check(s)
 def test_false_count(self):
  s=copy.deepcopy(self.slabs[0]);s['winding']=0
  with self.assertRaises(ValueError):replay.check(s)
 def test_false_error(self):
  s=copy.deepcopy(self.slabs[-1]);s['records'][0]['error']='0'
  with self.assertRaises(ValueError):replay.check(s)
 def test_root_nesting(self):
  b=[(a,z) for s in self.slabs for a,z in s['brackets']];self.assertEqual(len(self.ref['rows']),19)
  for j,(row,(a,z)) in enumerate(zip(self.ref['rows'],b),41):
   l,u=Q(row['lower']),Q(row['upper']);self.assertEqual(row['index'],j);self.assertEqual(u-l,Q(3,2**960));self.assertTrue(Q(a['t'])<l<u<Q(z['t']));self.assertEqual(row['signs'],[a['sign'],z['sign']]);self.assertEqual(row['signs'][0]*row['signs'][1],-1)
   for sign,(a,b) in zip(row['signs'],row['enclosures']):self.assertTrue(Q(a)>0 if sign==1 else Q(b)<0)
 def test_alternate(self):
  x=load('alternate-results.json');self.assertTrue(x['shared_interval_backend']);self.assertEqual((x['bracket_endpoints'],x['complex_vertices']),(38,16))
  for rr,s in zip(x['rows'],self.slabs):
   for row,v in zip(rr['brackets'],[v for p in s['brackets'] for v in p]):
    a,b=map(Q,row['interval']);l,u=map(Q,v['enclosure']);self.assertTrue(max(a,l)<=min(b,u));self.assertEqual(row['sign'],v['sign']);self.assertTrue(a>0 if row['sign']==1 else b<0)
   for v in rr['vertices']:
    w=s['records'][v['segment']];self.assertEqual(v['point'],w['a']);self.assertLessEqual(sum(abs(Q(a)-Q(b)) for a,b in zip(v['center'],w['points'][0])),Q(v['error'])+Q(w['errors'][0]))
 def test_moments(self):
  h,m=r.build(load('fresh-320.json'),self.old,{'rows':self.middle['rows']+self.ref['rows']});self.assertEqual(h,self.h);self.assertEqual(m,Q(self.res['mass_upper']));self.assertLess(m,Q(39,100))
 def test_rank50(self):
  rows=[a for a in self.res['results'] if a['rank']==50];self.assertEqual(len(rows),3)
  for row in rows:
   v=op.verify(self.h,row['kind'],row['proposal']);self.assertTrue(v['conditional_pass']);self.assertEqual(v['margin_numerators'],row['margin_numerators'])
 def test_rank51(self):
  rows=[a for a in self.res['results'] if a['rank']==51];self.assertEqual([a['conditional_pass'] for a in rows],[True,False,True])
  for row in rows:self.assertEqual(op.verify(self.h,row['kind'],row['proposal'])['margin_numerators'],row['margin_numerators'])
 def test_higher(self):self.assertFalse(any(a['conditional_pass'] for a in self.res['results'] if a['rank']>=52))
 def test_band(self):self.assertEqual(band64.run(self.res,self.roots),load('band64-results.json'))
 def test_band_mass_guard(self):
  x=copy.copy(self.res);x['mass_upper']='1/2'
  with self.assertRaises(ValueError):band64.run(x,self.roots)
 def test_sample_replay(self):
  m=c.shift([r.outward(a,b) for a,b in self.h]);rows={a['s']:a for a in self.cos['rows']}
  for s in (2,4,256,512,1024,1606,1800,1988,1990,1992,2012):
   (a,b),n=c.evaluate(s,m);self.assertEqual([str(Q(a,r.S)),str(Q(b,r.S))],rows[s]['interval']);self.assertEqual(n,rows[s]['N'])
 def test_continuous(self):
  r0=self.h[0][0];abs2=self.h[1][1]/256*Q(2048,2047);self.assertEqual(abs2,Q(self.cos['absolute_second_moment_bound']));self.assertTrue(self.h[1][0]/256>c.MASS/256*(c.cosh_upper(Q(1,8))-1) and r0>c.MASS*(c.cosh_upper(Q(1,8))-1))
  end=2;prev=None;minimum=None
  for row in self.cos['rows']:
   s=row['s'];b=max(map(abs,map(Q,row['interval'])));self.assertEqual(row['status'],'PASS' if b<r0 else 'INCONCLUSIVE')
   if prev is not None:
    margin=r0-max(prev,b)-abs2*c.cosh_upper(c.BETA*s)/2;self.assertEqual(margin,Q(row['margin']))
    if end==s-2 and margin>0:end=s;minimum=margin if minimum is None else min(minimum,margin)
   prev=b
  self.assertEqual(end,1990);self.assertEqual(minimum,Q(self.cos['minimum_margin']));self.assertEqual(sum(a['status']=='PASS' for a in self.cos['rows']),995)
 def test_pole_geometry(self):self.assertEqual(ab.run(self.res),load('analytic-results.json'))
 def test_synthetic_nonreal(self):
  a,b=Q(65),Q(1,2);p,q=4*b/(a*a+b*b),4*a/(a*a+b*b);self.assertGreater(p,0);self.assertLess(p,Q(1,2048));self.assertEqual(p/(p*p+q*q),b/4)
 def test_wrong_root_sign(self):
  x=copy.deepcopy(self.ref);x['rows'][0]['signs'][0]*=-1
  with self.assertRaises(ValueError):r.build(load('fresh-320.json'),self.old,{'rows':self.middle['rows']+x['rows']})
if __name__=='__main__':unittest.main()
