"""Outward-rounded residual cosine certificates, with analytic centered Taylor remainder."""
from cosine import residual
from fast_sweep import *
from math import comb, factorial
C=Q(32,4095); MASS=Q(7,10); BETA=Q(1,512)

def ratmul(a,c):
    c=Q(c); l,u=sm(a,c.numerator); d=c.denominator
    return l//d,-(-u//d)

def shifted(h):
    # v=x/C-1; m_j=sum x v^j, using r_k=64^k sum x^(k+1).
    p=[ratmul(a,Q(4095,2048)**k) for k,a in enumerate(h)]
    out=[]
    for j in range(len(h)):
        m=(0,0)
        for k in range(j+1):m=add(m,sm(p[k],(-1)**(j-k)*comb(j,k)))
        out.append(m)
    return out

def init(s):
    # Evaluate cos(s sqrt C), -s²C/2*sinc(s sqrt C) by alternating series.
    z=Q(s*s)*C; a=(0,0);b=(0,0);t=rnd(1);u=rnd(1)
    K=512
    for k in range(K):
        a=add(a,t);b=add(b,u)
        t=ratmul(t,-z/((2*k+1)*(2*k+2)))
        u=ratmul(u,-z/((2*k+2)*(2*k+3)))
    assert z< (2*K+1)*(2*K+2)
    # alternating tails bounded by first omitted term
    a=add(a,(min(0,t[0]),max(0,t[1])))
    b=add(b,(min(0,u[0]),max(0,u[1])))
    return a,ratmul(b,-z/2)

def exp_upper(q):
    # e^q <= 3^ceil(q) for q>=0; exact rational bound.
    assert q>=0
    return 3**Q(q).__ceil__()

def remainder(s,N):
    return MASS*exp_upper(BETA*abs(s))* (C*s*s)**N/factorial(2*N)

def evaluate(s,m):
    if type(s)!=int or not 0<=s<=1600:raise ValueError('scope')
    if s==0:return m[0]
    z=Q(s*s)*C;a,b=init(s);v=(0,0)
    for j in range(len(m)):
        v=add(v,mul(a,m[j]))
        a,b=b,ratmul(neg(add(sm(b,(4*j+2)*(j+1)),ratmul(a,z))),Q(1,4*(j+2)*(j+1)))
    e=(remainder(s,len(m))*S).__ceil__()
    return v[0]-e,v[1]+e

def run():
    p=Path(__file__).parent
    h=residual(json.loads((p/'fresh-320.json').read_text()),json.loads((p/'deep-brackets.json').read_text()));m=shifted(h)
    for s in range(512,1537,64):
        a,b=evaluate(s,m);print(s,float(Q(a+b,2*S)),float(Q(b-a,S)),float(remainder(s,len(m))),max(abs(a),abs(b))<m[0][0],flush=True)
if __name__=='__main__':run()
