"""CMIE M0.229: exact integer development fixtures, not certification."""
import json
from math import isqrt
from pathlib import Path


def eta(n):
    a=[0]*(n+1)
    if n: a[1]=1
    for step in (1,23):
        for k in range(step,n,step):
            for j in range(n,k,-1): a[j]-=a[j-k]
    return a


def theta(n):
    a=[0]*(n+1); b=isqrt(2*n)+1
    # Both forms dominate (x*x+y*y)/2.
    for x in range(-b,b+1):
        for y in range(-b,b+1):
            u=x*x+x*y+6*y*y; v=2*x*x+x*y+3*y*y
            if u<=n: a[u]+=1
            if v<=n: a[v]-=1
    assert all(t%2==0 for t in a)
    return [t//2 for t in a]


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def local(p):
    roots=sum((x*x*x-x-1)%p==0 for x in range(p))
    det=0 if p==23 else (1 if p==2 or pow(-23%p,(p-1)//2,p)==1 else -1)
    return roots-1,det


def artin(n):
    a=[0]*(n+1)
    if n: a[1]=1
    for p in primes(n):
        trace,det=local(p); power=p; prev=1; cur=trace
        while power<=n:
            for m in range(1,n//power+1):
                if m%p: a[m*power]=a[m]*cur
            power*=p; prev,cur=cur,trace*cur-det*prev
    return a


def audit(n=4096):
    e,t,r=eta(n),theta(n),artin(n)
    mismatches=[i for i in range(1,n+1) if not e[i]==t[i]==r[i]]
    return {'classification':'FINITE_INTEGER_FIXTURES_NOT_CERTIFIED','bound':n,'coefficient_indices':n,'pairwise_comparisons':2*n,'matched_indices':n-len(mismatches),'mismatches':mismatches,'primes':len(primes(n)),'ramified_local_trace_determinant':local(23),'certified_artifacts':0,'approved_gates':0}

if __name__=='__main__':
    result=audit(); print(json.dumps(result,indent=2)); raise SystemExit(bool(result['mismatches']))
