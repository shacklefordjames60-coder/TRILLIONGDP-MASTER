import unittest,json,sys,copy
from pathlib import Path
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from asymptotic1501 import icbrt,certificate,max_k,synthetic_negative_control
import advance1501 as a
from replay import check
class M1501(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=json.loads(Path('m1501-results.json').read_text())
    def test_full_advance_replay(self):self.assertEqual(a.run(),self.r)
    def test_cube_root_exact(self):
        for n in (0,1,2,100,10**9,10**30):
            self.assertEqual(icbrt(n**3),n)
            if n:self.assertEqual(icbrt(n**3-1),n-1)
    def test_cube_root_negative(self):
        with self.assertRaises(ValueError):icbrt(-1)
    def test_max_k_examples(self):
        for e in self.r['far_order_examples']:
            self.assertEqual(e,certificate(e['k'],e['r'],102))
            self.assertTrue(e['arithmetic_sufficient']);self.assertFalse(e['occupancy_premise_satisfied_if_threshold_valid'])
            self.assertFalse(certificate(e['k']+1,e['r'])['arithmetic_sufficient'])
    def test_unqualified_occupancy(self):
        self.assertFalse(certificate(0,10**8)['occupancy_premise_satisfied_if_threshold_valid'])
        self.assertFalse(certificate(0,10**8,occupancy_threshold=10001)['occupancy_premise_satisfied_if_threshold_valid'])
        self.assertTrue(certificate(0,10**8,occupancy_threshold=10000)['occupancy_premise_satisfied_if_threshold_valid'])
        self.assertEqual(certificate(0,10**8,occupancy_threshold=10000)['classification'],'CONDITIONAL_ON_DYADIC_ZERO_OCCUPANCY')
    def test_bad_threshold(self):
        with self.assertRaises(ValueError):certificate(0,10**8,occupancy_threshold=1)
    def test_synthetic(self):self.assertEqual(synthetic_negative_control(),json.loads(Path('synthetic-far-order.json').read_text()));self.assertTrue(synthetic_negative_control()['negative'])
    def test_new_count(self):
        x=self.r['contours'][0];self.assertEqual((x['start'],x['end'],x['segments'],x['winding'],x['valid_brackets']),(100,102,384,3,3))
    def test_band(self):self.assertEqual(self.r['band']['r_max'],104620);self.assertLess(Q(self.r['band']['tail_ratio_upper']),1)
    def test_full_wedge(self):
        w=self.r['all_index_wedge'];self.assertEqual(w['slope'],500);self.assertLessEqual(w['slope']*(w['threshold']-1),self.r['band']['r_max']);self.assertLess(Q(w['tail_ratio_upper']),1)
    def test_wedge_base_thresholds(self):
        for w in self.r['asymptotic_wedges']:
            if w['status']=='CONDITIONAL_PASS':
                self.assertLess(Q(w['base_upper']),1);self.assertGreaterEqual((1-Q(w['base_upper']))*w['k_min'],w['dyadic_exponent'])
                self.assertLess(Q(self.r['conservative_mass'])/Q(w['L']),2**w['dyadic_exponent'])
            else:self.assertGreaterEqual(Q(w['base_upper']),1)
    def test_damping(self):self.assertGreaterEqual(Q(self.r['refined_damping']['margin']),0)
    def test_tampered_contour(self):
        x=json.loads(Path('slab-100-102.json').read_text());x['records'][0]['error']='0'
        with self.assertRaises(ValueError):check(x)
    def test_missing_segment(self):
        x=json.loads(Path('slab-100-102.json').read_text());x['records'].pop(0)
        with self.assertRaises(ValueError):check(x)
    def test_mass(self):self.assertLess(Q(self.r['mass_upper']),Q(67,250));self.assertEqual(self.r['universal'],'OPEN')
if __name__=='__main__':unittest.main()
