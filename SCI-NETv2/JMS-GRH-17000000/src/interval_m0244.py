"""Rational primal/dual certificates for closed interval moment mass."""
from fractions import Fraction as Q
from math import comb
from spectral_m0168 import exact_q
from truncated_m0243 import _moments, feasibility


def _interval(a,b):
    a,b=map(exact_q,(a,b))
    if not 0<=a<=b<=1:
        raise ValueError('Invalid closed interval')
    return a,b


def supported(values,a,b):
    m=_moments(values); a,b=_interval(a,b)
    if a==b:
        return m[0]>=0 and all(v==m[0]*a**j for j,v in enumerate(m))
    transformed=[sum((comb(k,j)*(-a)**(k-j)*m[j] for j in range(k+1)),Q(0))/(b-a)**k for k in range(len(m))]
    return feasibility(transformed)['feasible']


def bernstein_coefficients(poly,a,b):
    p=_moments(poly); a,b=_interval(a,b); n=len(p)-1
    power=[sum((p[j]*comb(j,k)*a**(j-k)*(b-a)**k for j in range(k,n+1)),Q(0)) for k in range(n+1)]
    return tuple(sum((power[k]*Q(comb(i,k),comb(n,k)) for k in range(i+1)),Q(0)) for i in range(n+1))


def certify(values,a,b,inside,majorant):
    """Verify feasible decomposition and sufficient Bernstein majorant proof.

    No optimizer: supplied primal and dual witnesses certify a bracket.
    """
    m=_moments(values); y=_moments(inside); p=_moments(majorant)
    a,b=_interval(a,b)
    if len(y)!=len(m) or len(p)>len(m) or not feasibility(m)['feasible']:
        raise ValueError('Invalid moment or polynomial dimensions')
    if not supported(y,a,b) or not feasibility([x-z for x,z in zip(m,y)])['feasible']:
        raise ValueError('Infeasible primal decomposition')
    outside=bernstein_coefficients(p,0,1)
    interval=bernstein_coefficients((p[0]-1,)+p[1:],a,b)
    if min(outside)<0 or min(interval)<0:
        raise ValueError('Bernstein majorant certificate not established')
    lo=y[0]; hi=min(m[0],sum((x*z for x,z in zip(p,m)),Q(0)))
    if not 0<=lo<=hi:
        raise ArithmeticError('Primal dual ordering mismatch')
    return dict(lower=lo,upper=hi,gap=hi-lo,optimal=lo==hi,
                actual_xi_evaluated=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
