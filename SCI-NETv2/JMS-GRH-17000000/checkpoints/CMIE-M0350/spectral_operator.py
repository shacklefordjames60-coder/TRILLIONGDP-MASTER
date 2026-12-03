"""Exact geometry of the conditional diagonal operator representation."""
from fractions import Fraction as Q
from parent_verify import add,mul,scale,inv,conj,norm2
import json
ONE=(Q(1),Q(0)); J=(Q(0),Q(1))
def node(a,b):return scale(inv(mul((Q(a),Q(b)),(Q(a),Q(b)))),16)
def cayley(x):
 z=mul(J,x);return mul(add(ONE,z),inv(add(ONE,scale(z,-1))))
def bound(T):
 T=Q(T)
 if T<5:raise ValueError('scope')
 D=(T*T+Q(1,4))**2+256
 return (D+32*T)/(D-32*T)
def run(T=28):
 T=Q(T); checks=0
 for a in (T,T+1,2*T,100,1000):
  for b in (-Q(1,2),-Q(1,4),Q(0),Q(1,4),Q(1,2)):
   x=node(a,b); C=cayley(x)
   assert abs(x[1])<=16/T**3
   assert norm2(C)<=bound(T)
   assert (norm2(C)==1)==(x[1]==0)
   checks+=1
 syn=node(T+1,Q(1,2));return {'height':str(T),'exact_checks':checks,'imaginary_operator_norm_upper':str(16/T**3),'cayley_norm_squared_upper':str(bound(T)),'synthetic_node':list(map(str,syn)),'synthetic_amplifies':norm2(cayley(syn))>1,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
