"""Exact support and shifted-resolvent bounds conditional on node premises."""
from fractions import Fraction as Q
import json
B=Q(611383,1000000);C=B/2;M=Q(6);T=32

def error(m,den,q):
 if type(m)!=int or m<1 or den<=0 or not 0<=q<1:raise ValueError('invalid bound scope')
 return M*q**(2*m)/(den*(1-q))

def run(brackets,old,new):
 a,b=map(Q,(brackets['rows'][0]['lower'],brackets['rows'][0]['upper']))
 if not 0<a<b or not 16/a**2<B or not Q(16,T*T)<B:raise ValueError('support bound')
 mass=Q(new['scaled_power_sums'][0][1])/2*Q(4*T*T+1,4*T*T-1)
 if mass>=3:raise ValueError('mass bound')
 if not (Q(T*T)-Q(1,4))/16>1/B:raise ValueError('disk geometry')
 rows=[]
 for name,den,q in [('unit_disk',1-C,C/(1-C)),('left_unit_halfdisk',Q(1),C),('u=-1',1+C,C/(1+C)),('u=i',Q(1),C),('u=-16',1+16*C,16*C/(1+16*C))]:
  e=error(60,den,q);rows.append({'domain':name,'den_lower':str(den),'q_upper':str(q),'error_upper':str(e),'display':float(e)})
 return {'support_upper':str(B),'known_node_upper':str(16/a**2),'known_node_upper_display':float(16/a**2),'unknown_reciprocal_real_lower':str((Q(T*T)-Q(1,4))/16),'mass_upper_each':3,'actual_mass_upper_from_strip':str(mass),'finite_rank':60,'moment_count':120,'finite_inequalities':120*121//2,'parent_moment_overlap':sum(max(Q(a),Q(c))<=min(Q(b),Q(d)) for (a,b),(c,d) in zip(old['moments'],new['moments'])),'parent_power_overlap':sum(max(Q(a),Q(c))<=min(Q(b),Q(d)) for (a,b),(c,d) in zip(old['scaled_power_sums'],new['scaled_power_sums'])),'shifted_center':str(C),'half_plane':'Re(u)<1/B','error_bounds':rows,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open('refined-brackets.json')),json.load(open('spectral-input.json')),json.load(open('fresh-spectral.json'))),indent=2))
