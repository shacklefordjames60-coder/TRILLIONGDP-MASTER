"""JS-SPE-001: exact rational bounds for smoothed dyadic energy.
Premises: published finite RH verification to H, zero count, and first zero >14.
No zero isolation or independent RH proof is performed here.
"""
from fractions import Fraction as Q
from math import isqrt
import json
S=10**36
H=3*10**12
C=Q(462,10000)
TH=Q(16,10000)
def up(x): return Q(-(-x.numerator*S//x.denominator),S)
def down(x): return Q(x.numerator*S//x.denominator,S)
def sqrt_up(x):
    assert x>=0
    k=isqrt(x.numerator*S*S//x.denominator)
    return Q(k+(k*k*x.denominator < x.numerator*S*S),S)
def unit(r):
    assert 1<=r<=2
    z=(r-1)/(r+1); p=z; lo=Q(0)
    for j in range(40):
        lo+=2*p/(2*j+1);p*=z*z
    return down(lo),up(lo+2*p/(81*(1-z*z)))
L0,L1=unit(Q(2))
def log(r):
    assert r>=1
    k=0
    while r>=2:r/=2;k+=1
    l,u=unit(r)
    return l+k*L0,u+k*L1
def atan(q):
    l=sum((Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(40)),Q(0))
    return l,l+Q(1,81*q**81)
a,b=atan(5);c,d=atan(239)
pil,piu=down(16*a-4*d),up(16*b-4*c)
logH=log(Q(H))[1]
logratio=log(Q(H)/(2*pil))[1]
# HSW: |N(t)-M(t)| <= .1038 log t+.2573 log log t+9.3675 <= log t+10.
# Stieltjes partial summation, both signs of imaginary part.
# 2 sum_{gamma>H} gamma^-2 <= (log(H/(2pi))+1)/(pi H)+(4 log H+41)/H^2.
tail=up((logratio+1)/(pil*H)+(4*logH+41)/H**2)
assert tail<Q(3,10**12)
# gamma_E upper via harmonic sums and lower log; establishes C without RH.
m=100000
harm=sum((-(-S//k) for k in range(1,m+1)),0)
gamma_u=Q(harm,S)-log(Q(m))[0]
assert 2+gamma_u-log(4*pil)[0]<C
# All verified low conjugate pairs: coefficient mass <= C by positivity of 2Re(1/rho).
# ||cos(gamma u+theta)||_2^2 <= L/2+1/(2 gamma), gamma>14.
low=up(C*sqrt_up(L1/2+Q(1,28)))
rows=[]
for n in range(10,71):
    a=2**n
    # for high pairs exp((beta-1/2)u) <= exp(u/2), u>=0.
    # weighted cos-square integral <= a/2+3a/(4H).
    high=up(tail*sqrt_up(Q(a,2)+Q(3*a,4*H)))
    trivial=sqrt_up(Q(14,3*a**3)) # integral of 16 exp(-3u) over a dyadic band
    norm=low+high+trivial
    upper=up(norm*norm)
    # compare pointwise triangle bound: no oscillatory pairing, same tail bound
    coarse=up((C*sqrt_up(L1)+tail*sqrt_up(Q(a))+trivial)**2)
    rows.append(dict(n=n,upper_endpoint=2*a,energy_upper=str(upper),energy_upper_decimal=float(upper),coarse_upper_decimal=float(coarse),passes=upper<TH,coarse_passes=coarse<TH))
assert all(r['passes'] for r in rows if r['n']<=64)
assert not next(r for r in rows if r['n']==65)['passes']
# algebraic checks for square root outward rounding, threshold and monotonic domains
for a in [1,2,3,2**64,2**65,10**100]:
    x=Q(a,3); y=sqrt_up(x); assert y*y>=x and (y-Q(1,S))**2<x
print(json.dumps(dict(scope='Imported finite RH and zero-count theorems; directed rational certificate; not independent RH',H=H,log2_upper=str(L1),tail_upper=str(tail),tail_upper_decimal=float(tail),low_norm_upper=str(low),low_norm_upper_decimal=float(low),threshold=str(TH),passing_bands=sum(r['passes'] for r in rows),coarse_passing_bands=sum(r['coarse_passes'] for r in rows),rows=rows),indent=2))
