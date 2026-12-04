"""Standard-library replay of exact sign witnesses, conditional on input moments."""
from fractions import Fraction as Q
from certificate import coeffs, verify
from higher import gamma
import json,sys

def audit(data,results):
    out={}
    for name in ('moments','alternate_moments'):
        J=[tuple(map(Q,x)) for x in data[name]]
        if len(J)!=259: raise ValueError('moment scope')
        g=gamma(J); expected={(d,n) for d in range(4,9) for n in range(259-d)}
        seen=set(); passes=0; new=0
        for r in results[name]:
            d,n=r['d'],r['n']; key=(d,n)
            if key not in expected or key in seen: raise ValueError('coverage violation')
            seen.add(key)
            if r['points'] is None: continue
            if not verify(coeffs(g,d,n),list(map(Q,r['points']))): raise ValueError('invalid witness')
            passes+=1; new+=d+n>32
        if seen!=expected: raise ValueError('missing configurations')
        out[name]={'cases':len(seen),'pass':passes,'new_outside_triangle':new}
    return out

if __name__=='__main__': print(json.dumps(audit(json.load(open(sys.argv[1])),json.load(open(sys.argv[2]))),indent=2))
