"""Residual spectral bounds: exact rational arithmetic, no universal claims."""
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path

def cosh_upper(q):
    q=Q(q); assert 0<=q<=1
    term=total=Q(1)
    for k in range(1,12):
        term*=q*q/((2*k-1)*(2*k));total+=term
    first=term*q*q/(23*24)
    return total+first/(1-q*q/(25*26))

def cosine(h,s,mass):
    # E(s)=sum (-1)^k (s^2/100)^k r_k/(2k)!
    z=Q(s*s,100); n=len(h); ratio=z/((2*n+1)*(2*n+2)); assert ratio<1
    c=Q(1); lo=hi=Q(0)
    for k,(a,b) in enumerate(h):
        lo+=c*(a if c>=0 else b);hi+=c*(b if c>=0 else a)
        c*=-z/((2*k+1)*(2*k+2))
    err=mass*abs(c)/(1-ratio)
    return lo-err,hi+err

def run(data):
    h=[tuple(map(Q,row)) for row in data['moments']];mass=Q(data['mass_upper']);assert mass<Q(3,5)
    # On [0,1], bound |E''(s)-E''(0)| and |E(s)-E(0)| by cosh(|s|/10)-1.
    diff=cosh_upper(Q(1,10))-1
    near0=h[1][0]/100-mass*diff/100>0 and h[0][0]-mass*diff>0
    rows=[]; last=1 if near0 else 0; margin=None
    for s in range(1,321):
        lo,hi=cosine(h,s,mass); sample=max(abs(lo),abs(hi))<h[0][0]
        rows.append({'s':s,'interval':[str(lo),str(hi)],'status':'PASS' if sample else 'INCONCLUSIVE'})
        if s>1 and last==s-1:
            prev=tuple(map(Q,rows[-2]['interval'])); e=mass/100*cosh_upper(Q(s,800))/8
            m=h[0][0]-max(abs(lo),abs(hi),*(abs(t) for t in prev))-e
            if m>0:last=s;margin=m if margin is None else min(margin,m)
    C=Q(32,6399);err=[]
    for U in (10,25,50,75,90):
        q=C*U/(1-C*U);v=2*mass*q**28/(1-2*C*U)
        err.append({'U':U,'upper':str(v),'display':float(v)})
    return {'conditional':True,'mass_upper':str(mass),'near_zero_pass':near0,'continuous_limit':last,'minimum_interpolation_margin':str(margin),'margin_display':float(margin) if margin is not None else None,'sample_passes':sum(r['status']=='PASS' for r in rows),'rows':rows,'resolvent_error_bounds_rank14':err,'pole_real_upper':'1/800','pole_modulus_upper':'1/10','imaginary_x_upper':'1/4000','cayley_radius_lower':'3999/4001','rational_probes':39}
if __name__=='__main__':
    r=run(json.loads(Path('residual40-results.json').read_text()));Path('bounds40-results.json').write_text(json.dumps(r,indent=2));print({k:v for k,v in r.items() if k not in ('rows','resolvent_error_bounds_rank14')})
