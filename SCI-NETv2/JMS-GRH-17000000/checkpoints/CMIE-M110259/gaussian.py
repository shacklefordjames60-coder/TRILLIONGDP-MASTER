"""Exact cancellation bounds for even cumulants; inherits M110100 local estimates."""
from fractions import Fraction as Q
from math import factorial,comb,isqrt
from degree_framework import mul
from octic import bound,P8
N=65535
EPS=Q(1,96)
O={1:2,3:11,5:90,7:965,9:12731}
E={4:Q(433,100),6:Q(261,10),8:Q(220),10:Q(2400)}
LIMITS={4:Q(1,25),6:Q(11,10),8:Q(43)}

def residuals():
    R={0:Q(0)}
    for k in (2,4,6,8):
        R[k]=(k-1)*R[k-2]+Q(7,8)*O[k+1]+E[k+2]/2+1
    return R

def cumulants(order=8):
    # Variables (epsilon, inverse curvature, z1,...,z8); |zi|<=1.
    if order not in (8,9):raise ValueError("order scope")
    Z=(0,)*(order+2); R=residuals(); M=[{Z:Q(1)}]; C=[{}]
    for k in range(1,order+1):
        p=[0]*(order+2);p[0]=1 if k%2 else 2;p[k+1]=1
        v={tuple(p):Q(O[k]) if k%2 else R[k]}
        if k%2==0:
            p=[0]*(order+2);p[1]=k//2
            v[tuple(p)]=Q(factorial(k),2**(k//2)*factorial(k//2))
        M.append(v)
        out=dict(v)
        for j in range(1,k):
            for p,x in mul(C[j],M[k-j]).items():
                out[p]=out.get(p,0)-comb(k-1,j-1)*x
        C.append({p:x for p,x in out.items() if x})
    return C

def even_bounds():
    C=cumulants();out={}
    for k in LIMITS:
        if any(p[0]<2 for p in C[k]):raise ValueError('Gaussian cancellation failed')
        out[k]=sum(abs(v)*EPS**(p[0]-2) for p,v in C[k].items())*EPS**2
    return out

def checks(N=N):
    a=Q(17,2); l=Q(67,68);h=1/l;Y=Q(134,117);b=Q(5,12)
    exp9=sum(Q(1,factorial(k)) for k in range(9))+Q(1,factorial(9))/(1-Q(1,10))
    fourth=Y/Q(99,100)*(h/a**3+7*Q(101,100)*h*h/a**2+6*Q(101,100)*h**3/a+Q(101,100)*h**4)
    raw9=Q(7,24)*Q(factorial(12),2*4**6*factorial(6))*Q(9,5)/(b**6*Q(16,25))+Q(1,1000)
    out={'parent_scope':N>=32999,'exp_upper':exp9<Q(2719,1000),
      'saddle9':9*Q(4,3)*Q(2719,1000)**9<2*N+1,
      'epsilon':Q(99,100)*Q(5,4)*Q(27,10)**9>96**2,
      'local_fourth_eta_series':Q(60*64**3,2**64)<Q(1,100),
      'geometric_series':Q(1,1)/(1-Q(32,2**64))<2,
      'local_fourth':fourth<3,
      'tail_slope':Q(5,6)-Q(10,144)>Q(1,2),
      'odd_tail_decreases':Q(9,12)-2*b*12<0,
      'odd_tail9':Q(16*12**9)/Q(27,10)**60<Q(1,1000),
      'raw9':raw9<O[9],
      'raw8':Q(42,5)*E[6]+EPS/100<E[8],
      'raw10_tail':Q(2*12**9)/Q(27,10)**60<Q(1,100),
      'raw10':Q(54,5)*E[8]+Q(1,100)<E[10],
      'residual_tail_coefficient':1+Q(14,144)+Q(14,5)+Q(7,32)<5,
      'residual_tail_decreases':Q(11,12)-2*b*12<0,
      'residual_tail':Q(512*12**11)/Q(27,10)**60<1}
    out.update({f'kappa{k}':v<LIMITS[k] for k,v in even_bounds().items()})
    return out

def caps():
    a=Q(9);c=Q(73,100)
    D={3:38/a+3,4:4*LIMITS[4]/a**2+Q(8,N),5:1480/a**2+Q(30,N),6:8*LIMITS[6]/a**3+Q(144,N*N),7:112000/a**3+Q(840,N*N),8:16*LIMITS[8]/a**4+Q(5760,N**3)}
    B=[{0:Q(1)}]
    for r in range(1,7):
        out={}
        for j in range(1,r+1):
            for k,v in B[r-j].items():
                p=k+(j+3)//2;out[p]=out.get(p,0)+comb(r-1,j-1)*D[j+2]*v
        B.append(out)
    C=[]
    for r in range(1,7):
        w=max(4,r+2);f=1+Q(2,N)
        if any(2*k<w for k in B[r]):raise ValueError('power bound')
        C.append(sum(v/(N**((2*k-w)//2)*(isqrt(N) if w%2 else 1)) for k,v in B[r].items())*f**((w+1)//2)/(c**(w//2)*(Q(85,100) if w%2 else 1)))
    return C

def run():
    from sharpen import run as parent
    from tail import checks8
    from septic import run as parent_septic
    s=Q(1,255);eta=Q(733,1000);c=Q(73,100);a=Q(9);B=caps()
    ch=checks();ch.update({'parent_sextic':parent()['pass'],'parent_eighth':all(checks8().values()),'parent_septic':parent_septic()['pass'],'fsecond':2*Q(1201,1000)/a-Q(2*N,2*N+1)<-eta,'gap_lower':eta*(1-eta/(2*(N+2)))>=c,'gap_upper':Q(1,N)+Q(1,N*N)<=s*s,'sqrt_c':Q(85,100)**2<c,'negative_witnesses':max(P8)*s<1})
    rows=[]
    for i,x in enumerate(P8):
        lo,hi,t=bound(8,x,s,B,14)
        rows.append({'x':str(x),'lower':str(lo),'upper':str(hi),'omitted_upper':str(t),'lower_approx':float(lo),'upper_approx':float(hi),'pass':lo>0 if i%2==0 else hi<0})
    return {'threshold':N,'checks':ch,'even_cumulant_bounds':{str(k):str(v) for k,v in even_bounds().items()},'caps':[str(v) for v in B],'signs':rows,'pass':all(ch.values()) and all(x['pass'] for x in rows)}

if __name__=='__main__':
    import json
    r=run();print(json.dumps(r,indent=2));assert r['pass']
