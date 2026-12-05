"""M110100: exact sufficient sextic tail constants; inherited analytic premises."""
from fractions import Fraction as Q
from math import factorial,isqrt
from degree_framework import certificate
N=32999

def run():
    a=Q(17,2); c=Q(71,100); eta=Q(357,500); s=Q(1,181)
    l=Q(67,68); h=1/l; Y=Q(134,117); b=Q(5,12)
    # V'(u)/y >= .99, V''(u)/y <=1.01, |V'''(u)|/y <=1.01 for y>=64.
    # Exponential power-sum bounds inherited from M8001.
    r=Q(1,2**64); m2=Q(1201,1000); m4=Q(433,100); m6=Q(261,10)
    eps=Q(1,64); tail=Q(1,1000); m=2*eps
    Z=2*sum((-Q(7,10))**k*2**(2*k+1)/((2*k+1)*factorial(k)) for k in range(10))
    odd={k:Q(7,24)*Q(factorial(k+3),2*4**((k+3)//2)*factorial((k+3)//2))*Q(9,5)/(b**((k+3)//2)*Q(16,25))+tail for k in (1,3,5)}
    C={
      'saddle':a*Q(4,3)*Q(11,4)**8*Q(5,3)<2*N+1,
      'local_y_min':a*l>8 and Q(5,4)*2**8>64,
      'Vprime':Q(1,128)+4*r<Q(1,100),
      'Vsecond':4*64*r<Q(1,100),
      'Vthird':6*64**2*r<Q(1,100),
      'u_lower':1-Q(1,8*a)==l,
      'y_upper':1/(1-a*(h-1))==Y,
      'curvature_lower':l*l*Q(7,8)>Q(5,6),
      'curvature_upper':Y/Q(99,100)*(h/a+Q(101,100)*h*h)<Q(7,5),
      'third_upper':Y/Q(99,100)*(h/a**2+3*Q(101,100)*h*h/a+Q(101,100)*h**3)<Q(7,4),
      'epsilon':Q(99,100)*Q(5,4)*Q(27,10)**8*Q(8,5)>4096,
      'normalizer':Z>2,
      'sqrt_bounds':Q(22,7)<Q(9,5)**2 and Q(16,25)**2<b,
      'tail_slope':Q(5,6)-Q(6,64)>Q(1,2),
      'tail_monotone':Q(6,8)-2*b*8<0,
      'tail_bound':Q(32*8**6)/Q(27,10)**26<tail,
      'raw1':odd[1]<2, 'raw3':odd[3]<11, 'raw5':odd[5]<90,
      'raw2':Q(6,5)+tail*eps<m2,
      'raw4':Q(18,5)*m2+tail*eps<m4,
      'raw6':6*m4+tail*eps<m6,
      'kappa3':11+6*m2+16*eps**2<19,
      'mu4':m4+4*m*11*eps+6*m*m*m2<Q(22,5),
      'variance4':3*m2*m2<Q(22,5),
      'kappa5':90+10*m4+40*11*eps**2+80*m2*eps**2+128*eps**4+190*m2<370,
      'mu6':m6+6*m*90*eps+15*m*m*m4+20*m**3*11*eps+15*m**4*m2<27,
      'kappa6_positive':27+30*m2**3<82,
      'kappa6_negative':15*Q(22,5)*m2+10*(19*eps)**2<82,
      'fsecond':2*m2/a-Q(2*N,2*N+1)<-eta,
      'gap_lower':eta*(1-eta/(2*(N+2)))>=c,
      'gap_upper':Q(1,N)+Q(1,N*N)<=s*s,
      'sqrt_c':Q(21,25)**2<c,
    }
    D3=38/a+3;D4=Q(88,5)/a**2+Q(8,N);D5=1480/a**2+Q(30,N);D6=656/a**3+Q(144,N*N)
    fac=1+Q(2,N)
    e=D3*fac**2/c**2
    h=(D4+D3**2/N**2)*fac**2/c**2
    j=(D5+3*D3*D4/N+D3**3/N**3)*fac**3/(isqrt(N)*c**2*Q(21,25))
    k=(D6+4*D3*D5/N**2+3*D4**2/N+6*D3**2*D4/N**3+D3**4/N**5)*fac**3/c**3
    caps=(Q(15),Q(1,2),Q(7,25),Q(3))
    C.update({f'ratio_{i+1}':x<y for i,(x,y) in enumerate(zip((e,h,j,k),caps))})
    rows=certificate(6,[-4,Q(-5,2),Q(-5,4),0,Q(5,4),Q(5,2),4],s,caps)
    return {'threshold':N,'checks':C,'normalizer_lower':str(Z),'raw_odd_bounds':{str(k):str(v) for k,v in odd.items()},'ratio_bounds':[str(x) for x in (e,h,j,k)],'signs':rows,'pass':all(C.values()) and all(x['pass'] for x in rows)}
if __name__=='__main__':
    import json
    a=run(); print(json.dumps(a,indent=2)); assert a['pass']
