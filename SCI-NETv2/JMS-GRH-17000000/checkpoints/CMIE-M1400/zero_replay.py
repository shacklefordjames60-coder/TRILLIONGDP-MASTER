"""Independent of binary64 wrapper, coefficient method for critical-line signs only."""
from mpmath import iv, mp
from fractions import Fraction as Q
from refine import enc, exact
import json

def coeff(N):
    a=[0]*(N+1); a[1]=1
    for step in (1,23):
        for j in range(step,N,step):
            for k in range(N,j,-1): a[k]-=a[k-j]
    return a

def qiv(x):
    x=Q(x); return iv.mpf(x.numerator)/x.denominator

def sign(x):
    lo,hi=map(exact,x._mpi_); return 1 if lo>0 else -1 if hi<0 else 0

def run(parent):
    iv.dps=80; mp.dps=80; c=2*iv.pi/iv.sqrt(23); h=iv.mpf(1)/64; a=iv.mpf(1)/2; L=6; n=384; N=192; A=coeff(N); nodes=[]
    for j in range(n+1):
        u=h*j; q=iv.exp(-c*iv.exp(u)); v=iv.mpf(0)
        for k in reversed(A): v=v*q+k
        tail=q**(N+1)*(N+1-N*q)/(1-q)**2; err=tail.b
        w=2*iv.exp(u/2)*(v+iv.mpf([-err,err]))*h
        if j==0: w/=2
        nodes.append((u,w))
    b=c*iv.cos(a); B=2*iv.exp(18*a)*iv.exp(-b)/(b*(1-iv.exp(-b))**2)
    disc=2*B/(iv.exp(2*iv.pi*a/h)-1)
    tail=2*iv.exp(L-c*iv.exp(L))/(c*iv.exp(L)-1)
    E=(disc+tail).b
    rows=[]
    for row in parent['refined_brackets']:
        bounds=[Q(row['a']),Q(row['b'])]; checks=[]
        for t in bounds:
            if not 0<t<18: raise ValueError('scope')
            v=sum((w*iv.cos(qiv(t)*u) for u,w in nodes),iv.mpf(0))+iv.mpf([-E,E]); checks.append({'t':str(t),'enclosure':enc(v),'sign':sign(v)})
        match=[c['sign'] for c in checks]==row['endpoint_signs'] and checks[0]['sign']*checks[1]['sign']==-1
        rows.append({'endpoints':checks,'matches_parent':match})
    return {'precision':80,'step_denominator':64,'cutoff':6,'coefficients':192,'analytic_error':enc(E),'brackets':rows,'matches':sum(r['matches_parent'] for r in rows),'full_contour_replayed':False,'certified_artifacts':0}
if __name__=='__main__': print(json.dumps(run(json.load(open('parent-reconciliation.json'))),indent=2))
