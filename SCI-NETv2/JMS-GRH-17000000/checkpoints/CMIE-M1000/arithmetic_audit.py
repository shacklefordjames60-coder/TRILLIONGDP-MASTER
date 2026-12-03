"""Finite exact arithmetic comparison using pentagonal, theta and local factors.
Classical identities and the discriminant-23 correspondence are inherited premises.
"""
from math import isqrt
from pathlib import Path
import json

def pentagonal(N):
    p={0:1}
    k=1
    while k*(3*k-1)//2<=N:
        for j in (k*(3*k-1)//2,k*(3*k+1)//2):
            if j<=N:p[j]=(-1)**k
        k+=1
    a=[0]*(N+1)
    for i,u in p.items():
        for j,v in p.items():
            if 1+i+23*j<=N:a[1+i+23*j]+=u*v
    return a

def theta(N):
    a=[0]*(N+1);b=isqrt(2*N)+1
    for x in range(-b,b+1):
        for y in range(-b,b+1):
            u=x*x+x*y+6*y*y;v=2*x*x+x*y+3*y*y
            if u<=N:a[u]+=1
            if v<=N:a[v]-=1
    assert all(v%2==0 for v in a)
    return [v//2 for v in a]

def primes(N):
    flags=bytearray(b'\1')*(N+1);flags[:2]=b'\0\0'
    for p in range(2,isqrt(N)+1):
        if flags[p]:flags[p*p::p]=b'\0'*((N-p*p)//p+1)
    return [p for p in range(2,N+1) if flags[p]]

def local(p):
    tr=sum((x*x*x-x-1)%p==0 for x in range(p))-1
    d=0 if p==23 else 1 if p==2 or pow(-23%p,(p-1)//2,p)==1 else -1
    return tr,d

def artin(N):
    a=[0]*(N+1);a[1]=1;checks=0
    for p in primes(N):
        t,d=local(p);A=[1,t];B=[2,t];k=1;pp=p
        while pp<=N:
            if k>=len(A):A.append(t*A[-1]-d*A[-2]);B.append(t*B[-1]-d*B[-2])
            assert k*A[k]==sum(B[j]*A[k-j] for j in range(1,k+1));checks+=1
            for m in range(1,N//pp+1):
                if m%p:a[m*pp]=a[m]*A[k]
            pp*=p;k+=1
    return a,checks

def derivative(a,K):
    # q f'/f = 1 - sum sigma_1(n) q^n - 23 sum sigma_1(n) q^(23n).
    sig=[0]*(K+1)
    for d in range(1,K+1):
        for k in range(d,K+1,d):sig[k]+=d
    c=[sig[k]+(23*sig[k//23] if k%23==0 else 0) for k in range(K+1)]
    for n in range(2,K+1):assert (n-1)*a[n]==-sum(c[k]*a[n-k] for k in range(1,n))
    return K-1

def run(N=16384,K=2048):
    assert 2<=K<=N
    a=pentagonal(N);b=theta(N);c,checks=artin(N);assert a==b==c
    return {'N':N,'matched_indices':N,'pairwise_comparisons':2*N,'prime_power_trace_checks':checks,'log_derivative_checks':derivative(a,K),'prime_count':len(primes(N)),'max_abs_coefficient':max(map(abs,a)),'classification':'FINITE_EXACT_PRODUCER_CHECK_NOT_CERTIFICATION'}
if __name__=='__main__':
    d=run();Path(__file__).with_name('arithmetic-results.json').write_text(json.dumps(d,indent=2));print(d)
