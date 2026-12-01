"""Synthetic interval and analytic envelope fixtures; no Xi workload."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from xi_enclosure_m0173 import I, tail_bounds as tail, moment_enclosure as moment, normalized_coefficients as norm


class XiEnclosureTests(unittest.TestCase):
    def test_exact_zero_order_tail(self):
        self.assertEqual(tail(0,1,1),(Q(2,15),Q(16,15)))

    def test_second_moment_tail(self):
        self.assertEqual(tail(1,2,3),(Q(1,60),Q(68,15)))

    def test_decay(self):
        a,b=tail(2,4,16)
        c,d=tail(2,8,32)
        self.assertLess(c,a); self.assertLess(d,b)

    def test_exact_cell_integration(self):
        a,b=tail(1,2,2)
        r=moment(1,2,2,[(0,1,I.point(2)),(1,2,I.point(3))])
        self.assertEqual(r,I(Q(23,3),Q(23,3)+a+b))

    def test_interval_cell(self):
        a,b=tail(0,2,1)
        self.assertEqual(moment(0,2,1,[(0,1,I(Q(1),Q(2)))]),I(Q(1),Q(2)+a+b))

    def test_partition_rejection(self):
        for cells in ([],[(Q(1,2),1,I.point(1))],[(0,Q(1,2),I.point(1))],
                      [(0,1,I.point(1)),(0,1,I.point(1))],[(0,1,I.point(-1))]):
            with self.assertRaises(ValueError): moment(0,2,1,cells)

    def test_normalization(self):
        r=norm([I.point(2),I.point(6),I.point(24)])
        self.assertEqual(r['coefficients'],[I.point(1),I.point(Q(3,2)),I.point(Q(1,2))])
        for k in ('premises_verified','actual_xi_evaluated','project_certified','universal_grh_verified'):
            self.assertFalse(r[k])

    def test_uncertain_normalization(self):
        r=norm([I(Q(1),Q(2)),I(Q(2),Q(4))])
        self.assertEqual(r['coefficients'][1],I(Q(1,2),Q(2)))
        with self.assertRaises(ValueError): norm([I(Q(0),Q(1))])

    def test_invalid(self):
        for args in [(True,1,1),(1,1.0,1)]:
            with self.assertRaises(TypeError): tail(*args)
        for args in [(-1,1,1),(1,0,1),(1,1,0),(65,1,1)]:
            with self.assertRaises(ValueError): tail(*args)


if __name__=='__main__': unittest.main()
