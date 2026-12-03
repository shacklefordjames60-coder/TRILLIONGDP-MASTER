import unittest
from fractions import Fraction as Q
from backend import Evaluator,I
from recordcheck import load,check_region
class Tests(unittest.TestCase):
    def test_t10(self):
        self.assertEqual(check_region(load('result-T10.json'))['winding'],3)
    def test_t12(self):
        self.assertEqual(check_region(load('result-T12.json'))['winding'],5)
    def test_failed_attempt(self):
        self.assertIsNone(check_region(load('result-T10-n1024.json'))['winding'])
    def test_forged_count(self):
        r=load('result-T12.json');r['winding']=4
        with self.assertRaises(ValueError):check_region(r)
    def test_missing_segment(self):
        r=load('result-T10.json');r['records'].pop(1);r['segments']-=1
        with self.assertRaises(ValueError):check_region(r)
    def test_forged_sign(self):
        r=load('result-T12.json');r['signs'][0]['sign']=-1
        with self.assertRaises(ValueError):check_region(r)
    def test_forged_certification(self):
        r=load('result-T12.json');r['certified_artifacts']=1
        with self.assertRaises(ValueError):check_region(r)
    def test_scope(self):
        with self.assertRaises(ValueError):Evaluator(21)
    def test_bound(self):
        e=Evaluator(12);self.assertTrue(0<e.err<1e-30);self.assertLess(e.local_m2((Q(12),Q(0)),(Q(12),Q(1,2))),e.m2)
    def test_recomputed_signs(self):
        e=Evaluator(12)
        for row in load('result-T12.json')['signs']:
            re,_=e.value(Q(row['t']),Q(0));v=re+I(-e.err,e.err)
            self.assertEqual(row['enclosure'],[v.lo,v.hi]);self.assertEqual(row['sign'],1 if v.lo>0 else -1 if v.hi<0 else 0)
    def test_parent_scope(self):
        p=load('parent-checkpoint.json');self.assertEqual(p['M0.234']['approved_gates'],0);self.assertFalse(p['M0.234']['production_authorized'])
    def test_overlap_brackets(self):
        a=load('result-T10.json');b=load('result-T12.json');self.assertEqual(a['real_brackets'],b['real_brackets'][:3])
