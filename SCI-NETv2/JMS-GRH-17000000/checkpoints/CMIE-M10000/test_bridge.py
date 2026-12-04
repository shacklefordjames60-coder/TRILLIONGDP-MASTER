import json,unittest,subprocess
from pathlib import Path
from fractions import Fraction as Q
from bridge import rational,unpack,replay,gaps
from quartic import replay as qr,verify
from parent_constants import checks
ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.A,cls.B=[json.loads((ROOT/f'grid{i}.json').read_text()) for i in (256,320)]
        cls.W=[json.loads((ROOT/f'quartic{i}.json').read_text()) for i in (256,320)]
    def test_constant_checks(self):self.assertTrue(all(checks().values()))
    def test_scope(self):self.assertEqual([len(d['moments']) for d in (self.A,self.B)],[5603,5603])
    def test_overlap(self):
        self.assertTrue(all(max(rational(a),rational(c))<=min(rational(b),rational(d)) for (a,b),(c,d) in zip(self.A['moments'],self.B['moments'])))
    def test_cubic_primary(self):self.assertEqual(replay(self.A)['pass'],5600)
    def test_cubic_alternate(self):self.assertEqual(replay(self.B)['pass'],5600)
    def test_quartic_primary(self):self.assertEqual(qr(self.A,self.W[0]['rows'])['pass'],5599)
    def test_quartic_alternate(self):self.assertEqual(qr(self.B,self.W[1]['rows'])['pass'],5599)
    def test_accumulator_exact(self):
        s=subprocess.check_output([str(ROOT/'accumulate')],input='2 1 1\n1 0 1 0 2 0 2 0\n3 0 4 0\n',text=True)
        for k,line in enumerate(s.splitlines()):
            parts=line.split(); v=[]
            for i in (0,2,4):
                _,m,e,_=unpack(parts[i],parts[i+1]);v.append(rational([m,e]))
            self.assertEqual(v,[2**k,2**k,3*4**k])
    def test_bad_moment(self):
        with self.assertRaises(ValueError):gaps({'max_moment':0,'moments':[[[2,0],[1,0]]]})
    def test_bad_witness(self):self.assertFalse(verify([(Q(1),Q(1))]*5,[Q(0)]*5))
    def test_bridge_boundary(self):
        self.assertTrue(all(d['replay']['minimum_lower_gt_1e-12'] for d in (self.A,self.B)))
        self.assertLess(Q(1352*5603**3,5600**4),1)
if __name__=='__main__':unittest.main()
