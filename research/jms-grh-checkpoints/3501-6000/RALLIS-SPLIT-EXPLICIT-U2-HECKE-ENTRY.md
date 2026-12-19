# JShackleford CMIE — an exact global Hecke entry in a standalone principal-level example

This is an end-to-end arithmetic check of one Hecke entry in a definite unitary group with an explicit split place and principal level. It is **not** the marked principal-level block in the Riemann project and does not supply its Gram determinant.

## Input and result

Take E=Q(i), H=I_2, trivial coefficient weight, and K maximal integral except for the principal congruence kernel modulo (3) at the inert place above 3. At the split rational prime 5 choose w=(2+i), where i≡3 mod 5. Take the identity global class as both source and destination. For the unnormalized spherical indicator of diag(π,1), with local K-volume one, the entry of the Hecke operator in the identity class is exactly **2**: only the two coordinate-line neighbors return to that class. This does not identify the destinations of the other four neighbors.

There are six right neighbors at w, identified by the image line of their lattice in F_5². Their components at the conjugate place are forced by the unitary embedding, and they are the identity away from 5. A neighbor returns to the identity class precisely when there is a global rational unitary γ giving that lattice at w, integral with unit determinant away from 5, and equal to I modulo (3). The rational witness and its local inverse determine the needed level element; at the conjugate split place its condition follows from the unitary relation. For trivial weight each such neighbor has coefficient one. No division by the number of neighbors is applied.

## Exact exhaustive check

Any witness is integral away from 5. At w it is integral and has determinant valuation 1. At the conjugate place its entries have valuations at least −1, by the index-5 lattice condition and the conjugate inverse relation. Hence γ=A/5 with Gaussian integer entries. From A*A=25 I, each column of A has squared norm 25, which exhaustively bounds each integer coordinate by 5. The checker enumerates all such columns and pairs them subject to Hermitian orthogonality.

It checks A≡5I modulo (3), entry integrality at w by reducing mod 5 under the chosen Hensel root, and exact determinant valuation 1 by checking v_w(det A)=3 (modulo 5^4). Image lines are computed from A/5 modulo w, using mod 25 data before division by 5. These local tests are exact: at w a lattice of index 5 with the specified residue image is the preimage of that line, and away from 5 integrality of the inverse follows from unitarity because 5 is a unit.

There are 248 possible columns, 1,440 unitary pairs, 13 that satisfy the level condition at 3, and 4 whose entries are integral at w. Two of those four have the required determinant valuation. The two witnesses are diagonal with off-identity entry (-4+3i)/5, once in each diagonal position. This entry equals i(2+i)/(2-i) and is 1 modulo (3). Their image lines are distinct, so even if one counts neighbors rather than witnesses, the entry is 2.

This tests the complete local-to-global witness path from the [neighbor export](RALLIS-SPLIT-HECKE-NEIGHBOR-EXPORT.md) and [global bounds](RALLIS-SPLIT-GLOBAL-TRANSPORT-BOUND.md) on a real arithmetic example. That example is not a benchmark against the actual source block. The project's marked input, bound, and independent-proof status remain unchanged.

```js
console.log((() => {
const m=(x,p)=>((x%p)+p)%p;
const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], neg=([a,b])=>[-a,-b], bar=([a,b])=>[a,-b],n=([a,b])=>a*a+b*b;
let root=3;for(let p=5;p<625;p*=5){const a=Array.from({length:5},(_,i)=>root+p*i).filter(x=>m(x*x+1,5*p)===0);if(a.length!==1)throw Error('root');root=a[0];}
const ev=([a,b],p)=>m(a+root*b,p);
const es=[];for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++)if(a*a+b*b<=25)es.push([a,b]);
const cols=[];for(const a of es)for(const b of es)if(n(a)+n(b)===25)cols.push([a,b]);
const mod3=(z,a)=>m(z[0]-a,3)===0&&z[1]%3===0;
const lines={"∞":[],0:[],1:[],2:[],3:[],4:[]};let unitary=0, congruent=0,integral=0;
for(const [a,c] of cols)for(const [b,d] of cols){
 if(add(mul(bar(a),b),mul(bar(c),d)).some(Boolean))continue;
 unitary++;if(!mod3(a,5)||!mod3(d,5)||!mod3(b,0)||!mod3(c,0))continue;
 congruent++;const v=[a,b,c,d];if(v.some(z=>ev(z,5)!==0))continue;
 integral++;
 const D=add(mul(a,d),neg(mul(b,c)));const nd=ev(D,625);
 if(nd%125||!nd)continue;
 const [A,B,C,D0]=v.map(z=>ev(z,25)/5),x=A||B,y=A?C:B?D0:0;
 if(!x&&!y){if(C||D0)lines["∞"].push(v);else throw Error('rank zero');}
 else{const key=x===0?"∞":m(y*[0,1,3,2,4][x],5);lines[key].push(v);}
}
const counts=Object.fromEntries(Object.entries(lines).map(([k,v])=>[k,v.length]));return {root,cols:cols.length,unitary,congruent,integral,counts,witnesses:lines};
})());
```
