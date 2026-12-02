import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from flat_m0246 import recover


def moments(atoms,n):
    return [sum((w*x**j for x,w in atoms),Q(0)) for j in range(n+1)]


class FlatTests(unittest.TestCase):
    def test_rational_atoms(self):
        m=moments([(Q(1,3),Q(2,3)),(Q(2,3),Q(2,3))],4)
        r=recover(m)
        self.assertEqual(r['annihilator'],(Q(2,9),-1,1))
        self.assertEqual(r['weight_polynomial'],(Q(2,3),0))
        self.assertEqual(r['root_intervals'],((Q(1,3),Q(1,3)),(Q(2,3),Q(2,3))))
        self.assertEqual(sorted(v for _,v in r['multiplicity_factors']),[1,2])

    def test_algebraic_atoms(self):
        # Roots of x^2-x+1/8; masses 2*x at each root.
        p=[Q(2),Q(1)]
        for _ in range(5): p.append(p[-1]-p[-2]/8)
        r=recover([2*v for v in p[1:6]])
        self.assertEqual(r['annihilator'],(Q(1,8),-1,1))
        self.assertEqual(r['weight_polynomial'],(0,2))
        self.assertEqual(r['multiplicity_factors'],(((Q(1,8),-1,1),2),))
        for a,b in r['root_intervals']: self.assertLessEqual(b-a,Q(1,2**24))

    def test_algebraic_nonquantized(self):
        p=[Q(2),Q(1)]
        for _ in range(3): p.append(p[-1]-p[-2]/8)
        self.assertFalse(recover(p)['spectral_quantization'])

    def test_zero_atom(self):
        r=recover(moments([(Q(0),Q(1)),(Q(1),Q(1))],4))
        self.assertFalse(r['spectral_quantization'])
        self.assertEqual(r['root_intervals'],((0,0),(1,1)))

    def test_zero_measure(self):
        self.assertEqual(recover([0,0,0])['rank'],0)

    def test_scale(self):
        m=moments([(Q(1,4),Q(1,2))],2)
        self.assertTrue(recover(m,2)['spectral_quantization'])
        self.assertFalse(recover(m,3)['spectral_quantization'])

    def test_nonflat(self):
        with self.assertRaises(ValueError): recover([1,Q(1,2),Q(1,3)])

    def test_invalid(self):
        for m in ([1],[1,0],[1,2,4],[1,0,1]):
            with self.assertRaises(ValueError): recover(m)
        with self.assertRaises(ValueError): recover([1,1,1],bits=True)
        with self.assertRaises(TypeError): recover([True,1,1])

    def test_redundant_prefix(self):
        a=[(Q(1,5),Q(2,5)),(Q(4,5),Q(4,5))]
        self.assertEqual(recover(moments(a,4)),recover(moments(a,8)))

    def test_no_promotion(self):
        r=recover([1,1,1])
        for k in ('actual_xi_evaluated','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
