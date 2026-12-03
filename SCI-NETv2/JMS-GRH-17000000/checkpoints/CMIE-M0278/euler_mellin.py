"""Independent Dirichlet-series vs eta-Mellin interval comparison at real s=3,4,5."""
import json
from mpmath import iv
from math import factorial
from fractions import Fraction as Q
from refine import exact,enc
from arithmetic import eta,artin,local,primes

def encl(x): return tuple(exact(t) for t in x._mpi_)
def overlap(a,b):
    a,b=encl(a),encl(b);return max(a[0],b[0])<=min(a[1],b[1])
def positive(x):return encl(x)[0]>0

def integ_power(s,b,L):
    return iv.exp(-b*L)*sum((iv.mpf(factorial(s-1)//factorial(j))*L**j/b**(s-j) for j in range(s)),iv.mpf(0))

def compare(N=4096):
    iv.dps=60
    aa=artin(N); ee=eta(N)
    if aa!=ee: raise ValueError('coefficient mismatch')
    # local logarithmic derivative trace recurrence; exact integer cross-check
    tests=0
    for p in primes(N):
        tr,det=local(p); ak=[1,tr]; bk=[2,tr]; power=p; k=1
        while power<=N:
            if k>=len(ak):ak.append(tr*ak[-1]-det*ak[-2]);bk.append(tr*bk[-1]-det*bk[-2])
            if k*ak[k]!=sum(bk[m]*ak[k-m] for m in range(1,k+1)):raise ValueError('trace identity')
            tests+=1;k+=1;power*=p
    c=2*iv.pi/iv.sqrt(23);step=64;h=iv.mpf(1)/step;cut=4;a=iv.mpf(1)/2;b=c*iv.cos(a);L=iv.exp(cut); nodes=[]
    for j in range(step*cut+1):
        u=h*j;q=iv.exp(-c*iv.exp(u));p=iv.mpf(1);r=iv.mpf(1);s=iv.mpf(1);q23=q**23
        for l in range(128):r*=q;s*=q23;p*=(1-r)*(1-s)
        om=q**129/(1-q)+q23**129/(1-q23)
        if not positive(1-om):raise ValueError('eta tail')
        W=2*iv.exp(u/2)*q*p*iv.mpf([(1-om).a,1])*h
        if j==0: W/=2
        nodes.append((u,W))
    rows=[]
    for s in (3,4,5):
        # |a_n| <= n, so absolute error <= N^(2-s)/(s-2)
        series=sum((iv.mpf(aa[n])/n**s for n in range(1,N+1)),iv.mpf(0));err=iv.mpf(N)**(2-s)/(s-2); series+=iv.mpf([-err.b,err.b]); pref=iv.mpf(factorial(s-1))/c**s
        direct=pref*series
        v=iv.mpf(s)-iv.mpf(1)/2
        val=sum((W*(iv.exp(v*u)+iv.exp(-v*u))/2 for u,W in nodes),iv.mpf(0))
        # boundary integral bound from even extension and |a_n|<=n,
        # cosh(v(u+ia)) <= exp(v |u|), integrand <=2 exp(s|u|) q/(1-q)^2
        B=2*integ_power(s,b,iv.mpf(1))/(1-iv.exp(-b))**2
        disc=2*B/(iv.exp(2*iv.pi*a/h)-1)
        # decreasing tail: beyond cutoff real integrand <=2 exp(su) exp(-c exp(u)) / (1-exp(-c exp(cut)))^2
        tail=2*integ_power(s,c,L)/(1-iv.exp(-c*L))**2
        e=(disc+tail).b;val+=iv.mpf([-e,e]);ok=overlap(direct,val)
        rows.append({'s':s,'dirichlet_completed':enc(direct),'mellin':enc(val),'overlap':ok})
    return {'coefficient_matches':N,'local_trace_recurrences':tests,'rows':rows,'passes':sum(r['overlap'] for r in rows),'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(compare(),indent=2))
