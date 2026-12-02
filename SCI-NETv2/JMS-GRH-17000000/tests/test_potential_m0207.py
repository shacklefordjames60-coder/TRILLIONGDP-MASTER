"""Synthetic Jensen defect and height-tail arithmetic checks."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from potential_m0207 import jensen_prefix as prefix, zero_defect as defect, height_tail_upper as tail

class PotentialTests(unittest.TestCase):
    def test_interior(self):
        r=prefix([(Q(1,4),2)])
        self.assertEqual((r['lower'],r['listed_upper'],r['interior_count']),(Q(3,4),3,2))

    def test_boundary_and_exterior(self):
        r=prefix([(1,2),(2,3),(Q(1,2),1)],Q(1,2))
        self.assertEqual((r['lower'],r['listed_upper'],r['interior_count']),(0,0,0))

    def test_monotonicity(self):
        nodes=[(Q(1,4),1),(Q(1,2),2)]
        a,b=prefix(nodes,Q(1,2)),prefix(nodes,1)
        self.assertLess(a['lower'],b['lower'])
        self.assertLess(a['listed_upper'],b['listed_upper'])

    def test_zero_geometry(self):
        self.assertEqual(defect(0,15),(0,0))
        for d in (Q(1,8),Q(1,4),Q(1,2)):
            p=((1-d)**2+100)/((1+d)**2+100)
            r=prefix([(p,1)])
            self.assertEqual(defect(d,10),(r['lower'],r['listed_upper']))

    def test_no_cancellation(self):
        a=prefix([(Q(1,4),1)])
        b=prefix([(Q(1,4),1),(Q(1,9),1)])
        self.assertGreater(b['lower'],a['lower'])

    def test_tail(self):
        self.assertEqual(tail(3*10**12,1,29)['upper'],Q(31,750000000000))
        self.assertFalse(tail(100,1,5)['premises_verified'])

    def test_no_promotion(self):
        for r in (prefix([]),tail(10,1,3)):
            for key in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
                self.assertFalse(r[key])
        self.assertFalse(prefix([])['completeness_verified'])

    def test_invalid(self):
        with self.assertRaises(TypeError): prefix([(1,True)])
        with self.assertRaises(ValueError): prefix([(0,1)])
        with self.assertRaises(ValueError): prefix([],2)
        with self.assertRaises(TypeError): defect(0.1,1)
        with self.assertRaises(ValueError): defect(-1,1)
        with self.assertRaises(ValueError): tail(1,1,1)

if __name__=='__main__': unittest.main()
