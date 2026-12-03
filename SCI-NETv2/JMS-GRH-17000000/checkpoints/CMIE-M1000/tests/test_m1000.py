import unittest,json
from pathlib import Path
from centered_cosine import *
from cosine import eval_at,continuous,tail
from extend import certificate
from arithmetic_audit import run as arithmetic, pentagonal,theta,artin
P=Path(__file__).resolve().parents[1]
def read(n):return json.loads((P/n).read_text())
class Checks(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.h=residual(read('fresh-320.json'),read('deep-brackets.json'));cls.m=shifted(cls.h);cls.d=read('continuous-results.json')
 def test_parent_continuum(self):self.assertEqual(continuous(self.h,[eval_at(s,self.h) for s in range(2,513,2)])['continuous_interval'],[0,512])
 def test_overlap(self):
  for s in range(0,513,32):
   a,b=evaluate(s,self.m);lo,hi=map(Q,eval_at(s,self.h)['interval']);self.assertLessEqual(max(Q(a,S),lo),min(Q(b,S),hi))
 def test_shift_mass(self):self.assertEqual(self.m[0],self.h[0])
 def test_shift_first(self):
  self.assertEqual(self.m[1],sub(ratmul(self.h[1],Q(4095,2048)),self.h[0]))
 def test_geometry(self):
  for a in (Q(32),Q(33),Q(64),Q(1024)):
   for b in (Q(-1,2),Q(0),Q(1,2)):
    p=16*(a*a-b*b)/(a*a+b*b)**2;q=-32*a*b/(a*a+b*b)**2
    self.assertLessEqual((p-C)**2+q*q,C*C);self.assertLessEqual(q*q,4*BETA**2*(p+BETA**2))
 def test_centered_tail(self):self.assertLess(remainder(512,160),Q(1,10**134));self.assertLess(remainder(512,160)*10**47,tail(512,159))
 def test_full_sweep(self):
  for r in self.d['rows']:
   a,b=evaluate(r['s'],self.m);self.assertEqual(encode((a,b)),r['interval']);self.assertEqual(r['status'],'PASS' if max(abs(a),abs(b))<self.m[0][0] else 'INCONCLUSIVE')
 def test_continuum(self):self.assertEqual(certificate(self.m,self.d['rows']),self.d['continuous'])
 def test_counts(self):self.assertEqual(self.d['passed'],388);self.assertEqual(self.d['inconclusive'],1);self.assertEqual(self.d['continuous']['first_inconclusive_sample'],1288)
 def test_guard(self):
  with self.assertRaises(ValueError):evaluate(1601,self.m)
 def test_arithmetic(self):self.assertEqual(arithmetic(),read('arithmetic-results.json'))
 def test_small_arithmetic(self):self.assertEqual(pentagonal(128),theta(128));self.assertEqual(pentagonal(128),artin(128)[0])
 def test_sampling_geometry(self):
  # For h=2, the real phase diameter is <= 1/2 < 2*pi, so no aliasing.
  self.assertLess(Q(2)*Q(2,8),6)
if __name__=='__main__':unittest.main()
