import unittest
from fractions import Fraction as Q
from far_order1650 import icbrt,ceil_log2,cutoff,certificate,max_k,occupancy_bound

class FarOrder(unittest.TestCase):
    def test_cube_root(self):
        for m in (1,2,10,10**6,10**30):
            self.assertEqual(icbrt(m**3),m)
            self.assertEqual(icbrt(m**3-1),m-1)
    def test_log(self):
        for m in (1,2,10,100):
            self.assertEqual(ceil_log2(2**m),m)
            self.assertEqual(ceil_log2(2**m+1),m+1)
    def test_cutoff_phase(self):
        for r in (1,32,10**6,10**24):
            A=cutoff(r)
            self.assertGreaterEqual(A,104)
            self.assertGreater(A**3,64*r)
    def test_maximum(self):
        for r in (10**8,10**9,10**12,10**15,10**18,10**24):
            k=max_k(r)
            self.assertIsNotNone(k)
            self.assertTrue(certificate(k,r)['arithmetic_sufficient'])
            self.assertFalse(certificate(k+1,r)['arithmetic_sufficient'])
    def test_no_occupancy_claim(self):
        self.assertFalse(certificate(0,10**12)['occupancy_if_assumption_valid'])
        self.assertTrue(certificate(0,10**12,occupancy_threshold=104)['occupancy_if_assumption_valid'])
        self.assertEqual(certificate(0,10**12,occupancy_threshold=104)['classification'],'CONDITIONAL_ON_DYADIC_OCCUPANCY')
    def test_threshold_boundary(self):
        A=cutoff(10**12)
        self.assertTrue(certificate(0,10**12,occupancy_threshold=2*A)['occupancy_if_assumption_valid'])
        self.assertFalse(certificate(0,10**12,occupancy_threshold=2*A+1)['occupancy_if_assumption_valid'])
    def test_zero_count(self):
        self.assertEqual(occupancy_bound(Q(1,2),2,102),2**25)
        self.assertEqual(occupancy_bound(1,0,102),102)
    def test_invalid(self):
        for args in ((-1,100),(0,0),(0,100,7),(0,100,102,1)):
            with self.assertRaises(ValueError):certificate(*args)
        with self.assertRaises(ValueError):occupancy_bound(0,1,102)
    def test_exact_constants(self):
        # v_low >= 15/A^2, v_witness >= 15/(16A^2), and log damping >= -5/A^2.
        for A in (8,102,10000):
            self.assertGreaterEqual(Q(16)/(A*A+Q(1,4)),Q(15,A*A))
            self.assertGreaterEqual(Q(16)/(16*A*A+Q(1,4)),Q(15,16*A*A))
            self.assertLessEqual(Q(4,A*A-4),Q(5,A*A))
            self.assertEqual(Q(9,10)*15-5,Q(17,2))
    def test_small_r_inconclusive(self):
        self.assertIsNone(max_k(1))
        self.assertFalse(certificate(0,1)['arithmetic_sufficient'])

if __name__=='__main__':unittest.main()
