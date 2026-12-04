"""Exact rational constant checks for a sufficient quartic tail threshold."""
from fractions import Fraction as Q
from math import comb
import json
N=65536
s=Q(1,250)

def base_poly():
    # P0(s X-1), p=1-s^2, expanded in s and X.
    out={}
    for k,a in enumerate([1,4,6,4,1]):
        m=k*(k-1)//2
        for j in range(k+1):
            for i in range(m+1):
                key=(j+2*i,j)
                out[key]=out.get(key,0)+a*comb(k,j)*(-1)**(k-j)*comb(m,i)*(-1)**i
    return {k:v for k,v in out.items() if v}

def checks():
    P=base_poly(); E=sum(abs(v)*3**j for (i,j),v in P.items() if i>=6)
    e=Q(64); h=Q(7,5); small=Q(23,N*N)
    r=lambda x,M: M*7*e*small
    bounds={
      'zero':E*s*s+12*e*s*s+h+r(0,1),
      'two':48*s+E*s*s+4*Q(26,25)*(2+3*s)*e*s+Q(26,25)*h+r(2,Q(26,25)),
      'three':252*s+E*s*s+4*Q(21,20)*(3+3*s)*e*s+Q(21,20)*h+r(3,Q(21,20))}
    return {
      'saddle':8*Q(4,3)*3**8<2*N+1,
      'fourth_tail_rate':Q(4,5)-Q(4,16)>=Q(1,2),
      'fourth_tail_constant':32*4**4<=16*512,
      'fourth_tail_monotonic':Q(4,4)-Q(4,5)*4<0,
      'fourth_raw':5+12*Q(1,32)<Q(11,2),
      'central_fourth':Q(11,2)+4*Q(1,4)*Q(47,32)+6*Q(1,4)**2*Q(4,3)<8,
      'variance_squared':3*Q(4,3)**2<8,
      'fsecond':Q(1,3)-Q(2*N,2*N+1)<-Q(13,20),
      'fthird':Q(160,8)+3==23,
      'gap_lower':Q(13,20)*(1-Q(13,40*(N+2)))>=Q(3,5),
      'gap_upper':Q(1,N)+Q(1,N*N)<=s*s,
      'e_ratio':Q(23)*Q(25,9)*(1+Q(2,N))**2<e,
      'h_ratio':Q(25,9)*(1+Q(2,N))**2*(Q(1,2)+Q(8,N)+Q(529,N*N))<h,
      'leading':{(i,j):v for (i,j),v in P.items() if i<=4}=={(4,0):3,(4,2):-6,(4,4):1},
      'linear_error':{j:v for (i,j),v in P.items() if i==5}=={1:-24,3:12},
      'remainder':E<=14375,
      'z_bound_two':(1+2*s)**4<Q(26,25),
      'z_bound_three':(1+3*s)**4<Q(21,20),
      'rightmost_negative':3*s<1,
      'zero_sign':bounds['zero']<3,
      'two_sign':bounds['two']<5,
      'three_sign':bounds['three']<30,
    }, {k:str(v) for k,v in bounds.items()}

if __name__=='__main__':
    a,b=checks(); print(json.dumps({'checks':a,'error_bounds':b,'threshold':N},indent=2));assert all(a.values())
