"""Hecke-23 finite interval development fixture; no independent certification."""
import json
import mpmath as mp
from coefficients import eta
iv=mp.iv
iv.dps=35
C=2*iv.pi/iv.sqrt(23)
N=32
A=eta(N)

def upper(x): return x.b

def lower(x): return x.a

def data(u):
    v=C*iv.exp(u); q=iv.exp(-v); e=2*iv.exp(u/2)
    return v,q,e

def midpoint_weight(u):
    v,q,e=data(u)
    p=iv.mpf(0)
    for a in reversed(A[1:]): p=p*q+a
    p=p*q
    # |a_n| <= d(n) <= n from degree-two unitary Artin factors.
    tail=q**(N+1)*((N+1)-N*q)/(1-q)**2
    return e*(p+iv.mpf([-1,1])*upper(tail))

def deriv_bounds(u):
    v,q,e=data(u)
    s1=q/(1-q)**2; s2=q*(1+q)/(1-q)**3
    s3=q*(1+4*q+q*q)/(1-q)**4
    return e*s1,e*(s1/2+v*s2),e*(s1/4+2*v*s2+v*v*s3)

def tail(k,r=0):
    # u >= 4: u^k <= 4^k exp(k*(u-4)/4); e^u >= e^4*(1+u-4).
    b=C*iv.exp(4); a=iv.mpf('0.5')+iv.mpf(r)
    return 2*4**k*iv.exp(4*a-b)/(b-a-iv.mpf(k)/4)

def enclosure(t,steps=4096,r='0.005'):
    t=iv.mpf(t); r=iv.mpf(r); h=iv.mpf(4)/steps
    val=iv.mpf(0); der=iv.mpf(0); ev=iv.mpf(0); ed=iv.mpf(0); m2=iv.mpf(0)
    for j in range(steps):
        l=h*j; b=h*(j+1); u=iv.mpf([l.a,b.b]); mid=(l+b)/2
        w=midpoint_weight(mid); c=iv.cos(t*mid); sn=iv.sin(t*mid)
        val+=h*w*c; der-=h*mid*w*sn
        w0,w1,w2=deriv_bounds(u); d2=w2+2*abs(t)*w1+t*t*w0
        ev+=h**3/24*upper(d2)
        ed+=h**3/24*upper(u*d2+2*(w1+abs(t)*w0))
        v,q,e=data(u); m2+=h*upper(e*q*u*u*iv.exp(r*u))
    val+=iv.mpf([-1,1])*upper(ev+tail(0)); der+=iv.mpf([-1,1])*upper(ed+tail(1))
    m2=upper(m2+tail(2,r))
    return val,der,m2

def interval_str(x):
    return str(x)

def audit(steps=4096):
    c='5.11568333'; r=iv.mpf('0.005'); f,d,m=enclosure(c,steps)
    # Compare using intervals, not rounded display numbers. Rouché against d*(z-c).
    dmin=lower(abs(d)); fmax=upper(abs(f)); remainder=upper(fmax+m*r*r/2); linear=lower(dmin*r)
    passed=bool(linear>remainder)
    return {'classification':'INTERVAL_DEVELOPMENT_FIXTURE_NOT_INDEPENDENTLY_CERTIFIED','center':c,'radius':'0.005','steps':steps,'terms':N,'value_enclosure':interval_str(f),'derivative_enclosure':interval_str(d),'second_derivative_upper':interval_str(m),'rouche_remainder_upper':interval_str(remainder),'rouche_linear_lower':interval_str(linear),'rouche_strict_margin':interval_str(linear-remainder),'rouche_pass':passed,'conditional_disk_zero_count_with_multiplicity':1 if passed else None,'critical_line_membership_by_conjugation':passed,'region_completeness':False,'universal_hecke_grh':'NOT_ESTABLISHED','approved_gates':0,'certified_artifacts':0,'backend':'mpmath '+mp.__version__}

if __name__=='__main__': print(json.dumps(audit(),indent=2))
