import unittest, json, copy
from fractions import Fraction as Q
from pathlib import Path
from certificate import at, verify, replay, coeffs
from jensen import gamma_intervals

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(Path(__file__).with_name('results.json').read_text())
    def test_complete_replay(self): self.assertEqual(replay(self.data)['pass'],528)
    def test_bad_points(self): self.assertFalse(verify([(Q(1),Q(1))]*3,[Q(-3),Q(-1),Q(0)]))
    def test_real_roots(self): self.assertTrue(verify([(Q(2),Q(2)),(Q(3),Q(3)),(Q(1),Q(1))],[Q(-3),Q(-3,2),Q(0)]))
    def test_inconclusive_interval(self): self.assertEqual(at([(Q(-1),Q(1))],Q(0)),0)
    def test_reversed_interval(self): self.assertRaises(ValueError,at,[(Q(1),Q(0))],Q(0))
    def test_duplicate(self):
        d=copy.deepcopy(self.data);d['polynomials'][1]=d['polynomials'][0];self.assertRaises(ValueError,replay,d)
    def test_missing(self):
        d=copy.deepcopy(self.data);d['polynomials'].pop();self.assertRaises(ValueError,replay,d)
    def test_mutated_witness(self):
        d=copy.deepcopy(self.data);d['polynomials'][0]['points']=['0','0'];self.assertRaises(ValueError,replay,d)
    def test_derivative_closure(self):
        g=[tuple(map(Q,r)) for r in self.data['gamma']];p=coeffs(g,32,0)
        self.assertEqual([(a*k,b*k) for k,(a,b) in enumerate(p) if k],[(32*a,32*b) for a,b in coeffs(g,31,1)])
    def test_alternate_grid(self):
        h=gamma_intervals(32,112);g=[tuple(map(Q,r)) for r in self.data['gamma']]
        self.assertTrue(all(max(a,c)<=min(b,d) for (a,b),(c,d) in zip(g,h)))

if __name__=='__main__': unittest.main()
