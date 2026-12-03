import copy,unittest
from fractions import Fraction as Q
from base import I,Evaluator
from shifted import coeff,Shifted,halfweight
from moments import moments,power_sums,ldlt
from spectral import check
from recordcheck import check_region,load
from reconcile import en,sign,overlap
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(c):
    c.r=load('shifted-T18.json'); c.s=load('spectral-results.json'); c.e=Shifted(18); c.m,_=moments()
 def test_parent_scope(self): self.assertEqual(load('parent-checkpoint.json')['checkpoint'],'M0.235')
 def test_coeff(self): self.assertEqual(coeff(8),[0,1,-1,-1,0,0,1,0,1])
 def test_region16(self): self.assertEqual(check_region(load('result-T16.json'))['winding'],7)
 def test_region18(self): self.assertEqual(check_region(self.r)['winding'],9)
 def test_missing_edge(self):
    r=copy.deepcopy(self.r); r['records'].pop(10); r['segments']-=1
    with self.assertRaises(ValueError):check_region(r)
 def test_forged_count(self):
    r=copy.deepcopy(self.r); r['winding']=10
    with self.assertRaises(ValueError):check_region(r)
 def test_forged_sign(self):
    r=copy.deepcopy(self.r); r['signs'][0]['sign']*=-1
    with self.assertRaises(ValueError):check_region(r)
 def test_forged_certification(self):
    r=copy.deepcopy(self.r); r['certified_artifacts']=1
    with self.assertRaises(ValueError):check_region(r)
 def test_forged_distance(self):
    r=copy.deepcopy(self.r); r['records'][0]['distance_squared']='1'
    with self.assertRaises(ValueError):check_region(r)
 def test_invalid_error(self):
    r=copy.deepcopy(self.r); r['records'][0]['error_upper']=-1
    with self.assertRaises(ValueError):check_region(r)
 def test_signs_replay(self):
    for z in self.r['signs']: self.assertEqual(sign(en(self.e,Q(z['t']))[0]),z['sign'])
 def test_refined_brackets(self):
    for z in load('reconciliation.json')['refined_brackets']:
     a,b=Q(z['a']),Q(z['b']); self.assertLess(a,b); self.assertEqual(sign(en(self.e,a)[0])*sign(en(self.e,b)[0]),-1)
 def test_overlap(self): self.assertTrue(all(z['overlap'] for z in load('reconciliation.json')['overlap_checks']))
 def test_symmetry(self):
    a,b=self.e.value(Q(5),Q(1,4)); c,d=self.e.value(Q(5),-Q(1,4));self.assertEqual((a.lo,a.hi,b.lo,b.hi),(c.lo,c.hi,-d.hi,-d.lo))
 def test_invalid_scope(self):
    with self.assertRaises(ValueError):Shifted(41)
 def test_moments(self): self.assertTrue(all(self.m[k].lo>0 for k in range(0,21,2)))
 def test_jensen(self): self.assertEqual([check(n,self.m)['conditional_all_roots_real_simple'] for n in range(2,21,2)],[True]*10)
 def test_hankel(self):
    p=power_sums(self.m,10); self.assertTrue(ldlt(p,4,0)['positive_definite_conditional']);self.assertTrue(ldlt(p,4,1)['positive_definite_conditional']);self.assertFalse(ldlt(p,5,1)['positive_definite_conditional'])
 def test_gates(self):
    g=load('gate-contracts.json'); self.assertEqual(g['open_gates'],0);self.assertEqual(sum(len(x['requirements']) for x in g['gates'].values()),40);self.assertTrue(all(x['local_decision'] is None for x in g['gates'].values()))
 def test_obligations(self): self.assertEqual(len(load('proof-obligations.json')['obligations']),16);self.assertFalse(load('proof-obligations.json')['authorized'])
if __name__=='__main__':unittest.main()
