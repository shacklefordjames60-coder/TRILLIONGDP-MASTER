"""Exact rational/dyadic interval replay. Checks arithmetic, not provenance or analytic premises."""
from fractions import Fraction as Q
from math import factorial
import json, sys
BITS=4096
S=1<<BITS

def floor(q): return Q((q*S).__floor__(),S)
def ceil(q): return Q((q*S).__ceil__(),S)
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I): self.lo,self.hi=a.lo,a.hi; return
        self.lo,self.hi=Q(a),Q(a if b is None else b)
        if self.lo>self.hi: raise ValueError('reversed interval')
    @classmethod
    def rounded(cls,a,b): return cls(floor(a),ceil(b))
    def __add__(a,b):
        b=I(b); return I.rounded(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): return a+-I(b)
    def __mul__(a,b):
        b=I(b); vals=[x*y for x in (a.lo,a.hi) for y in (b.lo,b.hi)]; return I.rounded(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I(b)
        if b.lo<=0<=b.hi: raise ValueError('zero denominator')
        return a*I.rounded(1/b.hi,1/b.lo)
    def enc(a): return [str(a.lo),str(a.hi)]
    def overlap(a,b): return max(a.lo,b.lo)<=min(a.hi,b.hi)

def powers(m,r):
    if m[0].lo<=0: raise ValueError('invalid normalization')
    A=[I(1)]+[(-1)**j*m[j]*32**j/(m[0]*factorial(2*j)) for j in range(1,2*r+1)]
    p=[]
    for k in range(2*r): p.append(-(k+1)*A[k+1]-sum((A[j]*p[k-j] for j in range(1,k+1)),I(0)))
    return p

def ldl(p,n,shift):
    if n<1 or shift not in (0,1) or len(p)<2*n-1+shift: raise ValueError('bad matrix scope')
    L=[[I(int(i==j)) for j in range(n)] for i in range(n)]; D=[]
    for i in range(n):
        d=p[2*i+shift]-sum((L[i][k]*L[i][k]*D[k] for k in range(i)),I(0)); D.append(d)
        if d.lo<=0: break
        for j in range(i+1,n): L[j][i]=(p[i+j+shift]-sum((L[j][k]*L[i][k]*D[k] for k in range(i)),I(0)))/d
    return {'rank':n,'shift':shift,'pivots':[d.enc() for d in D],'last_pivot_approx':[float(D[-1].lo),float(D[-1].hi)],'conditional_positive_definite':len(D)==n and all(d.lo>0 for d in D),'negative_pivot_after_positive_prefix':D[-1].hi<0}

def verify(j):
    r=j['rank']
    if type(r)!=int or not 1<=r<=24 or j['scale']!=32 or j['moment_orders']!=list(range(0,4*r+1,2)) or len(j['moments'])!=2*r+1 or len(j['scaled_power_sums'])!=2*r or j['universal']!='OPEN' or j['certified_artifacts']!=0: raise ValueError('scope')
    m=[I(*x) for x in j['moments']]; p=powers(m,r)
    if not all(a.overlap(I(*b)) for a,b in zip(p,j['scaled_power_sums'])): raise ValueError('power sum mismatch')
    results=[ldl(p,n,s) for n in range(1,r+1) for s in (0,1)]
    return {'rank':r,'dyadic_bits':BITS,'power_sum_overlap':len(p),'matrices':results,'passes':sum(x['conditional_positive_definite'] for x in results),'negative_pivots':sum(x['negative_pivot_after_positive_prefix'] for x in results),'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__': print(json.dumps(verify(json.load(open(sys.argv[1]))),indent=2))
