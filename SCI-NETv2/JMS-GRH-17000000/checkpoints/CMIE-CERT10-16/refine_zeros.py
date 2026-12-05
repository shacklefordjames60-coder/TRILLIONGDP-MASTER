"""Tighten disjoint real brackets with exact integer evaluations and common uniform error."""
from contour_exact import load_coeffs,error_bound,Q,lcm
from pathlib import Path
import json
R=Path(__file__).resolve().parent
p,errors=load_coeffs();E=error_bound(errors,12);D=lcm(*(x.denominator for x in p));coeff=[int(x*D) for x in p]
def sign(x):
    a,b=x.numerator,x.denominator;v=coeff[-1];s=1
    for c in reversed(coeff[:-1]):s*=b;v=v*a+c*s
    if v*E.denominator>E.numerator*D*s:return 1
    if v*E.denominator<-E.numerator*D*s:return -1
    return 0

def main():
    r=json.loads((R/'contour-results.json').read_text())[-1];assert r['regional_completeness_conditional']
    out=[]
    for a,b in r['real_sign_brackets']:
        l,h=Q(a),Q(b);sl,sh=sign(l),sign(h);assert sl*sh==-1
        steps=0
        for _ in range(60):
            m=(l+h)/2;s=sign(m)
            if s==0:break
            if s==sl:l=m
            else:assert s==sh;h=m
            steps+=1
        assert sign(l)==sl and sign(h)==sh
        out.append({'original':[a,b],'left':str(l),'right':str(h),'width':str(h-l),'left_sign':sl,'right_sign':sh,'bisections':steps})
    assert all(Q(a['right'])<Q(b['left']) for a,b in zip(out,out[1:]));assert len(out)==r['winding']
    (R/'refined-zero-brackets.json').write_text(json.dumps(out,indent=2)+'\n')
    for x in out:print(float((Q(x['left'])+Q(x['right']))/2),x['width'],x['bisections'])
if __name__=='__main__':main()
