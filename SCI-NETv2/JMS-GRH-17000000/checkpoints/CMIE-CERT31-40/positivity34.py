"""Exact interval solid Toeplitz minors; no all-order claim."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent
S=10**180

def require(ok,msg):
 if not ok:raise ValueError(msg)
def intervals(paths):
 blocks=[json.loads(Path(p).read_text()) for p in paths]
 require(len(blocks)==2 and len(blocks[0]['moments'])==len(blocks[1]['moments']),'block length')
 b=[]
 for k,(a,c) in enumerate(zip(*(z['moments'] for z in blocks))):
  l,h=map(Q,a);u,v=map(Q,c);L,H=max(l,u),min(h,v);require(0<L<=H,'bad interval');f=factorial(2*k);b.append((L/f,H/f))
 return b

def det(a):
 a=[list(x) for x in a];n=len(a);prev=1;sign=1
 for k in range(n-1):
  if a[k][k]==0:
   p=next((i for i in range(k+1,n) if a[i][k]),None)
   if p is None:return 0
   a[k],a[p]=a[p],a[k];sign=-sign
  p=a[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    q,rem=divmod(a[i][j]*p-a[i][k]*a[k][j],prev);require(rem==0,'nonexact Bareiss');a[i][j]=q
   a[i][k]=0
  prev=p
 return sign*a[-1][-1]

def interval_det(a):
 # Each integer-scaled entry is within radius e of its integer midpoint.
 # By a telescoping product bound, det error <= r! ((M+e)^r-M^r).
 n=len(a);mid=[[(l+h)//2 for l,h in row] for row in a];M=max(abs(v) for row in mid for v in row);e=max(max(v-l,h-v) for row,m in zip(a,mid) for (l,h),v in zip(row,m));d=det(mid);err=factorial(n)*((M+e)**n-M**n)
 return d-err,d+err

def solid(b,n,r):
 require(0<=n and n+r-1<len(b),'out of range')
 base=sum(b[n])/2;ratio=(sum(b[n+1])/2)/base
 vals={}
 for j in range(1-r,r):
  if n+j<0:vals[j]=(0,0);continue
  l,h=b[n+j];c=base*ratio**j;lo=l*S/c;hi=h*S/c
  vals[j]=(lo.numerator//lo.denominator,-(-hi.numerator//hi.denominator))
 return interval_det([[vals[j-i] for j in range(r)] for i in range(r)])

def run(b,orders):
 out=[]
 for r in orders:
  counts={'order':r,'attempted':0,'strict_positive':0,'strict_negative':0,'inconclusive':0,'exceptions':[]}
  for n in range(len(b)-r+1):
   l,h=solid(b,n,r);counts['attempted']+=1
   key='strict_positive' if l>0 else 'strict_negative' if h<0 else 'inconclusive';counts[key]+=1
   if key!='strict_positive':counts['exceptions'].append({'offset':n,'status':key})
  out.append(counts);print(counts,flush=True)
 return out
if __name__=='__main__':
 p=Path(sys.argv[1]);K=int(sys.argv[2]);b=intervals([p/f'moments-{g}-{K}.json' for g in (1024,2048)])
 out=run(b,range(3,9));(R/'solid-minors.json').write_text(json.dumps({'input_max_index':K,'method':'exact scaled integer interval determinant, contiguous Toeplitz rows/columns only','results':out,'all_order_claim':False},indent=2)+'\n')
