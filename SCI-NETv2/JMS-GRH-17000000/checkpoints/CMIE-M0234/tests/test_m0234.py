import copy, unittest
from fractions import Fraction as Q
from backend import I, C0, weight, tail, distance2, winding, Evaluator
from certification import load, check_region, audit
from spectral import evaluate, poly
class Tests(unittest.TestCase):
    def test_rational_rounding(self):
        v=I(Q(1,3)); self.assertLessEqual(Q(v.lo),Q(1,3)); self.assertGreaterEqual(Q(v.hi),Q(1,3))
    def test_signed_product(self):
        v=I(-2,3)*I(-4,5); self.assertLessEqual(v.lo,-12); self.assertGreaterEqual(v.hi,15)
    def test_zero_division(self):
        with self.assertRaises(ValueError): I(1)/I(-1,1)
    def test_pi_sqrt(self): self.assertTrue(1.31<C0.lo<C0.hi<1.32)
    def test_weight(self): self.assertGreater(weight(I(0)).lo,0)
    def test_tail(self): self.assertTrue(0<tail(8).hi<1e-20)
    def test_winding(self): self.assertEqual(winding([(Q(1),Q(1)),(Q(-1),Q(1)),(Q(-1),Q(-1)),(Q(1),Q(-1))]),1)
    def test_origin(self):
        with self.assertRaises(ValueError): winding([(-1,0),(1,0),(1,1)])
    def test_scope(self):
        with self.assertRaises(ValueError): Evaluator(11)
    def test_record6(self): self.assertEqual(check_region(load('result-T6.json'))['winding'],1)
    def test_record8(self): self.assertTrue(check_region(load('result-T8.json'))['conditional_complete'])
    def test_record10(self): self.assertIsNone(check_region(load('result-T10.json'))['winding'])
    def test_forged_count(self):
        r=load('result-T8.json'); r['winding']=1
        with self.assertRaises(ValueError): check_region(r)
    def test_forged_sign(self):
        r=load('result-T8.json'); r['signs'][0]['sign']=-1
        with self.assertRaises(ValueError): check_region(r)
    def test_forged_segment(self):
        r=load('result-T8.json'); r['records'][0]['pass']=False
        with self.assertRaises(ValueError): check_region(r)
    def test_gap(self):
        r=load('result-T8.json'); r['records'].pop(1); r['segments']-=1
        with self.assertRaises(ValueError): check_region(r)
    def test_spectral_records(self):
        r=load('spectral-results.json'); m=[I(*v) for v in r['moments']]
        for j in r['jensen']:
            self.assertTrue(j['conditional_all_roots_real_simple']); a=poly(j['degree'],m)
            for z in j['signs']:
                p=evaluate(a,Q(z['x'])); self.assertEqual(1 if p.lo>0 else -1 if p.hi<0 else 0,z['sign'])
    def test_no_authorization(self):
        r=audit(); self.assertEqual(r['approved_gates'],0); self.assertEqual(r['certified_artifacts'],0); self.assertFalse(r['production_authorized']); self.assertIsNone(r['signed_independent_decision'])
if __name__=='__main__': unittest.main()
