"""Exact finite diagnostics on inherited M7672 moment intervals, not an asymptotic proof."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def gaps(J):
    if any(not 0<a<=b for a,b in J):
        raise ValueError('invalid moment interval')
    return [(1-Q(2*n+1,2*n+3)*A*C/b**2,
             1-Q(2*n+1,2*n+3)*a*c/B**2)
            for n,((a,A),(b,B),(c,C)) in enumerate(zip(J,J[1:],J[2:]))]


def diagnose(J):
    g=gaps(J)
    rows=[]
    for n,((a,A),(b,B)) in enumerate(zip(g,g[1:])):
        if not (0<a<=A<1 and 0<b<=B<1):
            raise ValueError('nonpositive or invalid gap')
        diff=max(abs(A-b),abs(B-a))
        upper=diff**2/(4*min(a,b)**3)
        rows.append({'n':n,'scaled_gap_lower':str((n+1)*a),
                     'scaled_gap_upper':str((n+1)*A),
                     'variation_squared_upper':str(upper), 'pass':upper<1})
    return rows


def audit(data):
    out={}
    for name in ('moments','alternate_moments'):
        J=[tuple(map(Q,x)) for x in data[name]]
        if len(J)!=259: raise ValueError('expected 259 moments')
        rows=diagnose(J)
        out[name]={'cases':len(rows),'pass':sum(r['pass'] for r in rows),
                   'selected':[rows[n] for n in (0,31,63,127,255)]}
    return out

if __name__=='__main__':
    print(json.dumps(audit(json.loads(Path(sys.argv[1]).read_text())),indent=2))
