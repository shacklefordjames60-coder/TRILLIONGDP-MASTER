import unittest, json, copy
from pathlib import Path
from fractions import Fraction as Q
import band1400 as b, wedges, residual100 as r, improved_operator as op, cosine100 as c
from replay import check

class Checkpoint(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.band=b.load('band-results.json');cls.res=b.load('residual100-results.json');cls.cos=b.load('cosine100-results.json');cls.refined=[row for f in ('refined-64-80.json','refined-80-96.json','refined-96-100.json') for row in b.load(f)['rows']];cls.old,_,_=b.parent.inputs();cls.h=[tuple(map(Q,x)) for x in cls.res['moments']]
 def test_band_replay(self):self.assertEqual(b.run(100),self.band)
 def test_wedges_replay(self):self.assertEqual(wedges.run(),b.load('wedge-results.json'))
 def test_complete_scope(self):
  self.assertEqual(self.band['height'],100);self.assertEqual(self.band['known_nodes'],106);self.assertEqual(sum(x['segments'] for x in self.band['contours']),2842);self.assertEqual(sum(x['winding'] for x in self.band['contours']),32)
 def test_band_boundaries(self):
  previous=43110
  for x in self.band['bands']:
   self.assertEqual(x['previous_order'],previous);self.assertLess(Q(x['tail_ratio_upper']),1);self.assertGreater(x['r_max'],previous);self.assertLessEqual(Q(x['positive_phase_squared']),b.P**2);self.assertLessEqual(Q(x['negative_phase']),b.P);previous=x['r_max']
  self.assertEqual(previous,98592)
 def test_missing_segment(self):
  d=b.load('slab-98-100.json');d['records'].pop(4)
  with self.assertRaises(ValueError):check(d)
 def test_modified_error(self):
  d=b.load('slab-98-100.json');d['records'][0]['error']='0'
  with self.assertRaises(ValueError):check(d)
 def test_modified_winding(self):
  d=b.load('slab-98-100.json');d['winding']+=1
  with self.assertRaises(ValueError):check(d)
 def test_modified_sign(self):
  d=b.load('slab-98-100.json');d['brackets'][0][0]['sign']*=-1
  with self.assertRaises(ValueError):check(d)
 def test_refinement_scope(self):self.assertEqual([x['index'] for x in self.refined],list(range(60,107)))
 def test_refined_nesting_and_width(self):
  coarse=self.old[59:]+self.band['new_brackets'];self.assertEqual(len(coarse),47)
  for x,z in zip(self.refined,coarse):
   a,h=Q(x['lower']),Q(x['upper']);self.assertTrue(Q(z['lower'])<a<h<Q(z['upper']));self.assertEqual(h-a,Q(3,2**320));self.assertEqual(x['parent'],[z['lower'],z['upper']])
 def test_refined_signs(self):
  for x in self.refined:
   sg=[]
   for a,h in x['enclosures']:
    a,h=Q(a),Q(h);self.assertLessEqual(a,h);sg.append(1 if a>0 else -1 if h<0 else 0)
   self.assertEqual(sg,x['signs']);self.assertEqual(sg[0]*sg[1],-1)
 def test_residual_moments(self):
  h,m=r.build(b.load('fresh-320.json'),b.load('deep-brackets.json'),{'rows':b.load('refined-48.json')['rows']+b.load('refined-64.json')['rows']+self.refined});self.assertEqual(h,self.h);self.assertEqual(m,Q(self.res['mass_upper']));self.assertLess(m,Q(34,125))
 def test_all_successful_matrix_proposals(self):
  for x in self.res['results']:
   if x['conditional_pass']:self.assertEqual(op.verify(self.h,x['kind'],x['proposal']),x)
 def test_rank_45(self):
  self.assertEqual(sum(x['conditional_pass'] for x in self.res['results'] if x['rank']==45),3);self.assertFalse(any(x['conditional_pass'] for x in self.res['results'] if x['rank']>=46))
 def test_invalid_matrix_proposal(self):
  x=next(x for x in self.res['results'] if x['conditional_pass']);p=copy.deepcopy(x['proposal']);p[0][0]=0
  with self.assertRaises(ValueError):op.verify(self.h,x['kind'],p)
 def test_cosine_sample_replay(self):
  h=[r.outward(*x) for x in self.h];m=c.shift(h)
  for x in self.cos['rows'][::134]+self.cos['rows'][-1:]:
   (a,d),n=c.evaluate(x['s'],m);self.assertEqual(x['N'],n);self.assertEqual(x['interval'],[str(Q(a,r.S)),str(Q(d,r.S))])
 def test_cosine_interpolation(self):
  h=[r.outward(*x) for x in self.h];r0=Q(h[0][0],r.S);abs2=Q(h[1][1],r.S*625)*Q(5000,4999);self.assertEqual(abs2,Q(self.cos['absolute_second_moment_bound']));near0=Q(h[1][0],r.S*625)>c.MASS/625*(c.cosh_upper(Q(1,8))-1) and r0>c.MASS*(c.cosh_upper(Q(1,8))-1);self.assertTrue(near0);end=2;previous=None;mm=None
  for j,x in enumerate(self.cos['rows'],1):
   self.assertEqual(x['s'],2*j);a,d=map(Q,x['interval']);bound=max(abs(a),abs(d));self.assertEqual(x['status'],'PASS' if bound<r0 else 'INCONCLUSIVE')
   if previous is not None:
    margin=r0-max(bound,previous)-abs2*c.cosh_upper(c.BETA*x['s'])/2;self.assertEqual(margin,Q(x['margin']))
    if end==x['s']-2 and margin>0:end=x['s'];mm=margin if mm is None else min(mm,margin)
   previous=bound
  self.assertEqual(end,self.cos['continuous_limit']);self.assertEqual(mm,Q(self.cos['minimum_margin']))
 def test_pole_geometry(self):
  for a in (101,120,1000):
   t=Q(a);den=t*t+Q(1,4);p=2/den;q=4*t/den;norm=p*p+q*q;self.assertLess(p,Q(1,5000));self.assertEqual(p,norm/8);self.assertGreater(q,25*norm);self.assertLess(norm,Q(1,625))
 def test_no_universal_claim(self):self.assertEqual(self.band['universal'],'OPEN')

if __name__=='__main__':unittest.main()
