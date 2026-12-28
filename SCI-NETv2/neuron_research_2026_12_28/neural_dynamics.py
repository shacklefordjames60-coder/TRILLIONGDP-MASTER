"""Deterministic research reference: classical HH and adaptive LIF; no biological validation."""
from math import exp, expm1, isfinite


def vtrap(x, scale):
    q = x / scale
    return scale * (1 + q / 2 + q*q / 12) if abs(q) < 1e-6 else -x / expm1(-q)


def rates(v):
    return ((0.1*vtrap(v+40, 10), 4*exp(-(v+65)/18)),
            (0.07*exp(-(v+65)/20), 1/(1+exp(-(v+35)/10))),
            (0.01*vtrap(v+55, 10), 0.125*exp(-(v+65)/80)))


def initial(v=-65.):
    return (v, *(a/(a+b) for a,b in rates(v)))


def rhs(s, current):
    v,m,h,n = s
    dv = current - 120*m**3*h*(v-50) - 36*n**4*(v+77) - .3*(v+54.4)
    return (dv, *(a*(1-q)-b*q for q,(a,b) in zip((m,h,n), rates(v))))


def rk2(s, current, dt):
    k = rhs(s, current)
    mid = tuple(x+dt*y/2 for x,y in zip(s,k))
    out = tuple(x+dt*y for x,y in zip(s,rhs(mid,current)))
    if not all(isfinite(x) for x in out) or not all(0 <= x <= 1 for x in out[1:]):
        raise ArithmeticError('HH integration outside admissible numerical state')
    return out


def simulate_hh(current, dt=.02, duration=600., discard=100.):
    if not all(map(isfinite,(current,dt,duration,discard))) or not (0 < dt <= .02 and 0 <= discard < duration <= 2000 and abs(current)<=30):
        raise ValueError('Outside supported reference grid')
    steps = round(duration/dt)
    if steps > 500000 or abs(steps*dt-duration)>1e-8:
        raise ValueError('Unsupported step grid')
    s=initial(); spikes=[]; low=high=s[0]; balance=0.
    for i in range(steps):
        old=s; s=rk2(s,current,dt)
        low=min(low,s[0]); high=max(high,s[0])
        if old[0]<0<=s[0]:
            t=(i+(0-old[0])/(s[0]-old[0]))*dt
            if t>=discard: spikes.append(t)
        mid=tuple(x+dt*y/2 for x,y in zip(old,rhs(old,current)))
        balance=max(balance,abs((s[0]-old[0])-dt*rhs(mid,current)[0]))
    hz=1000*(len(spikes)-1)/(spikes[-1]-spikes[0]) if len(spikes)>1 else None
    return dict(current=current,dt=dt,spikes=len(spikes),rate_hz=hz,voltage_min=low,voltage_max=high,step_balance_residual_mv=balance)


def adaptive_lif(drive=25., dt=.1, duration=1000., adapt=True):
    if not all(map(isfinite,(drive,dt,duration))) or not (0<=drive<=50 and .01<=dt<=.1 and 0<duration<=2000):
        raise ValueError('Outside supported reference grid')
    # Voltage in mV, time in ms; drive and adaptation are voltage-equivalent.
    v=-65.; a=0.; spikes=[]; theta=-50.; r=0.; steps=round(duration/dt)
    if abs(steps*dt-duration)>1e-8: raise ValueError('Unsupported step grid')
    for i in range(steps):
        a*=exp(-dt/100); r*=exp(-dt/200)
        target=-65+drive-a
        v=target+(v-target)*exp(-dt/20)
        if v>=theta:
            spikes.append((i+1)*dt); v=-65.; r+=5
            if adapt: a+=5
        if adapt: theta=max(-55.,min(-40.,theta+dt*.0005*(r-20)))
    return dict(spikes=len(spikes),rate_hz=len(spikes)*1000/duration,threshold_mv=theta,adaptation_mv=a)


def stdp(weight, delta_ms):
    if not all(map(isfinite,(weight,delta_ms))) or not 0<=weight<=1: raise ValueError('Invalid synapse')
    change=.01*exp(-delta_ms/20) if delta_ms>0 else (-.012*exp(delta_ms/20) if delta_ms<0 else 0.)
    return max(0.,min(1.,weight+change))
