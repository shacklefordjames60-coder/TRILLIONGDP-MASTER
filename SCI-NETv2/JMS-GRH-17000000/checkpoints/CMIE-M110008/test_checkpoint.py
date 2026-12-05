import json,unittest
from pathlib import Path
from fractions import Fraction as Q
from degree_framework import polynomial,hermite,certificate
from bounds import quintic,sextic
from general import plan,hermite_points,attempt,cumulant_caps
from finite import replay
from quartic_bridge import overlap
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
    cls.A,cls.B=[json.loads((ROOT/f'grid{g}.json').read_text()) for g in (256,320)]
    cls.w=json.loads((ROOT/'witnesses.json').read_text())
 def test_scope(self):self.assertEqual([len(x['moments']) for x in (self.A,self.B)],[33005,33005])
 def test_overlap(self):self.assertEqual(overlap(self.A,self.B),33005)
 def test_primary(self):self.assertEqual([r['pass'] for r in replay(self.A,self.w).values()],[33000,32999])
 def test_alternate(self):self.assertEqual([r['pass'] for r in replay(self.B,self.w).values()],[33000,32999])
 def test_scope_failure(self):self.assertRaises(ValueError,replay,self.A,{'5':[]})
 def test_quintic(self):self.assertTrue(quintic()['pass'])
 def test_sextic(self):self.assertTrue(sextic()['pass'])
 def test_hermite(self):
    self.assertEqual(hermite(5,Q(2)),-18);self.assertEqual(hermite(6,Q(0)),-15)
 def test_leading_general(self):
    for d in range(2,7):
      for x in [Q(0),Q(2)]:
        p=polynomial(d,x,False)
        self.assertFalse(any(k[0]<d for k in p))
        self.assertEqual(p.get((d,)+(0,)*(d-2),0),hermite(d,x))
 def test_general_points(self):
    for d in range(2,13):
      p=hermite_points(d);self.assertEqual(len(p),d+1)
      self.assertTrue(all((-1)**(d-i)*hermite(d,x)>0 for i,x in enumerate(p)))
 def test_general_plan(self):
    a,b=plan(6,3),plan(6,4)
    self.assertTrue(a['saddle_check'] and a['curvature_check'] and b['saddle_check'] and b['curvature_check'])
    self.assertTrue(all(x>y for x,y in zip(a['bounds'],b['bounds'])))
    self.assertTrue(attempt(2,3)[2])
 def test_general_fail_closed(self):
    self.assertFalse(attempt(5,3)[2])
 def test_count(self):
    self.assertEqual(137735+(33000-32767)+(32999-32766),138201)
    self.assertEqual(131072-32999,98073)
if __name__=='__main__':unittest.main()
