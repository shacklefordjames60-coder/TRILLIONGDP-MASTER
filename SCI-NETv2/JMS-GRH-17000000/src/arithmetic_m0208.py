"""Rational enclosure of fractional-part approximation energy; no gate authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def fractional_energy(coefficients, cutoff, subdivisions=1):
    """Bound integral_0^1 |sum d_n frac(1/(n*x))|^2 dx for real rational d_n.

    Integrate in u=1/x on [1,cutoff] and bound the missing tail.
    The result is not a convergence certificate or an RH proof.
    """
    if type(cutoff) is not int or type(subdivisions) is not int:
        raise TypeError('Exact integer budget required')
    if not 1 <= len(coefficients) <= 32 or not 2 <= cutoff <= 512 or not 1 <= subdivisions <= 16:
        raise ValueError('Reference budget exceeded')
    d = [exact_q(v) for v in coefficients]
    a = sum((v/n for n,v in enumerate(d,1)),Q(0))
    mass = sum(map(abs,d),Q(0))
    lo = hi = Q(0)
    for k in range(1,cutoff):
        b = sum((v*(k//n) for n,v in enumerate(d,1)),Q(0))
        for j in range(subdivisions):
            l = Q(k)+Q(j,subdivisions)
            r = l+Q(1,subdivisions)
            if b == 0:
                val = a*a*(r-l)
                lo += val
                hi += val
            else:
                # Integral of (a*u-b)^2; endpoint values give Simpson exactly.
                mid = (l+r)/2
                v = (r-l)*((a*l-b)**2+4*(a*mid-b)**2+(a*r-b)**2)/6
                lo += v/(r*r)
                hi += v/(l*l)
    tail = mass*mass/cutoff
    return dict(lower=lo, upper=hi+tail, truncated_upper=hi, tail_upper=tail,
                normalization=a, normalized=(a==1),
                actual_xi_evaluated=False, convergence_proved=False,
                universal_grh_verified=False, project_certified=False,
                authorization='DISABLED')


def hypothetical_zero_lower(delta, gamma):
    """Conditional energy lower bound if rho=1/2+delta+i*gamma is a zeta zero."""
    d,g = map(exact_q,(delta,gamma))
    if not 0 < d < Q(1,2):
        raise ValueError('Require a hypothetical zero inside the right half-strip')
    return dict(lower=2*d/((Q(1,2)-d)**2+g*g), zero_premise_verified=False,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
