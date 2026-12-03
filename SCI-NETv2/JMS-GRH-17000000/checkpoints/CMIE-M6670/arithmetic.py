"""M6670: independent eta-product moment enclosure and coefficient replay.
Uses mpmath interval backend; no claim of independent backend qualification.
"""
from math import factorial
from fractions import Fraction
from mpmath import iv
import json

def pentagonal(n):
    out={0:1}
    for k in range(1,n+1):
        a=k*(3*k-1)//2; b=k*(3*k+1)//2
        if a>n: break
        out[a]=(-1)**k
        if b<=n: out[b]=(-1)**k
    return out

def eta_coefficients(n):
    out=[0]*(n+1)
    for a,sa in pentagonal(n).items():
        for b,sb in pentagonal(n//23).items():
            j=1+a+23*b
            if j<=n: out[j]+=sa*sb
    return out

def direct_coefficients(n):
    a=[0]*(n+1)
    if n: a[1]=1
    for d in (1,23):
        for j in range(d,n+1,d):
            for k in range(n,j-1,-1): a[k]-=a[k-j]
    return a

def eta_real(q,n):
    p=q
    for j in range(1,n+1): p*=(1-q**j)*(1-q**(23*j))
    tail=q**(n+1)/(1-q)+q**(23*(n+1))/(1-q**23)
    # Product of (1-v) lies between 1-sum(v) and 1.
    return p*iv.mpf([1-tail.b,1])

def enclose(count=8, panels=4096, cutoff=5, terms=24):
    iv.dps=40
    c=2*iv.pi/iv.sqrt(23); d=iv.mpf(cutoff)/panels
    totals=[iv.mpf(0) for _ in range(count+1)]
    for j in range(panels):
        u=iv.mpf([j,j+1])*d
        q=iv.exp(-c*iv.exp(u)); w=2*iv.exp(u/2)*eta_real(q,terms)*d
        for k in range(count+1): totals[k]+=w*u**(2*k)
    y=iv.exp(cutoff)
    for k in range(count+1):
        m=2*k
        tail=2*iv.exp(-c*y)*sum(iv.mpf(factorial(m)//factorial(m-j))*y**(m-j)/c**(j+1) for j in range(m+1))
        totals[k]+=iv.mpf([0,tail.b])
    e=[(-16)**k*totals[k]/(factorial(2*k)*totals[0]) for k in range(count+1)]
    e[0]=iv.mpf(1)
    h=[]
    for k in range(count): h.append(-(k+1)*e[k+1]-sum(e[j]*h[k-j] for j in range(1,k+1)))
    return totals,e,h

def gamma_tail(m,b,y):
    return iv.exp(-b*y)*sum(iv.mpf(factorial(m)//factorial(m-j))*y**(m-j)/b**(j+1) for j in range(m+1))

def trapezoid(count=8, step_denominator=64, cutoff=5, terms=128):
    """Even full-line trapezoid, strip boundary L1 and monotone tail bounds."""
    iv.dps=90
    c=2*iv.pi/iv.sqrt(23); delta=iv.mpf(1)/2; b=c*iv.cos(delta)
    h=iv.mpf(1)/step_denominator; q0=iv.exp(-b)
    C=iv.exp(q0/(1-q0)+q0**23/(1-q0**23))
    y=iv.exp(cutoff); assert c*y > 2*count+1
    totals=[iv.mpf(0) for _ in range(count+1)]
    for j in range(cutoff*step_denominator+1):
        u=j*h; q=iv.exp(-c*iv.exp(u)); w=2*iv.exp(u/2)*eta_real(q,terms)*h
        if j==0: w/=2
        for k in range(count+1): totals[k]+=w*u**(2*k)
    for k in range(count+1):
        boundary=2*C*gamma_tail(2*k,b,iv.mpf(1))
        disc=2*boundary/(iv.exp(2*iv.pi*delta/h)-1)
        tail=2*gamma_tail(2*k,c,y)
        totals[k]+=iv.mpf([-disc.b,(disc+tail).b])
    e=[(-16)**k*totals[k]/(factorial(2*k)*totals[0]) for k in range(count+1)]
    e[0]=iv.mpf(1); h=[]
    for k in range(count): h.append(-(k+1)*e[k+1]-sum(e[j]*h[k-j] for j in range(1,k+1)))
    return totals,e,h

def exact_endpoint(x):
    sign,man,exp,_=x
    return str(Fraction((-1 if sign else 1)*man)*Fraction(2)**exp)

def record(x):
    return {'lower':exact_endpoint(x._mpi_[0]),'upper':exact_endpoint(x._mpi_[1]),'approx':str(x)}

if __name__=='__main__':
    a=eta_coefficients(4096); b=direct_coefficients(4096)
    t,e,h=trapezoid()
    print(json.dumps({'coefficient_comparisons':4096,'coefficient_mismatches':sum(x!=y for x,y in zip(a,b)), 'trapezoid_step_denominator':64,'cutoff':5,'product_terms':128,'moments':[record(x) for x in t],'normalized_coefficients':[record(x) for x in e],'inverse_zero_moments':[record(x) for x in h], 'certified_artifacts':0},indent=2))
