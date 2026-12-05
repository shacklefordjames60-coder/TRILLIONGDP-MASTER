import unittest,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
from refined_next import raw_caps,cumulant_caps,premise_checks,ratio_caps,run
from refined import ratio_caps as old_caps
from quartic_bridge import ratios,overlap
from extend import S,T,normalized,shifted,verify
from finite1314 import PARENT
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
    cls.A,cls.B=[json.loads((PARENT/f'grid{g}.json').read_text()) for g in (512,640)]
    cls.ps=[ratios(A) for A in (cls.A,cls.B)]
 def test_overlap(self): self.assertEqual(overlap(self.A,self.B),65543)
 def test_parent_hash(self):
    for name,h in json.loads((ROOT/'parent-hashes.json').read_text()).items(): self.assertEqual(hashlib.sha256((PARENT/name).read_bytes()).hexdigest(),h)
 def test_sharper_caps(self):
    a=ratio_caps(12,65531,Q(9),Q(77,100));b=old_caps(12,65531,Q(9),Q(77,100));self.assertTrue(all(x<y for x,y in zip(a,b)))
 def test_cumulants(self):
    C=cumulant_caps(14);self.assertEqual(set(C),set(range(3,15)));self.assertLess(C[13],115253858);self.assertLess(C[14],102419232402)
 def test_premises(self):
    self.assertTrue(all(premise_checks(14,262144,Q(9),Q(77,100),Q(775,1000),Q(1,511)).values()))
 def test_degree12(self):
    saved=json.loads((ROOT/'tail12-boundary.json').read_text());self.assertEqual(saved,run(12,65531,[Q(r['x']) for r in saved['signs']]));self.assertTrue(saved['pass'])
 def test_degree13_saved(self):
    r=json.loads((ROOT/'tail13-trial.json').read_text());self.assertTrue(r['pass']);self.assertEqual(r['threshold'],262144);self.assertTrue(all(r['checks'].values()));self.assertEqual(len(r['signs']),14)
 def test_rejected(self):
    r=json.loads((ROOT/'tail13-65530.json').read_text());self.assertFalse(r['pass']);self.assertEqual(sum(x['pass'] for x in r['signs']),4)
 def test_finite_and_fraction_replay(self):
    for d,start,end in ((13,0,16383),(13,16384,65529),(14,0,8191)):
      r=json.loads((ROOT/f'finite{d}-{start}-{end}.json').read_text());self.assertEqual(r['passes'],[end-start+1]*2);self.assertEqual(r['failures'],[[],[]]);self.assertEqual(len(r['witnesses']),end-start+1)
      for p in self.ps:
       for n in (start,(start+end)//2,end):
        c=shifted(normalized(p,n,d));w=r['witnesses'][n-start];self.assertTrue(verify(c,w))
        for i,pt in enumerate(w):
          x=Q(pt,T);lo=hi=Q(0)
          for l,h in reversed(c):
            u,v=(lo*x,hi*x) if x>=0 else (hi*x,lo*x);lo,hi=u+Q(l,S),v+Q(h,S)
          self.assertTrue(lo>0 if (d-i)%2==0 else hi<0)
 def test_counts(self):self.assertEqual(497841+65530+8192,571563);self.assertEqual(262144-65530,196614)
if __name__=='__main__':unittest.main()
