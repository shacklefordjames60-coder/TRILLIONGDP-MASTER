"""Supplementary small-prime discriminant audit, not a global maximality claim."""
import json, math
from sympy import Matrix, sympify, primerange, trace
from verify import local_enlarge, conductor, ck, counts

def main():
    counts.clear()  # ignore module-initialization crosschecks in this supplement
    data=json.load(open('results.json')); out={}
    for weight,w in data['weights'].items():
        if 'relative_order' not in w: continue
        d=w['dimension']; H=[Matrix(w['matrices'][str(i)]) for i in range(1,d+1)]
        B=sympify(w['relative_order']['overorder_basis'],locals={'Matrix':Matrix})
        D=int(w['remaining_discriminant']); factors={}; rem=D; stages=[]
        for p0 in primerange(2,1001):
            p=int(p0);e=0
            while rem%p==0:rem//=p;e+=1
            if e:factors[p]=e
            if e>=2 and p not in (2,3,5,7):
                B,stage=local_enlarge(H,p,B);stages.append(stage)
        ck('factor reconstruction',D==rem*math.prod(p**e for p,e in factors.items()))
        result=conductor(H,B)
        ck('discriminant identity',result['overorder_discriminant']*result['overorder_index']**2==w['order_discriminant'])
        out[weight]={'small_prime_factors_before':factors,'unfactored_cofactor_before':rem,'extra_stages':stages,'relative_order':result,'global_maximality':'NOT_CERTIFIED'}
    json.dump({'weights':out,'counts':dict(counts),'total':sum(counts.values())},open('audit.json','w'),indent=2,sort_keys=True,default=int)
    for k,w in out.items():print(k,w['extra_stages'],w['relative_order']['overorder_index'],w['relative_order']['quotient_snf'][-1])
    print('assertions',sum(counts.values()))
if __name__=='__main__':main()
