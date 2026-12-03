import unittest
from verify import *
class Fixtures(unittest.TestCase):
    def test_gaussian_ramification(self): self.assertEqual(quadratic_case(-1,2)['observed'],[(1,2)])
    def test_gaussian_inert(self): self.assertEqual(quadratic_case(-1,3)['observed'],[(2,1)])
    def test_gaussian_split(self): self.assertEqual(quadratic_case(-1,5)['observed'],[(1,1),(1,1)])
    def test_hecke_base_field(self): self.assertEqual(quadratic_case(-23,23)['observed'],[(1,2)])
    def test_mixed_conductor(self): self.assertEqual(cyclotomic_case(12,2)['observed'],[(2,2)])
    def test_prime_power(self): self.assertEqual(cyclotomic_case(8,2)['observed'],[(1,4)])
    def test_inert_cyclotomic(self): self.assertEqual(cyclotomic_case(5,2)['observed'],[(4,1)])
    def test_split_cyclotomic(self): self.assertEqual(cyclotomic_case(5,11)['observed'],[(1,1)]*4)
    def test_trivial_field(self): self.assertEqual(cyclotomic_case(1,2)['observed'],[(1,1)])
    def test_repeated_prime_power(self): self.assertEqual(prime_power_split(72,2),(8,9))
    def test_all_cases(self):
        r=run(); self.assertEqual(r['matches'],r['cases']); self.assertEqual(r['approved_gates'],0); self.assertEqual(r['certified_artifacts'],0)
if __name__=='__main__': unittest.main()
