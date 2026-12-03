import json,unittest
from fractions import Fraction as Q
from pathlib import Path
from tight_centered import tight_bound,bound
from toeplitz import verify

def read(f):return json.loads(Path(f).read_text())

class M0601(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.s=read('fresh-spectral.json');cls.new=read('tight-centered-50.json');cls.old=read('parent-centered.json');cls.r=read('toeplitz-rank45.json')[0]
 def test_normalization(self):self.assertGreater(Q(self.s['moments'][0][0]),Q(1,4))
 def test_cutoff_elementary(self):self.assertGreater(Q(27,10)**7,1000);self.assertLess(Q(8*2**98,993*2**1000),Q(1,2**890))
 def test_tail_replay(self):
  m=Q(self.s['moments'][-1][1])/Q(self.s['moments'][0][0]);L=120
  self.assertEqual([str(min(bound(L),tight_bound(m,L,j))) for j in range(51)],self.new['centered_tail_bounds'])
 def test_tighter(self):self.assertTrue(all(Q(x)<bound(120) for x in self.new['centered_tail_bounds']))
 def test_scope_rejection(self):
  with self.assertRaises(ValueError):tight_bound(Q(1),120,122)
 def test_overlap(self):
  for a,b in zip(self.old['coefficients'],self.new['coefficients']):
   for c in ('real','imag'):
    l,u=map(Q,a[c]);v,w=map(Q,b[c]);self.assertLessEqual(max(l,v),min(u,w))
 def test_rank45_replay(self):self.assertEqual(verify(self.new,self.r['proposal']),self.r);self.assertTrue(self.r['conditional_pass'])
 def test_rank45_margin(self):self.assertGreater(Q(min(map(int,self.r['margin_numerators'])),int(self.r['common_denominator'])),Q(9999,10000))
 def test_inconclusive(self):self.assertEqual([x['rank'] for x in read('toeplitz-higher.json') if not x['conditional_pass']],[46,48,50])
 def test_proposal_rejection(self):
  with self.assertRaises(ValueError):verify(self.new,[[(0,0)]])
 def test_no_certification(self):self.assertEqual(self.new['certified_artifacts'],0);self.assertEqual(self.new['universal'],'OPEN')
if __name__=='__main__':unittest.main()
