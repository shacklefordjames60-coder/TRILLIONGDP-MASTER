"""Fresh cubic bridge: interval weights, MPFR accumulation, rational replay."""
import json,sys,subprocess
from pathlib import Path
from fractions import Fraction as Q
from mpmath import iv
from arithmetic import eta_real
ROOT=Path(__file__).resolve().parent

def pack(v,upper=False):
    s,m,e,b=v._mpi_[int(upper)]
    assert not s and b<=160
    return f'{m} {e}'
def unpack(s,e):
    m=int(s,2); e=int(e)
    if not m: return (0,0,0,0)
    while not m&1: m>>=1; e+=1
    return (0,m,e,m.bit_length())
def endpoint(t):
    s,m,e,b=t
    return [-m if s else m,e]
def rational(x):
    m,e=x; return Q(m<<e) if e>=0 else Q(m,1<<-e)

def moments(N=80000,grid=640,U=11,start=65530):
    assert 0<=start<=N
    iv.dps=42
    c=2*iv.pi/iv.sqrt(23); delta=iv.mpf(1)/8; h=iv.mpf(1)/grid
    b=c*iv.cos(delta); q0=iv.exp(-b)
    C=iv.exp(q0/(1-q0)+q0**23/(1-q0**23))
    bins=128*U
    lines=[f'{N-start} {U*grid+1} {bins} {start}']
    for j in range(U*grid+1):
        u=j*h; q=iv.exp(-c*iv.exp(u))
        terms=56 if j<grid else 24 if j<2*grid else 10 if j<3*grid else 4 if j<4*grid else 2
        w=2*h*iv.exp(u/2)*eta_real(q,terms)
        if j==0: w/=2
        assert w.a>0
        lines.append(' '.join((pack(w),pack(w,True),pack(u*u),pack(u*u,True))))
    for j in range(bins):
        l=iv.mpf(j)/128; r=iv.mpf(j+1)/128
        w=2*C*iv.exp(r/2-b*iv.exp(l))/128
        z=r*r+delta*delta
        lines.append(pack(w,True)+' '+pack(z,True))
    proc=subprocess.run([str(ROOT/'accumulate_window')],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True)
    rows=proc.stdout.splitlines(); assert len(rows)==N-start+1
    factor=2/(iv.exp(2*iv.pi*delta/h)-1)
    y=iv.exp(U); Z=iv.mpf(U)*U+delta*delta
    tailsB=2*C*iv.exp(iv.mpf(U)/2-b*y)
    tailsR=2*iv.exp(iv.mpf(U)/2-c*y)
    bp=Z**start; rp=iv.mpf(U*U)**start; out=[]; maxrel=0
    for k,line in enumerate(rows,start):
        a,ae,d,de,B,Be=line.split()
        base=iv.make_mpf((unpack(a,ae),unpack(d,de)))
        upper=iv.make_mpf((unpack(B,Be),unpack(B,Be)))
        rateB=b*y-iv.mpf(2*k)/U-iv.mpf(1)/2
        rateR=c*y-iv.mpf(2*k)/U-iv.mpf(1)/2
        assert rateB.a>0 and rateR.a>0
        disc=factor*(upper+tailsB*bp/rateB)
        tail=tailsR*rp/rateR
        result=base+iv.mpf([-disc.b,(disc+tail).b])
        assert result.a>0
        maxrel=max(maxrel,float(((result.b-result.a)/result.a).b))
        out.append([endpoint(t) for t in result._mpi_])
        bp*=Z; rp*=U*U
    return {'grid':grid,'max_moment':N,'start_moment':start,'cutoff':U,'moments':out,'max_relative_width_approx':maxrel}


if __name__=='__main__':
    print(json.dumps(moments(int(sys.argv[2]),int(sys.argv[1]),11,int(sys.argv[3])),separators=(',',':')))
