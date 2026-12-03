"""Integer fixed-point scalar Cayley verification using bracket uncertainty and unknown tail."""
from fractions import Fraction as Q
import json,sys
S=1<<128

def run(spectral,brackets,centered,N=8192):
 T=brackets['height']; rows=brackets['rows']; assert T==32 and len(rows)==22 and 1<=N<=100000
 b0=Q(centered['coefficients'][0]['real'][0]);b0hi=Q(centered['coefficients'][0]['real'][1]);q=Q(16,T*T);d=Q(16,T**3);M=(1+d)/(1-d); B=[];known=Q(0);weight=Q(0);e0=e1=Q(0);last=Q(0)
 for r in rows:
  l,u=Q(r['lower']),Q(r['upper']);assert last<l<u<T;last=u;assert r['signs'][0]*r['signs'][1]==-1
  lo,hi=16/u**2,16/l**2;x=(lo+hi)/2;delta=(hi-lo)/2;w=x*x/(1+x*x)
  known+=lo;weight+=lo*lo/(1+lo*lo);e0+=2*hi*delta+Q(2,S);e1+=w*(2*delta+Q(2,S))
  B.append(((1-x*x)/(1+x*x),2*x/(1+x*x),w))
 h0=Q(spectral['scaled_power_sums'][0][1])/2;mass=Q(4*T*T+1,4*T*T-1)*(h0-known)
 theta=Q(2,T)+q*q/(1-q*q);tail=min(q*mass/(1-q*q),(b0hi-weight)/(1-theta*theta/2))
 if min(tail,mass,b0)<=0:raise ValueError('bounds')
 states=[(S,0)]*len(B);b=(b0*S).__floor__();c0=(e0*S).__ceil__();c1=(e1*S).__ceil__();v=(tail*S).__ceil__();out=[];prefix=0
 for n in range(1,N+1):
  v=(M*v).__ceil__();re=im=0
  for j,(a,beta,w) in enumerate(B):
   p,s=states[j];p1=(a*p-beta*s).__floor__();s1=(beta*p+a*s).__floor__();states[j]=(p1,s1);re+=(w*p1).__floor__();im+=(w*s1).__floor__()
  e=c0+n*c1+v; margin=b-e; gap=margin*margin-re*re-im*im;ok=margin>0 and gap>0
  if ok and prefix==n-1:prefix=n
  out.append({'n':n,'pass':ok,'margin_integer':str(margin),'norm2_integer':str(re*re+im*im),'gap_integer':str(gap)})
 return {'N':N,'height':T,'scale':str(S),'unknown_weight_upper':str(tail),'unknown_weight_upper_display':float(tail),'amplification_upper':str(M),'prefix':prefix,'passes':sum(x['pass'] for x in out),'rows':out,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open('spectral-input.json')),json.load(open('refined-brackets.json')),json.load(open('centered.json')),int(sys.argv[1])),indent=2))
