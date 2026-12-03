"""Adaptive truncation with exact directed fixed-point arithmetic."""
from centered_cosine import *

def exp_bound(q):
    q=Q(q); assert 0<=q<=8
    term=total=Q(1)
    for j in range(1,33):
        term*=q/j; total+=term
    first=term*q/33
    return total+first/(1-q/34)

def adaptive(s,m):
    if type(s)!=int or not 0<=s<=1600:raise ValueError('scope')
    if s==0:return m[0],0,Q(0)
    z=C*s*s;a,b=init(s);v=(0,0); best=None
    e=MASS
    # Evaluate every prefix; choose narrowest certified enclosure.
    for j in range(len(m)):
        v=add(v,mul(a,m[j]));n=j+1
        e*=z/((2*n-1)*(2*n));err=e*exp_bound((BETA*s)**2/(2*(2*n+1)));ei=(err*S).__ceil__()
        box=v[0]-ei,v[1]+ei
        if best is None or box[1]-box[0]<best[0][1]-best[0][0]:best=box,n,err
        a,b=b,ratmul(neg(add(sm(b,(4*j+2)*(j+1)),ratmul(a,z))),Q(1,4*(j+2)*(j+1)))
    return best

def load():
    p=Path(__file__).parent;h=residual(json.loads((p/'fresh-320.json').read_text()),json.loads((p/'deep-brackets.json').read_text()));return h,shifted(h)
def continuum(rows,m):
    """Check each consecutive interval, using the inherited [0,1286] certificate."""
    mass=Q(m[0][0],S); margin=None; end=1286
    assert [r['s'] for r in rows]==list(range(1286,1329,2))
    for a,b in zip(rows,rows[1:]):
        assert b['s']==a['s']+2
        # |cos(z)| <= cosh(Im z) <= (exp(|Im z|)+1)/2
        derivative=MASS/64*(exp_bound(BETA*b['s'])+1)/2
        err=derivative/2
        bound=max(abs(Q(v)) for r in (a,b) for v in r['interval'])
        local=mass-bound-err
        if local<=0:break
        end=b['s'];margin=local if margin is None else min(margin,local)
    return {'interval':[0,end],'min_margin':str(margin),'margin_display':float(margin),'first_uncovered_endpoint':end+2}

def sweep():
    h,m=load();rows=[]
    for s in range(1286,1329,2):
        (a,b),n,e=adaptive(s,m)
        rows.append({'s':s,'interval':encode((a,b)),'N':n,'remainder':str(e),'status':'PASS' if max(abs(a),abs(b))<m[0][0] else 'VIOLATION' if a>m[0][1] or b<-m[0][1] else 'INCONCLUSIVE'})
    result={'rows':rows,'continuous':continuum(rows,m),'passes':sum(r['status']=='PASS' for r in rows),'inconclusive':sum(r['status']=='INCONCLUSIVE' for r in rows),'violations':sum(r['status']=='VIOLATION' for r in rows)}
    return result

if __name__=='__main__':
    result=sweep();Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2))
    print({k:v for k,v in result.items() if k!='rows' and k!='continuous'},result['continuous']['interval'],result['continuous']['margin_display'])
