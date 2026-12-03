"""M0.1002 exact rational replay and residual pole geometry."""
from direct import *
from math import isqrt


def pole(a,b):
    a,b=Q(a),Q(b)
    if a<=32 or not 0<b<=Q(1,2):raise ValueError('positive-height right-half-plane pole scope')
    return 4*b/(a*a+b*b),4*a/(a*a+b*b)

def cap(p,q):
    p,q=Q(p),abs(Q(q));r2=p*p+q*q
    return p>0 and p<=r2/8 and q>8*r2 and r2<Q(1,64)

def cusp_bound(q):
    # p<=4-sqrt(16-q^2); rational outward upper bound.
    q=abs(Q(q))
    if not 0<=q<=Q(1,8):raise ValueError('scope')
    scale=1<<128; lower=Q(isqrt(((16-q*q)*scale*scale).__floor__()),scale)
    return q*q/(4+lower)

def run():
    h,_=load();m,old=direct_shift();mass=Q(m[0][0],S)
    assert h[1][0]>0
    # h_1 (unscaled) equals sum x^2; real by conjugation.
    abs2=Q(h[1][1],64*S)*Q(512,511)
    rows=[]
    for s in range(1320,1335,2):
        (a,b),n,e=adaptive(s,m)
        status='PASS' if max(abs(a),abs(b))<m[0][0] else 'VIOLATION' if a>m[0][1] or b<-m[0][1] else 'INCONCLUSIVE'
        rows.append({'s':s,'N':n,'interval':encode((a,b)),'width_display':float(Q(b-a,S)),'status':status})
    end=1320;intervals=[]
    for a,b in zip(rows,rows[1:]):
        derivative=abs2*(exp_bound(BETA*b['s'])+1)/2
        err=derivative/2
        margin=mass-max(abs(Q(v)) for row in (a,b) for v in row['interval'])-err
        intervals.append({'interval':[a['s'],b['s']],'margin':str(margin),'margin_display':float(margin),'status':'PASS' if margin>0 else 'INCONCLUSIVE'})
        if margin>0 and end==a['s']:end=b['s']
    checks=0
    for a in (Q(32001,1000),Q(33),Q(40),Q(64),Q(128),Q(1024),Q(10**6)):
        for b in (Q(1,1000),Q(1,16),Q(1,8),Q(1,4),Q(1,2)):
            p,q=pole(a,b);assert cap(p,q);assert p<=cusp_bound(q);assert p<Q(1,512);checks+=1
    return {'strictly_narrower_shifted_moments':sum(b-a<d-c for (a,b),(c,d) in zip(m,old)), 'moment_count':len(m),'absolute_second_moment_bound':str(abs2),'absolute_second_moment_display':float(abs2),'rows':rows,'interpolation':intervals,'conditional_continuous_end':end,'minimum_new_margin_display':min(r['margin_display'] for r in intervals if r['interval'][1]<=end),'first_inconclusive_sample':next(r['s'] for r in rows if r['status']!='PASS'),'pole_geometry_exact_checks':checks,'pole_examples':[{'a':a,'b':'1/2','p':str(pole(a,Q(1,2))[0]),'q':str(pole(a,Q(1,2))[1])} for a in (33,64,128,1024)]}
if __name__=='__main__':
    r=run();Path(__file__).with_name('results.json').write_text(json.dumps(r,indent=2));print({k:v for k,v in r.items() if k not in ('rows','interpolation','absolute_second_moment_bound','pole_examples')});print([(x['s'],x['status']) for x in r['rows']]);print([(x['interval'],x['margin_display']) for x in r['interpolation']])
