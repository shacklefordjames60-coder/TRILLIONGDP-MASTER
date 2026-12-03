import json,sys
from contour import Engine,Q
from recordcheck import check
T=int(sys.argv[1]) if len(sys.argv)>1 else 24
e=Engine(T); brackets=[]; last=None
def get_sign(t):
 _,_,r=e.vertex((t,Q(0))); lo,hi=r[0]-e.E,r[1]+e.E
 return 1 if lo>0 else -1 if hi<0 else 0

for j in range(4*T+1):
 t=Q(j,4); _,_,r=e.vertex((t,Q(0))); lo,hi=r[0]-e.E,r[1]+e.E
 s=1 if lo>0 else -1 if hi<0 else 0
 if s:
  if last and last[1]*s==-1:
   a,b=last[0],t; sa=last[1]
   for _ in range(12):
    m=(a+b)/2; sm=get_sign(m)
    if not sm: break
    if sm==sa:a=m
    else:b=m
   brackets.append((a,b))
  last=(t,s)
print('brackets',len(brackets),file=sys.stderr,flush=True)
r=e.run(brackets); check(r)
with open(f'contour-T{T}.json','w') as f:json.dump(r,f)
print(json.dumps(check(r),indent=2),flush=True)
