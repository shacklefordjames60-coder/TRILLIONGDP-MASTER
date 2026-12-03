"""Complementary far-order Hausdorff positivity lemma, exact integer checks.
The external premise is a zero with real ordinate in [sqrt(r),2 sqrt(r)].
No numerical threshold for eventual dyadic zero occupancy is asserted.
"""
from math import isqrt
from fractions import Fraction as Q

def icbrt(r):
    if type(r) is not int or r<0: raise ValueError('nonnegative integer required')
    a,b=0,1 << ((r.bit_length()+2)//3)
    while a<b:
        mid=(a+b+1)//2
        if mid**3<=r:a=mid
        else:b=mid-1
    return a

def certificate(k,r,T=102,occupancy_threshold=None):
    if type(k) is not int or type(r) is not int or k<0 or r<32 or T<8:raise ValueError('domain')
    n=k+1;m=icbrt(r);A=4*(m+1);b=(r-1).bit_length();d=r//(4*(m+1)**2)
    # All unknown nodes with a>=A have positive phase, and dyadic witness is in this region.
    tests={'phase_n':n<=m,'known_boundary':A>=T,'witness_above_A':r>=A*A,'power_domination':d>=65+n*b}
    if occupancy_threshold is not None and (type(occupancy_threshold) is not int or occupancy_threshold<T):raise ValueError('threshold')
    # A supplied threshold is an assumption, never a certified zero count.
    occupancy=occupancy_threshold is not None and r>=occupancy_threshold**2
    return dict(k=k,r=r,m=m,A=A,ceil_log2_r=b,negative_decay_exponent=d,positive_exponent=65+n*b,checks=tests,arithmetic_sufficient=all(tests.values()),occupancy_threshold_assumed=occupancy_threshold,occupancy_premise_satisfied_if_threshold_valid=occupancy,classification='CONDITIONAL_ON_DYADIC_ZERO_OCCUPANCY' if all(tests.values()) else 'INCONCLUSIVE')

def max_k(r,T=102):
    if type(r) is not int or r<32:raise ValueError('domain')
    m=icbrt(r);d=r//(4*(m+1)**2);b=(r-1).bit_length();n=min(m,(d-65)//b)
    if n<1 or 4*(m+1)<T or r<16*(m+1)**2:return None
    return n-1

def synthetic_negative_control(n=201):
    """Nonreal pair plus an infinite dyadic real tail. Exact r=0 negative control."""
    if type(n) is not int or n<1:raise ValueError('n')
    # x = 64/(206+i)^2, for t=103+i/2.
    den=206**2+1
    x=(Q(64*(206**2-1),den**2),Q(-64*412,den**2))
    z=(Q(1),Q(0))
    def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
    for _ in range(n):z=mul(z,x)
    tail=Q(16,10**12)**n/(1-Q(1,4)**n)
    total=2*z[0]+tail
    return dict(n=n,k=n-1,r=0,negative=total<0,dyadic_occupancy_threshold=10**6,synthetic=True,sign=(total>0)-(total<0))
