from adaptive import *

def direct_shift():
    p=Path(__file__).parent
    full=json.loads((p/'fresh-320.json').read_text());br=json.loads((p/'deep-brackets.json').read_text())
    h=[rnd(Q(a)*32**k/2,Q(b)*32**k/2) for k,(a,b) in enumerate(full['scaled_power_sums'])]
    m=shifted(h)
    for row in br['rows']:
        l,u=Q(row['lower']),Q(row['upper']); xlo,xhi=16/u**2,16/l**2
        vlo,vhi=xlo/C-1,xhi/C-1
        assert 0<vlo<=vhi
        x=rnd(xlo,xhi);v=rnd(vlo,vhi)
        for k in range(len(m)):
            m[k]=sub(m[k],x);x=mul(x,v)
    old=shifted(residual(full,br));out=[]
    for (a,b),(c,d) in zip(old,m):
        lo,hi=max(a,c),min(b,d);assert lo<=hi;out.append((lo,hi))
    return out,old

if __name__=='__main__':
    m,old=direct_shift();print('improved',sum(b-a<d-c for (a,b),(c,d) in zip(m,old)),flush=True)
    for s in range(1320,1361,2):
        (a,b),n,e=adaptive(s,m);print(s,n,float(Q(b-a,S)),float(Q(a+b,2*S)),max(abs(a),abs(b))<m[0][0],flush=True)
