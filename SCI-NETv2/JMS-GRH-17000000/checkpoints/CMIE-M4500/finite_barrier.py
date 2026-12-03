"""M0.4500: arbitrary finite Bernstein-row negative control.
Constructs synthetic nonreal nodes satisfying every row through any given degree.
This is not an actual Hecke-23 counterexample.
"""
from fractions import Fraction as Q
import unittest


def certificate(N,T=104):
    T=Q(T)
    if type(N) is not int or N<0 or T<6: raise ValueError('domain')
    a=T+1
    b=min(Q(1,2),a/(4*(N+1)))
    # alpha <= 2b/a, beta <= alpha for |x|<1/2.
    # (k+1)alpha+r beta <= (N+1)alpha <= 1/2 < pi/2.
    phase=2*b*(N+1)/a
    m=1
    while m*b<a: m*=2
    excess=64*(16-a*a+b*b+2*m*a*b)/((a*a+b*b)**2*(m*m+1))
    assert 0<b<=Q(1,2) and 16/(a*a+b*b)<Q(1,2)
    assert phase<=Q(1,2) and excess>0
    return dict(a=a,b=b,degree=N,phase_upper=phase,dyadic_probe=m,excess=excess)


def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def power(a,n):
    result=(Q(1),Q(0))
    for _ in range(n): result=mul(result,a)
    return result


def difference(a,b,k,r):
    a,b=Q(a),Q(b)
    d=(a*a+b*b)**2
    x=(16*(a*a-b*b)/d,-32*a*b/d)
    return 2*mul(power(x,k+1),power((1-x[0],-x[1]),r))[0]


class Tests(unittest.TestCase):
    def test_large_degrees(self):
        for N in (0,159,110889,10**6,17_000_000,10**30):
            c=certificate(N)
            self.assertGreater(c['a'],104)
            self.assertGreater(c['b'],0)
            self.assertLessEqual(c['phase_upper'],Q(1,2))
            self.assertGreater(c['excess'],0)
    def test_exact_rows(self):
        c=certificate(24)
        for n in range(25):
            for k in range(n+1): self.assertGreater(difference(c['a'],c['b'],k,n-k),0)
    def test_dyadic(self):
        m=certificate(10**6)['dyadic_probe']
        self.assertEqual(m&(m-1),0)
    def test_invalid(self):
        with self.assertRaises(ValueError): certificate(-1)
        with self.assertRaises(ValueError): certificate(1,4)


if __name__ == '__main__':
    unittest.main()
