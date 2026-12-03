"""Exact integer Hermitian congruence checker for centered moment coefficients."""
from fractions import Fraction as Q
from mpmath import mp
from dyadic import BITS,S
import json,sys
PBITS=1024;PS=1<<PBITS

def grid(interval):
 a,b=map(Q,interval)
 if a>b:raise ValueError('reversed interval')
 return (int((a*S).__floor__()),int((b*S).__ceil__()))
def coeff(data,m):
 a=data['coefficients'][:m]
 if len(a)!=m or any(x['n']!=j for j,x in enumerate(a)):raise ValueError('scope')
 b=[(grid(x['real']),grid(x['imag'])) for x in a]
 if b[0][1]!=(0,0):raise ValueError('non-real b0')
 return b

def proposal(data,m):
 mp.dps=450;b=coeff(data,m)
 b=[mp.mpc(mp.mpf(sum(x))/(2*S),mp.mpf(sum(y))/(2*S)) for x,y in b]
 M=mp.matrix([[b[j-k] if j>=k else mp.conj(b[k-j]) for k in range(m)] for j in range(m)])
 L=mp.cholesky(M);P=L**-1
 return [[(int(mp.nint(P[j,k].real*PS)),int(mp.nint(P[j,k].imag*PS))) if k<=j else (0,0) for k in range(m)] for j in range(m)]

def verify(data,P):
 m=len(P);b=coeff(data,m)
 if any(len(row)!=m or any(len(z)!=2 or any(type(x)!=int for x in z) for z in row) for row in P):raise ValueError('proposal shape')
 if any(P[j][j][0]<=0 or P[j][j][1] or any(tuple(z)!=(0,0) for z in P[j][j+1:]) for j in range(m)):raise ValueError('triangular proposal')
 diag=[0]*m;off=[0]*m
 for j in range(m):
  for k in range(j+1):
   re=[0]*(2*m-1);im=[0]*(2*m-1);o=m-1
   for u in range(j+1):
    a,e=P[j][u]
    for v in range(k+1):
     f,g=P[k][v];d=o+u-v
     re[d]+=a*f+e*g;im[d]+=e*f-a*g
   lr=ur=li=ui=0
   for d in range(m):
    a,e=re[o+d],im[o+d];f,g=(re[o-d],im[o-d]) if d else (0,0)
    x,y=b[d]
    for v,c1,c2 in ((x,a+f,e+g),(y,g-e,a-f)):
     lr+=c1*v[0 if c1>=0 else 1];ur+=c1*v[1 if c1>=0 else 0]
     li+=c2*v[0 if c2>=0 else 1];ui+=c2*v[1 if c2>=0 else 0]
   if j==k:
    if not li<=0<=ui:raise ValueError('non-Hermitian')
    diag[j]=lr
   else:
    v=max(abs(lr),abs(ur))+max(abs(li),abs(ui));off[j]+=v;off[k]+=v
 margins=[d-o for d,o in zip(diag,off)];den=S*PS*PS
 return {'rank':m,'proposal':P,'common_denominator':str(den),'margin_numerators':[str(x) for x in margins],'minimum_margin_display':float(Q(min(margins),den)),'conditional_pass':min(margins)>0}
if __name__=='__main__':
 import time
 data=json.load(open(sys.argv[1]));out=[]
 for m in map(int,sys.argv[2:]):
  t=time.monotonic()
  try:r=verify(data,proposal(data,m))
  except Exception as e:r={'rank':m,'conditional_pass':False,'reason':str(e)}
  out.append(r);print(m,r['conditional_pass'],r.get('minimum_margin_display'),round(time.monotonic()-t,2),file=sys.stderr,flush=True)
 print(json.dumps(out,indent=2))
