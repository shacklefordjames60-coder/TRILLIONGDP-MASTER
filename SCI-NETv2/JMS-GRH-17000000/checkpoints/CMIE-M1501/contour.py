from fractions import Fraction as Q
from functools import lru_cache
from mpmath import iv
from zero_replay import coeff,qiv,sign
from refine import exact,enc
import json,sys

def bounds(x):return tuple(map(exact,x._mpi_))
def upper(x):return bounds(x)[1]
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dist2(a,b):
 d=sub(b,a);n=dot(d,d)
 if not n or dot(a,d)>=0:return dot(a,a)
 if dot(b,d)<=0:return dot(b,b)
 return cross(a,b)**2/n

def winding(poly):
 n=0
 for a,b in zip(poly,poly[1:]+poly[:1]):
  if not dist2(a,b):raise ValueError('origin crossing')
  if a[1]<=0<b[1] and cross(a,b)>0:n+=1
  if b[1]<=0<a[1] and cross(a,b)<0:n-=1
 return n

class Engine:
 def __init__(self,T=18,cutoff=4,dps=50):
  if type(T)!=int or not 1<=T<=108:raise ValueError('scope')
  iv.dps=dps;self.T=T;c=2*iv.pi/iv.sqrt(23);h=iv.mpf(1)/(128 if T>100 else 96 if T>80 else 64);a=iv.mpf(1)/2;L=cutoff;N=320 if T>100 else 256 if T>80 else 192;A=coeff(N);self.nodes=[]
  for j in range((128 if T>100 else 96 if T>80 else 64)*L+1):
   u=h*j;q=iv.exp(-c*iv.exp(u));v=iv.mpf(0)
   for k in reversed(A):v=v*q+k
   e=(q**(N+1)*(N+1-N*q)/(1-q)**2).b
   w=2*iv.exp(u/2)*(v+iv.mpf([-e,e]))*h
   if j==0:w/=2
   self.nodes.append((u,w))
  b=c*iv.cos(a);B=2*iv.exp(T*a)*iv.exp(-b)/(b*(1-iv.exp(-b))**2)
  self.E=upper(2*B/(iv.exp(2*iv.pi*a/h)-1)+2*iv.exp(-c*iv.exp(L))/c)
  self.delta=qiv(Q(13,10));b=c*iv.cos(self.delta);q=iv.exp(-b)
  self.C=2*(1+self.delta**2)*q*(1/b+2/b**2+2/b**3)/(1-q)**2
 @lru_cache(None)
 def trig(self,x):
  x=qiv(x);return [(iv.cos(x*u),iv.sin(x*u)) for u,w in self.nodes]
 @lru_cache(None)
 def hyper(self,y):
  y=qiv(y);out=[]
  for u,w in self.nodes:
   ep=iv.exp(y*u);en=iv.exp(-y*u);out.append((w*(ep+en)/2,w*(ep-en)/2))
  return out
 @lru_cache(None)
 def vertex(self,p):
  x,y=p;re=iv.mpf(0);im=iv.mpf(0)
  for (cs,sn),(ch,sh) in zip(self.trig(x),self.hyper(abs(y))):
   re+=cs*ch
   if y:im-=sn*sh
  if y<0:im=-im
  r=bounds(re);i=bounds(im);z=((r[0]+r[1])/2,(i[0]+i[1])/2)
  return z,(r[1]-r[0]+i[1]-i[0])/2+self.E,r
 def run(self,brackets,maxdepth=12,start=0):
  T=Q(self.T);R=Q(1,2);start=Q(start);corners=[(start,-R),(T,-R),(T,R),(start,R)];records=[];poly=[]
  def seg(a,b,depth=0):
   pa,ea,_=self.vertex(a);pb,eb,_=self.vertex(b);d=sub(b,a)
   m2=upper(self.C*iv.exp(-self.delta*qiv(min(a[0],b[0]))));err=max(ea,eb)+m2*dot(d,d)/8;dist=dist2(pa,pb);ok=dist>err**2
   if not ok and depth<maxdepth and dist>max(ea,eb)**2:
    m=tuple((x+y)/2 for x,y in zip(a,b));seg(a,m,depth+1);seg(m,b,depth+1);return
   records.append({'a':list(map(str,a)),'b':list(map(str,b)),'pa':list(map(str,pa)),'pb':list(map(str,pb)),'ea':str(ea),'eb':str(eb),'m2':str(m2),'error':str(err),'dist2':str(dist),'pass':ok});poly.append(pa)
  for a,b in zip(corners,corners[1:]+corners[:1]):
   d=sub(b,a);n=int(4*(abs(d[0])+abs(d[1])))
   for j in range(n):seg(tuple(a[k]+d[k]*Q(j,n) for k in range(2)),tuple(a[k]+d[k]*Q(j+1,n) for k in range(2)))
  fails=sum(not r['pass'] for r in records);count=None if fails else winding(poly);bs=[];last=start
  for a,b in brackets:
   a,b=Q(a),Q(b)
   if not last<a<b<T:raise ValueError('bad brackets')
   last=b;row=[]
   for t in (a,b):
    _,_,r=self.vertex((t,Q(0)));r=(r[0]-self.E,r[1]+self.E);s=1 if r[0]>0 else -1 if r[1]<0 else 0;row.append({'t':str(t),'sign':s,'enclosure':list(map(str,r))})
   bs.append(row)
  complete=count==len(bs) and all(r[0]['sign']*r[1]['sign']==-1 for r in bs)
  return {'start':str(start),'height':self.T,'step_denominator':32,'cutoff':4,'coefficients':128,'dps':50,'analytic_error':str(self.E),'segments':len(records),'failed_segments':fails,'winding':count,'brackets':bs,'conditional_complete':complete,'records':records,'certified_artifacts':0}
if __name__=='__main__':
 parent=json.load(open('parent-reconciliation.json'));T=int(sys.argv[1]) if len(sys.argv)>1 else 18
 bs=[(r['a'],r['b']) for r in parent['refined_brackets'] if Q(r['b'])<T];print(json.dumps(Engine(T).run(bs),indent=2))
