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
# K(u) = integral_0^u exp(-2(u-v)) F(v) dv.
# For each zero, multiplier 1/(rho+3/2); absolute <=1/|gamma|.
# Difference multiplier low <=2, high <=1+sqrt(2)<5/2.
# Transient + convolved remainder <=9 exp(-3u/2); difference <=13 exp(-3u/2).
assert C/14+tail/H< Q(1,100)
low_d=up(2*low/14)
threshold=Q(1,10000)
rows=[]
for n in range(10,181):
    a=2**n
    high=up(Q(5,2)*tail/H*sqrt_up(Q(a,2)+Q(3*a,4*H)))
    remainder=sqrt_up(Q(169*7,24*a**3))
    bound=up((low_d+high+remainder)**2)
    rows.append({'n':n,'upper':str(bound),'upper_decimal':float(bound),'passes':bound<threshold})
passed=[r['n'] for r in rows if r['passes']]
assert passed==list(range(10,max(passed)+1))
print(json.dumps({'scope':'Filtered difference energy, depends on finite RH and zero-count theorems; not unfiltered energy or RH proof','H':H,'tail_upper':str(tail),'filtered_tail_upper':str(up(tail/H)),'filtered_tail_upper_decimal':float(up(tail/H)),'low_difference_norm_upper':str(low_d),'threshold':str(threshold),'last_passing_band':max(passed),'first_inconclusive_band':max(passed)+1,'passing_bands':len(passed),'rows':rows},indent=2))
