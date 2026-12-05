"""Truncated exact expansion plus positive univariate tail majorant."""
from math import comb, factorial
from fractions import Fraction as Q
from functools import lru_cache
from degree_framework import hermite
from tail import caps, checks8
from sharpen import run as parent

def tmul(a,b,K):
    out={}
    for k,v in a.items():
        for l,w in b.items():
            if k[0]+l[0]>K:continue
            m=tuple(i+j for i,j in zip(k,l));out[m]=out.get(m,0)+v*w
    return {k:v for k,v in out.items() if v}

@lru_cache(None)
def low(d,K):
    zero=(0,)*(d-1);out={}
    for k in range(d+1):
        term={zero:1}
        for i in range(k-1):
            p={zero:1,(2,)+(0,)*(d-2):-1}
            for r in range(1,i+1):
                key=[max(4,r+2)]+[0]*(d-2);key[r]=1;p[tuple(key)]=comb(i,r)
            for _ in range(k-i-1):term=tmul(term,p,K)
        for key,v in term.items():
            for l in range(min(k,K-key[0])+1):
                j=key[0]+l;a=key[1:];m=(j,a,l)
                out[m]=out.get(m,0)+comb(d,k)*comb(k,l)*(-1)**(k-l)*v
    out={k:v for k,v in out.items() if v}
    if any(j<d for j,a,l in out):raise ValueError('cancellation failed')
    return out

def conv(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:c[i+j]+=x*y
    return c

def bound(d,x,s0,B,K=14):
    x,s0=Q(x),Q(s0);B=tuple(map(Q,B));groups={}
    if not 2<=d<=14 or K<d or len(B)!=d-2 or not 0<s0 or any(c<0 for c in B):raise ValueError("scope")
    for (j,a,l),v in low(d,K).items():
        g=groups.setdefault(a,{});m=j-d;g[m]=g.get(m,Q(0))+v*x**l
    if groups[(0,)*(d-2)].get(0,0)!=hermite(d,x):raise ValueError('leading term mismatch')
    lo=hi=Q(0)
    for a,g in groups.items():
        m=max(g);v=[g.get(k,0)*s0**k for k in range(m+1)]
        b=[sum(v[k]*Q(comb(i,k),comb(m,k)) for k in range(i+1)) for i in range(m+1)]
        L,H=min(b),max(b);M=Q(1)
        for p,c in zip(a,B):M*=c**p
        if any(p%2 for p in a):z=max(abs(L),abs(H))*M;lo-=z;hi+=z
        elif any(a):lo+=min(0,L)*M;hi+=max(0,H)*M
        else:lo+=L;hi+=H
    # Majorize every omitted coefficient before cancellation by multiplying
    # absolute-coefficient polys in s after substituting |X| and |A| bounds.
    # Store coefficients weighted by s0^j, to sum the omitted terms directly.
    T=Q(0)
    for k in range(d+1):
        term=[Q(1)]
        for _ in range(k):term=conv(term,[1,abs(x)*s0])
        for i in range(k-1):
            p=[Q(0)]*(max(4,i+2)+1);p[0]=1;p[2]=s0*s0
            for r in range(1,i+1):p[max(4,r+2)]+=comb(i,r)*B[r-1]*s0**max(4,r+2)
            for _ in range(k-i-1):term=conv(term,p)
        T+=comb(d,k)*sum(term[K+1:])/s0**d
    return lo-T,hi+T,T

P8=[-5,Q(-7,2),Q(-9,4),-1,0,1,Q(9,4),Q(7,2),5]
def run(N=450000,a=Q(11),c=Q(77,100),eta=Q(781,1000),s=Q(1,670),points=P8,K=14):
    a,c,eta,s=map(Q,(a,c,eta,s))
    if a.denominator not in (1,2) or not 0<s or len(points)!=9 or any(x>=y for x,y in zip(points,points[1:])):raise ValueError("scope")
    B=caps(8,N,a,c)
    ch={'parent_sextic':parent()['pass'],'exp_bound':sum(Q(1,factorial(k)) for k in range(9))+Q(1,factorial(9))/(1-Q(1,10))<Q(2719,1000),'sqrt_exp':Q(33,20)**2>Q(2719,1000),'saddle':a*Q(4,3)*Q(2719,1000)**int(a)*(Q(33,20) if a.denominator==2 else 1)<2*N+1,'fsecond':2*Q(1201,1000)/a-Q(2*N,2*N+1)<-eta,'gap_lower':eta*(1-eta/(2*(N+2)))>=c,'gap_upper':Q(1,N)+Q(1,N*N)<=s*s,'negative_points':max(points)*s<1,**checks8()}
    rows=[]
    for i,x in enumerate(points):
        lo,hi,T=bound(8,x,s,B,K);rows.append({'x':str(x),'lower':str(lo),'upper':str(hi),'omitted_upper':str(T),'lower_approx':float(lo),'upper_approx':float(hi),'pass':lo>0 if i%2==0 else hi<0})
    return {'threshold':N,'checks':ch,'caps':[str(x) for x in B],'signs':rows,'pass':all(ch.values()) and all(r['pass'] for r in rows)}
if __name__=='__main__':
    import json
    r=run();print(json.dumps(r,indent=2))
