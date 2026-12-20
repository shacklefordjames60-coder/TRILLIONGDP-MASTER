/*
Append-only capped index for integral evaluation columns in fixed row coordinates.
Keep a triangular Z-basis of L = im(A)+p^C Z^d, beginning with p^C I.
At a pivot d>0 and new coefficient h, if d divides h, subtract the exact
multiple. Otherwise Bezout gives u*d+w*h=g=gcd(d,h); replace (b,a) by
(u*b+w*a, -(h/g)*b+(d/g)*a). The transform has determinant 1, so it preserves
the span and clears the new column at this pivot. After all pivots, the
index has valuation sum v_p(diagonal). Cap this sum at C: if the Smith
exponents of im(A) at p are e_i (infinity allowed), adding p^C I gives
sum min(e_i,C); capping that sum returns min(C, sum e_i).
A saturated cap is only a lower certificate. Coordinate changes, removals,
and a larger requested cap need a rebuild (or an independently valid update).
Exact BigInt arithmetic; no claim about bit growth for large input.

Sample benchmark: {"comparisons":8100,"brute":2700,"timings":{"rebuild":[101,98,90,94,100],"stream":[20,20,22,21,21]}}
Median 21 ms for append-only updates versus 98 ms for rebuilding the capped
calculation at each prefix (~4.7x); the benchmarks from distinct checkpoints
are not multiplicative. All 8,100 prefixes matched the full capped algorithm;
2,700 also matched independent minor enumeration. Synthetic only: no genuine
pairing data, benchmark bound change, or Lean certification.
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


// Streaming index for an append-only sequence of integral columns, relative to p^C.
function createIndex(rank,p,C){
  const cap=p**BigInt(C);
  const basis=Array.from({length:rank},(_,i)=>Array.from({length:rank},(_,j)=>i===j?cap:0n));
  let v=C*rank;
  const val=a=>{let n=0;while(a%p===0n){a/=p;n++;}return n;};
  const egcd=(a,b)=>{let u=1n,w=0n,x=0n,y=1n;while(b){const q=a/b;[a,b]=[b,a-q*b];[u,x]=[x,u-q*x];[w,y]=[y,w-q*y];}return a>0n?[a,u,w]:[-a,-u,-w];};
  function append(col){
    if(col.length!==rank)throw Error("column size");
    let a=col.slice();
    for(let i=0;i<rank;i++){
      const b=basis[i], d=b[i], h=a[i];
      if(h===0n)continue;
      if(h%d===0n){const q=h/d;a=a.map((x,j)=>x-q*b[j]);continue;}
      const [g,u,w]=egcd(d,h);
      basis[i]=b.map((x,j)=>u*x+w*a[j]);
      a=a.map((x,j)=>(d/g)*x-(h/g)*b[j]);
      v+=val(g)-val(d);
      if(basis[i][i]!==g||a[i]!==0n)throw Error("pivot");
    }
    return Math.min(C,v);
  }
  return {append};
}
function streamingTest(){
  let state=73317;
  function rand(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state>>>15;}
  const cases=[];let comparisons=0, brute=0;
  for(const p of [2n,3n,5n])for(let r=1;r<=5;r++)for(let k=0;k<45;k++){
    const C=k%9;
    const cols=Array.from({length:12},(_,j)=>Array.from({length:r},(_,i)=>BigInt(rand()%29-14)*p**BigInt((i+j+k)%4)));
    if(k%5===0&&r>1)for(const c of cols)c[r-1]=c[0];
    const idx=createIndex(r,p,C);
    for(let j=0;j<cols.length;j++){
      const ans=idx.append(cols[j]), A=cols[0].map((_,i)=>cols.slice(0,j+1).map(c=>c[i]));
      if(ans!==cappedMinorValuation(A,p,C))throw Error("prefix mismatch");
      comparisons++;
      if(j<r+1){if(ans!==minorsVal(A,p,C))throw Error("minor mismatch");brute++;}
    }
    cases.push([r,p,C,cols]);
  }
  const timings={rebuild:[],stream:[]};
  for(let i=0;i<5;i++)for(const k of i%2?["stream","rebuild"]:["rebuild","stream"]){
    const t=Date.now();let sum=0;
    for(const [r,p,C,cols] of cases){
      if(k==="stream"){
        const s=createIndex(r,p,C);for(const col of cols)sum+=s.append(col);
      }else for(let j=0;j<cols.length;j++){
        const A=cols[0].map((_,i)=>cols.slice(0,j+1).map(c=>c[i]));sum+=cappedMinorValuation(A,p,C);
      }
    }
    if(!sum)throw Error("empty comparison");timings[k].push(Date.now()-t);
  }
  return {comparisons,brute,timings};
}

console.log(JSON.stringify(streamingTest(),null,2));
