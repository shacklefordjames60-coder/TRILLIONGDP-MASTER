"""Exact sufficient constants for quintic and sextic tails, conditional on M8001/M110002."""
from fractions import Fraction as Q
from math import isqrt
from degree_framework import certificate
import json

def constants(N,a,c,eta,s0,B):
    # a is a lower bound on the saddle, a can be integer or half integer.
    a=Q(a);c=Q(c);eta=Q(eta);s0=Q(s0);B=tuple(map(Q,B))
    # Rational exp upper bound using e < 11/4, sqrt(e)<5/3.
    exp_upper=Q(11,4)**int(a)*(Q(5,3) if a.denominator==2 else 1)
    # f derivatives bounded by t^{-order/2} or stronger powers.
    D3=160/a+3;D4=24/a**2+Q(8,N);D5=7600/a**2+Q(30,N);D6=1120/a**3+Q(144,N*N)
    # p'=p ell', etc. ell=Delta^2 f. Normalize bounds on Delta^r p by s^weights.
    fac=1+Q(2,N);rootN=isqrt(N);rootc=Q(isqrt((c*10000).numerator//(c*10000).denominator),100)
    if rootc**2==c:rootc-=Q(1,100)
    e=D3*fac**2/c**2
    h=(D4+D3**2/N**2)*fac**2/c**2
    j=(D5+3*D3*D4/N+D3**3/N**3)*fac**3/(rootN*c**2*rootc)
    k=(D6+4*D3*D5/N**2+3*D4**2/N+6*D3**2*D4/N**3+D3**4/N**5)*fac**3/c**3
    checks={
      'saddle':a*Q(4,3)*exp_upper<2*N+1,
      'epsilon':Q(9,10)*Q(5,4)*Q(27,10)**8*Q(8,5)>4096 and a>=Q(17,2),
      'central_fourth':Q(11,2)+4*Q(1,8)*Q(47,64)+6*Q(1,8)**2*Q(4,3)<6,
      'variance_term':3*Q(4,3)**2<6,
      'raw_sixth_tail':4*8**5 < Q(1,10)*2**25,
      'sixth_raw':Q(25,4)*Q(11,2)+Q(1,10)<35,
      'central_sixth':35+6*Q(1,8)*Q(480,64)+15*Q(1,8)**2*Q(11,2)+20*Q(1,8)**3*Q(47,64)+15*Q(1,8)**4*Q(4,3)<42,
      'sixth_positive':42+30*Q(4,3)**3<140,
      'sixth_negative':15*6*Q(4,3)+10*Q(80,64)**2<140,
      'fsecond':Q(8,3)/a-Q(2*N,2*N+1)<-eta,
      'gap_lower':eta*(1-eta/(2*(N+2)))>=c,
      'gap_upper':Q(1,N)+Q(1,N*N)<=s0*s0,
      'sqrt_lower':rootc**2<c,
      'ratio_e':e<B[0], 'ratio_h':h<B[1], 'ratio_j':j<B[2]
    }
    if len(B)==4:checks['ratio_k']=k<B[3]
    return checks, list(map(float,(e,h,j,k)))

def quintic():
    N=32767;B=(48,Q(73,100),Q(31,20));s0=Q(1,181)
    a,b=constants(N,Q(17,2),Q(17,25),Q(137,200),s0,B)
    r=certificate(5,[-4,-2,Q(-3,4),Q(3,4),2,4],s0,B)
    return {'threshold':N,'checks':a,'ratio_bounds_approx':b,'signs':r,'pass':all(a.values()) and all(v['pass'] for v in r)}

def sextic(N=2**17,a=Q(19,2),c=Q(71,100),eta=Q(719,1000),s0=Q(1,362),B=(40,Q(54,100),Q(57,100),Q(37,10))):
    ch,b=constants(N,a,c,eta,s0,B)
    r=certificate(6,[-4,Q(-5,2),Q(-5,4),0,Q(5,4),Q(5,2),4],s0,B)
    return {'threshold':N,'checks':ch,'ratio_bounds_approx':b,'signs':r,'pass':all(ch.values()) and all(v['pass'] for v in r)}
if __name__=='__main__':
    print(json.dumps({'quintic':quintic(),'sextic':sextic()},indent=2))
