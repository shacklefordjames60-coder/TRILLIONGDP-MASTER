"""Ninth-cumulant bounds and effective nonic tail; exact rational checks."""
from fractions import Fraction as Q
from math import comb,isqrt,factorial
from gaussian import cumulants,EPS,checks,even_bounds,LIMITS
from octic import bound

ODD={3:Q(18),5:Q(231),7:Q(4260),9:Q(100241)}
POINTS=[-6,Q(-33,8),Q(-14,5),Q(-13,8),Q(-1,2),Q(1,2),Q(13,8),Q(14,5),Q(33,8),6]

def odd_bounds():
    C=cumulants(9);out={}
    for k in ODD:
        if any(p[0]<1 for p in C[k]):raise ValueError('odd cancellation failed')
        out[k]=sum(abs(v)*EPS**(p[0]-1) for p,v in C[k].items())
    return out

def caps(N,a,c):
    D={3:2*ODD[3]/a+3,4:4*LIMITS[4]/a**2+Q(8,N),
       5:4*ODD[5]/a**2+Q(30,N),6:8*LIMITS[6]/a**3+Q(144,N*N),
       7:8*ODD[7]/a**3+Q(840,N*N),8:16*LIMITS[8]/a**4+Q(5760,N**3),
       9:16*ODD[9]/a**4+Q(45360,N**3)}
    B=[{0:Q(1)}]
    for r in range(1,8):
        out={}
        for j in range(1,r+1):
            for k,v in B[r-j].items():
                p=k+(j+3)//2;out[p]=out.get(p,0)+comb(r-1,j-1)*D[j+2]*v
        B.append(out)
    C=[];rootc=Q(isqrt(int(c*10000)),100)
    if rootc**2==c:rootc-=Q(1,100)
    for r in range(1,8):
        w=max(4,r+2);f=1+Q(2,N)
        if any(2*k<w for k in B[r]):raise ValueError('power bound')
        C.append(sum(v/(N**((2*k-w)//2)*(isqrt(N) if w%2 else 1)) for k,v in B[r].items())*f**((w+1)//2)/(c**(w//2)*(rootc if w%2 else 1)))
    return C

def run(N=65534,a=Q(9),c=Q(73,100),eta=Q(733,1000),s=Q(1,255),points=POINTS,K=15):
    a,c,eta,s=map(Q,(a,c,eta,s));points=list(map(Q,points))
    if N<65534 or a<9 or a.denominator not in (1,2) or not 0<c<1 or not 0<s or len(points)!=10 or any(x>=y for x,y in zip(points,points[1:])):raise ValueError('scope')
    B=caps(N,a,c)
    from sharpen import run as parent_sextic
    from septic import run as parent_septic
    from tail import checks8
    ch=checks(N);ch.update({'parent_sextic':parent_sextic()['pass'],'parent_septic':parent_septic()['pass'],'parent_eighth':all(checks8().values())});ch.update({f'odd{k}':v<ODD[k] for k,v in odd_bounds().items()})
    ch.update({'saddle':a*Q(4,3)*Q(2719,1000)**int(a)*(Q(33,20) if a.denominator==2 else 1)<2*N+1,'sqrt_exp':Q(33,20)**2>Q(2719,1000),'fsecond':2*Q(1201,1000)/a-Q(2*N,2*N+1)<-eta,'gap_lower':eta*(1-eta/(2*(N+2)))>=c,'gap_upper':Q(1,N)+Q(1,N*N)<=s*s,'negative_witnesses':max(points)*s<1})
    rows=[]
    for i,x in enumerate(points):
        lo,hi,t=bound(9,x,s,B,K);rows.append({'x':str(x),'lower':str(lo),'upper':str(hi),'omitted_upper':str(t),'lower_approx':float(lo),'upper_approx':float(hi),'pass':hi<0 if i%2==0 else lo>0})
    return {'threshold':N,'checks':ch,'odd_cumulant_bounds_per_epsilon':{str(k):str(v) for k,v in odd_bounds().items()},'caps':[str(v) for v in B],'signs':rows,'pass':all(ch.values()) and all(x['pass'] for x in rows)}
if __name__=='__main__':
    import json
    r=run();print(json.dumps(r,indent=2));assert r['pass']
