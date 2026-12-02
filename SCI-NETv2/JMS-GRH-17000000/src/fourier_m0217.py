"""Exact finite Abel-energy reference, not an RH proof or workload authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def abel_energy(steps, radius):
    """Energy of a finite step polynomial divided by 1-z, including its tail."""
    a = tuple(steps)
    r = exact_q(radius)
    if not 1 <= len(a) <= 128 or not 0 <= r < 1:
        raise ValueError('Invalid radius or reference budget')
    if any(type(x) is not int for x in a):
        raise TypeError('Exact integer steps required')
    if any(abs(x) > 1 for x in a):
        raise ValueError('Invalid step')
    t = r*r
    s = 0
    direct = Q(0)
    for n, x in enumerate(a, 1):
        s += x
        direct += s*s*t**n
    tail = s*s*t**(len(a)+1)/(1-t)
    spectral = sum((a[i]*a[j]*t**(max(i,j)+1) for i in range(len(a))
                    for j in range(len(a))), Q(0))/(1-t)
    if direct+tail != spectral:
        raise ArithmeticError('Abel energy identity mismatch')
    return dict(prefix=direct, constant_tail=tail, energy=spectral,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def high_arc_bound(radius, halfwidth_squared):
    """Bound the weighted Abel energy outside |theta|<h, h^2 supplied exactly.

    Requires steps bounded in magnitude by one and normalized cycle frequency.
    Applies to the infinite series as well as a finite step polynomial.
    """
    r, h2 = map(exact_q, (radius, halfwidth_squared))
    if not Q(1,2) <= r < 1 or not 0 < h2 <= Q(1,4):
        raise ValueError('Invalid arc parameters')
    return r*r/((1-r*r)*16*r*h2)


def localized_bound(radius):
    """High-arc bound for h=sqrt(1-r), valid for r>=3/4."""
    r = exact_q(radius)
    if not Q(3,4) <= r < 1:
        raise ValueError('Invalid localization radius')
    return dict(high_arc_upper=high_arc_bound(r,1-r),
                low_arc_verified=False, actual_xi_evaluated=False,
                universal_grh_verified=False, project_certified=False,
                authorization='DISABLED')
