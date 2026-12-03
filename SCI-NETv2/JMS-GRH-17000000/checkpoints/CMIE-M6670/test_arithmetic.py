import unittest
from fractions import Fraction as Q
from arithmetic import eta_coefficients,direct_coefficients,trapezoid,exact_endpoint

def bounds(x): return tuple(Q(exact_endpoint(y)) for y in x._mpi_)

class ArithmeticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t,cls.e,cls.h=trapezoid()
    def test_coefficients(self): self.assertEqual(eta_coefficients(4096),direct_coefficients(4096))
    def test_prefix(self): self.assertEqual(eta_coefficients(6),[0,1,-1,-1,0,0,1])
    def test_normalization(self): self.assertEqual(bounds(self.e[0]),(Q(1),Q(1)))
    def test_positive_integrals(self): self.assertTrue(all(bounds(x)[0]>0 for x in self.t))
    def test_alternating_coefficients(self): self.assertTrue(all(bounds((-1)**k*x)[0]>0 for k,x in enumerate(self.e)))
    def test_moments(self): self.assertTrue(all(bounds(x)[0]>0 for x in self.h))
    def test_differences(self):
        row=self.h[:]; n=0
        while row:
            self.assertTrue(all(bounds(x)[0]>0 for x in row)); n+=len(row)
            row=[a-b for a,b in zip(row,row[1:])]
        self.assertEqual(n,36)
    def test_grid_overlap(self):
        t,e,h=trapezoid(step_denominator=80,terms=144)
        for x,y in zip(self.h,h):
            a,b=bounds(x); c,d=bounds(y); self.assertLessEqual(max(a,c),min(b,d))
    def test_synthetic_curvature_condition(self):
        # epsilon=1/1000, frequency=8: log curvature correction < 1
        eps=Q(1,1000); b=8
        self.assertLess(eps*b*b/(1-eps),1)
if __name__=='__main__': unittest.main()
