/*
Source-specific reduction for evaluating COMPARISON OUTPUT residues.
Pinned input: LiftVolumeHeight.lean lines 378–425,
https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L378-L425
The tight frame gives U phi = sum_a f'_a (n_Aut <f'_a,phi>).
At a prime coprime to the twist conductor, the source certifies integrality
of the glued vector and coefficient using the conjugate embedding as well.

For a batch of input generators y_j and fixed evaluations H, write the paired
output matrix as sum_a V_a W_a, where V_a is the column H(f'_a), and W_a is
the row of n_Aut <f'_a,y_j>. Assume the chosen H yields integral entries or
first clear and track a common evaluation denominator. Let v_min mean the
least valuation of an entry (infinity for zero). If
  v_min(V_a) + v_min(W_a) >= C,
the entire outer product vanishes modulo p^C. Even if a term is retained,
the same test works per entry. This gives the exact capped residues because
the discarded terms are individually zero to that precision. A disjoint
symbolic partition with the same lower bound on every omitted member can
skip those members without enumeration, but the source supplies no such
partition here. A general p-adic place uses its actual normalization.

Do not treat individual frame vectors or truncated real sums as orthogonal
to false lifts. The native full comparison output has that property; the
residue calculation represents the full output only at the certified cap.
Neither source integrality nor complex smallness by itself proves the
strict valuation threshold or lets us omit any untested frame index.

Synthetic model: {"cases":2100,"total":50400,"dropped":29713,"bruteProducts":907200,"sparseProducts":273511}.
Exact residues matched in 2,100 cases; 29,713 whole terms were dropped,
with 273,511 vs 907,200 scalar products (~70% fewer). This counts products,
not total time or native sparsity. Actual source rows and pairing data remain
missing; there is no new proof bound.
*/
"use strict";
function run(){
 const reduce=(x,m)=>((x%m)+m)%m;
 let seed=28101, cases=0, dropped=0,total=0, bruteProducts=0,sparseProducts=0,tailRank=0;
 const next=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return BigInt((seed>>>16)%17-8);};
 for(const p of [2n,3n,5n])for(let d=1;d<=5;d++)for(let C=1;C<=7;C++)for(let m=0;m<20;m++){
  const cap=p**BigInt(C), rows=6, terms=24;
  const get=(n,k)=>Array.from({length:n},()=>next()*p**BigInt(k));
  const v=x=>{let k=0;while(k<C&&x%p===0n){x/=p;k++;}return k;};
  const val=x=>x.reduce((a,b)=>Math.min(a,v(b)),C);
  const all=Array.from({length:rows},()=>Array(d).fill(0n)), fast=all.map(r=>r.slice());
  for(let k=0;k<terms;k++){
    const a=get(rows,(k+m)%5),b=get(d,(k+2*m)%5);total++;
    for(let i=0;i<rows;i++)for(let j=0;j<d;j++){all[i][j]+=a[i]*b[j];bruteProducts++;}
    if(val(a)+val(b)>=C){dropped++;continue;}
    for(let i=0;i<rows;i++)for(let j=0;j<d;j++)if(v(a[i])+v(b[j])<C){fast[i][j]+=a[i]*b[j];sparseProducts++;}
  }
  if(all.some((r,i)=>r.some((x,j)=>reduce(x,cap)!==reduce(fast[i][j],cap))))throw Error("bad pruning");
  cases++;
 }
 return {cases,total,dropped,bruteProducts,sparseProducts};
}
console.log(JSON.stringify(run(),null,2));
