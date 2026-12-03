"""Centered cosine sweep and conditional continuum certificate."""
from centered_cosine import *
from cosine import eval_at,continuous

def certificate(m,rows):
    assert [r['s'] for r in rows]==list(range(512,1289,2))
    mass=Q(m[0][0],S); M=MASS*exp_upper(Q(1286)*BETA)/64
    err=M/2; envelope=Q(0); first=None; prefix=512
    for r in rows:
        a,b=map(Q,r['interval']);bound=max(abs(a),abs(b))
        if r['s']<=1286:envelope=max(envelope,bound)
        if first is None and bound>=mass:first=r['s']
        if r['s']==prefix+2 and bound+err<mass:prefix=r['s']
    assert prefix>=1286 and envelope+err<mass
    return {'continuous_interval':[0,1286],'sample_envelope':str(envelope),'envelope_display':float(envelope),'interpolation_error':str(err),'margin':str(mass-envelope-err),'margin_display':float(mass-envelope-err),'first_inconclusive_sample':first,'derivative_upper':str(M)}

def run():
    p=Path(__file__).parent;h=residual(json.loads((p/'fresh-320.json').read_text()),json.loads((p/'deep-brackets.json').read_text()));m=shifted(h)
    # Independently replay original interval in parent package via parent algorithm at selected anchors.
    overlaps=0
    for s in range(0,513,32):
        a,b=evaluate(s,m);lo,hi=map(Q,eval_at(s,h)['interval']);assert max(Q(a,S),lo)<=min(Q(b,S),hi);overlaps+=1
    rows=[]
    for s in range(512,1289,2):
        a,b=evaluate(s,m);status='PASS' if max(abs(a),abs(b))<m[0][0] else 'VIOLATION' if a>m[0][1] or b<-m[0][1] else 'INCONCLUSIVE'
        rows.append({'s':s,'interval':encode((a,b)),'status':status})
    d={'rows':rows,'overlaps':overlaps,'passed':sum(r['status']=='PASS' for r in rows),'inconclusive':sum(r['status']=='INCONCLUSIVE' for r in rows),'continuous':certificate(m,rows),'tail1286':str(remainder(1286,len(m)))}
    (p/'continuous-results.json').write_text(json.dumps(d,indent=2));print({k:v for k,v in d.items() if k!='rows' and k!='tail1286'},flush=True)
if __name__=='__main__':run()
