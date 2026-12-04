import json
import unittest
from pathlib import Path
from fractions import Fraction as Q
from cubic import gaps, margin, replay, run

class CubicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path=Path(__file__).with_name('results.json')
        cls.r=json.loads(path.read_text()) if path.exists() else run()
        cls.J=[tuple(map(Q,x)) for x in cls.r['moments']]
        cls.K=[tuple(map(Q,x)) for x in cls.r['alternate_moments']]
    def test_scope(self):
        self.assertEqual(len(self.J),259); self.assertEqual(len(self.K),259)
    def test_positive_moments(self):
        self.assertTrue(all(0<a<=b for a,b in self.J+self.K))
    def test_overlap(self):
        self.assertTrue(all(max(a,c)<=min(b,d) for (a,b),(c,d) in zip(self.J,self.K)))
    def test_replay(self):
        rows=replay(self.J); self.assertEqual(rows,self.r['rows'])
        self.assertEqual([x['shift'] for x in rows],list(range(256)))
        self.assertTrue(all(x['pass'] for x in rows))
    def test_alternate_replay(self):
        rows=replay(self.K); self.assertEqual(len(rows),256)
        self.assertTrue(all(x['pass'] for x in rows))
    def test_minimum_margin(self):
        self.assertGreater(min(Q(x['lower']) for x in replay(self.J)),Q(6,10**8))
    def test_equal_gap(self):
        x=Q(1,10); self.assertEqual(margin((x,x),(x,x)),4*x**3-x**4)
    def test_synthetic_counterexample(self):
        x=Q(1,100); y=Q(1,2)
        self.assertLess(margin((x,x),(y,y)),0)
    def test_ambiguous(self):
        self.assertIsNone(margin((Q(-1,100),Q(1,10)),(Q(1,2),Q(1,2))))
    def test_bad_moments(self):
        with self.assertRaises(ValueError): gaps([(Q(2),Q(1))])

if __name__=='__main__': unittest.main()
