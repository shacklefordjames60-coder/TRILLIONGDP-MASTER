import unittest,json
from pathlib import Path
from fractions import Fraction as Q
from rays import node,envelope,ray_certificate,candidate_slopes
from ray_control import box,mul,S,evaluate

class Rays(unittest.TestCase):
    def test_envelope(self):
        for p,q in [(1,1),(3,2),(686,1)]:
            x=Q(q,p+q)
            self.assertEqual(x**q*(1-x)**p,envelope(p,q))
            for v in (Q(1,10),Q(1,2),Q(9,10)):
                self.assertLessEqual(v**q*(1-v)**p,envelope(p,q))
    def test_real_control(self):
        self.assertFalse(ray_certificate(node(105),688,1)['exceeds_real_envelope'])
    def test_nonreal_control(self):
        self.assertTrue(all(x['exceeds_real_envelope'] for x in candidate_slopes(105,Q(1,2))))
    def test_conjugacy(self):
        self.assertEqual(ray_certificate(node(105,Q(1,2)),688,1),ray_certificate(node(105,-Q(1,2)),688,1))
    def test_directed_products(self):
        for a in (Q(-2,3),Q(0),Q(4,7)):
            for b in (Q(-3,7),Q(1,5)):
                lo,hi=mul(box(a),box(b));self.assertLessEqual(Q(lo,S),a*b);self.assertGreaterEqual(Q(hi,S),a*b)
    def test_negative_ray(self):
        r=evaluate();self.assertTrue(r['negative']);self.assertLess(Q(r['total_normalized_upper']),-Q(18,100))
        self.assertEqual(r,json.loads(Path('ray-results.json').read_text()))
    def test_replay(self):
        self.assertEqual(candidate_slopes(105,Q(1,2)),json.loads(Path('slope-results.json').read_text()))
    def test_domain(self):
        for p,q in [(0,1),(1,0),(True,1)]:
            with self.assertRaises(ValueError):envelope(p,q)
        with self.assertRaises(ValueError):node(2,1)

if __name__=='__main__':unittest.main()
