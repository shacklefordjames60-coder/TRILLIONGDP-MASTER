"""Exact rational constant and polynomial checks, conditional on inherited saddle bounds."""
from fractions import Fraction as Q
from math import comb
import json
N=2**18
s0=Q(1,511)
E,H,J=Q(38),Q(5,8),Q(1,2)
Z=(0,0,0,0)

def mul(a,b):
    out={}
    for k,x in a.items():
        for l,y in b.items():
            m=tuple(i+j for i,j in zip(k,l));out[m]=out.get(m,0)+x*y
    return {k:v for k,v in out.items() if v}

def poly(x):
    # Variables s, E', H', J': p_i=1-s^2+i E' s^4+C(i,2) H' s^4+C(i,3) J' s^5.
    out={}; z={Z:-1,(1,0,0,0):x}; zp={Z:1}
    for k in range(6):
        term=zp
        for i in range(k-1):
            p={Z:1,(2,0,0,0):-1,(4,1,0,0):i,(4,0,1,0):comb(i,2),(5,0,0,1):comb(i,3)}
            for _ in range(k-i-1):term=mul(term,p)
        for m,v in term.items():out[m]=out.get(m,0)+comb(5,k)*v
        zp=mul(zp,z)
    return {k:v for k,v in out.items() if v}

def checks():
    b=Q(2,5); c=Q(18,25); fac=1+Q(2,N)
    # |kappa5(X)| <=1900 epsilon using inherited raw and centered bounds.
    raw5=Q(105)*Q(9,5)/(32*b**4*Q(3,5))+72
    central5=480+5*8*Q(11,2)+10*8**2*47*Q(1,32)**2+10*8**3*Q(4,3)*Q(1,32)**2+4*8**5*Q(1,32)**4
    third=Q(19); fourth=Q(8,25)+Q(8,N)
    j=(76+Q(30,N)+3*third*fourth/N+third**3/N**3)*fac**3/(512*c*c*Q(21,25))
    out={'saddle':10*Q(4,3)*Q(11,4)**10<2*N+1,
         'fifth_tail_rate':Q(4,5)-Q(5,16)>Q(1,3),
         'fifth_tail_decreasing':5-Q(4,5)*16<0,
         'fifth_tail_constant':48*4**5<=96*512,
         'raw_fifth':raw5<480,
         'fifth_cumulant':central5+10*Q(4,3)*80<1900,
         'fsecond':Q(8,30)-Q(2*N,2*N+1)<-Q(73,100),
         'gap_lower':Q(73,100)*(1-Q(73,200*(N+2)))>=c,
         'gap_upper':Q(1,N)+Q(1,N*N)<=s0*s0,
         'fthird':Q(160,10)+3==third,
         'fifth_polygamma':N>=1,
         'ratio_e':third*fac**2/c**2<E,
         'ratio_h':(fourth+third**2/N**2)*fac**2/c**2<H,
         'sqrt_c':Q(21,25)**2<c,
         'ratio_j':j<J,
         'negative_points':4*s0<1}
    errors={}
    for x in map(Q,(-4,-2,'-7/10','7/10',2,4)):
        P=poly(x); h=x**5-10*x**3+15*x
        out[f'leading_{x}']=not any(i<5 for i,e,f,g in P) and P.get((5,0,0,0))==h
        err=sum(abs(v)*s0**(i-5)*E**e*H**f*J**g for (i,e,f,g),v in P.items() if i>=5 and (i,e,f,g)!=(5,0,0,0))
        errors[str(x)]=float(err)
        out[f'sign_{x}']=err<abs(h)
    return out,errors

if __name__=='__main__':
    a,b=checks(); print(json.dumps({'threshold':N,'checks':a,'error_approx':b},indent=2));assert all(a.values())
