"""Exact dyadic interval polynomial certificates from M10000 moments."""
import json, math, sys
from fractions import Fraction as Q
B=256
S=1<<B
T=1<<32

def dyadic(x):
    m,e=x
    if type(m) is not int or type(e) is not int: raise ValueError('bad endpoint')
    return Q(m<<e) if e>=0 else Q(m,1<<-e)

def floor(x): return x.numerator//x.denominator

def outward(x,y):return (floor(x*S),-floor(-y*S))

def mul(a,b):
    v=[x*y for x in a for y in b]
    return min(v)//S,-((-max(v))//S)

def scale(a,k):return (a[0]*k,a[1]*k) if k>=0 else (a[1]*k,a[0]*k)

def ratios(data):
    J=[tuple(map(dyadic,row)) for row in data['moments']]
    if len(J)!=data['max_moment']+1 or any(not 0<a<=b for a,b in J):raise ValueError('bad moment scope or interval')
    return [outward(Q(2*n+1,2*n+3)*a*c/Bb**2,Q(2*n+1,2*n+3)*A*C/b**2) for n,((a,A),(b,Bb),(c,C)) in enumerate(zip(J,J[1:],J[2:]))]

def normalized(p,n,d):
    c=[(S,S),(d*S,d*S)]; v=(S,S); r=(S,S)
    for k in range(2,d+1):
        r=mul(r,p[n+k-2]); v=mul(v,r); c.append(scale(v,math.comb(d,k)))
    return c

def shifted(c):
    d=len(c)-1; out=[]
    for j in range(d+1):
        v=[scale(c[k],(-1)**(k-j)*math.comb(k,j)) for k in range(j,d+1)]
        out.append((sum(a for a,b in v),sum(b for a,b in v)))
    return out

def sign(c,x):
    a=b=0
    for l,h in reversed(c):
        aa,bb=(a*x,b*x) if x>=0 else (b*x,a*x)
        a,b=aa//T+l,-((-bb)//T)+h
    return 1 if a>0 else -1 if b<0 else 0

def verify(c,points):
    d=len(c)-1
    return (d>=1 and len(points)==d+1 and all(type(x) is int for x in points)
            and all(x<y for x,y in zip(points,points[1:])) and points[-1]<=T
            and c[-1][0]>0 and all(sign(c,x)==(-1)**(d-i) for i,x in enumerate(points)))

def propose(c,s):
    import numpy as np
    d=len(c)-1
    mid=[float(a+b)/2/S*s**j for j,(a,b) in enumerate(c)]
    norm=max(map(abs,mid))
    roots=sorted(np.roots([x/norm for x in reversed(mid)]),key=lambda z:z.real)
    if len(roots)!=d or any(abs(z.imag)>1e-7 or z.real*s>=1 for z in roots):return None
    pts=[roots[0].real*s-s]+[(a.real+b.real)*s/2 for a,b in zip(roots,roots[1:])]+[min(1,roots[-1].real*s+s)]
    w=[round(x*T) for x in pts]
    return w if verify(c,w) else None

def run(A,D=12):
    p=ratios(A); rows={}
    for d in range(5,D+1):
        w=[]
        for n in range(A['max_moment']-d+1):
            c=shifted(normalized(p,n,d)); s=math.sqrt(max(1e-30,1-float(Q(sum(p[n]),2*S))))
            w.append(propose(c,s))
        rows[str(d)]=w
        print('degree',d,'pass',sum(x is not None for x in w),'/',len(w),file=sys.stderr,flush=True)
    return rows

def replay(A,rows):
    p=ratios(A); out={}
    for ds,w in rows.items():
        d=int(ds)
        if d<5 or len(w)!=A['max_moment']-d+1: raise ValueError('bad witness scope')
        failures=[]; missing=[]
        for n,pts in enumerate(w):
            if pts is None:missing.append(n);continue
            if not verify(shifted(normalized(p,n,d)),pts):failures.append(n)
        out[ds]={'cases':len(w),'pass':len(w)-len(failures)-len(missing),'failures':failures,'missing':missing}
    return out

if __name__=='__main__':
    A=json.load(open(sys.argv[1])); rows=run(A,int(sys.argv[2]) if len(sys.argv)>2 else 12)
    print(json.dumps(rows,separators=(',',':')))
