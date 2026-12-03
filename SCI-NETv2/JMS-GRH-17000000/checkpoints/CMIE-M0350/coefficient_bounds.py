"""Exact fixed-point rotation and unknown-tail bound; no GRH assumption for unknown zeros."""
from fractions import Fraction as Q
import json,sys
SCALE=2**96

def run(spectral,brackets,centered,N=1024,T=28):
 if type(N)!=int or N<1 or N>10000 or T!=28:raise ValueError('scope')
 rows=brackets['rows']; assert len(rows)==18
 h0=Q(spectral['scaled_power_sums'][0][1])/2
 b0=Q(centered['coefficients'][0]['real'][0]); q=Q(16,T*T);d=Q(16,T**3); M=(1+d)/(1-d)
 B=[]; known_lo=Q(0); known_weight_lo=Q(0)
 for r in rows:
  l,u=Q(r['lower']),Q(r['upper']); assert 0<l<u<T
  lo,hi=16/u**2,16/l**2; x=(lo+hi)/2; delta=(hi-lo)/2; w=x*x/(1+x*x)
  known_lo+=lo;known_weight_lo+=lo*lo/(1+lo*lo)
  # exact rational unit rotation C(x)
  re,im=(1-x*x)/(1+x*x),2*x/(1+x*x)
  B.append((re,im,w,delta,hi))
 S=Q(4*T*T+1,4*T*T-1)*(h0-known_lo)
 tail=q*S/(1-q*q)
 # b0's unknown tail mass is real by conjugation. A tighter upper bound on sum |w(x)| follows from w=x^2/(1+x^2).
 # Arg w <=2*arg x + |arg(1+x²)| <= 2/T+ q²/(1-q²); cos >=1-angle²/2.
 angle=Q(2,T)+q*q/(1-q*q); coslo=1-angle*angle/2
 b0hi=Q(centered['coefficients'][0]['real'][1]); tail2=(b0hi-known_weight_lo)/coslo
 if min(S,tail,tail2)<=0 or coslo<=0:raise ValueError('inconsistent bounds')
 tail=min(tail,tail2)
 states=[(SCALE,0) for _ in B]; rowsout=[]; Mpow=Q(1)
 for n in range(1,N+1):
  Mpow=Q((Mpow*M*SCALE).__ceil__(),SCALE); re=im=err=Q(0)
  for j,(a,b,w,delta,hi) in enumerate(B):
   p,s=states[j]; p1=(a*p-b*s).__floor__();s1=(b*p+a*s).__floor__();states[j]=(p1,s1)
   re+=w*Q(p1,SCALE);im+=w*Q(s1,SCALE)
   err+=2*hi*delta+w*(2*n*delta+Q(2*n,SCALE))
  err+=tail*Mpow
  # Euclidean norm <= b0-err iff squared inequality, with positive RHS.
  margin=b0-err; ok=margin>0 and re*re+im*im<margin*margin
  rowsout.append({'n':n,'conditional_pass':ok,'margin_display':float(margin),'norm_squared_display':float(re*re+im*im),'error_display':float(err),'squared_margin_display':float(margin*margin-re*re-im*im)})
 prefix=0
 for r in rowsout:
  if not r['conditional_pass']:break
  prefix+=1
 return {'N':N,'height':T,'unknown_abs_x_upper':str(S),'unknown_weight_upper':str(tail),'unknown_weight_upper_display':float(tail),'b0_lower_display':float(b0),'amplification_upper':str(M),'fixed_point_bits':96,'passes':sum(r['conditional_pass'] for r in rowsout),'prefix':prefix,'rows':rowsout,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open('spectral-input.json')),json.load(open('parent-zero-brackets.json')),json.load(open('centered-fresh.json')),int(sys.argv[1])),indent=2))
