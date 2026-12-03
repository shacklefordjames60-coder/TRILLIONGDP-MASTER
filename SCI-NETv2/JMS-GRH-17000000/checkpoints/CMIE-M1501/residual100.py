"""Directed integer residual moments for 106 verified real nodes; finite model only."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
import improved_operator as op
sys.set_int_max_str_digits(0)
BITS=2048; S=1<<BITS; SCALE=625

def load(p):return json.loads(Path(p).read_text())
def outward(a,b):return (a*S).__floor__(),(b*S).__ceil__()
def mul(a,b):
 if min(*a,*b)<0:raise ValueError('positive root interval required')
 return a[0]*b[0]//S,-(-a[1]*b[1]//S)
def build(full,old,new,count=128):
 if full['scale']!=32 or len(old['rows'])!=22 or len(new['rows'])!=84 or count>len(full['scaled_power_sums']):raise ValueError('scope')
 roots=[];last=Q(0)
 for i,row in enumerate(old['rows']+new['rows'],1):
  l,u=Q(row['lower']),Q(row['upper']);sg=[]
  for a,b in row['enclosures']:
   a,b=Q(a),Q(b)
   if a>b:raise ValueError('enclosure')
   sg.append(1 if a>0 else -1 if b<0 else 0)
  if row['index']!=i or not last<l<u<100 or sg!=row['signs'] or sg[0]*sg[1]!=-1:raise ValueError('root')
  last=u;roots.append(outward(16/u**2,16/l**2))
 y=[(SCALE*l,SCALE*u) for l,u in roots];v=roots[:];h=[]
 for k,(a,b) in enumerate(full['scaled_power_sums'][:count]):
  a,b=outward(Q(a)*Q(625,2)**k/2,Q(b)*Q(625,2)**k/2)
  h.append((Q(a-sum(u for l,u in v),S),Q(b-sum(l for l,u in v),S)))
  v=[mul(p,x) for p,x in zip(v,y)]
 # |x|/Re(x) <= (a^2+b^2)/(a^2-b^2) <= 40001/39999.
 return h,h[0][1]*Q(40001,39999)

def run(ranks=(24,32,36,40,44)):
 h,mass=build(load('fresh-320.json'),load('deep-brackets.json'),{'rows':load('refined-48.json')['rows']+load('refined-64.json')['rows']+load('refined-64-80.json')['rows']+load('refined-80-96.json')['rows']+load('refined-96-100.json')['rows']})
 out=dict(known_removed=106,scale='y=625x, weight x',moments=[list(map(str,v)) for v in h],mass_upper=str(mass),mass_display=float(mass),results=[],conditional=True)
 for m in ranks:
  for kind in ('H0','H1','H0-H1'):
   try:r=op.verify(h,kind,op.propose(h,m,kind))
   except (ValueError,ZeroDivisionError) as e:r=dict(rank=m,kind=kind,conditional_pass=False,reason=str(e))
   out['results'].append(r);print(m,kind,r['conditional_pass'],r.get('minimum_margin'),flush=True)
   Path('residual100-results.json').write_text(json.dumps(out,indent=2))
 return out
if __name__=='__main__':run(tuple(map(int,sys.argv[1:])) or (24,32,36,40,44))
