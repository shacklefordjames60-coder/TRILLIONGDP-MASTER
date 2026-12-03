import unittest
from fractions import Fraction as Q
from verify import *
class TestM291(unittest.TestCase):
    def test_points(self):
        for n in range(1,100): self.assertEqual(norm2(point(n)),1)
    def test_cutoff(self):
        self.assertEqual(safe_count(18),17)
        self.assertTrue(cutoff(18,17)); self.assertFalse(cutoff(18,18))
    def test_bound(self): self.assertEqual(global_bound(),1+Q(1,12474))
    def test_model(self):
        r=run(); self.assertEqual(r['synthetic_amplification_identity_checks'],175); self.assertEqual(r['synthetic_resolvent_coefficient_checks'],65)
    def test_bad_point(self):
        for n in (0,-1,True,Q(1,2)):
            with self.assertRaises(ValueError): point(n)
    def test_bad_height(self):
        with self.assertRaises(ValueError): safe_count(0)
    def test_real(self):
        for n in (1,17,100000): self.assertLessEqual(ampl((Q(2),Q(0)),n),1)
    def test_witness(self):
        q=(Q(3),Q(1,100)); self.assertFalse(predicate(q,200)); self.assertTrue(predicate(q,201))
    def test_no_certification(self):
        r=run(); self.assertEqual(r['universal_hecke23'],'OPEN'); self.assertEqual(r['approved_gates'],0); self.assertEqual(r['certified_artifacts'],0)
if __name__=='__main__':unittest.main()
