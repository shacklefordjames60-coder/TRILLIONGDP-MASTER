from refined_next import *
from numpy.polynomial.hermite_e import hermeroots
import json,sys,time
for d in map(int,sys.argv[1:]):
    roots=hermeroots([0]*(d-1)+[1]);pts=[Q(-d)]+[Q(round(float(x)*16),16) for x in roots]+[Q(d)]
    for N in (65543-d,98304,131072,262144,1048576):
        start=time.monotonic();r=run(d,N,pts);print(d,N,r['pass'],[(x['x'],x['pass']) for x in r['signs']],time.monotonic()-start,flush=True)
        if r['pass']:
            open(f'tail{d}.json','w').write(json.dumps(r,indent=2)+'\n');break
