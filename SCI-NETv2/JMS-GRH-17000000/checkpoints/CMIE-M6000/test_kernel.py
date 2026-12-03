import unittest
from fractions import Fraction as Q
from kernel import kernel,kernel_series,mul,div,pivots,qualify

class Tests(unittest.TestCase):
    def test_algebraic_series(self):
        for u,v in ((Q(1,4),Q(1,4)),(Q(1,7),Q(2,9)),(Q(-1,3),Q(1,2))):
            self.assertEqual(kernel_series(18,u,v),[kernel(n,u,v) for n in range(19)])
    def test_directed_arithmetic(self):
        self.assertEqual(mul((-2,3),(4,5),4),(-3,4))
        self.assertEqual(div((-2,3),(4,5),4),(-2,3))
    def test_spd(self):
        p,bad=pivots([[(8,8),(4,4)],[(4,4),(8,8)]],4)
        self.assertIsNone(bad);self.assertEqual(p,[(8,8),(6,6)])
    def test_reject_indefinite(self):
        p,bad=pivots([[(4,4),(8,8)],[(8,8),(4,4)]],4)
        self.assertEqual(len(p),1);self.assertLess(bad[1],0)
    def test_atomic_moment_measure(self):
        s=1<<128;e=[(int(s*(Q(1,4)**n+Q(3,4)**n)),int(s*(Q(1,4)**n+Q(3,4)**n))) for n in range(8)]
        r=qualify(e,s,4,128)
        self.assertTrue(all(x['proved_leading_rank']==2 for x in r))

if __name__=='__main__': unittest.main()
