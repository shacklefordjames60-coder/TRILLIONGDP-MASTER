"""Residual entire cosine transform, exact fixed-point sample enclosures."""
from fast_sweep import *
from math import factorial

def residual(full,br):
    assert full['scale']==32 and br['height']==32 and len(br['rows'])==22
    h=[rnd(Q(a)*32**k/2,Q(b)*32**k/2) for k,(a,b) in enumerate(full['scaled_power_sums'])]
    for row in br['rows']:
        l,u=Q(row['lower']),Q(row['upper']);assert 0<l<u<32
        x=rnd(16/u**2,16/l**2);y=sm(x,64);p=x
        for k in range(len(h)):
            h[k]=sub(h[k],p);p=mul(p,y)
    return h

def tail(s,K):
    v=Q(s*s,64);ratio=v/((2*K+3)*(2*K+4))
    if ratio>=1:raise ValueError('tail ratio')
    return Q(7,10)*v**(K+1)/factorial(2*K+2)/(1-ratio)

def eval_at(s,h):
    if type(s)!=int or not 0<=s<=512:raise ValueError('sample scope')
    a=b=0;num=den=1
    for k,(l,u) in enumerate(h):
        if k: num*=s*s;den*=64*(2*k-1)*(2*k)
        if k%2: l,u=-u,-l
        a+=l*num//den;b+=-(-u*num//den)
    e=(tail(s,len(h)-1)*S).__ceil__();a-=e;b+=e
    status='PASS' if max(abs(a),abs(b))<h[0][0] else 'VIOLATION' if a>h[0][1] or b<-h[0][1] else 'INCONCLUSIVE'
    return {'s':s,'interval':encode((a,b)),'status':status,'display':float(Q(a+b,2*S)),'width':float(Q(b-a,S))}

def main():
    p=Path(__file__).parent;h=residual(json.loads((p/'fresh-320.json').read_text()),json.loads((p/'deep-brackets.json').read_text()))
    assert h[0][0]>0
    out=[eval_at(s,h) for s in range(2,513,2)]
    result={'mass':encode(h[0]),'sample_count':len(out),'passes':sum(x['status']=='PASS' for x in out),'violations':sum(x['status']=='VIOLATION' for x in out),'rows':out,'tail512':str(tail(512,len(h)-1)),'exponential_type_upper':'1/512'}
    result['continuous']=continuous(h,out)
    (p/'cosine-results.json').write_text(json.dumps(result,indent=2));print({k:v for k,v in result.items() if k not in ('rows','mass','tail512')});print('last',out[-1]['display'],out[-1]['width'])

def continuous(h,rows):
    # r_1=64*h_1; |cos(z)-1|<=cosh(|z|)-1<1/7 for |z|<=1/2.
    # factorial ratio after first term <=1/48, hence cosh(1/2)-1<=6/47<1/7.
    assert Q(6,47)<Q(1,7)
    masslo=Q(h[0][0],S);h1lo=Q(h[1][0],64*S)
    assert h1lo>Q(1,640) and masslo>Q(1,10)
    # |E''(s)-E''(0)|<= (7/10)/64/7=1/640 on [0,4].
    # |E(s)-E(0)|<1/10 there, so E(s)>0 and E(s)<=E(0).
    error=Q(21,1280) # (7/10)*3/64 times 2^2/8
    seq=[r for r in rows if r['s']>=4]
    assert [r['s'] for r in seq]==list(range(4,513,2))
    M=max(abs(Q(v)) for r in seq for v in r['interval'])
    assert M+error<masslo
    return {'continuous_interval':[0,512],'strict_except_zero':True,'h1_lower':str(h1lo),'sample_envelope':str(M),'interpolation_error':str(error),'margin':str(masslo-M-error),'margin_display':float(masslo-M-error)}

if __name__=='__main__':main()
