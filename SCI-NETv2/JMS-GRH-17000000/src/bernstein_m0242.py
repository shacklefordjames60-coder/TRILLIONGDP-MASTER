"""Exact Bernstein reconstruction; mass bounds conditional on a representing measure."""
from fractions import Fraction as Q
from math import comb, prod, ceil, floor
from spectral_m0168 import exact_q


def reconstruct(moments):
    m=tuple(map(exact_q,moments)); n=len(m)-1
    if not 2<=n<=128 or m[0]<0:
        raise ValueError('Require order 2 through 128 and nonnegative mass')
    w=tuple(comb(n,j)*sum(((-1)**r*comb(n-j,r)*m[j+r] for r in range(n-j+1)),Q(0)) for j in range(n+1))
    if any(x<0 for x in w):
        raise ValueError('Negative Bernstein weight')
    if sum(w)!=m[0]:
        raise ArithmeticError('Mass conservation mismatch')
    # Exact factorial moments, not ordinary moments of grid coordinates.
    for k in range(n+1):
        f=sum((w[j]*prod(range(j-k+1,j+1)) for j in range(k,n+1)),Q(0))
        if f!=m[k]*prod(range(n-k+1,n+1)):
            raise ArithmeticError('Factorial moment mismatch')
    variance=(m[1]-m[2])/n
    if not 0<=variance<=m[0]/(4*n):
        raise ValueError('Inconsistent binomial variance')
    return dict(order=n,weights=w,mass=m[0],coupling_cost_squared=variance,
                lipschitz_unit_error_squared=m[0]*variance,
                representing_measure_verified=False,actual_xi_evaluated=False,
                universal_grh_verified=False,project_certified=False,authorization='DISABLED')


def interval_mass(moments,lower,upper,padding):
    r=reconstruct(moments); n=r['order']; w=r['weights']; mass=r['mass']
    a,b,h=map(exact_q,(lower,upper,padding))
    if not 0<=a<=b<=1 or not 0<h<=1:
        raise ValueError('Invalid interval or padding')
    error=r['coupling_cost_squared']/h**2
    inside=sum((v for j,v in enumerate(w) if a+h<=Q(j,n)<=b-h),Q(0))
    outside=sum((v for j,v in enumerate(w) if a-h<=Q(j,n)<=b+h),Q(0))
    return dict(lower=max(Q(0),inside-error),upper=min(mass,outside+error),
                leakage_upper=min(mass,error),conditional=True,
                spectral_correspondence_verified=False,authorization='DISABLED')


def multiplicity_range(moments,lower,upper,padding,scale):
    a,b,c=map(exact_q,(lower,upper,scale))
    if not 0<a<=b<=1 or c<=0:
        raise ValueError('Require interval away from zero and positive scale')
    r=interval_mass(moments,a,b,padding)
    lo=ceil(r['lower']/(c*b)); hi=floor(r['upper']/(c*a))
    return dict(minimum=lo,maximum=hi,conditional_obstruction=lo>hi,
                spectral_correspondence_verified=False,project_certified=False,
                authorization='DISABLED')
