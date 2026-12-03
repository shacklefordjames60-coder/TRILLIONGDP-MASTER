import json, unittest
from pathlib import Path
from fractions import Fraction as Q
from contour import distance2,winding,Evaluator,run

class ContourTests(unittest.TestCase):
    def test_winding_orientation(self):
        p=[(-1,-1),(1,-1),(1,1),(-1,1)]
        self.assertEqual(winding(p),1); self.assertEqual(winding(p[::-1]),-1)
    def test_zero_winding(self):
        self.assertEqual(winding([(1,1),(2,1),(2,2),(1,2)]),0)
    def test_origin_crossing_rejected(self):
        with self.assertRaises(ValueError): winding([(-1,0),(1,0),(1,1)])
    def test_exact_distance(self):
        self.assertEqual(distance2((Q(1),Q(-1)),(Q(1),Q(1))),1)
        self.assertEqual(distance2((Q(1),Q(1)),(Q(2),Q(2))),2)
        self.assertEqual(distance2((Q(1),Q(0)),(Q(0),Q(1))),Q(1,2))
    def test_evaluator_domain(self):
        with self.assertRaises(ValueError): Evaluator(3)
        e=Evaluator(16)
        with self.assertRaises(ValueError): e.value(Q(7),Q(0))
    def test_coarse_fails_closed(self):
        r=run(16,2,64)
        self.assertGreater(r['contour_failed_segments'],0); self.assertIsNone(r['winding_number']); self.assertFalse(r['region_complete_conditional'])
    def test_recorded_run(self):
        r=json.loads((Path(__file__).resolve().parents[1]/'results.json').read_text())
        self.assertEqual(r['contour_segments'],224); self.assertTrue(all(s['pass'] for s in r['segments']))
        p=[tuple(Q(x) for x in s['image_vertex']) for s in r['segments']]
        self.assertEqual(winding(p),1); self.assertTrue(r['region_complete_conditional'])
        self.assertEqual(r['certified_artifacts'],0); self.assertEqual(r['approved_gates'],0)
