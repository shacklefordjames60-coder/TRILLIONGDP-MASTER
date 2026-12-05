"""M110100: conditional seventh-cumulant bound and septic tail."""
from fractions import Fraction as Q
from math import factorial,isqrt
from degree_framework import certificate
from sharpen import run as sextic
N=131072

def run():
    eps=Q(1,64); m2=Q(1201,1000); m4=Q(433,100); m6=Q(261,10); b=Q(5,12)
    a=Q(19,2); c=Q(74,100); eta=Q(745,1000); s=Q(1,361); f=1+Q(2,N)
    raw7=Q(7,24)*Q(factorial(10),2*4**5*factorial(5))*Q(9,5)/(b**5*Q(16,25))+Q(1,1000)
    mu5=90+10*m4+40*11*eps**2+80*m2*eps**2+128*eps**4
    mu7=965+14*m6+84*90*eps**2+280*m4*eps**2+560*11*eps**4+672*m2*eps**4+768*eps**6
    C={'parent_sextic':sextic()['pass'],
       'tail_slope':Q(5,6)-Q(7,64)>Q(1,2),'tail_monotone':Q(7,8)-2*b*8<0,
       'tail7':Q(32*8**7)/Q(27,10)**26<Q(1,1000),'raw7':raw7<965,
       'mu5':mu5<140,'mu7':mu7<1340,
       'kappa7':1340+21*140*m2+35*Q(22,5)*19+210*19*m2*m2<14000,
       'saddle':a*Q(4,3)*Q(11,4)**9*Q(5,3)<2*N+1,
       'fsecond':2*m2/a-Q(2*N,2*N+1)<-eta,
       'gap_lower':eta*(1-eta/(2*(N+2)))>=c,
       'gap_upper':Q(1,N)+Q(1,N*N)<=s*s,'sqrt_c':Q(86,100)**2<c}
    D3=38/a+3;D4=Q(88,5)/a**2+Q(8,N);D5=1480/a**2+Q(30,N);D6=656/a**3+Q(144,N*N);D7=112000/a**3+Q(840,N*N)
    rootc=Q(86,100)
    e=D3*f**2/c**2; h=(D4+D3**2/N**2)*f**2/c**2
    j=(D5+3*D3*D4/N+D3**3/N**3)*f**3/(isqrt(N)*c**2*rootc)
    k=(D6+4*D3*D5/N**2+3*D4**2/N+6*D3**2*D4/N**3+D3**4/N**5)*f**3/c**3
    v=(D7+5*D3*D6/N+10*D4*D5/N+10*D3**2*D5/N**3+15*D3*D4**2/N**2+10*D3**3*D4/N**4+D3**5/N**6)*f**4/(isqrt(N)*c**3*rootc)
    caps=(Q(64,5),Q(9,25),Q(1,10),Q(189,100),Q(26,25))
    C.update({f'ratio_{i+1}':x<y for i,(x,y) in enumerate(zip((e,h,j,k,v),caps))})
    rows=certificate(7,[-5,Q(-25,8),Q(-15,8),Q(-3,4),Q(3,4),Q(15,8),Q(25,8),5],s,caps)
    return {'threshold':N,'checks':C,'ratio_bounds':[str(x) for x in (e,h,j,k,v)],'signs':rows,'pass':all(C.values()) and all(x['pass'] for x in rows)}
if __name__=='__main__':
    import json
    a=run();print(json.dumps(a,indent=2));assert a['pass']
