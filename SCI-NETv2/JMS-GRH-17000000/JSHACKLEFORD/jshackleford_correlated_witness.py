from fractions import Fraction as Q
from math import isqrt,factorial
from collections import Counter
from pathlib import Path
import json
C=22500; K=3000; n0=10**23; m0=3*10**11; L=Q(273,100); a=Q(21,10); w=Q(29,20); h=Q(1,100000)
assert Q(C,K)>L**2 and isqrt(n0)>=m0
assert L*m0*(1-h)>Q(11,4)**27
# log log(t) <= log(t)/8 for log(t)>=27, via exp(27/8)>27.
assert sum(Q(27,8)**i/factorial(i) for i in range(12))>27
assert Q(1038,10000)+Q(2573,80000)+Q(93675,270000)<Q(484,1000)
assert Q(484,1000)*(1+h/27)<Q(485,1000)
assert (1-Q(2,27)-2*h/27)/Q(44,7)>Q(147,1000)
assert 2*w*Q(147,1000)-Q(97,100)/L>Q(7,100)
assert (1+h/27)/6+Q(97,100)/L<Q(53,100)
assert 1+6/L<4
assert a*(2+a/m0)/(1-a/m0)**3<Q(4201,1000)
assert w*(2+w/m0)/(1-w/m0)**3<Q(2901,1000)
assert Q(2*K)/(1-a/m0)**5<6001
phase=Q((m0+1)**2,m0)/L*(Q(4201,1000*m0)+Q(6001,m0*m0));wp=Q((m0+1)**2,m0)/L*(Q(2901,1000*m0)+Q(6001,m0*m0))
assert phase<Q(31,20) and wp<Q(107,100)
x=Q(107,100); assert 1-x*x/2+x**4/24-x**6/720>Q(12,25)
vl=(1+w/m0)**-2;vh=(1-w/m0)**-2
assert L**2*(m0-w)**2>7*(m0+1)**2
assert Q((m0+1)**2)*max(1-vl,vh-1)**2/(2*vl**2)<Q(421,100)
assert Q(n0,7*n0-1)<Q(15,100)
assert Q(K,2)*(vh**2-1)<Q(1,100) and Q(K*K,n0)*vh**3/(3*(1-Q(K,n0)*vh))<Q(1,100)
assert Q(421+15+2,100)<Q(44,10)
assert (2+h)**2/(2*(1+h)**4)>Q(199,100)
penalty=K*(Q(1,2)-Q(4999,10000)/(1+h)**4);assert penalty<Q(37,100)
assert Q(199,100)*a*a-Q(44,10)-Q(37,100)>4
assert Q(199,100)*((a+1)**2-a*a)>10
assert Q(2**10,2**10-1)<Q(101,100)
assert sum(Q(1,factorial(i)) for i in range(6))>Q(19,7)
assert m0>=8*10**10 and Q(n0,8*10**10)-1505>100
ratio=Q(25,12)*(2*Q(53,100)/Q(7,100)*Q(101,100)*Q(7,19)**4+400*Q(1,2**100));assert ratio<1
# Exact height and correlated witness parameter. No individual zero evaluated.
H=3000175332800; q=Q(C,H*H); d=Q(1,10**9); A=1+d; Z=1+2*d;r=1-3*d
lo=isqrt((Q(H*H)/Z-Q(1,4)).numerator//(Q(H*H)/Z-Q(1,4)).denominator)+1
hi=isqrt((Q(H*H)/A-Q(1,4)).numerator//(Q(H*H)/A-Q(1,4)).denominator)
assert H//2<lo<hi<H and hi-lo>7*(2*42+22)
assert A<=Q(H*H)/(hi*hi+Q(1,4))<=Q(H*H)/(lo*lo+Q(1,4))<=Z
assert 1/(A*q/11250)<2**83
# log(a)-r*(a/(1-a*q)-1) >= delta*(1-r)-delta^2/2 - Z^2*q/(1-Z*q)
# delta in [d,2d], so (3d-delta/2)*delta >=2d^2.
loss=2*d*d-Z*Z*q/(1-Z*q);assert loss>Q(1,10**18) and 10**20*loss>83
S=int(r/q);J=K*S-1;assert n0<2500*399960000000000000000-1;assert J*J<=K*(S*(J-1)+1)
checks=Counter()
for i in range(2001):
 t=1+Q(i-1000,1000)*h;v=1/t**2
 assert (v-1)**2/(2*max(1,v))>=Q(199,100)*(t-1)**2;checks['loss']+=1
 assert K*(Q(1,2)-Q(4999,10000)*v*v)<Q(37,100);checks['damping']+=1
for i in range(1001):
 delta=d*(1+Q(i,1000));z=1+delta
 assert delta-delta*delta/2-r*(z/(1-z*q)-1)>=loss;checks['correlated_witness']+=1
for n in list(range(n0,n0+257))+[10**24,J]:
 m=isqrt(n);v0=(1+w/m)**-2;v1=(1-w/m)**-2
 assert Q((m+1)**2,m)/L*(Q(4201,1000*m)+Q(6001,m*m))<Q(31,20);checks['phase']+=1
 assert n*max(1-v0,v1-1)**2/(2*v0*v0)<Q(421,100);checks['witness']+=1
for j in [n0,J//2,J-2,J-1]:assert (j+1)**2<=K*(S*j+1);checks['overlap']+=1
out=dict(classification='PROPOSED_ANALYTICAL_PENDING_REVIEW_NOT_RH_PROOF',K=K,n_min=n0,H=H,interval=[lo,hi],wedge_slope=S,full_rows=J,phase=float(phase),witness_phase=float(wp),exterior_ratio=float(ratio),witness_loss=str(loss),checks=dict(checks),sample_checks=sum(checks.values()))
p=Path(__file__).resolve().parent.parent/'evidence/correlated_witness.json';p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
