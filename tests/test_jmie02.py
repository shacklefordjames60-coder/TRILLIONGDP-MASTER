import unittest
from fractions import Fraction as F
from omega_guard.jmie02 import (
    toeplitz_covariance, sqrt_enclosure, compare_sqrt, converge,
    merkle_proof, verify_merkle
)

class ExtensionTests(unittest.TestCase):
    def test_toeplitz(self):
        self.assertEqual(toeplitz_covariance([1,-1,1,-1], 2),
                         ((F(1),F(-3,4)),(F(-3,4),F(1))))
    def test_constant(self):
        self.assertEqual(toeplitz_covariance([7]*4, 2), ((0,0),(0,0)))
    def test_order_limit(self):
        with self.assertRaises(ValueError):
            toeplitz_covariance([1,2],3)
    def test_sqrt_grid(self):
        for p in (0,1,2,7,13,64):
            for n in range(30):
                q = F(n,7)
                lo,hi = sqrt_enclosure(q,p)
                self.assertLessEqual(lo*lo,q)
                self.assertGreaterEqual(hi*hi,q)
                self.assertLessEqual(hi-lo,F(1,2**p))
    def test_exact_root(self):
        self.assertEqual(sqrt_enclosure('9/16',2),(F(3,4),F(3,4)))
    def test_invalid_root(self):
        with self.assertRaises(ValueError):
            sqrt_enclosure(-1,8)
    def test_comparisons(self):
        self.assertEqual(compare_sqrt(2,2)[0],'BELOW')
        self.assertEqual(compare_sqrt(2,1)[0],'AT_OR_ABOVE')
        self.assertEqual(compare_sqrt(4,2),('AT_OR_ABOVE',0))
    def test_budget(self):
        self.assertEqual(compare_sqrt(2,'71/50',1),('UNKNOWN',1))
    def test_consensus(self):
        self.assertEqual(converge([('a',0,'1/2'),('b','1/4',1)]),
                         ('CONSISTENT',(F(1,4),F(1,2))))
    def test_duplicate_group(self):
        self.assertEqual(converge([('a',0,1),('a',0,1)])[0],'INSUFFICIENT')
    def test_conflict(self):
        self.assertEqual(converge([('a',0,1),('b',2,3)])[0],'CONFLICT')
    def test_empty(self):
        self.assertEqual(converge([]),('INSUFFICIENT',None))
    def test_merkle_grid(self):
        for n in range(1,18):
            leaves = [str(i).encode() for i in range(n)]
            for i in range(n):
                root,proof = merkle_proof(leaves,i)
                self.assertTrue(verify_merkle(leaves[i],i,n,proof,root))
                self.assertFalse(verify_merkle(b'changed',i,n,proof,root))
                self.assertFalse(verify_merkle(leaves[i],i,n+1,proof,root))
    def test_merkle_path_length(self):
        root,proof = merkle_proof([b'a',b'b',b'c'],2)
        self.assertFalse(verify_merkle(b'c',2,3,proof[:-1],root))
        self.assertFalse(verify_merkle(b'c',2,3,proof+(bytes(32),),root))
    def test_merkle_index(self):
        root,proof = merkle_proof([b'a',b'b'],0)
        self.assertFalse(verify_merkle(b'a',1,2,proof,root))
