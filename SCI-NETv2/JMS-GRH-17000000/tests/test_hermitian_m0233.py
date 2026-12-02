import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from hermitian_m0233 import exterior_bounds as bounds

class HermitianTests(unittest.TestCase):
    def test_square(self):
        r=bounds(1,[[(1,1),(0,0)],[(0,0),(2,1)]])
        self.assertEqual((r['hermitian_gram'],r['content_norm'],r['embedding_product']),(10,10,100))

    def test_fractional_square(self):
        r=bounds(1,[[(Q(1,2),Q(1,2))]])
        self.assertEqual((r['hermitian_gram'],r['content_norm'],r['lower']),(Q(1,2),Q(1,2),Q(1,4)))

    def test_nonprincipal_content(self):
        r=bounds(5,[[(2,0)],[(1,1)]])
        self.assertEqual((r['hermitian_gram'],r['content_norm']),(10,2))

    def test_rectangular(self):
        r=bounds(1,[[(1,0),(0,0)],[(0,0),(1,0)],[(1,0),(1,0)]])
        self.assertEqual((r['hermitian_gram'],r['content_norm']),(3,1))

    def test_nonorthogonal_complex(self):
        r=bounds(3,[[(1,0),(0,1)],[(0,1),(1,0)]])
        self.assertEqual(r['hermitian_gram'],3)
        self.assertEqual(r['content_norm'],3)

    def test_scaling(self):
        a=[[(2,0)],[(1,1)]]
        x=bounds(5,a); y=bounds(5,[[tuple(Q(v,3) for v in row[0])] for row in a])
        self.assertEqual(y['hermitian_gram'],x['hermitian_gram']/9)
        self.assertEqual(y['content_norm'],x['content_norm']/9)

    def test_no_promotion(self):
        r=bounds(1,[[(1,0)]])
        self.assertFalse(r['project_certified'])
        self.assertFalse(r['universal_grh_verified'])
        self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for d,a in ((4,[[(1,0)]]),(1,[[(0,0)]]),(1,[[(1,0),(1,0)]]),(1,[[(1,0)],[(1,0),(0,0)]])):
            with self.assertRaises(ValueError): bounds(d,a)
        with self.assertRaises(TypeError): bounds(1,[[(True,0)]])
