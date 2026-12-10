"""JS-SBR-001: exact synthetic reconstruction, not actual Xi zero verification."""
from fractions import Fraction as Q
from collections import Counter
import json
counts=Counter()
def solve(A,b):
    n=len(b); M=[list(map(Q,row))+[Q(v)] for row,v in zip(A,b)]
    for i in range(n):
        p=next((j for j in range(i,n) if M[j][i]),None)
        if p is None: return None
        M[i],M[p]=M[p],M[i]; d=M[i][i]; M[i]=[v/d for v in M[i]]
        for j in range(n):
            if i!=j:
                d=M[j][i]; M[j]=[a-d*c for a,c in zip(M[j],M[i])]
    return [row[-1] for row in M]
def poly_eval(p,t):
    s=Q(0)
    for c in reversed(p): s=s*t+c
    return s
for y in map(Q,['1/100','1/3','1','4','25']):
    for d in range(1,7):
        for variant in range(4):
            xs=[y*(2+i+Q(variant,5)) for i in range(d)]
            mult=[1+(i+variant)%4 for i in range(d)]
            t=[1/(x*x+y*y) for x in xs]
            mu=[sum(m*z**(k+1) for z,m in zip(t,mult)) for k in range(2*d+4)]
            for a in (Q(-1,8),Q(0),Q(1,16),Q(1,4)):
                w=y*(1+a); v=w*w-y*y
                jump=sum(2*m*w/(x*x+w*w) for x,m in zip(xs,mult))
                rational=sum(m*z/(1+v*z) for z,m in zip(t,mult))
                assert jump/(2*w)==rational; counts['boundary_rational_identity']+=1
            # rank from exact leading Hankel minors, via invertible solves
            for k in range(1,d+2):
                H=[[mu[i+j] for j in range(k)] for i in range(k)]
                assert (solve(H,[0]*k) is not None)==(k<=d); counts['hankel_rank']+=1
            H=[[mu[i+j] for j in range(d)] for i in range(d)]
            p=solve(H,[-mu[i+d] for i in range(d)])+[Q(1)]
            for z in t:
                assert poly_eval(p,z)==0; counts['annihilating_roots']+=1
            for k in range(4):
                assert sum(p[j]*mu[k+j] for j in range(d+1))==0;counts['moment_recurrence']+=1
            # Verify recovered weights at exact isolated fixture roots (not numerical root isolation).
            a=solve([[z**k for z in t] for k in range(d)],mu[:d])
            for z,w,m,x in zip(t,a,mult,xs):
                assert w/z==m;counts['multiplicity']+=1
                assert 1/z-y*y==x*x;counts['real_coordinate']+=1
print(json.dumps({'classification':'SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION','fixtures':120,'counts':dict(counts),'passed':sum(counts.values())},indent=2))
