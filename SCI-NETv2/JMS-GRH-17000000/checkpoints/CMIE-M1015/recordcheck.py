"""Recompute geometry, orientation, count and bracket consistency using exact rational arithmetic. Not an independent analytic enclosure proof."""
from contour import Q,dist2,winding,sub,dot
import json,sys

def check(r):
 T=Q(r['height']);start=Q(r['start']);R=Q(1,2);cs=[(start,-R),(T,-R),(T,R),(start,R)]; side=0; pos=cs[0];poly=[];prev=None;first=None;failed=0
 for s in r['records']:
  a,b,pa,pb=(tuple(map(Q,s[k])) for k in ('a','b','pa','pb'))
  if side>=4 or a!=pos:raise ValueError('contour gap')
  start,end=cs[side],cs[(side+1)%4];d=sub(end,start);v=sub(b,start);u=sub(a,start)
  if d[0]*v[1]!=d[1]*v[0] or not 0<=dot(u,d)<dot(v,d)<=dot(d,d):raise ValueError('bad side')
  if prev is not None and pa!=prev:raise ValueError('vertex mismatch')
  if first is None:first=pa
  prev=pb;pos=b
  if b==end:side+=1
  ea,eb,m2=map(Q,(s['ea'],s['eb'],s['m2']))
  if min(ea,eb,m2)<0:raise ValueError('negative uncertainty')
  err=max(ea,eb)+m2*dot(sub(b,a),sub(b,a))/8;d2=dist2(pa,pb);ok=d2>err*err
  if Q(s['error'])!=err or Q(s['dist2'])!=d2 or s['pass'] is not ok:raise ValueError('geometry tamper')
  failed+=not ok;poly.append(pa)
 if side!=4 or prev!=first:raise ValueError('open contour')
 count=None if failed else winding(poly)
 last=start;valid=0
 for a,b in r['brackets']:
  ta,tb=Q(a['t']),Q(b['t'])
  if not last<ta<tb<T:raise ValueError('overlap/outside')
  last=tb;signs=[]
  for e in (a,b):
   lo,hi=map(Q,e['enclosure']);s=1 if lo>0 else -1 if hi<0 else 0
   if lo>hi or s!=e['sign']:raise ValueError('sign tamper')
   signs.append(s)
  valid+=signs[0]*signs[1]==-1
 complete=count==len(r['brackets'])==valid
 if (r['segments'],r['failed_segments'],r['winding'],r['conditional_complete'])!=(len(poly),failed,count,complete):raise ValueError('summary tamper')
 if r['certified_artifacts']!=0:raise ValueError('unauthorized')
 return {'segments':len(poly),'failed':failed,'winding':count,'brackets':valid,'conditional_complete':complete,'certified_artifacts':0}
if __name__=='__main__':print(json.dumps(check(json.load(open(sys.argv[1]))),indent=2))
