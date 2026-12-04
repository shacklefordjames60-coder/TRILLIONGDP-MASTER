import unittest,json
from pathlib import Path
from fractions import Fraction as Q
from extend import S,T,mul,outward,normalized,shifted,sign,verify,replay
from quartic_tail import checks
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
    def test_constant_checks(self):self.assertTrue(all(checks()[0].values()))
    def test_rounding(self):
        a=outward(Q(-1,3),Q(2,7)); b=outward(Q(-3,5),Q(4,5)); lo,hi=mul(a,b)
        self.assertLessEqual(Q(lo,S),Q(-4,15)); self.assertGreaterEqual(Q(hi,S),Q(1,5))
    def test_normalized(self):
        p=[(S//2,S//2)]*3
        self.assertEqual(normalized(p,0,4),[(S,S),(4*S,4*S),(3*S,3*S),(S//2,S//2),(S//64,S//64)])
    def test_shift(self):self.assertEqual(shifted([(S,S),(2*S,2*S),(S,S)]),[(0,0),(0,0),(S,S)])
    def test_sign(self):self.assertEqual(sign([(0,0),(S,S)],-T//2),-1)
    def test_fail_closed(self):self.assertFalse(verify([(0,0),(S,S)],[0,0]))
    def test_roots(self):self.assertTrue(verify([(-S//4,-S//4),(0,0),(S,S)],[-T,0,T]))
    def test_recorded_scope(self):
        r=json.loads((ROOT/'replay.json').read_text())
        self.assertEqual(set(r),{'256','320'})
        for grid in r.values():
            self.assertEqual(set(grid),set(map(str,range(5,13))))
            self.assertEqual(sum(v['pass'] for v in grid.values()),44756)
            self.assertTrue(all(not v['failures'] and not v['missing'] for v in grid.values()))
    def test_parent_scope(self):
        w=json.loads((ROOT/'witnesses.json').read_text())
        d=json.loads((ROOT/'grid256.json').read_text())
        with self.assertRaises(ValueError):replay(d,{'5':w['5'][:-1]})
if __name__=='__main__':unittest.main()
