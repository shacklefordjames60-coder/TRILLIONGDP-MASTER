"""Exact higher-order conditional cumulant and tail bounds, M110259."""
from fractions import Fraction as Q
from math import comb,factorial,isqrt
from functools import lru_cache
from degree_framework import mul
from octic import bound
EPS=Q(1,96); b=Q(5,12)

def raw_odd(j):
    m=(j+3)//2
    return Q(7,24)*Q(factorial(2*m),2*4**m*factorial(m))*Q(9,5)/(b**m*Q(16,25))+Q(1,1000)

def raw_caps(d):
    O={j:Q(1+int(raw_odd(j))) for j in range(1,d+2,2)}
    E={0:Q(1),2:Q(1201,1000),4:Q(433,100),6:Q(261,10),8:Q(220),10:Q(2400)}
    for k in range(12,d+3,2): E[k]=Q(1+int(Q(6,5)*(k-1)*E[k-2]+Q(1,100)))
    return O,E

@lru_cache(None)
def cumulant_caps(d):
    O,E=raw_caps(d); R={0:Q(0)}
    for k in range(2,d+1,2):R[k]=(k-1)*R[k-2]+Q(7,8)*O[k+1]+E[k+2]/2+1
    Z=(0,)*(d+2); M=[{Z:Q(1)}]; C=[{}]; out={}
    for k in range(1,d+1):
        p=[0]*(d+2);p[0]=1 if k%2 else 2;p[k+1]=1
        v={tuple(p):O[k] if k%2 else R[k]}
        if not k%2:
            p=[0]*(d+2);p[1]=k//2;v[tuple(p)]=Q(factorial(k),2**(k//2)*factorial(k//2))
        M.append(v); w=dict(v)
        for j in range(1,k):
            for p,x in mul(C[j],M[k-j]).items():w[p]=w.get(p,0)-comb(k-1,j-1)*x
        C.append({p:x for p,x in w.items() if x})
        if k>=3:
            e=1 if k%2 else 2
            if any(p[0]<e for p in C[k]):raise ValueError('cancellation')
            out[k]=sum(abs(x)*EPS**(p[0]-e) for p,x in C[k].items())
    return out

def premise_checks(d,N,a,c,eta,s):
    O,E=raw_caps(d); j=d+2
    return {'scope': 3<=d<=14 and N>=65530 and a==9,
      'parent_saddle':9*Q(4,3)*Q(2719,1000)**9<2*N+1,
      'parent_exp':sum(Q(1,factorial(k)) for k in range(9))+Q(1,factorial(9))/(1-Q(1,10))<Q(2719,1000),
      'epsilon':Q(99,100)*Q(5,4)*Q(27,10)**9>96**2,
      'tail_rate':Q(5,6)-Q(j,144)>Q(1,2),
      'tail_odd':16*Q(12)**(d+1)/Q(27,10)**60<Q(1,1000),
      'tail_even':2*Q(12)**(d+1)/Q(27,10)**60<Q(1,100),
      'residual_tail':512*Q(12)**(d+3)/Q(27,10)**60<1,
      'tail_monotonic':Q(d+3,12)<2*b*12,
      'variance_refinement':1+EPS**2*(Q(7,8)*O[3]+E[4]/2+1)<Q(1002,1000),
      'fsecond':2*Q(1002,1000)/a-Q(2*N,2*N+1)<-eta,
      'gap_lower':eta*(1-eta/(2*(N+2)))>=c,
      'gap_upper':Q(1,N)+Q(1,N*N)<=s*s}

def ratio_caps(d,N,a,c):
    C=cumulant_caps(d);D={}
    for j in range(3,d+1):
        m=j//2;power=m+1
        # retain eps^2=a/q for even orders, eps=sqrt(a/q) for odd orders
        base=2**(m if j%2 else m-1)*C[j]/a**(m if j%2 else m-1)
        pg=Q(factorial(j-2),N**(j-1-power))+Q(factorial(j-1),N**(j-power))
        D[j]=(power,base+pg)
    B=[{0:Q(1)}]
    for r in range(1,d-1):
        out={}
        for j in range(1,r+1):
            power,val=D[j+2]
            for k,v in B[r-j].items():out[k+power]=out.get(k+power,0)+comb(r-1,j-1)*val*v
        B.append(out)
    rootc=Q(isqrt(int(c*10000)),100)
    if not 0<rootc**2<=c:raise ValueError('sqrt c')
    f=1+Q(2,N); caps=[]
    for r in range(1,d-1):
        w=max(4,r+2)
        if any(2*k<w for k in B[r]):raise ValueError('power')
        caps.append(sum(v/(N**((2*k-w)//2)*(isqrt(N) if w%2 else 1)) for k,v in B[r].items())*f**((w+1)//2)/(c**(w//2)*(rootc if w%2 else 1)))
    return caps

def run(d,N,points,K=None):
    a=Q(9);c=Q(77,100);eta=Q(775,1000);s=Q(1,isqrt(N)-1);K=K or d+6
    ch=premise_checks(d,N,a,c,eta,s);B=[Q(-((-x*10**6).numerator//(-x*10**6).denominator),10**6) for x in ratio_caps(d,N,a,c)]
    points=list(map(Q,points)); ch['witness_scope']=len(points)==d+1 and all(x<y for x,y in zip(points,points[1:])) and points[-1]*s<1
    rows=[]
    for i,x in enumerate(points):
        lo,hi,_=bound(d,x,s,B,K);rows.append({'x':str(x),'lo':str(lo),'hi':str(hi),'lo_approx':float(lo),'hi_approx':float(hi),'pass':lo>0 if (d-i)%2==0 else hi<0})
    return {'degree':d,'threshold':N,'checks':ch,'caps':[str(v) for v in B],'signs':rows,'pass':all(ch.values()) and all(r['pass'] for r in rows)}
