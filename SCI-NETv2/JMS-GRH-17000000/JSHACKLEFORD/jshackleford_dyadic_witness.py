"""Synthetic exact-rational regression for JS-QDW; not tests of actual Xi zeros."""
from fractions import Fraction as Q
import json
counts={k:0 for k in ('curvature','scale_selection','slope_bound','geometry')}
for x in map(Q,[1,2,5,10,100]):
 for r in (Q(1,2),Q(1,3),Q(1,10),Q(1,100),Q(1,10000)):
  y=x*r
  h0=2*x
  h=h0
  while h>y/2: h/=2
  assert y/4<h<=y/2;counts['scale_selection']+=1
  slope=2*y/(x*x+y*y)
  assert h/(4*x*x)>=slope/32;counts['slope_bound']+=1
  for k in range(21):
   u=y*Q(k,20)
   a=2*u-y
   neg_f2=4*(x*x-a*a)/(x*x+a*a)**2
   assert neg_f2>=1/(x*x);counts['curvature']+=1
for T in (2,3,10,100,10**6,10**12,10**20):
 A=Q(T*T)+Q(1,4)-Q(1,4*T*T)
 x=32*A/(A*A+1);y=32/(A*A+1)
 assert x>=2*y and 2*y/(x*x+y*y)==Q(1,16);counts['geometry']+=1
result={'classification':'SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION','passed':sum(counts.values()),'counts':counts}
print(json.dumps(result,indent=2))
