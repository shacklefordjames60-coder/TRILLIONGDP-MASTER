"""Exact rational polynomial moment evaluation; inherited analytic enclosures only."""
from fractions import Fraction as Q
from math import comb
from parent_verify import add,mul,scale,inv,conj,power,norm2
from dyadic import I
import json
Z=(Q(0),Q(0)); O=(Q(1),Q(0)); J=(Q(0),Q(1)); B=Q(1,3); D=(Q(1),-B)
def pmul(a,b):
    c=[Z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=add(c[i+j],mul(x,y))
    return c
def polynomial(n,L=40):
    # n=0: take real part of sum x^2/(1-ix); otherwise x^2(1+ix)^(n-1)/(1-ix)^(n+1)
    p=n+1 if n else 1; d=max(n-1,0); M=L-d-2
    if M<0:raise ValueError('degree')
    c=[Z]*(M+1)
    for m in range(M+1):
        factor=scale(mul(power(inv(D),p+m),power(J,m)),comb(p+m-1,m))
        for j in range(m+1):c[j]=add(c[j],scale(factor,comb(m,j)*(-B)**(m-j)))
    num=[Z,Z]+[scale(power(J,j),comb(d,j)) for j in range(d+1)]
    poly=pmul(c,num)
    # |x-B|<=1/3; |D|>=1; sum |x|<7, |x|<=16/25
    ratio=Q(p+M+1,3*(M+2)); assert ratio<1
    E=7*Q(16,25)*(1+Q(16,25))**d*comb(p+M,M+1)*Q(1,3)**(M+1)/(1-ratio)
    return poly,E

def enclose(poly,h,E):
    out=[]
    for j in range(2):
        lo=hi=Q(0)
        for k,c in enumerate(poly):
            if c[j]:
                if k<1:raise ValueError('constant moment')
                a,b=h[k-1]; v,w=c[j]*a,c[j]*b;lo+=min(v,w);hi+=max(v,w)
        out.append(I(lo-E,hi+E))
    return tuple(out)
def cmul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cconj(a):return a[0],-a[1]
def csub(a,b):return a[0]-b[0],a[1]-b[1]
def ld(b,n):
    L=[[(I(0),I(0)) for j in range(n)] for i in range(n)];D=[]
    for i in range(n):
        v=b[0][0]-sum(((L[i][j][0]*L[i][j][0]+L[i][j][1]*L[i][j][1])*D[j] for j in range(i)),I(0));D.append(v)
        if v.lo<=0:break
        for k in range(i+1,n):
            z=b[k-i]
            for j in range(i):
                w=cmul(L[k][j],cconj(L[i][j]));z=csub(z,(w[0]*D[j],w[1]*D[j]))
            L[k][i]=(z[0]/v,z[1]/v)
    return {'rank':n,'pivots':[[str(x.lo),str(x.hi)] for x in D],'conditional_pass':len(D)==n and all(x.lo>0 for x in D),'last_pivot_display':[float(D[-1].lo),float(D[-1].hi)]}
def run(r):
    assert r['scale']==32 and len(r['scaled_power_sums'])==40
    h=[tuple(Q(s)/2**(k+1) for s in p) for k,p in enumerate(r['scaled_power_sums'])]; assert all(a<=b for a,b in h)
    b=[]; rows=[]
    for n in range(10):
        p,e=polynomial(n); v=enclose(p,h,e)
        if not n:v=(v[0],I(0))
        b.append(v);rows.append({'n':n,'real':v[0].enc(),'imag':v[1].enc(),'tail':str(e),'tail_display':float(e),'center_display':[float((v[0].lo+v[0].hi)/2),float((v[1].lo+v[1].hi)/2)]})
    mats=[ld(b,n) for n in range(1,11)]
    return {'moments':rows,'matrices':mats,'passes':sum(x['conditional_pass'] for x in mats),'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open('parent-spectral-input.json'))),indent=2))
