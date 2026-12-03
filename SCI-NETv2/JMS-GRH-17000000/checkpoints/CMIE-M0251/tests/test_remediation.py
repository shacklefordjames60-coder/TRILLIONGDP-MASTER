import unittest,json,copy
from fractions import Fraction as Q
from pathlib import Path
from verify import I,verify,ldl,powers
from hausdorff import check
ROOT=Path(__file__).resolve().parents[1]
def load(n): return json.loads((ROOT/n).read_text())
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.j=load('spectral-input.json'); cls.r=verify(cls.j)
    def test_all_hankel(self): self.assertEqual(self.r['passes'],24)
    def test_shifted_five(self): self.assertTrue(self.r['matrices'][9]['conditional_positive_definite'])
    def test_high_rank(self): self.assertTrue(self.r['matrices'][-1]['conditional_positive_definite'])
    def test_positive_pivots_exact(self): self.assertTrue(all(Q(a)>0 for x in self.r['matrices'] for a,b in x['pivots']))
    def test_power_sums(self): self.assertEqual(self.r['power_sum_overlap'],24)
    def test_previous_overlap(self):
        old=load('parent-spectral.json'); self.assertTrue(all(I(*a).overlap(I(*b)) for a,b in zip(self.j['moments'],old['moments'][::2])))
    def test_forged_power(self):
        j=copy.deepcopy(self.j);j['scaled_power_sums'][0]=['0','0'];self.assertRaises(ValueError,verify,j)
    def test_invalid_interval(self): self.assertRaises(ValueError,I,1,0)
    def test_division(self):
        with self.assertRaises(ValueError): I(1)/I(-1,1)
    def test_exact_enclosure(self):
        x=I(1)/3; self.assertLessEqual(x.lo,Q(1,3));self.assertGreaterEqual(x.hi,Q(1,3))
    def test_negative_pivot(self): self.assertTrue(ldl([I(1),I(2),I(1)],2,0)['negative_pivot_after_positive_prefix'])
    def test_inconclusive_pivot(self): self.assertFalse(ldl([I(-1,1)],1,0)['conditional_positive_definite'])
    def test_universal_forgery(self):
        j=copy.deepcopy(self.j);j['universal']='PROVED'; self.assertRaises(ValueError,verify,j)
    def test_cert_forgery(self):
        j=copy.deepcopy(self.j);j['certified_artifacts']=1; self.assertRaises(ValueError,verify,j)
    def test_hausdorff(self):
        r=check(self.j);self.assertEqual(r['checks'],300);self.assertEqual(r['positive'],300);self.assertEqual(r['universal'],'OPEN')
    def test_zero_replay(self):
        r=load('zero-replay.json');self.assertEqual(r['matches'],9);self.assertFalse(r['full_contour_replayed']);self.assertTrue(all(Q(a['enclosure'][0])>0 if a['sign']==1 else Q(a['enclosure'][1])<0 for b in r['brackets'] for a in b['endpoints']))
    def test_gates(self):
        g=load('gate-contracts.json');self.assertEqual(g['open_gates'],0);self.assertEqual(g['certified_artifacts'],0)
    def test_obligations(self): self.assertTrue(all(x['status']=='OPEN_UNVERIFIED' for x in load('proof-obligations.json')['obligations']))
if __name__=='__main__': unittest.main()
