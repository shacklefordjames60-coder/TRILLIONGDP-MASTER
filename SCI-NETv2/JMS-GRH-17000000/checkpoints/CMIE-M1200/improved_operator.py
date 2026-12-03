"""Finite Hausdorff moment compression. All acceptance checks are integer arithmetic.
Approximate Cholesky generates proposals only; actual moments are interval inputs.
"""
from fractions import Fraction as Q
from mpmath import mp
import json,sys
BITS=4096; SCALE=1<<BITS; PBITS=1024

def enclosures(data):
    if data['scale']!=32: raise ValueError('scope')
    return [(Q(a)/2**(k+1),Q(b)/2**(k+1)) for k,(a,b) in enumerate(data['scaled_power_sums'])]
def bounds(h,m,kind):
    if m<1 or len(h)<2*m or kind not in ('H0','H1','H0-H1','5H0/8-H1','611383H0/1000000-H1'): raise ValueError('scope')
    out=[]
    for j in range(2*m-1):
        a,b=h[j];c,d=h[j+1]
        lo,hi=(a,b) if kind=='H0' else (c,d) if kind=='H1' else (a-d,b-c) if kind=='H0-H1' else (Q(5,8)*a-d,Q(5,8)*b-c) if kind=='5H0/8-H1' else (Q(611383,1000000)*a-d,Q(611383,1000000)*b-c)
        if lo>hi:raise ValueError('reversed')
        out.append(((lo*SCALE).__floor__(),(hi*SCALE).__ceil__()))
    return out

def verify(h,kind,P):
    m=len(P); v=bounds(h,m,kind)
    if any(len(row)!=m or any(type(x)!=int for x in row) for row in P) or any(P[j][j]<=0 or any(P[j][k] for k in range(j+1,m)) for j in range(m)): raise ValueError('proposal')
    diagonal=[0]*m; off=[0]*m
    for j in range(m):
        for k in range(j+1):
            coeff=[0]*(j+k+1)
            for u in range(j+1):
                for w in range(k+1):coeff[u+w]+=P[j][u]*P[k][w]
            lo=sum(c*v[l][0 if c>=0 else 1] for l,c in enumerate(coeff)); hi=sum(c*v[l][1 if c>=0 else 0] for l,c in enumerate(coeff))
            if j==k:diagonal[j]=lo
            else:
                a=max(abs(lo),abs(hi));off[j]+=a;off[k]+=a
    den=SCALE*(1<<(2*PBITS)); margins=[d-o for d,o in zip(diagonal,off)]
    return {'rank':m,'kind':kind,'proposal':P,'margin_numerators':[str(x) for x in margins],'common_denominator':str(den),'minimum_margin':float(Q(min(margins),den)),'conditional_pass':min(margins)>0}

def propose(h,m,kind):
    mp.dps=600; v=bounds(h,m,kind); mid=[mp.mpf(a+b)/(2*SCALE) for a,b in v]
    A=mp.matrix([[mid[j+k] for k in range(m)] for j in range(m)]); P=mp.cholesky(A)**-1
    return [[int(mp.nint(P[j,k]*(1<<PBITS))) if k<=j else 0 for k in range(m)] for j in range(m)]

def run(data,ranks):
    h=enclosures(data);out=[]
    for m in ranks:
        for kind in ('H0','H1','H0-H1','5H0/8-H1','611383H0/1000000-H1'):
            try:out.append(verify(h,kind,propose(h,m,kind)))
            except (ValueError,ZeroDivisionError) as e:out.append({'rank':m,'kind':kind,'conditional_pass':False,'reason':str(e)})
    return {'results':out,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open(sys.argv[1])),list(map(int,sys.argv[2:]))),indent=2))
