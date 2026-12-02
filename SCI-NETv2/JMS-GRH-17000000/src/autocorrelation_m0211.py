"""Bounded rational Gram-entry reference; not a convergence certificate."""
from fractions import Fraction as Q
from math import gcd, lcm


def indices(m, n):
    if type(m) is not int or type(n) is not int:
        raise TypeError('Exact positive integer indices required')
    if not 1 <= m <= 32 or not 1 <= n <= 32:
        raise ValueError('Reference index budget exceeded')


def periodic_mean(m, n):
    """Mean of frac(u/m)*frac(u/n) over a common period."""
    indices(m, n)
    return Q(1, 4) + Q(gcd(m, n)**2, 12*m*n)


def cell_mass(m, n, k, l, r):
    """Exact unweighted product integral on a subinterval of [k,k+1]."""
    def f(u):
        return (u/m-k//m)*(u/n-k//n)
    return (r-l)*(f(l)+4*f((l+r)/2)+f(r))/6


def gram_enclosure(m, n, cutoff, subdivisions=1):
    """Enclose full-space Gram entry, including an infinite periodic tail."""
    indices(m, n)
    if type(cutoff) is not int or type(subdivisions) is not int:
        raise TypeError('Exact integer integration budget required')
    if not 1 <= cutoff <= 512 or not 1 <= subdivisions <= 16:
        raise ValueError('Reference integration budget exceeded')
    lo = hi = Q(1, m*n)  # u in (0,1): integrand is constant
    for k in range(1, cutoff):
        for j in range(subdivisions):
            l = Q(k)+Q(j,subdivisions)
            r = l+Q(1,subdivisions)
            mass = cell_mass(m,n,k,l,r)
            lo += mass/r**2
            hi += mass/l**2
    p = lcm(m,n)
    mean = periodic_mean(m,n)
    tail_lo = mean/Q(cutoff+p)
    tail_hi = min(Q(1,cutoff),mean*(Q(1,cutoff)+Q(p,cutoff**2)))
    return dict(lower=lo+tail_lo,upper=hi+tail_hi,tail_lower=tail_lo,
                tail_upper=tail_hi,period=p,mean=mean,
                universal_convergence_proved=False,project_certified=False,
                authorization='DISABLED')
