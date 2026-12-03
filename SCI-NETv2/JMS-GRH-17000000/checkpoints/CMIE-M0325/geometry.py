"""Exact geometric consequences of a conditional height T zero certificate."""
from fractions import Fraction as Q
from parent_verify import add,mul,scale,inv,conj,norm2
import json
O=(Q(1),Q(0)); J=(Q(0),Q(1))
def sub(a,b):return add(a,scale(b,-1))
def pole(a,b):
    q=scale(mul((Q(a),Q(b)),(Q(a),Q(b))),Q(1,16))
    return mul(sub(q,J),inv(add(q,J)))
def limits(T):
    T=Q(T)
    if T<5:raise ValueError('scope')
    D=T*T-Q(1,4); d=16/T**3
    return {'T':str(T),'probes':(T-Q(65,4)/T).__floor__(),'growth_upper':str((1+d)/(1-d)),'radius_lower':str((1-d)/(1+d)),'bernstein_upper':str(1+8/(T*T*(T*T-16))),'cap_radius':str(32/D),'radial_depth_over_minus_imag':str(2*T/D),'horizontal_depth_over_minus_imag':str((T+16)/D),'radial_depth_squared_upper':str(64*T/D**2)}
def run(T=28):
    l=limits(T); c=0
    for a in (T,T+1,32,40,100,1000):
        for b in (Q(1,2),Q(1,4),Q(1,100),Q(0)):
            if a<T:continue
            z=pole(a,b);p,y=z;assert y<0
            assert norm2(sub(O,z))<=Q(l['cap_radius'])**2
            assert 0<=1-norm2(z)<=(-y)*Q(l['radial_depth_over_minus_imag'])
            assert 0<1-p<=(-y)*Q(l['horizontal_depth_over_minus_imag'])
            assert 1-norm2(z)<=Q(l['radial_depth_squared_upper'])
            c+=1
    return {'geometry_checks':c,'height24':limits(24),'height28':l,'synthetic_pole_t29_plus_i_over2':list(map(str,pole(29,Q(1,2)))),'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
