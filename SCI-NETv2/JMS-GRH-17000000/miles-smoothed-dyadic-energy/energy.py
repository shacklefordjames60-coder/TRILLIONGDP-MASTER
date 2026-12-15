"""Directed integer finite smoothed-error energy and exact synthetic pole test.
No RH assumption in computation; uniform infinite-scale estimate remains unproved.
"""
from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache
import json
S=10**18; T=10**24; N=2**20

def ceil(a,b): return -(-a//b)
def atan(q):
    n=40
    l=sum((Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),Q(0))
    return l,l+Q(1,(2*n+1)*q**(2*n+1))
a,b=atan(5);c,d=atan(239)
pi=(16*a-4*d,16*b-4*c)
# 24 positive terms, followed by a tail < 1/S for exact z <= 1/3.
assert 2*Q(1,3)**49/(49*(1-Q(1,9)))<Q(1,S)
def unit(n,d):
    assert d<=n<=2*d
    z0=(n-d)*S//(n+d); z1=ceil((n-d)*S,n+d)
    z20=z0*z0//S; z21=ceil(z1*z1,S)
    p0,p1=z0,z1; l=u=0
    for j in range(24):
        l+=2*p0//(2*j+1); u+=ceil(2*p1,2*j+1)
        p0=p0*z20//S; p1=ceil(p1*z21,S)
    return l,u+1
l2,u2=unit(2,1)
def log(n,d=1):
    assert n>=d>0
    k=0
    while n>=2*d: d*=2;k+=1
    l,u=unit(n,d)
    return l+k*l2,u+k*u2
L=log((2*pi[0]).numerator,(2*pi[0]).denominator)[0]
U=log((2*pi[1]).numerator,(2*pi[1]).denominator)[1]
# exact classical constant enclosure, gamma via harmonic bounds.
m=100000
lo=sum(S//k for k in range(1,m+1));hi=sum(ceil(S,k) for k in range(1,m+1))
ml,mu=log(m); gl=lo-mu-ceil(S,m);gu=hi-ml
p4l=log((4*pi[0]).numerator,(4*pi[0]).denominator)[0]
p4u=log((4*pi[1]).numerator,(4*pi[1]).denominator)[1]
cl=2*S+gl-p4u;cu=2*S+gu-p4l
assert Q(4618,100000)<Q(cl,S)<Q(cu,S)<Q(462,10000)
# Exact prime sieve and independent odd-only sieve.
s=bytearray(b'\x01')*(N+1);s[:2]=b'\0\0'
for p in range(2,isqrt(N)+1):
    if s[p]:s[p*p::p]=b'\0'*((N-p*p)//p+1)
primes=[i for i in range(2,N+1) if s[i]]
o=bytearray(b'\x01')*((N+1)//2);o[0]=0
for p in range(3,isqrt(N)+1,2):
    if o[p//2]:o[p*p//2::p]=b'\0'*((len(o)-1-p*p//2)//p+1)
assert primes==[2]+[2*i+1 for i in range(1,len(o)) if o[i]]
events={}; powers=0
for p in primes:
    l,u=log(p);v=p
    while v<=N:
        assert v not in events;events[v]=(l,u);powers+=1;v*=p
# G0 = integral_1^x psi(t)dt - x^2/2 + x log(2*pi).
# Maintain directed psi and psi integral, units 1/S. Bound |G0| on each event cell.
points=sorted(set(events)|{1,N}|{2**k for k in range(21)})
psi_l=psi_u=integ_l=integ_u=0
bands={k:[0,0,0] for k in range(10,20)}
for a,b in zip(points,points[1:]):
    dl,du=events.get(a,(0,0));psi_l+=dl;psi_u+=du
    h=b-a
    f0=2*integ_l-a*a*S+2*a*L; f1=2*integ_u-a*a*S+2*a*U
    # derivative psi(a)-x+log(2*pi) over cell; denominator S.
    slope=max(abs(psi_l-b*S+L),abs(psi_u-a*S+U))
    radius=2*h*slope
    upper=max(abs(f0),abs(f1))+radius
    lower=max(0,f0,-f1)-radius;lower=max(0,lower)
    k=a.bit_length()-1
    if k in bands:
        den=3*a**3*b**3*(2*S)**2
        num=T*(b**3-a**3)
        bands[k][0]+=lower**2*num//den
        bands[k][1]+=ceil(upper**2*num,den)
        bands[k][2]+=1
    integ_l+=h*psi_l;integ_u+=h*psi_u
# RH implies |G0|/x^(3/2)<.0462+4/x^(3/2) < .047 for x>=1024.
# .047^2 log2 < .0016. This finite test does not establish all scales.
assert Q(462,10000)+Q(4,1024*32)<Q(47,1000)
assert Q(47,1000)**2*Q(u2,S)<Q(16,10000)
assert all(v[1]<T*16//10000 for v in bands.values())
# Refute the proposed nonincreasing-energy induction using disjoint certified intervals.
increases=[]; decreases=[]
for k in range(10,19):
    a,b=bands[k],bands[k+1]
    if b[0]>a[1]: increases.append({'from_n':k,'to_n':k+1,'ratio_lower':str(Q(b[0],a[1])),'ratio_lower_decimal':float(Q(b[0],a[1]))})
    if b[1]<a[0]: decreases.append({'from_n':k,'to_n':k+1})
assert [r['from_n'] for r in increases]==[12,14,16,17]
# Synthetic normalized profile e^(d v)-2+e^(-d v), identically zero before cutoff.
# At x/X=16^j, d=1/4, profile is exact rational 2^j-2+2^-j.
synthetic=[{'j':j,'x_over_X':str(16**j),'normalized_profile':str(Q(2**j)-2+Q(1,2**j))} for j in range(0,13)]
# Laplace transform of synthetic tail: 1/(z-d)-2/z+1/(z+d).
# With z=d+epsilon, epsilon times transform tends to 1 (nonremovable pole).
d=Q(1,4);res=[]
for k in range(1,13):
    e=Q(1,10**k);z=d+e;r=e*(1/(z-d)-2/z+1/(z+d))
    assert 0<r<1 and 1-r<8*e
    res.append({'epsilon':str(e),'scaled_transform':str(r),'approx':float(r)})
print(json.dumps({'scope':'Finite directed arithmetic; synthetic signal is not a zeta or prime counterexample','sieve_endpoint':N,'prime_count':len(primes),'prime_power_count':powers,'log_scale':S,'energy_scale':T,'constant_interval':[str(Q(cl,S)),str(Q(cu,S))],'bands':[{'n':k,'lower':str(Q(v[0],T)),'upper':str(Q(v[1],T)),'upper_decimal':float(Q(v[1],T)),'cells':v[2]} for k,v in bands.items()],'certified_increases':increases,'certified_decreases':decreases,'synthetic':synthetic,'pole_tests':res},indent=2))
