"""Exact geometry replay. Does not establish analytic input enclosures."""
from high_order import Q,geom,l1,sub,dot,winding,add,mul
from pathlib import Path
import json

def check(r):
 if (r['start'],r['height'],r['degree'])!=(32,36,7):raise ValueError('scope')
 cs=[(Q(32),-Q(1,2)),(Q(36),-Q(1,2)),(Q(36),Q(1,2)),(Q(32),Q(1,2))];side=0;pos=cs[0];poly=[];first=prev=None;failed=0;ratios=[]
 for row in r['records']:
  a,b=(tuple(map(Q,row[k])) for k in ('a','b'))
  if side>=4 or a!=pos:raise ValueError('gap')
  s,t=cs[side],cs[(side+1)%4];d=sub(t,s);v=sub(b,s);u=sub(a,s)
  if d[0]*v[1]!=d[1]*v[0] or not 0<=dot(u,d)<dot(v,d)<=dot(d,d):raise ValueError('side or orientation')
  pts=[tuple(map(Q,p)) for p in row['points']];errors=list(map(Q,row['errors']));M=Q(row['M'])
  if len(pts)!=8 or len(errors)!=8 or any(len(p)!=2 for p in pts) or min(errors)<Q(r['analytic_error']) or M<=0:raise ValueError('input enclosure')
  if prev is not None and pts[0]!=prev:raise ValueError('vertex continuity')
  if first is None:first=pts[0]
  prev=pts[-1];pos=b;poly.append(pts[0]);side+=b==t
  e,d2,rem,ok=geom(a,b,pts,errors,M)
  if (e,d2,rem,ok)!=(Q(row['error']),Q(row['dist2']),Q(row['remainder']),row['passed']):raise ValueError('geometry mismatch')
  failed+=not ok;ratios.append(d2/e**2)
 if side!=4 or prev!=first:raise ValueError('closure')
 count=None if failed else winding(poly);last=Q(32);valid=0
 for a,b in r['brackets']:
  ta,tb=Q(a['t']),Q(b['t'])
  if not last<ta<tb<36:raise ValueError('overlap')
  last=tb;ss=[]
  for v in (a,b):
   lo,hi=map(Q,v['enclosure']);s=1 if lo>0 else -1 if hi<0 else 0
   if lo>hi or s!=v['sign']:raise ValueError('bracket sign')
   ss.append(s)
  valid+=ss[0]*ss[1]==-1
 complete=count==len(r['brackets'])==valid
 if (len(poly),failed,count,complete)!=(r['segments'],r['failed'],r['winding'],r['conditional_complete']):raise ValueError('summary mismatch')
 return dict(segments=len(poly),failed=failed,winding=count,valid_brackets=valid,conditional_complete=complete,minimum_squared_safety_ratio_floor=str(min(ratios)*10**6//1/ Q(10**6)),analytic_inputs_independently_reproduced=False)
if __name__=='__main__':
 r=check(json.loads(Path('slab-high-order.json').read_text()));Path('slab-replay.json').write_text(json.dumps(r,indent=2));print(r)
