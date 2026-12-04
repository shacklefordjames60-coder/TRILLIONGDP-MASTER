import json, unittest
from fractions import Fraction as Q
from pathlib import Path
from quartic_bridge import cmp, ratio, overlap, replay, validate
from tail import checks
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.A,cls.B=[json.loads((ROOT/f'grid{g}.json').read_text()) for g in (256,320)]
        cls.w=json.loads((ROOT/'witnesses.json').read_text())
    def test_scope(self): self.assertEqual([len(validate(d)) for d in (self.A,self.B)],[32772,32772])
    def test_overlap(self): self.assertEqual(overlap(self.A,self.B),32772)
    def test_primary(self): self.assertEqual(replay(self.A,self.w)['pass'],32768)
    def test_alternate(self): self.assertEqual(replay(self.B,self.w)['pass'],32768)
    def test_missing(self): self.assertRaises(ValueError,replay,self.A,self.w[:-1])
    def test_cmp(self): self.assertEqual(cmp((3,100000),(6,99999)),0)
    def test_ratio(self): self.assertEqual(ratio((1,99999),(1,100000),(1,100001),0),Q(1,3))
    def test_bad_interval(self): self.assertRaises(ValueError,validate,{'max_moment':0,'moments':[[[2,0],[1,0]]]})
    def test_tail(self): self.assertTrue(all(checks()[0].values()))
if __name__=='__main__': unittest.main()
