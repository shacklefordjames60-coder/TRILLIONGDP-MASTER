"""Exact sufficient saddle-window positivity checks; no claim of GRH.
Witness occupancy and inherited spectral assumptions remain explicit.
"""
from fractions import Fraction as Q
from math import isqrt
import json


def ceil_log2(x):
    if x < 1:
        raise ValueError('log domain')
    n = (x.numerator + x.denominator - 1)//x.denominator
    return (n-1).bit_length()


def floor_sqrt(x):
    if x < 0:
        raise ValueError('sqrt domain')
    return isqrt(x.numerator//x.denominator)


def ceil_sqrt(x):
    y = floor_sqrt(x)
    return y if y*y == x else y+1


def certificate(k, r, T=104, m=None):
    if any(type(i) is not int for i in (k,r,T)) or k<1 or r<1 or T<8:
        raise ValueError('integer domain')
    if k>r:
        return dict(k=k,r=r,classification='INCONCLUSIVE',reason='k exceeds r')
    v0=Q(k,r)
    h=ceil_log2(3/v0)
    if m is None:
        m=isqrt(k//(4*(h+1)))
    if type(m) is not int or m<0:
        raise ValueError('invalid window denominator')
    if m<2:
        return dict(k=k,r=r,h=h,m=m,classification='INCONCLUSIVE',reason='window too broad')
    delta=Q(1,m)
    lo=max(T+1,ceil_sqrt(16/(v0*(1+delta/4))))
    hi_sq=16/(v0*(1-delta/4))-Q(1,4)
    hi=floor_sqrt(hi_sq)
    phase=v0*(2+k*delta)**2
    checks=dict(small_nodes=Q(16,T*T)<=Q(1,4),
                window_size=v0*(1+delta)<=Q(1,4),
                curvature=4*k*k<=r,
                phase=phase<=1,
                domination=k*delta**2>=4*(h+1),
                integer_interval=hi>lo)
    return dict(k=k,r=r,T=T,m=m,h=h,delta=str(delta),v0=str(v0),
                phase_squared_upper=str(phase/4),
                tail_decay_lower=str(k*delta**2/4-2*Q(k*k,r)),
                witness_interval=[lo,hi],witness_width=hi-lo,
                checks=checks,arithmetic_sufficient=all(checks.values()),
                classification='CONDITIONAL_ON_LOCAL_OCCUPANCY' if all(checks.values()) else 'INCONCLUSIVE')


def examples():
    return [certificate(isqrt(r//(9*r.bit_length())),r) for r in (10**8,10**9,10**12,10**15,10**18,10**24)]

if __name__=='__main__':
    print(json.dumps(examples(),indent=2))
