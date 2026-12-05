"""Fresh cubic bridge: interval weights, MPFR accumulation, rational replay."""
import json,sys,subprocess
from pathlib import Path
from fractions import Fraction as Q
from mpmath import iv
from arithmetic import eta_real
from prune import prune
ROOT=Path(__file__).resolve().parent

def pack(v,upper=False):
    s,m,e,b=v._mpi_[int(upper)]
    assert not s and b<=256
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

def moments(N=140000,grid=1024,U=12,start=79980):
    assert 0<=start<=N
    iv.dps=72
    c=2*iv.pi/iv.sqrt(23); delta=iv.mpf(1)/8; h=iv.mpf(1)/grid
    b=c*iv.cos(delta); q0=iv.exp(-b)
    C=iv.exp(q0/(1-q0)+q0**23/(1-q0**23))
    bins=256*U
    real=[]; boundary=[]
    # For all k in this window the elementary real-summand envelope
    # 2h exp(u/2-c exp(u)) u^(2k) increases up to L and decreases after R.
    # Verify endpoint dominance against a retained positive reference before
    # skipping nodes. All comparisons are directed interval comparisons.
    L=iv.mpf(115)/10; R=iv.mpf(123)/10; j0=1185*grid//100
    assert 0<L<R<U and L<j0*h<R
    def weight(j):
        u=j*h; q=iv.exp(-c*iv.exp(u))
        terms=128 if j<grid else 48 if j<2*grid else 20 if j<3*grid else 8 if j<4*grid else 2
        w=2*h*iv.exp(u/2)*eta_real(q,terms)
        if j==0:w/=2
        assert w.a>0
        return w,u*u
    w0,z0=weight(j0); eps=iv.mpf(2)**(-240)
    assert (iv.mpf(1)/2-c*iv.exp(L)+2*start/L).a>0
    assert (iv.mpf(1)/2-c*iv.exp(R)+2*N/R).b<0
    for u in (L,R):
        for k in (start,N):
            assert (2*h*iv.exp(u/2-c*iv.exp(u))*u**(2*k)).b <= (eps*w0.a*z0.a**k).a
    first=(115*grid+9)//10; last=123*grid//10
    skipped=U*grid+1-(last-first+1)
    for j in range(first,last+1):real.append(weight(j))
    for j in range(bins):
        l=iv.mpf(j)/256; r=iv.mpf(j+1)/256
        w=2*C*iv.exp(r/2-b*iv.exp(l))/256
        z=r*r+delta*delta
        boundary.append((w.b,z.b))
    real,rf,nr=prune(real,start,N); rf*=1+skipped*eps; nr+=skipped; boundary,bf,nb=prune(boundary,start,N)
    print('pruned',nr,nb,'retained',len(real),len(boundary),file=sys.stderr,flush=True)
    lines=[f'{N-start} {len(real)} {len(boundary)} {start}']
    lines += [' '.join((pack(w),pack(w,True),pack(z),pack(z,True))) for w,z in real]
    lines += [pack(w,True)+' '+pack(z,True) for w,z in boundary]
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
        base=iv.mpf([base.a,(base.b*rf).b])
        disc=factor*(upper*bf+tailsB*bp/rateB)
        tail=tailsR*rp/rateR
        result=base+iv.mpf([-disc.b,(disc+tail).b])
        assert result.a>0
        maxrel=max(maxrel,float(((result.b-result.a)/result.a).b))
        out.append([endpoint(t) for t in result._mpi_])
        bp*=Z; rp*=U*U
    return {'grid':grid,'max_moment':N,'start_moment':start,'cutoff':U,'moments':out,'pruned_real':nr,'pruned_boundary':nb,'precision_dps':72,'max_relative_width_approx':maxrel}


if __name__=='__main__':
    print(json.dumps(moments(int(sys.argv[2]),int(sys.argv[1]),14,int(sys.argv[3])),separators=(',',':')))
