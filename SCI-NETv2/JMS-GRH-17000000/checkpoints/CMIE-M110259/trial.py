from refined import *
from numpy.polynomial.hermite_e import hermeroots
import json,sys
for d in map(int,sys.argv[1:]):
    roots=hermeroots([0]*(d-1)+[1]);pts=[Q(-d)]+[Q(round(float(x)*16),16) for x in roots]+[Q(d)]
    for N in (65543-d,131072,262144,1048576):
        r=run(d,N,pts);print(d,N,r['pass'],[(x['x'],round(x['lo_approx'],3),round(x['hi_approx'],3),x['pass']) for x in r['signs']],flush=True)
        if r['pass']:
            open(f'tail{d}.json','w').write(json.dumps(r,indent=2)+'\n');break
