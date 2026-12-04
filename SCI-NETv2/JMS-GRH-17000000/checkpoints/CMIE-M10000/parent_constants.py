"""Rational checks for M0.8001 sufficient constants; not a formal theorem prover."""
from fractions import Fraction as Q
from math import factorial
import json

N=5600

def checks():
    r=Q(1,16); l=Q(55,56); h=1/l; c=Q(2,5)
    # Taylor lower bound and geometric majorant for exp(1).
    e_lo=sum(Q(1,factorial(k)) for k in range(5))
    e_hi=e_lo+Q(1,120)/(1-Q(1,6))
    return {
        'e_lower':e_lo>Q(27,10), 'e_upper':e_hi<Q(11,4),
        'c_upper':Q(2)*Q(22,7)/Q(19,4)<Q(4,3),
        'c_lower':Q(6)/Q(24,5)==Q(5,4),
        'sqrt23_bounds':Q(19,4)**2<23<Q(24,5)**2,
        'k3_series':(1+4*r+r*r)/(1-r)**4<2,
        'k4_series':(1+11*r+11*r*r+r**3)/(1-r)**5<3,
        'Vprime_lower':Q(1,32)+Q(4,2**16)<Q(1,10),
        'Vsecond_upper':Q(64,2**16)<Q(1,10),
        'Vthird_upper':Q(6*16**2,2**16)<1,
        'saddle_threshold':7*Q(4,3)*Q(11,4)**7<2*N+1,
        'local_shift':Q(7,55)<Q(1,7),
        'local_y_min':7*l>4,
        'local_curvature_lower':l*l*Q(6,7)>Q(4,5),
        'local_curvature_upper':Q(7,6)/Q(9,10)*(h/7+Q(11,10)*h*h)<2,
        'local_third_upper':Q(7,6)/Q(9,10)*(h/49+3*Q(11,10)*h*h/7+2*h**3)<4,
        'R_lower':Q(9,10)*Q(5,4)*Q(27,10)**7>1024,
        'tail_exponential':Q(27,10)**6*(1+Q(2,5))>512,
        'tail_decay':Q(4,5)-Q(3,16)>Q(1,2),
        'tail_k1':32*4<=512,
        'tail_k2':32*4**2<=512,
        'tail_k3':32*4**3<=4*512,
        'sqrtpi_upper':Q(22,7)<Q(9,5)**2,
        'sqrtc_lower':Q(3,5)**2<c,
        'mean_bound':3*Q(9,5)/(8*c**2*Q(3,5))+Q(3,4)<8,
        'third_raw':15*Q(9,5)/(16*c**3*Q(3,5))+3<47,
        'second_raw':Q(5,4)+Q(3,128)<Q(4,3),
        'central_third':47+3*8*Q(4,3)+2*8**3*Q(1,32)**2==80,
        'fsecond':Q(8,21)-Q(2*N,2*N+1)<-Q(3,5),
        'fthird':Q(160,7)+3<26,
        'gap_lower':Q(3,5)*(1-Q(3,20))>=Q(1,2),
        'cubic_threshold':2*26**2*(N+3)**3<N**4,
    }

if __name__=='__main__':
    x=checks(); print(json.dumps(x,indent=2)); assert all(x.values())
