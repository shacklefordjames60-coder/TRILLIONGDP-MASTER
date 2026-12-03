"""Separate quadrature grid and coefficient count, same interval backend."""
from alternate_contour import Engine,Q
from pathlib import Path
import json

def run():
 rows=[];e=Engine(64,cutoff=6,dps=80)
 for f in sorted(Path('.').glob('slab-*.json')):
  d=json.loads(f.read_text());br=[];vertices=[]
  for pair in d['brackets']:
   for r in pair:
    t=Q(r['t']);_,_,(l,u)=e.vertex((t,Q(0)));l-=e.E;u+=e.E
    a,b=map(Q,r['enclosure']);sign=1 if l>0 else -1 if u<0 else 0
    ok=max(l,a)<=min(u,b) and sign==r['sign'] and sign!=0
    if not ok:raise ValueError('bracket overlap')
    br.append(dict(t=str(t),interval=[str(l),str(u)],sign=sign,overlap=ok))
  for i in (0,len(d['records'])//4,len(d['records'])//2,3*len(d['records'])//4):
   r=d['records'][i];p=tuple(map(Q,r['a']));z,er,_=e.vertex(p);z0=tuple(map(Q,r['points'][0]));er0=Q(r['errors'][0]);distance=sum(abs(a-b) for a,b in zip(z,z0));ok=distance<=er+er0
   if not ok:raise ValueError('vertex overlap')
   vertices.append(dict(segment=i,point=list(map(str,p)),center=list(map(str,z)),error=str(er),overlap=ok))
  rows.append(dict(slab=f.name,brackets=br,vertices=vertices))
 return dict(step_denominator=64,cutoff=6,terms=192,dps=80,shared_interval_backend=True,bracket_endpoints=sum(len(r['brackets']) for r in rows),complex_vertices=sum(len(r['vertices']) for r in rows),rows=rows,conditional=True)
if __name__=='__main__':
 d=run();Path('alternate-results.json').write_text(json.dumps(d,indent=2));print({k:v for k,v in d.items() if k!='rows'})
