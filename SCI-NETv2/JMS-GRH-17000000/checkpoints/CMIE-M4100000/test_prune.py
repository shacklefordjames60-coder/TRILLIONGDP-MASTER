import unittest
from mpmath import iv
from prune import prune
from fractions import Fraction as Q
class Tests(unittest.TestCase):
    def setUp(self):iv.dps=72
    def test_reference_endpoint_bound(self):
        rows=[(iv.mpf(1),iv.mpf(2)),(iv.mpf(2)**-20,iv.mpf(1)),(iv.mpf(2)**-20,iv.mpf(4))]
        keep,inflate,removed=prune(rows,2,4,8)
        self.assertEqual(removed,2);self.assertEqual(len(keep),1)
        for k in range(2,5):
            full=2**k+Q(1,2**20)*(1+4**k)
            self.assertLessEqual(full,(1+Q(1,128))*2**k)
        self.assertEqual(inflate,iv.mpf(1)+iv.mpf(2)/256)
    def test_late_dominant_not_pruned(self):
        rows=[(iv.mpf(1),iv.mpf(2)),(iv.mpf(2)**-12,iv.mpf(4))]
        keep,_,removed=prune(rows,1,20,8)
        self.assertEqual(removed,0);self.assertEqual(len(keep),2)
    def test_invalid_scope(self):
        with self.assertRaises(ValueError):prune([],1,2)
        with self.assertRaises(ValueError):prune([(iv.mpf(1),iv.mpf(1))],0,2)
if __name__=='__main__':unittest.main()
