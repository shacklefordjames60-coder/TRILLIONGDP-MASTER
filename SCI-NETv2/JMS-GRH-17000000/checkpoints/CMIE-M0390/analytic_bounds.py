from fractions import Fraction as Q
import json

def run(s,b):
 T=b['height']; assert T==32 and len(b['rows'])==22
 q=Q(5,8);h0=Q(s['scaled_power_sums'][0][1])/2
 # Known nodes positive, unknown conjugate nodes have |x|/Re x <= (4T²+1)/(4T²-1).
 S=Q(4*T*T+1,4*T*T-1)*h0
 assert S<3 and max(16/Q(r['lower'])**2 for r in b['rows'])<q and Q(16,T*T)<q
 assert Q(16,T**3)==Q(1,2048)
 bound=6*q**80/(1-q)
 return {'moment_model_dimension':40,'moments_matched':80,'support_upper':str(q),'actual_abs_node_mass_upper':'3','finite_model_mass_upper':'3','resolvent_uniform_bound':str(bound),'resolvent_uniform_bound_display':float(bound),'domain':'|u|<=1','probe_count':int(Q(T)-Q(65,4*T)),'cayley_radius_lower':str(Q(2047,2049)),'pole_cap_radius':str(Q(128,4*T*T-1)),'bernstein_growth_upper':str(1+Q(16,T*T)/(2*(1-Q(16,T*T))*T*T)),'operator_imag_upper':str(Q(16,T**3)),'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(json.load(open('spectral-input.json')),json.load(open('refined-brackets.json'))),indent=2))
