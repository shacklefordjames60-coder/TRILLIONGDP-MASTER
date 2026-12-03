"""Producer-side exact algebraic checks; synthetic nodes are not Hecke zeros."""
from fractions import Fraction as Q
from math import comb
from parent_verify import add,mul,scale,inv,conj,norm2,power
import json
I=(Q(0),Q(1)); ONE=(Q(1),Q(0)); ZERO=(Q(0),Q(0))
def sub(a,b):return add(a,scale(b,-1))
def div(a,b):return mul(a,inv(b))
def summ(xs):
    out=ZERO
    for x in xs:out=add(out,x)
    return out

def cayley(x): return div(add(ONE,mul(I,x)),sub(ONE,mul(I,x)))
def weight(x): return div(x,sub(ONE,mul(I,x)))
def coefficient(xs,N):
    return summ(mul(weight(x),power(cayley(x),N)) for x in xs)
def deriv_coeff(xs,j): return summ(power(weight(x),j+1) for x in xs)
def from_derivatives(xs,N):
    return summ(scale(mul(power(scale(I,2),j),deriv_coeff(xs,j)),comb(N,j)) for j in range(N+1))
def H(xs,u): return summ(div(x,sub(ONE,mul(x,u))) for x in xs)
def generating(xs,z):return summ(div(weight(x),sub(ONE,mul(z,cayley(x)))) for x in xs)
def resolvent(xs,z):return div(H(xs,div(mul(I,add(ONE,z)),sub(ONE,z))),sub(ONE,z))
def node(a,b):return inv(scale(power((Q(a),Q(b)),2),Q(1,16)))
def cutoff(T):
    T=Q(T)
    if T<5:raise ValueError('height must be >=5')
    d=16/T**3
    return {'height':str(T),'probe_count':max(0,(T-Q(65,4)/T).__floor__()),'bernstein_growth_upper':str(1+8/(T*T*(T*T-16))),'cayley_growth_upper':str((1+d)/(1-d)),'cayley_radius_lower':str((1-d)/(1+d)),'possible_interior_pole_cap_radius':str(Q(32)/(T*T-Q(1,4)))}
def run():
    xs=[(Q(16,25),Q(0)),node(25,Q(1,2)),node(25,Q(-1,2)),node(40,Q(1,100)),node(40,Q(-1,100))]
    sign_checks=0
    for a in (5,19,24,25,40,100,1000):
        for b in (Q(-1,2),Q(-1,100),Q(0),Q(1,100),Q(1,2)):
            x=node(a,b); y=cayley(x)
            assert (norm2(y)>1)==(x[1]<0)
            assert (norm2(y)==1)==(x[1]==0)
            assert norm2(y)==((1-x[1])**2+x[0]**2)/((1+x[1])**2+x[0]**2)
            if a>=24:
                c=cutoff(24); assert norm2(y)<=Q(c['cayley_growth_upper'])**2
                if x[1]<0: assert norm2(sub(ONE,inv(y)))<=Q(c['possible_interior_pole_cap_radius'])**2
            sign_checks+=1
    cases=[xs,xs[:1],xs+xs[1:3],list(reversed(xs))]
    dc=0;rc=0
    for nodes in cases:
        for N in range(17):
            assert coefficient(nodes,N)==from_derivatives(nodes,N);dc+=1
        for z in (ZERO,(Q(1,4),Q(1,5)),(Q(-1,3),Q(1,6)),(Q(0),Q(-1,4)),(Q(1,2),Q(0))):
            assert generating(nodes,z)==resolvent(nodes,z);rc+=1
    assert norm2(cayley(xs[1]))>1 and norm2(inv(cayley(xs[1])))<1
    # Euler convergence on |z|<=1/2: y>=1/3, p<=4/3,
    # hence p<16*y*y-1/64 -> Im(sqrt(u))>1/8.
    margin=16*Q(1,3)**2-Q(1,64)-Q(4,3)
    assert margin>0
    return {'synthetic_sign_geometry_checks':sign_checks,'synthetic_derivative_identity_checks':dc,'synthetic_resolvent_checks':rc,'synthetic_nonreal_pole_detected':True,'synthetic_pole_radius_squared':str(norm2(inv(cayley(xs[1])))),'height_comparison':[cutoff(t) for t in (18,24,32,64,128)],'euler_disk_radius':'1/2','euler_disk_parabola_margin':str(margin),'universal_hecke23':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
