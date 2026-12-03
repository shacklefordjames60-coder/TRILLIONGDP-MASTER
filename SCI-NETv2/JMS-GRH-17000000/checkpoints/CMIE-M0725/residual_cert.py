import improved_operator as o
from fractions import Fraction as Q
import json,sys,time
h=[tuple(map(Q,v)) for v in json.load(open('residual-moments.json'))['moments']]
for rank in map(int,sys.argv[1:]):
 rows=[]
 for kind in ('H0','H1','H0-H1'):
  t=time.monotonic()
  try:r=o.verify(h,kind,o.propose(h,rank,kind))
  except (ValueError,ZeroDivisionError) as e:r={'rank':rank,'kind':kind,'conditional_pass':False,'reason':str(e)}
  rows.append(r);print(rank,kind,r['conditional_pass'],r.get('minimum_margin'),r.get('reason'),round(time.monotonic()-t,2),file=sys.stderr,flush=True)
  if not r['conditional_pass']:break
 with open(f'residual-rank{rank}.json','w') as f:json.dump({'results':rows},f)
 if len(rows)==3 and all(r['conditional_pass'] for r in rows):break
