import unittest
import mpmath as mp
from verify import audit, enclosure, midpoint_weight, tail, iv

class AnalyticTests(unittest.TestCase):
    def test_weight_positive(self):
        for u in [0,1,2,3,4]: self.assertTrue(midpoint_weight(iv.mpf(u)).a>0)
    def test_tail_positive_small(self):
        for k in [0,1,2]:
            self.assertTrue(tail(k,'0.005').a>0)
            self.assertTrue(tail(k,'0.005').b<iv.mpf('1e-25'))
    def test_evenness(self):
        a,b,_=enclosure('2',64); c,d,_=enclosure('-2',64)
        self.assertTrue(a.a<=c.b and c.a<=a.b)
        self.assertTrue(b.a<=(-d).b and (-d).a<=b.b)
    def test_coarse_run_fails_closed(self):
        a=audit(64)
        self.assertFalse(a['rouche_pass']); self.assertIsNone(a['conditional_disk_zero_count_with_multiplicity'])
    def test_disk(self):
        a=audit()
        self.assertTrue(a['rouche_pass']); self.assertEqual(a['conditional_disk_zero_count_with_multiplicity'],1)
        self.assertFalse(a['region_completeness']); self.assertEqual(a['certified_artifacts'],0); self.assertEqual(a['approved_gates'],0)

if __name__=='__main__': unittest.main()
