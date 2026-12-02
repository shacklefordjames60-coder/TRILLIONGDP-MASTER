"""Exact even-kernel cumulant diagnostics; synthetic inputs only."""
from fractions import Fraction as Q
from math import factorial, comb
from spectral_m0168 import exact_q
from hausdorff_m0241 import moments, scan


def analyze(values):
    """Input (mu_0, mu_2, ...); no claim of moment realizability."""
    mu = tuple(map(exact_q, values))
    if not 2 <= len(mu) <= 33 or mu[0] != 1 or any(v < 0 for v in mu):
        raise ValueError('Require normalized nonnegative even moment prefix')
    if mu[1] <= 0:
        raise ValueError('Positive second moment required')
    f = tuple((-1)**n*v/factorial(2*n) for n,v in enumerate(mu))
    p = moments(f)
    cumulants = []
    for n in range(1,len(mu)):
        cumulants.append(mu[n]-sum((comb(2*n-1,2*j-1)*cumulants[j-1]*mu[n-j]
                                     for j in range(1,n)),Q(0)))
    if p != tuple((-1)**(n+1)*n*v/factorial(2*n)
                  for n,v in enumerate(cumulants,1)):
        raise ArithmeticError('Cumulant recurrence mismatch')
    h = scan(f,p[0])
    minor = p[0]*p[2]-p[1]**2 if len(p)>=3 else None
    return dict(coefficients=f,power_sums=p,cumulants=tuple(cumulants),
                first_hankel_minor=minor,hausdorff_witness=h['witness'],
                checked=h['checked'],finite_prefix_only=True,
                actual_xi_evaluated=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')


def compact_kernel(exponent,order):
    """Even density (k+1)/2 * (1-|u|)^k on [-1,1], k>=1."""
    if type(exponent) is not int or type(order) is not int:
        raise TypeError('Exact integer parameters required')
    if not 1<=exponent<=32 or not 1<=order<=32:
        raise ValueError('Reference parameter budget exceeded')
    return tuple(Q(factorial(exponent+1)*factorial(2*n),factorial(2*n+exponent+1))
                 for n in range(order+1))
