"""M0.827: exact elliptic geometry and correlated known-node subtraction."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json,sys
from cheb_growth import polys, linear
from dyadic import I
sys.set_int_max_str_digits(0)

def sqrt_upper(q,bits=128):
    if q<0: raise ValueError('negative radicand')
    s=1<<bits; n=isqrt((q*s*s).__floor__()); return Q(n+1,s)

def ellipse(T=32):
    T=Q(T)
    if T<1: raise ValueError('scope')
    C=T*T; b=Q(1,4)
    # S=(sqrt(b^2+4Cb)+C)/(C+b) at a=T, |Im t|=1/2.
    S=(sqrt_upper(b*b+4*C*b)+C)/(C+b)
    rho=S+sqrt_upper(S*S-1)
    # rational outward upper bound, decimal denominator 10^9
    R=Q((rho*10**9).__ceil__(),10**9)
    return {'T':str(T),'S_upper':str(S),'rho_upper':str(R),'display':float(R)}

def disk_bound(U,N,rho):
    U=Q(U);rho=Q(rho)
    if not 0<U<64 or N<1 or rho<=1:raise ValueError('scope')
    a=128/U-1; S=1<<128; W=a+Q(isqrt(((a*a-1)*S*S).__floor__()),S)
    if W<=rho:raise ValueError('pole separation')
    return Q(7,5)*(rho**N+rho**(-N))/((1-U/64)*(W**N-W**(-N)))

def height_from_rate(rate):
    rate=Q(rate)
    if rate<=1:raise ValueError('rate must exceed one')
    return 2/(rate+1/rate-2)

def sweep(full,brackets):
    if full['scale']!=32 or brackets['height']!=32 or len(brackets['rows'])!=22:raise ValueError('scope')
    h=[(Q(a)*2**(5*k)/2,Q(b)*2**(5*k)/2) for k,(a,b) in enumerate(full['scaled_power_sums'])]
    # Evaluate known node endpoint weights using positive recurrence at v>=1.
    N=len(h)-1; known=[[I(0),I(0)] for n in range(N+1)]
    for row in brackets['rows']:
        l,u=Q(row['lower']),Q(row['upper'])
        if not 0<l<u<32:raise ValueError('root interval')
        for j,x in enumerate((16/u**2,16/l**2)):
            x=I.rounded(x,x); v=128*x-1; a=I(1); delta=v-1
            known[0][j]=known[0][j]+x
            for n in range(1,N+1):
                a=a+delta; known[n][j]=known[n][j]+x*a
                delta=delta+2*(v-1)*a
    out=[]
    for n,p in enumerate(polys(N)):
        lo,hi=linear(p,h); lo-=known[n][1].hi;hi-=known[n][0].lo
        if lo>hi:raise ValueError('bad enclosure')
        out.append({'n':n,'lo':str(lo),'hi':str(hi)})
    mlo,mhi=map(Q,(out[0]['lo'],out[0]['hi']))
    if mlo<=0:raise ValueError('mass')
    prefix=0
    for r in out[1:]:
        lo,hi=Q(r['lo']),Q(r['hi']);r['status']='PASS' if max(abs(lo),abs(hi))<mlo else 'VIOLATION' if lo>mhi or hi<-mhi else 'INCONCLUSIVE'
        if r['n']==prefix+1 and r['status']=='PASS':prefix+=1
    return {'consecutive':prefix,'passes':sum(r.get('status')=='PASS' for r in out),'violations':sum(r.get('status')=='VIOLATION' for r in out),'rows':out}
if __name__=='__main__':
    p=Path(__file__).parent
    result={'ellipse':[ellipse(T) for T in (32,64,128,256,1024)],'sweep':sweep(json.loads((p/'fresh-320.json').read_text()),json.loads((p/'deep-brackets.json').read_text()))}
    rho=Q(result['ellipse'][0]['rho_upper'])
    result['bounds']=[{'U':U,'upper':str(disk_bound(U,120,rho)),'display':float(disk_bound(U,120,rho)),'improvement_factor':float(disk_bound(U,120,Q(641,500))/disk_bound(U,120,rho))} for U in (8,16,32,48,56,60)]
    result['rate_diagnostics']=[{'rate':str(r),'height_upper':str(height_from_rate(r)),'display':float(height_from_rate(r))} for r in (Q(11,10),Q(101,100),Q(1001,1000))]
    print(json.dumps(result,indent=2))
