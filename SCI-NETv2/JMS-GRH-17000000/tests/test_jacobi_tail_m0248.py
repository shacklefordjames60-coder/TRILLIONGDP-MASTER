import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from jacobi_tail_m0248 import tail, determinant, disk_error, real_enclosure
from math import prod

C=S=Q(1,2); R=Q(1,4)

class JacobiTailTests(unittest.TestCase):
    def test_trace(self):
        r=tail(C,S,R,2)
        self.assertEqual(r['trace'],Q(2,3))
        self.assertEqual(r['omitted_trace'],Q(1,24))
        self.assertEqual(r['boundary_coupling'],Q(1,64))
        self.assertEqual(r['trace_norm_upper'],Q(7,96))
        self.assertEqual(r['retained_trace']+r['omitted_trace'],r['trace'])

    def test_continuant(self):
        self.assertEqual(determinant(C,S,R,2,1),Q(111,256))
        self.assertEqual(determinant(C,S,R,3,0),1)
        self.assertEqual(determinant(C,S,0,8,1),prod(1-C*S**(2*j) for j in range(8)))

    def test_real_bounds(self):
        for n in (1,2,4,8):
            a=real_enclosure(C,S,R,n,1)
            d=determinant(C,S,R,16,1)
            self.assertTrue(a['lower']<=d<=a['upper'])
            self.assertEqual(a['error_upper'],tail(C,S,R,n)['omitted_trace'])

    def test_disk_bounds(self):
        for z in (-2,-1,0,1,2):
            a=determinant(C,S,R,4,z)
            b=determinant(C,S,R,12,z)
            self.assertLessEqual(abs(a-b),disk_error(C,S,R,4,abs(z)))
        self.assertEqual(disk_error(C,S,R,4,0),0)

    def test_decay(self):
        for n in (1,4,16):
            self.assertEqual(disk_error(C,S,R,n+1,2),S*S*disk_error(C,S,R,n,2))
            self.assertEqual(tail(C,S,R,n+1)['trace_norm_upper'],S*S*tail(C,S,R,n)['trace_norm_upper'])

    def test_positive_boundary(self):
        a=real_enclosure(C,S,Q(1,2),4,1)
        self.assertTrue(0<=a['lower']<=a['upper']<=1)
        self.assertEqual(real_enclosure(C,S,R,4,0)['lower'],1)

    def test_rejections(self):
        for args in ((0,S,R,1),(C,1,R,1),(C,S,1,1),(C,S,R,True),(C,S,R,65)):
            with self.assertRaises(ValueError): tail(*args)
        with self.assertRaises(TypeError): tail(C,0.5,R,1)
        with self.assertRaises(ValueError): disk_error(C,S,R,1,100)
        with self.assertRaises(ValueError): real_enclosure(C,S,R,1,2)
        with self.assertRaises(ValueError): real_enclosure(C,S,R,1,-1)

    def test_no_promotion(self):
        for r in (tail(C,S,R,4),real_enclosure(C,S,R,4,1)):
            self.assertTrue(r['reference_model'])
            for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')
