import unittest
from fractions import Fraction as Q
import strengthened as s
from analytic import q

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.result=s.run()
    def test_scope(self):
        self.assertEqual(self.result['r_max'],541)
        self.assertEqual(self.result['universal'],'OPEN')
        self.assertEqual(self.result['certified_artifacts'],0)
    def test_boundary(self):
        self.assertEqual(len(self.result['boundary_rows']),64)
        self.assertTrue(all(Q(row['ratio_upper_1e12'])<1 for row in self.result['boundary_rows']))
        self.assertLess(Q(self.result['base_ratio_upper_1e12']),1)
    def test_old_gap(self):self.assertLess(Q(self.result['old_failure_case']['new_ratio_upper_1e12']),Q(1,100000))
    def test_envelope_endpoints(self):
        self.assertEqual(s.envelope(0,0),1);self.assertEqual(s.envelope(0,4),1);self.assertEqual(s.envelope(3,0),q**3)
    def test_envelope_interior(self):
        k,r=1,100;v=Q(k)/(s.C*(k+r))
        self.assertLess(v,q);self.assertEqual(s.envelope(k,r),v**k*(1-s.C*v)**r)
    def test_envelope_grid(self):
        for k,r in [(1,100),(10,5),(0,10),(30,541)]:
            for j in range(21):
                v=q*j/20;self.assertLessEqual(v**k*(1-s.C*v)**r,s.envelope(k,r))
    def test_invalid_index(self):
        for args in [(-1,0),(1,-1),(True,2),(1,0.5)]:
            with self.assertRaises(ValueError):s.envelope(*args)
    def test_invalid_phase_scope(self):
        with self.assertRaises(ValueError):s.prove([],[],R=542)
    def test_invalid_bounds(self):
        with self.assertRaises(ValueError):s.prove([Q(1,100)]*9,[Q(1,20)]*9)
if __name__=='__main__':unittest.main()
