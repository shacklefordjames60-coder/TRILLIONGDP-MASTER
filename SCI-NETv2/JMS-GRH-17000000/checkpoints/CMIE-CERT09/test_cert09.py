import unittest
from exact_arithmetic import theta,eta_pentagonal,characters
import narrow_decimal as M
from decimal import Decimal as D
class Cert09(unittest.TestCase):
    def test_theta_brute(self):
        for a,b,c in ((1,1,6),(2,1,3),(2,-1,3)):
            N=80;ref=[0]*(N+1)
            for x in range(-20,21):
                for y in range(-20,21):
                    n=a*x*x+b*x*y+c*y*y
                    if n<=N:ref[n]+=1
            self.assertEqual(theta(a,b,c,N),ref)
    def test_sturm_prefix(self):
        self.assertEqual(theta(1,1,6,2),[1,2,0]);self.assertEqual(theta(2,1,3,2),[1,0,2]);self.assertEqual(eta_pentagonal(2),[0,1,-1])
    def test_composite_modulus_rejected(self):
        with self.assertRaises(AssertionError):characters(9)
    def test_character_primitive(self):
        t=characters(23);self.assertEqual(t['primitive_nonprincipal'],21);self.assertEqual(t['exponents'][0][1:],[0]*22)
    def test_eta_tail_zero_terms(self):
        l,u=M.B.eta_bounds(D('.001'),D('.001'),0);self.assertLess(l,u);self.assertLessEqual(u,D('.001'));self.assertGreater(l,D('.000998'))
    def test_constant_bounds(self):
        self.assertLess(M.cL,M.cH);self.assertLess(M.bL,M.bH);self.assertGreater(M.C,1)
    def test_monotone_envelope(self):
        self.assertGreater(M.env(D(1),0,D('.001')),M.env(D(2),0,D('.001')))
    def test_narrow_record(self):
        import json
        a=json.loads((M.R/'narrow-decimal.json').read_text());self.assertEqual(len(a),4)
        for x in a:
            self.assertLess(D(x['relative_width_upper']),D('1e-88'));self.assertEqual(len(x['overlapping_archive_grids']),2)
if __name__=='__main__':unittest.main()
