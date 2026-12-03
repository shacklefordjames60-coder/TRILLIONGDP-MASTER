import copy,json,unittest
from pathlib import Path
from fractions import Fraction as Q
from math import prod
import high_order as ho
from replay import check
import residual40 as r
import bounds40 as b
import improved_operator as op
P=Path(__file__).resolve().parents[1]
def load(n):return json.loads((P/n).read_text())
class TestCheckpoint(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.slab=load('slab-36-40.json');cls.result=load('residual40-results.json');cls.bounds=load('bounds40-results.json');cls.h=[tuple(map(Q,x)) for x in cls.result['moments']]
 def test_product_bound(self):
  self.assertEqual(ho.PRODUCT_BOUND,Q(375,235298))
  for j in range(1001):self.assertLessEqual(abs(prod(Q(j,1000)-Q(k,7) for k in range(8))),ho.PRODUCT_BOUND)
 def test_basis(self):
  for k in range(8):
   self.assertEqual([sum(c*Q(j,7)**k for j,c in enumerate(row)) for row in ho.B],[Q(0) if i<k else Q(__import__('math').comb(i,k),__import__('math').comb(7,k)) for i in range(8)])
 def test_slab(self):
  a=check(self.slab);self.assertEqual((a['segments'],a['failed'],a['winding'],a['valid_brackets']),(80,0,4,4));self.assertTrue(a['conditional_complete'])
 def test_missing_segment(self):
  x=copy.deepcopy(self.slab);x['records'].pop(2)
  with self.assertRaises(ValueError):check(x)
 def test_tampered_summary(self):
  x=copy.deepcopy(self.slab);x['winding']=0
  with self.assertRaises(ValueError):check(x)
 def test_tampered_error(self):
  x=copy.deepcopy(self.slab);x['records'][0]['error']='0'
  with self.assertRaises(ValueError):check(x)
 def test_wrong_sign(self):
  x=copy.deepcopy(self.slab);x['brackets'][0][0]['sign']*=-1
  with self.assertRaises(ValueError):check(x)
 def test_nested_brackets(self):
  x=load('new-brackets.json');self.assertEqual(len(x['rows']),9)
  parents=load('inherited-slab-32-36.json')['brackets']+self.slab['brackets']
  for i,(v,(a,b)) in enumerate(zip(x['rows'],parents),23):
   l,u=Q(v['lower']),Q(v['upper']);self.assertEqual(v['index'],i);self.assertTrue(Q(a['t'])<l<u<Q(b['t']));self.assertEqual(u-l,Q(3,2**80));self.assertEqual(v['signs'],[a['sign'],b['sign']])
   for sign,(lo,hi) in zip(v['signs'],v['enclosures']):self.assertTrue(Q(lo)>0 if sign==1 else Q(hi)<0)
 def test_moment_replay(self):
  h,mass=r.build(load('fresh-320.json'),load('deep-brackets.json'),load('new-brackets.json'));self.assertEqual(h,self.h);self.assertEqual(mass,Q(self.result['mass_upper']));self.assertLess(mass,Q(560697,1000000))
 def test_rank14_replay(self):
  rows=[x for x in self.result['results'] if x['rank']==14];self.assertEqual(len(rows),3)
  for row in rows:
   a=op.verify(self.h,row['kind'],row['proposal']);self.assertTrue(a['conditional_pass']);self.assertEqual(a['margin_numerators'],row['margin_numerators'])
 def test_higher_inconclusive(self):
  rows=[x for x in self.result['results'] if x['rank'] in (16,20)];self.assertEqual(len(rows),6);self.assertTrue(all(not x['conditional_pass'] for x in rows))
 def test_cosine_replay(self):
  self.assertEqual(b.run(self.result),self.bounds);self.assertEqual(self.bounds['continuous_limit'],305);self.assertEqual(self.bounds['rows'][305]['status'],'INCONCLUSIVE');self.assertGreater(Q(self.bounds['minimum_interpolation_margin']),0)
 def test_resolvent(self):
  c=Q(32,6399);m=Q(self.result['mass_upper'])
  for row in self.bounds['resolvent_error_bounds_rank14']:
   u=row['U'];q=c*u/(1-c*u);self.assertTrue(0<q<1);self.assertEqual(Q(row['upper']),2*m*q**28/(1-2*c*u))
 def test_pole_geometry(self):
  for a in (Q(40),Q(41),Q(100),Q(1000)):
   for c in (Q(1,1000),Q(1,4),Q(1,2)):
    p,q=4*c/(a*a+c*c),4*a/(a*a+c*c);v=p*p+q*q
    self.assertEqual(p/v,c/4);self.assertEqual(q/v,a/4);self.assertLess(p,Q(1,800));self.assertLess(v,Q(1,100));self.assertLessEqual(p,v/8);self.assertGreaterEqual(q,10*v)
if __name__=='__main__':unittest.main()
