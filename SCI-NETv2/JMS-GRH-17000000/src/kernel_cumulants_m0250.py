"""Exact compact-kernel obstruction models; no actual Xi evaluation."""
from fractions import Fraction as Q
from math import factorial, comb


def _q(x):
    if type(x) not in (int, Q):
        raise TypeError('Require exact integer or Fraction')
    return Q(x)


def _order(n):
    if type(n) is not int or not 1 <= n <= 64:
        raise ValueError('Require integer order 1 through 64')
    return n


def compact_moments(k, order):
    """Even moments of (k+1)/2 * (1-|u|)^k on [-1,1]."""
    if type(k) is not int or not 1 <= k <= 128:
        raise ValueError('Require integer shape 1 through 128')
    n = _order(order)
    return tuple(Q(factorial(k+1)*factorial(2*j),factorial(k+2*j+1))
                 for j in range(n+1))


def spectral_sums(even_moments):
    """Finite formal coefficient calculation, not a measure existence check."""
    mu = tuple(map(_q, even_moments))
    n = _order(len(mu)-1)
    if mu[0] != 1 or any(x < 0 for x in mu):
        raise ValueError('Require normalized nonnegative even moments')
    f = tuple((-1)**j*mu[j]/factorial(2*j) for j in range(n+1))
    p = [Q(0)]
    for j in range(1,n+1):
        p.append(-j*f[j]-sum((f[i]*p[j-i] for i in range(1,j)),Q(0)))
    # Independent cumulant recurrence for symmetric formal moment series.
    cumulants = [Q(0)]
    for j in range(1,n+1):
        cumulants.append(mu[j]-sum((comb(2*j-1,2*i-1)*cumulants[i]*mu[j-i]
                                    for i in range(1,j)),Q(0)))
    if any(p[j] != (-1)**(j+1)*j*cumulants[j]/factorial(2*j)
           for j in range(1,n+1)):
        raise ArithmeticError('Cumulant and logarithmic derivative mismatch')
    return dict(power_sums=tuple(p[1:]), cumulants=tuple(cumulants[1:]),
                negative_orders=tuple(j for j in range(1,n+1) if p[j]<0),
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def fourth_order_obstruction(k):
    """Exact p2 for compact reference family; negative iff integer k >= 3."""
    mu = compact_moments(k,2)
    a = k+2
    formula = Q(-a*a+3*a+6,a*a*(a+1)**2*(a+2)*(a+3))
    p2 = spectral_sums(mu)['power_sums'][1]
    if p2 != formula:
        raise ArithmeticError('Fourth-order identity mismatch')
    return p2
