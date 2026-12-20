/*
For integral A and certified prime p, compute the minimum valuation of the
full-row minors, capped at C. Zero ideals have valuation infinity. This can
supply a lower bound for m(T) in the false-lift index formula, without
enumerating minors. To translate it to an upper bound on clearing cost, use
a separately verified U>=m(B) and v(det G)+U-min(C,m(T)). A capped value
equal to C is not evidence that the true valuation equals C.

Proof: a unit pivot may be cleared using invertible row and column operations.
In the resulting block with a unit and a complementary matrix, the full-row
minor ideal equals the complementary full-row minor ideal. If all entries
are divisible by p, dividing the whole r-row block by p subtracts r from
each full-row minor valuation. If the remaining cap is <=r, stop; otherwise
the new residue precision left-r is available after division. Over Z/p^left
the returned capped value is independent of representatives since determinants
are polynomial in the entries. This handles rank-deficient images safely
as lower bounds, not as evidence of full rank.

Model replay (2,700 cases, including 1,675 saturated caps): compared exact
minor enumeration and a changed lift of every entry. Sample timings:
{"enumerate":[211,213,211,194,204],"eliminate":[34,34,33,32,38]}
Median 34 ms vs 211 ms (~6.2x) on this model only, five alternating runs.
Native rows still missing. No native speedup, bound change, or proof.
*/
"use strict";
// Return min(C, minimum valuation of a full-row minor), with min(C,infinity)=C.
function cappedMinorValuation(input,p,C) {
  if(!Number.isSafeInteger(C)||C<0 || p<=1n) throw Error("invalid cap or prime");
  // p is assumed prime; caller certifies primality.
  let left=C, value=0, A=input.map(r=>r.slice());
  if(A.length===0)return 0;
  const width=A[0].length;
  if(A.some(r=>r.length!==width))throw Error("nonrectangular");
  const mod=(x,m)=>((x%m)+m)%m;
  const inv=(x,m)=>{let a=mod(x,m), b=m, u=1n,v=0n;while(b){const k=a/b;[a,b]=[b,a-k*b];[u,v]=[v,u-k*v];}if(a!==1n)throw Error("not a unit");return mod(u,m);};
  while(A.length && left>0){
    const r=A.length, n=A[0].length;
    if(n<r)return C;
    let m=p**BigInt(left);
    A=A.map(row=>row.map(x=>mod(x,m)));
    let i=A.findIndex(row=>row.some(x=>x%p!==0n));
    if(i<0){
      if(left<=r)return C;
      A=A.map(row=>row.map(x=>x/p));left-=r;value+=r;
    }else{
      let j=A[i].findIndex(x=>x%p!==0n), row=A[i], z=inv(row[j],m);
      A=A.filter((_,k)=>k!==i).map(s=>{
        let f=mod(s[j]*z,m);return s.filter((_,k)=>k!==j).map((x,k)=>mod(x-f*row[k<j?k:k+1],m));
      });
    }
  }
  return value;
}
function det(A){if(!A.length)return 1n;return A[0].reduce((s,x,j)=>s+(j%2?-x:x)*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);}
function minorsVal(A,p,C){
  const rows=A.length,n=A[0].length;let best=C;
  function pick(from,cols){
    if(cols.length===rows){let x=det(A.map(r=>cols.map(c=>r[c]))),v=0;
      while(v<best&&x%p===0n){x/=p;v++;}best=v;return;}
    for(let j=from;j<=n-(rows-cols.length);j++)pick(j+1,[...cols,j]);
  }
  pick(0,[]);return best;
}
function run(){
  let seed=0x5eedcafe;
  function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
  let count=0,capped=0,cases=[];
  for(const p of [2n,3n,5n])for(let r=1;r<=4;r++)for(let n=r;n<=r+2;n++)for(let j=0;j<75;j++){
    let A=Array.from({length:r},(_,i)=>Array.from({length:n},()=>BigInt(rng()%29-14)*p**BigInt((i+j)%4)));
    if(j%7===0&&r>1)A[r-1]=A[0].slice();
    let C=j%9;
    const x=cappedMinorValuation(A,p,C),y=minorsVal(A,p,C);
    const m=p**BigInt(C);
    const lift=A.map(row=>row.map(a=>a+m*BigInt(rng()%13-6)));
    if(x!==y||x!==cappedMinorValuation(lift,p,C))throw Error("replay mismatch");
    count++;if(x===C)capped++;
    cases.push([A,p,C]);
  }
  const times={enumerate:[],eliminate:[]};
  for(let i=0;i<5;i++)for(const k of i%2?["eliminate","enumerate"]:["enumerate","eliminate"]){
    const f=k==="eliminate"?cappedMinorValuation:minorsVal,t=Date.now();
    let s=0;for(let j=0;j<2;j++)for(const [A,p,C] of cases)s+=f(A,p,C);
    if(s<=0)throw Error("missing valuation");times[k].push(Date.now()-t);
  }
  return {count,capped,times};
}
console.log(JSON.stringify(run(),null,2));
