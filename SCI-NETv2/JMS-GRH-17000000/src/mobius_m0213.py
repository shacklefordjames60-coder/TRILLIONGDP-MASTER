"""Exact reference bounds for Mobius approximation; no workload authorization."""
from fractions import Fraction as Q
from math import isqrt
from spectral_m0168 import exact_q


def mobius_prefix(n):
    if type(n) is not int:
        raise TypeError('Exact integer limit required')
    if not 1 <= n <= 512:
        raise ValueError('Reference limit exceeded')
    mu = [0]+[1]*n
    for p in range(2,n+1):
        if all(p%d for d in range(2,1+isqrt(p))):
            for k in range(p,n+1,p):
                mu[k] = -mu[k]
            for k in range(p*p,n+1,p*p):
                mu[k] = 0
    return mu


def floor_identity(y):
    y = exact_q(y)
    k = y.numerator//y.denominator
    if not 1 <= k <= 512:
        raise ValueError('Reference limit exceeded')
    return sum(mu*(k//n) for n,mu in enumerate(mobius_prefix(k)) if n)


def diagonal_local_bound(j, k):
    """L2 squared error on x>=1/k for eta=1/j, N=j**(2*j)."""
    if type(j) is not int or type(k) is not int:
        raise TypeError('Exact integer parameters required')
    if not 2 <= j <= 64 or not 1 <= k <= min(4096,j**(2*j)):
        raise ValueError('Reference budget or cutoff condition violated')
    log_upper = (k-1).bit_length()
    constant = Q(2+log_upper*(1+log_upper),j)
    return dict(upper=(k-1)*constant**2+Q(4,j*j), cutoff=j**(2*j),
                local_only=True, small_x_tail_verified=False,
                actual_xi_evaluated=False, convergence_proved=False,
                project_certified=False, authorization='DISABLED')


def absolute_l2_tail_squared(q, base):
    """Squared norm tail majorant for eta=1/2+1/q and N=base**q."""
    if type(q) is not int or type(base) is not int:
        raise TypeError('Exact integer parameters required')
    if not 1 <= q <= 64 or not 2 <= base <= 1024:
        raise ValueError('Reference budget exceeded')
    return Q(2*q*q,base*base)
