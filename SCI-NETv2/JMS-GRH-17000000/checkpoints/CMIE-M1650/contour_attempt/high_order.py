"""Producer-side high-order contour certificate, exact rational geometry."""
from contour import Engine,Q,upper,dist2,winding,sub,dot,qiv
from mpmath import iv
from math import comb
import json
from pathlib import Path

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,c):return tuple(x*c for x in a)
def l1(a):return sum(map(abs,a))

def basis(n):
 # Lagrange interpolation in Bernstein basis on [0,1]
 out=[]
 for j in range(n+1):
  p=[Q(1)];d=Q(1)
  for k in range(n+1):
   if k==j:continue
   q=Q(k,n);r=[Q(0)]*(len(p)+1)
   for i,x in enumerate(p):r[i]-=q*x;r[i+1]+=x
   p=r;d*=Q(j,n)-q
  out.append([sum(p[i]*Q(comb(l,i),comb(n,i)) for i in range(l+1))/d for l in range(n+1)])
 return list(map(list,zip(*out)))
N=7;B=basis(N)
# Pair the symmetric interpolation nodes for a sharper product bound.
from math import prod
PRODUCT_BOUND=prod(max(Q(j,N)*(1-Q(j,N)),(Q(1,2)-Q(j,N))**2) for j in range(4))
def geom(a,b,pts,errors,M):
 # P interpolation of centers; bound P-chord via Bernstein coefficients.
 A,Z=pts[0],pts[-1];delta=sub(Z,A)
 control=[];eps=[]
 for l,row in enumerate(B):
  p=tuple(sum(c*v[k] for c,v in zip(row,pts)) for k in (0,1))
  control.append(l1(sub(p,add(A,mul(delta,Q(l,N))))))
  eps.append(sum(abs(c)*e for c,e in zip(row,errors)))
 # Cauchy radius 1/2; M is upper bound on Xi on all such circles.
 # All interpolation nodes lie on segment; |prod(z-z_j)| <= length^8.
 remainder=M*2**(N+1)*dot(sub(b,a),sub(b,a))**((N+1)//2)*PRODUCT_BOUND
 err=max(c+e for c,e in zip(control,eps))+remainder
 d2=dist2(A,Z)
 return err,d2,remainder,d2>err**2

def run(start=36,end=40):
 if not 36<=start<end<=108:raise ValueError("scope")
 cutoff=6 if end>80 else 5; dps=100 if end>100 else 90 if end>80 else 60
 e=Engine(end,cutoff=cutoff,dps=dps);iv.dps=dps
 # |Xi(t)| on |t-t0|=1/2, t0 on contour: |Im t|<=1,
 # shift u by i delta, use even W and e^(3u/2)<=e^(2u) for u>=0.
 delta=qiv(Q(13,10));b0=2*iv.pi/iv.sqrt(23)*iv.cos(delta);q=iv.exp(-b0)
 const=2*q*(1/b0+1/b0**2)/(1-q)**2
 records=[];poly=[];bs=[];last=None
 for j in range(start*16,end*16+1):
  t=Q(j,16);_,_,r=e.vertex((t,Q(0)));s=1 if r[0]>e.E else -1 if r[1]<-e.E else 0
  if s and last and last[1]*s==-1:
   a,b=last[0],t;sa=last[1]
   for _ in range(12):
    m=(a+b)/2;_,_,r=e.vertex((m,Q(0)));sm=1 if r[0]>e.E else -1 if r[1]<-e.E else 0
    if not sm:break
    if sm==sa:a=m
    else:b=m
   bs.append((a,b))
  if s:last=(t,s)
 def seg(a,b,depth=0):
  xs=[add(a,mul(sub(b,a),Q(j,N))) for j in range(N+1)]
  vv=[e.vertex(x) for x in xs];pts=[v[0] for v in vv];errors=[v[1] for v in vv]
  M=upper(const*iv.exp(-delta*qiv(min(a[0],b[0])-Q(1,2))))
  err,d2,rem,ok=geom(a,b,pts,errors,M)
  if not ok and depth<5:
   m=add(a,mul(sub(b,a),Q(1,2)));seg(a,m,depth+1);seg(m,b,depth+1);return
  records.append(dict(a=list(map(str,a)),b=list(map(str,b)),points=[list(map(str,p)) for p in pts],errors=list(map(str,errors)),M=str(M),error=str(err),dist2=str(d2),remainder=str(rem),passed=ok));poly.append(pts[0])
 cs=[(Q(start),-Q(1,2)),(Q(end),-Q(1,2)),(Q(end),Q(1,2)),(Q(start),Q(1,2))]
 for a,b in zip(cs,cs[1:]+cs[:1]):
  n=int(8*l1(sub(b,a)))
  for j in range(n):seg(add(a,mul(sub(b,a),Q(j,n))),add(a,mul(sub(b,a),Q(j+1,n))))
  print('side complete',len(records),flush=True)
 brackets=[]
 for a,b in bs:
  row=[]
  for t in (a,b):
   _,_,r=e.vertex((t,Q(0)));lo,hi=r[0]-e.E,r[1]+e.E
   row.append(dict(t=str(t),enclosure=[str(lo),str(hi)],sign=1 if lo>0 else -1 if hi<0 else 0))
  brackets.append(row)
 failures=sum(not r['passed'] for r in records);count=None if failures else winding(poly)
 result=dict(start=start,height=end,degree=N,quadrature_step=128 if end>100 else 96 if end>80 else 64,cutoff=cutoff,dps=dps,eta_coefficients=320 if end>100 else 256 if end>80 else 192,analytic_error=str(e.E),segments=len(records),failed=failures,winding=count,brackets=brackets,conditional_complete=count==len(brackets) and all(a['sign']*b['sign']==-1 for a,b in brackets),records=records)
 Path(f'slab-{start}-{end}.json').write_text(json.dumps(result));print({k:v for k,v in result.items() if k not in ('records','brackets')},flush=True)
if __name__=='__main__':
 import sys
 run(*map(int,sys.argv[1:]))
