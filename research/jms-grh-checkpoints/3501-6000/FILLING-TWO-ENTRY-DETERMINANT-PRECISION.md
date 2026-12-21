# JShackleford–Miles checkpoint: paired determinant precision without a full recomputation

This targets the determinant measurements needed in the [twist interval checkpoint](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/060f5ba3574d783a2d54f34e63f47a57137f1590/research/jms-grh-checkpoints/3501-6000/FILLING-TWIST-INTERVAL-RECOVERY.md). It does not supply the native matrix.

Let a center matrix A over a DVR have nonzero determinant D of valuation k. For two independently uncertain matrix entries, insert errors e x and f y, with e and f known powers of a uniformizer and x,y ranging over the valuation ring. Write the determinant correction as

    e c_1 x + f c_2 y + e f c_12 x y.

Here c_1,c_2 are signed cofactors at the specified entries. The mixed coefficient vanishes if the entries share a row or column; otherwise it is the signed complementary minor deleting both rows and columns. Compare each of the three weighted coefficients to valuation k+1 in integer local units. All pass if and only if every perturbation keeps D unchanged modulo uniformizer^(k+1), so the leading determinant residue and valuation are certified. Sufficiency is termwise. Necessity follows by evaluating the correction at (1,0), (0,1) and (1,1), then subtracting to isolate the mixed term. Failure disproves uniform preservation of the leading residue, not necessarily the valuation alone. For coupled, rather than independent, errors a necessary condition requires that those Boolean choices are actually allowed. For more than two independent uncertain entries, their individual/pair tests alone need not catch higher-order terms.

Why useful: when only two entries need refinement, use two cofactors and one minor rather than recomputing a determinant for every admissible perturbation. A mixed term is genuinely necessary: at p=2, A=((0,1),(1,0)) has determinant −1; changing either diagonal alone has no effect, but changing both from 0 to 1 gives zero. The actual Gram and numerator inputs and their error model must still be supplied.

Replayed 152,064 exact two-by-two cases against the four Boolean choices; in 664 distinct-row/column cases both first-order terms passed but the mixed term failed. These are model results, not native pairing measurements. The benchmark remains 1,048.27 against 2, with no independent proof.

Runnable JavaScript body:

```js
let n=0,split=0;
const pow=(b,e)=>b**BigInt(e);
function v(x,p){if(!x)return Infinity;let q=0;while(x%p===0n){x/=p;q++;}return q;}
for(const p of [2n,3n,5n,7n])for(let a=-3n;a<=3n;a++)for(let b=-3n;b<=3n;b++)for(let c=-3n;c<=3n;c++)for(let d=-3n;d<=3n;d++){
 const D=a*d-b*c;if(!D)continue;const k=v(D,p)+1,mod=pow(p,k);
 for(let E=0;E<=2;E++)for(let F=0;F<=2;F++){
 const e=pow(p,E),f=pow(p,F);
 const ok=[e*d,f*a,e*f].every(x=>x%mod===0n);
 for(const xy of [0,1]){ // check separately for distinct rows/columns and shared row
 const same=xy===1;
 const coeffs=same?[e*d,-f*c,0n]:[e*d,f*a,e*f];
 let all=true;for(let x=0n;x<=1n;x++)for(let y=0n;y<=1n;y++){
 const H=same?(a+e*x)*d-(b+f*y)*c:(a+e*x)*(d+f*y)-b*c;
 if((H-D)%mod!==0n)all=false;
 }
 const expected=coeffs.every(x=>x%mod===0n);
 if(all!==expected||(!same&&expected!==ok))throw Error("wrong");
 if(!same&&!expected&&coeffs.slice(0,2).every(x=>x%mod===0n))split++;
 n++;
 }
 }
}
return {n,split};
```
