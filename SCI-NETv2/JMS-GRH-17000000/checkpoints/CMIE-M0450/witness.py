"""Exact rational synthetic Hankel-obstruction witness. No actual zero inference."""
from fractions import Fraction as Q
import json
Z=(Q(0),Q(0)); ONE=(Q(1),Q(0)); I=(Q(0),Q(1))
def c(a=0,b=0):return Q(a),Q(b)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def div(a,b):
 d=b[0]**2+b[1]**2
 if not d:raise ValueError('zero denominator')
 r=mul(a,conj(b));return r[0]/d,r[1]/d
def power(a,n):
 if n<0:return power(div(ONE,a),-n)
 out=ONE
 while n:
  if n&1:out=mul(out,a)
  a=mul(a,a);n//=2
 return out
def polmul(a,b):
 out=[Z]*(len(a)+len(b)-1)
 for j,x in enumerate(a):
  for k,y in enumerate(b):out[j+k]=add(out[j+k],mul(x,y))
 return out
def poladd(a,b):return [add(a[j] if j<len(a) else Z,b[j] if j<len(b) else Z) for j in range(max(len(a),len(b)))]
def polyval(p,x):
 r=Z
 for a in reversed(p):r=add(mul(r,x),a)
 return r
def lagrange(nodes,x):
 if len(set(nodes))!=len(nodes) or x not in nodes:raise ValueError('distinct nodes required')
 p=[ONE]
 for y in nodes:
  if y!=x:p=polmul(p,[div(neg(y),add(x,neg(y))),div(ONE,add(x,neg(y)))])
 return p
def l1(a):return abs(a[0])+abs(a[1])
def run():
 # All nodes are synthetic. Known outside radius r, plus a small real tail.
 x=div(c(16),power(c(20,Q(1,2)),2));y=conj(x)
 high=[c(Q(3,5)),c(Q(1,4)),x,y];tail=[c(Q(1,1000)),c(Q(1,2000))];r=Q(1,1000);S=Q(2,1000)
 assert x[0]>r and sum(l1(a) for a in tail)<=S
 L=lagrange(high,x);M=lagrange(high,y)
 C=sum(l1(a)*r**j for j,a in enumerate(L))+sum(l1(a)*r**j for j,a in enumerate(M))
 n=0
 while S*C*C*(r/x[0])**(2*n)>=2*x[0]:
  n+=1
  if n>10000:raise ValueError('budget')
 v=mul(I,power(x,-n));w=conj(v)
 q=poladd([mul(v,a) for a in L],[mul(w,a) for a in M]);p=[Z]*n+q
 assert all(a[1]==0 for a in p)
 vals=[polyval(p,a) for a in high];assert vals==[Z,Z,I,neg(I)]
 allnodes=high+tail;total=Z
 for a in allnodes:total=add(total,mul(a,power(polyval(p,a),2)))
 h=[]
 for k in range(2*len(p)-1):
  s=Z
  for a in allnodes:s=add(s,power(a,k+1))
  assert s[1]==0;h.append(s[0])
 qform=sum(a[0]*b[0]*h[j+k] for j,a in enumerate(p) for k,b in enumerate(p))
 assert total==(qform,Q(0)) and qform<0
 ub=-2*x[0]+S*C*C*(r/x[0])**(2*n);assert qform<=ub<0
 return {'classification':'SYNTHETIC_NOT_HECKE_EVIDENCE','nodes':[[str(a),str(b)] for a,b in allnodes],'tail_radius':str(r),'tail_mass_bound':str(S),'damping_power':n,'polynomial_degree':len(p)-1,'matrix_rank':len(p),'coefficients':[str(a[0]) for a in p],'interpolation_values':[[str(a),str(b)] for a,b in vals],'quadratic_form':str(qform),'quadratic_form_display':float(qform),'negative_upper_bound':str(ub),'negative_upper_bound_display':float(ub),'identity_verified':True,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
