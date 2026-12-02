import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from residual_m0238 import eigenpair, subspace
from spectral_m0168 import zero_count_complete_strict

I2=[[1,0],[0,1]]
I3=[[1,0,0],[0,1,0],[0,0,1]]
A=[[1,0],[0,4]]

class ResidualTests(unittest.TestCase):
    def test_exact(self):
        r=eigenpair([[2,0],[0,6]],[[2,0],[0,3]],[0,1],2)
        self.assertEqual(r['residual_squared'],0)
        self.assertTrue(r['exact_eigenpair'])

    def test_weighted(self):
        r=eigenpair([[2,0],[0,6]],[[2,0],[0,3]],[1,1],1)
        self.assertEqual((r['rayleigh'],r['residual_squared']),(Q(8,5),Q(3,5)))

    def test_scaling(self):
        self.assertEqual(eigenpair(A,I2,[1,2],3),eigenpair(A,I2,[3,6],3))

    def test_cluster_bound(self):
        r=subspace(A,I2,[[3],[1]],1,2,2)
        self.assertEqual(r['residual_frobenius_squared'],Q(81,100))
        self.assertEqual(r['sin_theta_frobenius_squared_upper'],Q(81,400))
        self.assertGreaterEqual(r['sin_theta_frobenius_squared_upper'],Q(1,10))

    def test_repeated_cluster_and_basis(self):
        a=[[1,0,0],[0,1,0],[0,0,5]]
        r=subspace(a,I3,[[1,0],[0,1],[0,0]],1,1,4)
        s=subspace(a,I3,[[2,1],[0,3],[0,0]],1,1,4)
        self.assertEqual(r,s)
        self.assertTrue(r['exact_invariant'])

    def test_nonorthogonal_nonzero_residual(self):
        a=[[1,0,0],[0,2,0],[0,0,8]]
        x=[[3,0],[0,1],[1,0]]; y=[[6,3],[0,2],[2,1]]
        r=subspace(a,I3,x,1,2,6)
        self.assertEqual(r,subspace(a,I3,y,1,2,6))
        self.assertEqual(r['residual_frobenius_squared'],Q(441,100))

    def test_rejected_claims(self):
        for args in ((A,I2,[[1],[0]],1,1,4),(A,I2,[[0],[1]],1,1,3),(A,I2,I2,1,2,2),(A,I2,[[0],[0]],1,1,3)):
            with self.assertRaises(ValueError): subspace(*args)
        with self.assertRaises(ValueError): eigenpair(A,I2,[0,0],1)
        with self.assertRaises(ValueError): eigenpair(A,[[1,0],[0,0]],[1,0],1)
        with self.assertRaises(TypeError): eigenpair(A,I2,[True,0],1)

    def test_strict_count_and_no_promotion(self):
        for count,parts in ((True,[1]),(1.0,[1]),(1,[True]),(1,[1.0])):
            with self.assertRaises(TypeError): zero_count_complete_strict(count,parts)
        self.assertTrue(zero_count_complete_strict(3,[1,2]))
        self.assertFalse(zero_count_complete_strict(3,[1]))
        r=subspace(A,I2,[[1],[0]],1,1,3)
        for k in ('theta_bound_verified','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
