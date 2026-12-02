"""Exact finite quadratic-field tests, not formal proof replay."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from numberfield_m0232 import ring,multiplication,principal_index,splitting,scalar_index

class NumberFieldTests(unittest.TestCase):
    def test_integral_basis(self):
        self.assertEqual(ring(1),(0,1,-4))
        self.assertEqual(ring(3),(1,1,-3))
        self.assertEqual(ring(5),(0,5,-20))

    def test_multiplication(self):
        self.assertEqual(multiplication(3,(2,3)),((2,-3),(3,5)))

    def test_principal_modulus(self):
        self.assertEqual(principal_index(1,(1,0),(2,1))['index'],5)
        self.assertEqual(principal_index(3,(1,0),(2,3))['index'],19)

    def test_common_ideal(self):
        r=principal_index(1,(1,1),(2,0))
        self.assertEqual((r['modulus_norm'],r['sum_ideal_norm'],r['index']),(4,2,2))
        self.assertEqual(principal_index(5,(0,0),(3,0))['index'],1)

    def test_splitting(self):
        self.assertEqual(splitting(1,2),((2,1),))
        self.assertEqual(splitting(1,3),((1,2),))
        self.assertEqual(splitting(1,5),((1,1),(1,1)))
        self.assertEqual(splitting(3,2),((1,2),))

    def test_scalar_index(self):
        for d in (1,3,5,7):
            for p in (2,3,5,7):
                self.assertEqual(scalar_index(d,p,3,2),p**12)

    def test_gram_and_flags(self):
        r=principal_index(1,(1,0),(2,1))
        self.assertEqual(r['normalized_gram_determinant'],100)
        for k in ('theta_bound_verified','project_certified','universal_grh_verified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for d in (True,0,4,4097):
            with self.assertRaises(ValueError): ring(d)
        with self.assertRaises(ValueError): principal_index(1,(1,0),(0,0))
        with self.assertRaises(ValueError): splitting(1,9)
        with self.assertRaises(ValueError): scalar_index(1,3,-1,1)
        with self.assertRaises(ValueError): multiplication(1,(True,0))
