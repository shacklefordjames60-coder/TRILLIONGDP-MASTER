import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from stieltjes_m0249 import atom_bounds, finite_atom, determinant_identity


class StieltjesTests(unittest.TestCase):
    def test_exact_atom(self):
        r=finite_atom([(Q(1,2),2)],Q(1,2),Q(1,10),Q(1,4))
        self.assertEqual((r['lower'],r['upper']),(2,2))

    def test_separation(self):
        r=finite_atom([(Q(1,4),1),(Q(3,4),3)],Q(1,4),Q(1,10),Q(1,2))
        self.assertEqual((r['lower'],r['upper']),(1,Q(29,26)))
        self.assertTrue(r['gap_verified'])

    def test_quadratic_convergence(self):
        a=[(Q(1,4),1),(Q(3,4),3)]
        for n in (10,100,1000):
            r=finite_atom(a,Q(1,4),Q(1,n),Q(1,2))
            self.assertLessEqual(r['upper']-r['lower'],Q(12,n*n))

    def test_absent_atom(self):
        r=finite_atom([(1,2)],0,Q(1,10),1)
        self.assertEqual(r['lower'],0)
        self.assertEqual(r['upper'],Q(2,101))

    def test_conditional_gap(self):
        r=atom_bounds(1,2,Q(1,10),Q(1,2))
        self.assertFalse(r['gap_verified'])
        self.assertEqual(r['lower'],Q(24,25))

    def test_invalid_gap(self):
        with self.assertRaises(ValueError): finite_atom([(Q(1,2),1)],0,1,1)
        with self.assertRaises(ValueError): atom_bounds(3,2,1,1)
        with self.assertRaises(TypeError): atom_bounds(True,2,1,1)
        with self.assertRaises(ValueError): finite_atom([(0,1),(0,2)],0,1,1)

    def test_repeated_determinant(self):
        r=determinant_identity([(Q(1,2),1),(Q(1,4),Q(1,4))],1,
                               [1,Q(-5,4),Q(1,2),Q(-1,16)])
        self.assertEqual(r['multiplicities'],(2,1))
        self.assertEqual((r['degree'],r['trace']),(3,Q(5,4)))
        self.assertTrue(r['identity_verified'])

    def test_scale_and_empty(self):
        r=determinant_identity([(Q(1,4),1)],2,[1,-1,Q(1,4)])
        self.assertEqual(r['multiplicities'],(2,))
        self.assertEqual(determinant_identity([],1,[1])['degree'],0)

    def test_obstructions(self):
        for atoms,f in (([(0,1)],[1]), ([(Q(1,2),Q(1,3))],[1,Q(-1,2)]),
                        ([(Q(1,2),1)],[1,-1,1]), ([(Q(1,2),1)],[1,Q(-1,2)])):
            with self.assertRaises(ValueError): determinant_identity(atoms,1,f)

    def test_no_promotion(self):
        for r in (finite_atom([],0,1,1),determinant_identity([],1,[1])):
            self.assertFalse(r['actual_xi_evaluated'])
            self.assertFalse(r['universal_grh_verified'])
            self.assertFalse(r['project_certified'])
            self.assertEqual(r['authorization'],'DISABLED')
