"""Compact dyadic ratio computation and exact quartic sign replay."""
import json, math, sys
from fractions import Fraction as Q
from extend import S,T,outward,normalized,shifted,verify
N=32768

def cmp(a,b):
    m,e=a; k,f=b
    if min(m,k)<=0: raise ValueError('nonpositive endpoint')
    return ((m<<max(e-f,0)) > (k<<max(f-e,0))) - ((m<<max(e-f,0)) < (k<<max(f-e,0)))
def validate(data):
    J=data['moments']
    if len(J)!=data['max_moment']+1 or any(cmp(a,b)>0 for a,b in J): raise ValueError('invalid scope or interval')
    return J

def ratio(a,b,c,n):
    m,e=a; k,f=b; l,g=c
    q=Q((2*n+1)*m*l,(2*n+3)*k*k); j=e+g-2*f
    return q*(1<<j) if j>=0 else q/(1<<-j)

def ratios(data):
    J=validate(data)
    return [outward(ratio(a,B,c,n),ratio(A,b,C,n)) for n,((a,A),(b,B),(c,C)) in enumerate(zip(J,J[1:],J[2:]))]

def overlap(A,B):
    a,b=validate(A),validate(B)
    return sum(cmp(x,Y)<=0 and cmp(y,X)<=0 for (x,X),(y,Y) in zip(a,b))

def generate(data):
    p=ratios(data); rows=[]
    for n in range(len(p)-2):
        a,b=p[n]
        if not 0<a<=b<S: raise ValueError('ratio outside (0,1)')
        s=math.sqrt(1-float(Q(a+b,2*S)))
        w=[round(x*s*T) for x in (-3,-1.75,0,1.75,3)]
        # For small n the outer witness may be positive in z; use z=0.
        w[-1]=min(T,w[-1])
        if not verify(shifted(normalized(p,n,4)),w):
            from extend import propose
            w=propose(shifted(normalized(p,n,4)),s)
        rows.append(w)
    return rows

def replay(data,rows):
    p=ratios(data)
    if len(rows)!=len(p)-2: raise ValueError('witness scope')
    failures=[n for n,w in enumerate(rows) if w is None or not verify(shifted(normalized(p,n,4)),w)]
    return {'cases':len(rows),'pass':len(rows)-len(failures),'failures':failures}

if __name__=='__main__':
    A,B=[json.load(open(f'grid{g}.json')) for g in (256,320)]
    w=generate(A); json.dump(w,open('witnesses.json','w'),separators=(',',':'))
    print(json.dumps({'overlaps':overlap(A,B),'256':replay(A,w),'320':replay(B,w)},indent=2))
