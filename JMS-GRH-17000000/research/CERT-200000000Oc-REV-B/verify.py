from fractions import Fraction as F
from math import comb,ceil,factorial
from pathlib import Path
import hashlib,zipfile,json,itertools
P=Path(__file__).resolve().parent
checks=0
def ck(v):
 global checks
 assert v
 checks+=1
with zipfile.ZipFile(P.parent/'JShackleford_CERT_200000000Oc.zip') as z:
 ck(z.testzip() is None)
 manifest=z.read('SHA256SUMS').decode().splitlines()
 for row in manifest:
  h,n=row.split();ck(hashlib.sha256(z.read(n)).hexdigest()==h)
 old=json.loads(z.read('results.json')); rows=json.loads(z.read('configurations.json'))

def weights(z,q):
 c=z/(1-z);C=c**q;D=(1-z)**(-q)
 left=[1-(-1)**q*C]
 for k in range(1,q):left.append(z*left[-1]-C*(-1)**(q-k)*comb(q,k))
 right=[F(0)]*q;right[-1]=-D*(-1)**q
 for k in range(q-1,0,-1):right[k-1]=z*right[k]-D*(-1)**k*comb(q,k)
 return left,right
for z,q in itertools.product([F(-1),F(-2,3),F(0),F(1,2),F(9,10),F(999,1000)],range(1,33)):
 l,r=weights(z,q)
 for k in range(q):
  ck(l[k]==sum(z**j/(1-z)**(j+1)*(-1)**(j-k)*comb(j,k) for j in range(k,q)))
  ck(r[k]==sum(F((-1)**k*comb(j,k),1)/(1-z)**(j+1) for j in range(k,q)))
 L=2*q+3; f=[F(k,L)**3+F(k%3,7) for k in range(L)]
 val=sum(l[k]*f[k]-z**L*r[k]*f[L-1-k] for k in range(q));d=f
 for j in range(q):d=[y-x for x,y in zip(d,d[1:])]
 rem=(z/(1-z))**q*sum(z**k*v for k,v in enumerate(d))
 ck(val+rem==sum(z**k*v for k,v in enumerate(f)))
# Recheck every inherited admissible endpoint error, without relying on rounded JSON.
for x in rows:
 if x['method']!='endpoint':continue
 j,b,ae,ge,q=(x[k] for k in ('j','b','a_exp','g_exp','q'))
 r=F(1,2**b);a=F(2)**ae;g=F(1,2**ge);L=2**(j-b)
 C=F(3100000000000)*r*r*a*(1+a)/(1-r*(1+a));B=2*3**ceil(C)
 ck(F(256*B*factorial(q),1)/(a*L*g)**q<=F(1,2**46))
 ck(q<L and r*(1+a)<1)
 # Input conditioning: with exact weights and powers, total weight norm <=2*(2/g)^q.
 amp=2**(1+q*(ge+1));bits=57+q*(ge+1)
 ck(F(256*amp,2**bits)<=F(1,2**48))
 x['input_bits']=bits
 x['linear_unit']=16*q+32
 x['fallback_unit']=(x['ops']-x['fast']*x['endpoint_unit'])//x['bad'] if x['bad'] else 0
 if x['bad']:ck(x['fallback_unit']*x['bad']==x['ops']-x['fast']*x['endpoint_unit'])
# For each fixed j,b,guard choose lowest q then lower analytic error; fallback same.
summary={};all_candidates=0
for price in (0,10,100,1000):
 items=[];single_items=[]
 for j in range(27,41):
  band=[x for x in rows if x['j']==j]; cand=[];single=[]
  for x in band:
   if x['method']!='endpoint':
    plan=dict(j=j,method=x['method'],cost=x['ops'],endpoints=0,input_bits=0)
    cand.append(plan);single.append(plan)
  groups={}
  for x in band:
   if x['method']=='endpoint':
    key=(x['b'],x['g_exp']); prev=groups.get(key)
    if prev is None or (x['q'],x['err'])<(prev['q'],prev['err']):groups[key]=x
  for b in sorted({k[0] for k in groups}):
   tiers=[groups[b,ge] for ge in range(4,11) if (b,ge) in groups]
   for m in range(1,len(tiers)+1):
    for chain in itertools.combinations(tiers,m):
     units=[x['linear_unit']+2*x['q']*price for x in chain]
     # No work on a failed guard other than guard check (not in proxy). All tiers share same partition.
     cnt=chain[0]['blocks']; bad=[x['bad'] for x in chain]; qs=[x['q'] for x in chain]
     ck(all(x['blocks']==cnt for x in chain))
     ck(all(a>=b for a,b in zip(bad,bad[1:])))
     cf=chain[-1]['fallback_unit']; u=units+[cf]
     cost=cnt*u[0]+sum(B*max(0,v-w) for B,w,v in zip(bad,u,u[1:]))
     ep=cnt*2*qs[0]+sum(B*max(0,2*(v-w)) for B,w,v in zip(bad,qs,qs[1:]))
     plan=dict(j=j,method='linear_endpoint',b=b,cost=cost,endpoints=ep,input_bits=max(x['input_bits'] for x in chain),tiers=[{k:x[k] for k in ('g_exp','q','a_exp','bad','linear_unit','err','input_bits')} for x in chain],fallback_unit=cf,blocks=cnt)
     cand.append(plan)
     if m==1:single.append(plan)
  all_candidates+=len(cand)
  items.append(min(cand,key=lambda p:p['cost']));single_items.append(min(single,key=lambda p:p['cost']))
 def aggregate(items):return dict(cost=2**27-1+sum(p['cost'] for p in items),endpoint_upper=sum(p['endpoints'] for p in items),max_input_bits=max(p['input_bits'] for p in items),bands=items)
 summary[str(price)]=dict(multitier=aggregate(items),single=aggregate(single_items),parent_cost=old['summaries'][str(price)]['penalized_ops'])
res=dict(checks=checks,manifest_entries=len(manifest),configurations=len(rows),candidate_evaluations=all_candidates,summary=summary)
(P/'results.json').write_text(json.dumps(res,indent=2)+'\n')
print('PASS',checks,'candidate evaluations',all_candidates)
for k,v in summary.items():print(k,v['parent_cost'],{x:y for x,y in v['multitier'].items() if x!='bands'},'single',v['single']['cost'])
