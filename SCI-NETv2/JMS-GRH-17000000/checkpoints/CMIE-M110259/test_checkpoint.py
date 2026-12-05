import json,unittest,hashlib
from pathlib import Path
from fractions import Fraction as Q
from refined import cumulant_caps,raw_caps,premise_checks,ratio_caps,run
from octic import low,bound
from degree_framework import polynomial,hermite
from extend import normalized,shifted,S,T,verify
from quartic_bridge import ratios,overlap
from bridge1112 import replay,START
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
    cls.grids=[json.loads((ROOT/f'grid{g}.json').read_text()) for g in (512,640)]
    cls.w=json.loads((ROOT/'witnesses1112.json').read_text());cls.r=json.loads((ROOT/'replay1112.json').read_text())
    cls.tails={d:json.loads((ROOT/f'tail{d}.json').read_text()) for d in (10,11,12)}
 def test_scope(self):self.assertEqual([len(d['moments']) for d in self.grids],[65543,65543])
 def test_overlap(self):self.assertEqual(overlap(*self.grids),65543)
 def test_parent_grid_hashes(self):
    parent=json.loads((ROOT/'parent-grid-hashes.json').read_text())
    for f,h in parent.items():self.assertEqual(hashlib.sha256((ROOT/f).read_bytes()).hexdigest(),h)
 def test_recorded_full_replay(self):
    for g in ('512','640'):
      for d in (11,12):
        r=self.r[g][str(d)];self.assertEqual((r['start'],r['end'],r['count'],r['pass'],r['failures']),(START[d],65542-d,59940,59940,[]))
 def test_bad_scope(self):self.assertRaises(ValueError,replay,self.grids[0],{'11':[]})
 def test_fraction_replay(self):
    for A in self.grids:
      p=ratios(A)
      for d in (11,12):
        for n in (START[d],10000,32768,65542-d):
          c=shifted(normalized(p,n,d));w=self.w[str(d)][n-START[d]];self.assertTrue(verify(c,w))
          for i,pt in enumerate(w):
            x=Q(pt,T);lo=hi=Q(0)
            for a,b in reversed(c):
              u,v=(lo*x,hi*x) if x>=0 else (hi*x,lo*x)
              lo,hi=u+Q(a,S),v+Q(b,S)
            self.assertTrue(lo>0 if (d-i)%2==0 else hi<0)
 def test_caps(self):
    C=cumulant_caps(12);self.assertEqual(set(C),set(range(3,13)));self.assertTrue(all(x>0 for x in C.values()))
    self.assertLess(C[10],20364354);self.assertLess(C[11],2959461);self.assertLess(C[12],1322942375)
 def test_consistent_caps(self):
    self.assertEqual(cumulant_caps(10),{k:v for k,v in cumulant_caps(12).items() if k<=10})
 def test_variance(self):
    O,E=raw_caps(12);self.assertLess(1+Q(1,96**2)*(Q(7,8)*O[3]+E[4]/2+1),Q(1002,1000))
 def test_small_expansion(self):
    for d in (3,4,5):
      x=Q(3,2);p=polynomial(d,x);g={}
      for (j,a,l),v in low(d,d+3).items():g[(j,)+a]=g.get((j,)+a,0)+v*x**l
      self.assertEqual({k:v for k,v in g.items() if v},{k:v for k,v in p.items() if k[0]<=d+3})
 def test_tail10(self):self.check_tail(10,65533)
 def test_tail11(self):self.check_tail(11,65532)
 def test_tail12(self):self.check_tail(12,131072)
 def check_tail(self,d,N):
    saved=self.tails[d];self.assertEqual(saved['threshold'],N)
    fresh=run(d,N,[Q(x['x']) for x in saved['signs']]);self.assertTrue(fresh['pass']);self.assertEqual(fresh,saved)
 def test_counts(self):
    self.assertEqual(377961+2*59940,497841);self.assertEqual(131072-65531,65541)
if __name__=='__main__':unittest.main()
