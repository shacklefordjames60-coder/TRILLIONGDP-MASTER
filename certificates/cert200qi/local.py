"""Deterministic primality on a proven finite domain; second implementation checks results."""
from sympy import isprime
import json, hashlib
BASES=(2,3,5,7,11,13,17,19,23,29,31,37)
LIMIT=318665857834031151167461

def prime(n):
    assert 0<=n<LIMIT
    if n<2:return False
    for p in BASES:
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in BASES:
        v=pow(a,d,n)
        if v in (1,n-1):continue
        for _ in range(s-1):
            v=v*v%n
            if v==n-1:break
        else:return False
    return True
W=100000
rows=[]
for a in (3*10**19,5*10**19-W,10**20-W,15*10**19-W,2*10**20-W):
    p=[n for n in range(a+1,a+W+1) if prime(n)]
    q=[n for n in range(a+1,a+W+1) if isprime(n)]
    assert p==q
    rows.append({'interval_open_closed':[a,a+W],'count':len(p),'first':p[0],'last':p[-1],'prime_list_sha256':hashlib.sha256(('\n'.join(map(str,p))+'\n').encode()).hexdigest()})
print(json.dumps({'deterministic_MR_limit_exclusive':LIMIT,'bases':BASES,'crosscheck':'SymPy isprime (probable-prime algorithm above 2^64; not independent proof)','windows':rows},indent=2))
