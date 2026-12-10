"""JS-MIC: exact rational integer multiplicity enclosure, synthetic tests only."""
from fractions import Fraction as Q
from collections import Counter
from math import ceil, floor
import json

def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def certificate(moments, eps, brackets):
    d=len(brackets)
    if not d or len(moments)<d or eps<0: raise ValueError('invalid dimensions or tolerance')
    if any(not (0<l<=t<=u) for l,t,u in brackets): raise ValueError('invalid positive bracket')
    if any(a[2]>=b[0] for a,b in zip(brackets,brackets[1:])): raise ValueError('overlapping brackets')
    A=moments[0]+eps
    if A<=0: raise ValueError('invalid total weight upper bound')
    B=max(u for l,t,u in brackets)
    delta=max(max(t-l,u-t) for l,t,u in brackets)
    result=[]
    for j,(l,t,u) in enumerate(brackets):
        c=[Q(1)]
        for i,(_,v,_) in enumerate(brackets):
            if i!=j: c=mul(c,[-v/(t-v),1/(t-v)])
        weight=sum(q*m for q,m in zip(c,moments))
        derivative=sum(k*abs(q)*B**(k-1) for k,q in enumerate(c) if k)
        err=eps*sum(map(abs,c))+A*delta*derivative
        lo=max(Q(0),weight-err)/u; hi=(weight+err)/l
        first=max(1,ceil(lo)); last=floor(hi)
        status='UNIQUE' if first==last else 'ABSTAIN' if first<last else 'INCONSISTENT'
        result.append(dict(lo=lo,hi=hi,integer=first if status=='UNIQUE' else None,status=status,weight=weight,error=err))
    return result

def main():
    counts=Counter(); outcomes=Counter(); fixtures=0
    for scale in map(Q,['1/100','1/3','1','3','100']):
        for d in range(1,5):
            for spacing in map(Q,['1','1/10','1/1000']):
                z=[scale*(1+i*spacing) for i in range(d)]
                m=[1+(i+d)%5 for i in range(d)]
                a=[v*n for v,n in zip(z,m)]
                mu=[sum(w*v**k for w,v in zip(a,z)) for k in range(d)]
                for mode in ('exact','tight','loose'):
                    fixtures+=1
                    delta=Q(0) if mode=='exact' else scale*spacing/(10**30 if mode=='tight' else 16)
                    eps=Q(0) if mode=='exact' else (min(mu)/10**30 if mode=='tight' else 2*mu[0])
                    brackets=[(v+(-1)**i*delta/2-delta,v+(-1)**i*delta/2,v+(-1)**i*delta/2+delta) for i,v in enumerate(z)]
                    measured=[v+eps*Q((-1)**i,2) for i,v in enumerate(mu)]
                    out=certificate(measured,eps,brackets)
                    for r,v,w,n,(l,t,u) in zip(out,z,a,m,brackets):
                        assert l<=v<=u;counts['node_enclosure']+=1
                        assert abs(r['weight']-w)<=r['error'];counts['weight_enclosure']+=1
                        assert r['lo']<=n<=r['hi'];counts['multiplicity_enclosure']+=1
                        assert r['status']!='INCONSISTENT';counts['consistent_integer_interval']+=1
                        if r['status']=='UNIQUE':assert r['integer']==n
                        else:assert r['integer'] is None
                        counts['fail_closed_decision']+=1
                        outcomes[mode+'_'+r['status']]+=1
                        if mode in ('exact','tight'):assert r['status']=='UNIQUE';counts['tight_exact_recovery']+=1
    invalid=[([Q(1)],Q(-1),[(Q(1),Q(1),Q(1))]),([Q(1)],Q(0),[(Q(0),Q(1),Q(2))]),([Q(1),Q(2)],Q(0),[(Q(1),Q(2),Q(3)),(Q(2),Q(3),Q(4))])]
    for args in invalid:
        try:certificate(*args)
        except ValueError:counts['invalid_input_rejection']+=1
        else:raise AssertionError('invalid input accepted')
    print(json.dumps(dict(classification='SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION',fixtures=fixtures,counts=counts,outcomes=outcomes,passed=sum(counts.values())),indent=2))
if __name__=='__main__':main()
