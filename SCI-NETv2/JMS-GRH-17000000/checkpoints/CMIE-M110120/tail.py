"""Exact derivative Bell caps and conditional Hermite tail checks."""
from fractions import Fraction as Q
from math import comb,isqrt

def caps(d,N,a,c):
    a,c=Q(a),Q(c)
    if not 2<=d<=8 or N<32999 or a<Q(17,2) or not Q(1,2)<c<1:raise ValueError("scope")
    D={3:38/a+3,4:Q(88,5)/a**2+Q(8,N),5:1480/a**2+Q(30,N),6:656/a**3+Q(144,N*N),7:112000/a**3+Q(840,N*N),8:49600/a**4+Q(5760,N**3)}
    B=[{0:Q(1)}]
    for r in range(1,d-1):
        out={}
        for j in range(1,r+1):
            power=(j+3)//2
            for k,v in B[r-j].items():
                out[k+power]=out.get(k+power,0)+comb(r-1,j-1)*D[j+2]*v
        B.append(out)
    rootc=Q(isqrt(int(c*10000)),100)
    if rootc**2==c:rootc-=Q(1,100)
    C=[]
    for r in range(1,d-1):
        w=max(4,r+2); f=1+Q(2,N)
        assert all(2*k>=w for k in B[r])
        C.append(sum(v/(N**((2*k-w)//2)*(isqrt(N) if w%2 else 1)) for k,v in B[r].items())*f**((w+1)//2)/(c**(w//2)*(rootc if w%2 else 1)))
    return C

def checks8():
    e=Q(1,64); m=2*e; m2=Q(1201,1000);m4=Q(433,100);m6=Q(261,10)
    raw=Q(42,5)*m6+e/100
    mu=raw+8*m*965*e+28*m*m*m6+56*m**3*90*e+70*m**4*m4+56*m**5*11*e+28*m**6*m2
    pos=224+420*Q(22,5)*m2*m2+560*(19*e)**2*m2
    neg=28*27*m2+56*140*19*e**2+35*Q(22,5)**2+630*m2**4
    return {'tail_slope':Q(5,6)-Q(8,64)>Q(1,2),'tail_monotone':Q(8,8)-Q(5,6)*8<0,'tail8':Q(32*8**8)/Q(27,10)**26<Q(1,100),'mu8':mu<224,'kappa8_pos':pos<3100,'kappa8_neg':neg<3100}

