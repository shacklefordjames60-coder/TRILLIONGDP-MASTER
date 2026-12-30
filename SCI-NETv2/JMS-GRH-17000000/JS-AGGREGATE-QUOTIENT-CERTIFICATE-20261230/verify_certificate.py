"""Exact finite DVR model witness verifier; does not certify RH or provenance."""
from itertools import product
from math import isqrt
import json, sys

def prime(p):
    return type(p) is int and p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def rank_mod(columns,n,p):
    pivots={}
    for col in columns:
        a=[x%p for x in col]
        for k,b in sorted(pivots.items()):
            if a[k]:
                z=a[k]
                a=[(x-z*y)%p for x,y in zip(a,b)]
        k=next((i for i,x in enumerate(a) if x),None)
        if k is not None:
            inv=pow(a[k],-1,p)
            pivots[k]=[(x*inv)%p for x in a]
    return len(pivots)

def matvec(B,v,m):
    return tuple(sum(a*x for a,x in zip(row,v))%m for row in B)

def verify(p,c,B,S,T,allowed_defect):
    """S,T are lists of columns. B square. Check B*S=p^c*T mod p^(c+1)."""
    n=len(B)
    if not prime(p) or type(c) is not int or c<0 or type(allowed_defect) is not int or not 0<=allowed_defect<=n:
        return False
    if any(len(row)!=n for row in B) or len(S)!=len(T) or len(T)>n:
        return False
    if any(len(col)!=n for col in S+T) or any(type(x) is not int for row in B+S+T for x in row):
        return False
    m=p**(c+1)
    if rank_mod(T,n,p)<n-allowed_defect: return False
    return all(matvec(B,s,m)==tuple(p**c*t%m for t in v) for s,v in zip(S,T))

def self_test():
    matrices=0; assertions=0; valid=0; tamper_rejected=0
    for p,c in [(2,0),(2,1),(2,2),(3,0),(3,1)]:
        m=p**(c+1); pc=p**c; n=2
        vectors=list(product(range(m),repeat=n))
        residue=list(product(range(p),repeat=n))
        for a,b,d,e in product(range(m),repeat=4):
            B=[[a,b],[d,e]]
            # Independent exhaustive enumeration of image and induced kernel.
            img={}
            for x in vectors: img.setdefault(matvec(B,x,m),x)
            kernel=[v for v in residue if tuple(pc*t for t in v) in img]
            k=rank_mod(kernel,n,p)
            assert len(kernel)==p**k; assertions+=1
            T=[]
            for v in kernel:
                if rank_mod(T+[v],n,p)>len(T):T.append(v)
            S=[img[tuple(pc*t for t in v)] for v in T]
            assert verify(p,c,B,S,T,n-k); valid+=1; assertions+=1
            if k:
                # A corrupt T differing in one residue coordinate cannot satisfy the same equation.
                bad=[list(v) for v in T];bad[0][0]+=1
                assert not verify(p,c,B,S,bad,n-k);tm=1
                tamper_rejected+=tm; assertions+=1
            if k<n:
                assert not verify(p,c,B,S,T,n-k-1);assertions+=1
            matrices+=1
    return dict(status='ABSTRACT_FINITE_DVR_MODEL_ONLY',matrices=matrices,exact_assertions=assertions,
                valid_certificates=valid,tampered_certificates_rejected=tamper_rejected,
                genuine_hecke_certificates=0)
if __name__=='__main__':
    if len(sys.argv)==1: print(json.dumps(self_test(),indent=2))
    else:
        d=json.load(open(sys.argv[1]))
        ok=verify(d['p'],d['c'],d['B'],d['S'],d['T'],d['allowed_defect'])
        print(json.dumps({'algebraic_identity_passed':ok,'provenance_verified':False,'rh_proved':False}))
        sys.exit(0 if ok else 1)
