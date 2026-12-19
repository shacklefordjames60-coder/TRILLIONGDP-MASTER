# JShackleford CMIE — exact denominator test for a two-eigenspace block

The [standalone class lattice](RALLIS-SPLIT-EXPLICIT-U2-ALL-PRIME-SMITH.md) showed that eigenvalue valuations alone can miss a denominator. When a candidate block has exactly two nonzero eigenspaces, their separation gives an exact and simpler correction.

Let L be the fixed DVR lattice, and Π the projection onto the first of two complementary eigenspaces over its fraction field. Set c to the smallest nonnegative integer for which π^c Π is integral on L. A nonzero projection has minimum matrix-entry valuation −c: its eigenvalue 1 prevents that valuation from being positive. The minimum entry valuation h(F) of the operator F=fΠ+g(I−Π), with v(0)=∞, is exactly

    h(F)=min(v(f), v(g), v(f−g)−c).

Indeed F=gI+(f−g)Π gives the lower bound by the ultrametric inequality. Eigenvalues of a matrix integral after scaling by π^−h(F) have nonnegative valuation, so h(F) is at most min(v(f),v(g)). If v(f−g)−c is smaller than that spectral minimum, a minimum-valuation entry of (f−g)Π cannot be canceled by the corresponding entry of gI, giving equality in this case too.

Thus integrality is equivalent to all three tests: f integral, g integral, and f−g divisible by π^c. The same formula gives the exact least clearing exponent, max(0,−h(F)). It also quantifies the contrast: congruent f and g can overcome a nonintegral projector. One must not infer failure from a nonintegral projector by itself.

## Obtain c without computing an eigenbasis

If one known operator T acts as distinct scalars λ,μ on the two eigenspaces, use Π=(T−μI)/(λ−μ). The exponent c is v(λ−μ)−h(T−μI) in the given lattice basis. For a threshold check, it suffices to know enough true local precision to decide that difference or a tight enough inequality; precision not resolving the minimum is inconclusive. Underlying hypotheses include the block really having these two eigenspaces, the same lattice for T and F, and the correct scalars. For more than two eigenspaces the displayed exact minimum need not apply.

For the standalone example, T=2J_3, λ=6 and μ=0, and at 3 the projector depth is 1. The two scalars 403/240 and 6448/6615 have valuations −1 and −3 and their difference has valuation −3. The formula gives h(F)=−4, agreeing with the lattice profile. This is not a claim that the project's actual block is two-eigenspace.

The code compares the formula with direct exact entry valuations for 6,048 cases, including 3,353 cases where the lattice has a larger denominator than the scalar valuations alone predict. No marked pairing or new Riemann bound has been established.

```js
console.log((() => {
function val(x,p){if(x===0n)return Infinity;let r=0;while(x%p===0n){x/=p;r++}return r;}
const mm=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,i)=>s+x*b[i][j],0n)));
let checks=0,extra=0,depths=0;
for(const p of [2n,3n,5n])for(let c=0;c<=6;c++)for(let j=0;j<24;j++)for(let k=0;k<12;k++){
 const pc=p**BigInt(c), h=BigInt(j-12), t=BigInt(k-6);
 const U=[[1n+h*t,h],[t,1n]], Ui=[[1n,-h],[-t,1n+h*t]];
 const P=mm(mm(U,[[pc,1n],[0n,0n]]),Ui);
 const ctr=c-Math.min(...P.flat().map(x=>val(x,p)));
 if(c!==ctr)throw Error('projector depth');depths++;
 const f=BigInt(j-10)*p**BigInt(k%4), g=k%3===0?f:BigInt(11-k)*p**BigInt(j%4), denominator=(j+k)%7;
 const M=P.map((r,i)=>r.map((z,l)=>(i===l?pc*g:0n)+(f-g)*z));
 const direct=Math.min(...M.flat().map(x=>val(x,p)))-c-denominator;
 const expected=Math.min(val(f,p)-denominator,val(g,p)-denominator,val(f-g,p)-denominator-c);
 if(direct!==expected)throw Error('denominator identity');
 if(direct<Math.min(val(f,p),val(g,p))-denominator)extra++;
 checks++;
}
return {checks,depths,extra};
})());
```
