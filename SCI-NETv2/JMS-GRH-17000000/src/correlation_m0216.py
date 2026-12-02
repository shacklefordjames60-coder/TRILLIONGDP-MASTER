"""Exact finite correlation identities; no production workload or authority."""
from fractions import Fraction as Q


def quadratic_energy(steps):
    a = tuple(steps)
    if not 1 <= len(a) <= 512:
        raise ValueError('Reference budget exceeded')
    if any(type(x) is not int for x in a):
        raise TypeError('Exact integer steps required')
    if any(abs(x)>1 for x in a):
        raise ValueError('Invalid step')
    n = len(a)
    w = [Q(1,j)-Q(1,n+1) for j in range(1,n+1)]
    diagonal = sum((x*x*v for x,v in zip(a,w)),Q(0))
    lags = tuple(sum((a[j]*a[j+h]*w[j+h] for j in range(n-h)),Q(0)) for h in range(1,n))
    total = diagonal+2*sum(lags,Q(0))
    s = 0
    direct = Q(0)
    for j,x in enumerate(a,1):
        s += x
        direct += Q(s*s,j*(j+1))
    if direct != total:
        raise ArithmeticError('Energy identity mismatch')
    return dict(energy=total,diagonal=diagonal,lags=lags,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def ramp_lower(start, length):
    """Dyadic energy lower bound for a run of +1 steps inside [start,2*start)."""
    if type(start) is not int or type(length) is not int:
        raise TypeError('Exact integer parameters required')
    if not 1 <= start <= 2**64 or start & (start-1) or not 1 <= length <= start:
        raise ValueError('Invalid dyadic run')
    return Q(length*(length*length-1),48*start*start)
