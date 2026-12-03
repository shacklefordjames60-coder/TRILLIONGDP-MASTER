import unittest,json,copy,math
from fractions import Fraction as Q
from pathlib import Path
from contour import winding,dist2,coeff
from recordcheck import check
from wedge import verify_constants,covered
from audit_rounding import fixed_upper

class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.r=json.loads(Path('contour-T18.json').read_text())
 def test_record(self):self.assertTrue(check(self.r)['conditional_complete'])
 def test_winding(self):self.assertEqual(winding([(-1,-1),(1,-1),(1,1),(-1,1)]),1)
 def test_orientation(self):self.assertEqual(winding([(-1,-1),(-1,1),(1,1),(1,-1)]),-1)
 def test_crossing(self):self.assertEqual(dist2((-1,0),(1,0)),0)
 def test_missing(self):
  r=dict(self.r);r['records']=self.r['records'][1:];self.assertRaises(ValueError,check,r)
 def test_count(self):
  r=dict(self.r,winding=10);self.assertRaises(ValueError,check,r)
 def test_error(self):
  r=dict(self.r);r['records']=[dict(self.r['records'][0],error='0')]+self.r['records'][1:];self.assertRaises(ValueError,check,r)
 def test_sign(self):
  r=dict(self.r,brackets=copy.deepcopy(self.r['brackets']));r['brackets'][0][0]['sign']*=-1;self.assertRaises(ValueError,check,r)
 def test_unauthorized(self):self.assertRaises(ValueError,check,dict(self.r,certified_artifacts=1))
 def test_wedge(self):self.assertTrue(verify_constants()['ratio_less_than_one']);self.assertTrue(verify_constants()['tail_less_than_256']);self.assertTrue(all(covered(k,k) for k in range(6,31)))
 def test_uncovered(self):self.assertFalse(covered(0,100));self.assertRaises(ValueError,covered,-1,1)
 def test_constructor(self):
  class I: __init__=fixed_upper
  for v in (Q(1,3),Q(2,7),Q(-1,10),Q(1,10)):
   self.assertLessEqual(Q(I(v).lo),v);self.assertGreaterEqual(Q(I(-1,v).hi),v)
  self.assertRaises(ValueError,I,Q(1,3),Q(1,3)-Q(1,10**30));self.assertRaises(ValueError,I,I(0),1)
 def test_coeff(self):self.assertEqual(coeff(5),[0,1,-1,-1,0,0])
if __name__=='__main__':unittest.main()
