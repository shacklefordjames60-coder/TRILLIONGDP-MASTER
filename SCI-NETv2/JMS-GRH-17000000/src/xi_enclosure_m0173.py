"""Conditional Xi moment enclosure; no actual Xi evaluation or gate authority."""
from fractions import Fraction as Q
from math import factorial
from JMS_GRH_17000000_MASTER_M0158 import Interval as I
from spectral_m0168 import exact_q


def limits(k, n, u):
    if any(type(v) is not int for v in (k,n,u)):
        raise TypeError('Exact integer indices required')
    if not (0 <= k <= 64 and 1 <= n <= 256 and 1 <= u <= 4096):
        raise ValueError('Invalid or out-of-budget indices')


def tail_bounds(k, n, u):
    """For K_n <= 32*16**(-n)*exp(-u), no RH assumption."""
    limits(k,n,u)
    p = 2*k
    series = Q(32*factorial(p),15*16**n)
    spatial = Q(32,15*2**u)*sum(factorial(p)//factorial(p-j)*u**(p-j)
                                for j in range(p+1))
    return series, spatial


def moment_enclosure(k, n, u, cells):
    """Cells (left,right,Interval) enclose the entire truncated kernel.

    External enclosures must be authentic; no point-sampling substitution.
    Bounds use exact integration of u**(2*k) on each cell.
    """
    series, spatial = tail_bounds(k,n,u)
    if not 1 <= len(cells) <= 4096:
        raise ValueError('Invalid or out-of-budget partition')
    cursor = Q(0)
    total = I.point(0)
    for left,right,value in cells:
        a,b = map(exact_q,(left,right))
        if a != cursor or not a < b <= u:
            raise ValueError('Partition must be ordered and complete')
        if type(value) is not I or value.lo < 0:
            raise ValueError('Nonnegative exact interval required')
        total += value.scale((b**(2*k+1)-a**(2*k+1))/Q(2*k+1))
        cursor = b
    if cursor != u:
        raise ValueError('Incomplete partition')
    return I(total.lo,total.hi+series+spatial)


def normalized_coefficients(moments):
    """Conditional normalization of supplied rigorous A_k enclosures."""
    if not 1 <= len(moments) <= 65 or any(type(a) is not I for a in moments):
        raise ValueError('Bounded exact interval sequence required')
    if moments[0].lo <= 0 or any(a.lo < 0 for a in moments):
        raise ValueError('Positive denominator and nonnegative moments required')
    b = [I.point(1)] + [a/moments[0].scale(factorial(2*k))
                        for k,a in enumerate(moments[1:],1)]
    return dict(coefficients=b, predicate='CONDITIONAL_COEFFICIENT_ENCLOSURE',
                premises_verified=False, actual_xi_evaluated=False,
                project_certified=False, universal_grh_verified=False)
