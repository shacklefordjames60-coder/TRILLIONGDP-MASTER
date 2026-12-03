"""Exact strip geometry and Chebyshev-moment tests. Not a universal proof."""
from fractions import Fraction as Q
from math import comb,isqrt
import json,sys
sys.set_int_max_str_digits(0)
RHO=Q(641,500); A=(RHO+1/RHO)/2; B=(RHO-1/RHO)/2
# polynomial in P=a^2/1024-1, q=b^2/1024, using dictionaries

def add(a,b):
 c=a.copy()
 for k,v in b.items(): c[k]=c.get(k,Q(0))+v
 return c

def scale(a,s):return {k:v*s for k,v in a.items()}
def mul(a,b):
 c={}
 for (i,j),v in a.items():
  for (k,l),w in b.items(): c[i+k,j+l]=c.get((i+k,j+l),Q(0))+v*w
 return c

def geometry():
 p={(0,0):Q(1),(1,0):Q(1)};q={(0,1):Q(1)};pq=add(p,q);s=mul(pq,pq);v=add(s,scale(add(p,scale(q,-1)),-2));f=add(add(mul(s,s),scale(mul(v,v),-1/A**2)),scale(mul(p,q),-16/B**2))
 lower=[sum((c if j==0 else min(0,c)*Q(1,4096)**j for (k,j),c in f.items() if k==i),Q(0)) for i in range(5)]
 if min(lower)<=0:raise ValueError('ellipse not certified')
 return lower

def bound(U,N,negative=False):
 U=Q(U)
 if U<=0 or N<1 or (not negative and U>=64):raise ValueError('scope')
 a=1+128/U if negative else 128/U-1;v=(a*a-1)*(1<<160);w=a+Q(isqrt(v.__floor__()),1<<80)
 if w<=RHO:raise ValueError('pole not separated from ellipse')
 return Q(7,5)*(RHO**N+RHO**(-N))/((1 if negative else 1-U/64)*(w**N-w**(-N)))

def polys(N):
 # T_n(2y-1), exact integer polynomial coefficients.
 a=[1];b=[-1,2];yield a
 for n in range(1,N+1):
  yield b
  c=[0]*(len(b)+1)
  for j,x in enumerate(b):c[j]-=2*x;c[j+1]+=4*x
  for j,x in enumerate(a):c[j]-=x
  a,b=b,c

def linear(p,h):
 return tuple(sum((c*h[j][s if c>=0 else 1-s] for j,c in enumerate(p)),Q(0)) for s in (0,1))

def sweep(data):
 h=[tuple(map(Q,row)) for row in data['moments']];out=[]
 if not h or h[0][0]<=0:raise ValueError('mass')
 for n,p in enumerate(polys(len(h)-1)):
  lo,hi=linear(p,h); status='PASS' if max(abs(lo),abs(hi))<h[0][0] else 'VIOLATION' if lo>h[0][1] or hi<-h[0][1] else 'INCONCLUSIVE'
  if n==0:status='IDENTITY'
  out.append({'n':n,'interval':[str(lo),str(hi)],'width_display':float(hi-lo),'mid_display':float((hi+lo)/2),'status':status})
 prefix=0
 for r in out[1:]:
  if r['status']!='PASS':break
  prefix=r['n']
 return {'rows':out,'consecutive':prefix,'passes':sum(r['status']=='PASS' for r in out),'violations':sum(r['status']=='VIOLATION' for r in out),'universal':'OPEN'}

# Gaussian rational arithmetic for synthetic exact negative control.
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def ca(a,b):return (a[0]+b[0],a[1]+b[1])
def cs(a,s):return (a[0]*s,a[1]*s)
def synthetic():
 # actual strip-compatible synthetic t=33+i/2 (not Hecke zeros)
 t=(Q(33),Q(1,2));t2=cm(t,t);den=t2[0]**2+t2[1]**2;x=(16*t2[0]/den,-16*t2[1]/den);v=ca(cs(x,128),(Q(-1),Q(0)))
 a=(Q(1),Q(0));b=v;mass=2*x[0];rows=[]
 for n in range(1,151):
  val=2*cm(x,b)[0]
  if abs(val)>mass:return {'first_violation':n,'value':str(val),'mass':str(mass),'display':float(val),'synthetic_only':True}
  a,b=b,ca(cs(cm(v,b),2),cs(a,-1))
 raise ValueError('negative control not detected')
if __name__=='__main__':
 if sys.argv[1]=='sweep':out=sweep(json.load(open(sys.argv[2])))
 else:
  N=int(sys.argv[2]);out={'rho':str(RHO),'positive_geometry_coefficients':[str(x) for x in geometry()],'N':N,'disk':[{'U':u,'upper':str(bound(u,N)),'display':float(bound(u,N))} for u in (8,16,32,48,56,60,62)],'negative':[{'u':-u,'upper':str(bound(u,N,True)),'display':float(bound(u,N,True))} for u in (16,64,128,256,512,1024)],'synthetic':synthetic()}
 print(json.dumps(out,indent=2))
