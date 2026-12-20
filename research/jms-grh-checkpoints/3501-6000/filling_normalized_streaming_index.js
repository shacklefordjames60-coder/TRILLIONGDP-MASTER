/*
Control coefficient growth in the append-only capped image index.

The index lattice always contains p^C Z^d. Reduce an incoming column modulo
p^C before insertion: replacing it by that representative leaves the generated
lattice unchanged. After exact insertion, reduce each earlier column's tail
against the later triangular pivots, in increasing coordinate order. Each
subtraction is an integer unimodular basis operation and does not change
already reduced coordinates. Each pivot divides p^C since the lattice contains
p^C e_i and applying the triangular basis to a vector with its earlier
coordinates zero cannot use earlier columns. Consequently every retained
tail coordinate lies in [0,next-coordinate pivot), and each pivot is <=p^C.
This controls stored coefficient size, not the need to know native residues.

Benchmark deliberately adds large multiples of p^C that should have no effect:
{"compared":3240,"peak":{"raw":810211,"bounded":144},"times":{"raw":1432,"bounded":38}}
The exact raw and bounded routes agree on every capped prefix and on the final
uncapped index of the already capped lattice. Peak sampled intermediate size
is measured on candidate columns and Bezout updates; timing includes this
instrumentation. The example demonstrates robustness to redundant high digits,
not a representative speedup on ordinary inputs or real pairing work.
No native data, numerical proof bound change, or Lean certification.
*/
"use strict";
// Streaming index for an append-only sequence of integral columns, relative to p^C.
function createBoundedIndex(rank,p,C,normalize=true){
  const cap=p**BigInt(C);
  const basis=Array.from({length:rank},(_,i)=>Array.from({length:rank},(_,j)=>i===j?cap:0n));
  let v=C*rank, maxBits=0;
  const sample=a=>{ for(const x of a)maxBits=Math.max(maxBits,(x<0n?-x:x).toString(2).length);};
  const val=a=>{let n=0;while(a%p===0n){a/=p;n++;}return n;};
  const egcd=(a,b)=>{let u=1n,w=0n,x=0n,y=1n;while(b){const q=a/b;[a,b]=[b,a-q*b];[u,x]=[x,u-q*x];[w,y]=[y,w-q*y];}return a>0n?[a,u,w]:[-a,-u,-w];};
  function append(col){
    if(col.length!==rank)throw Error("column size");
    let a=normalize?col.map(x=>(x%cap+cap)%cap):col.slice();sample(a);
    for(let i=0;i<rank;i++){
      const b=basis[i], d=b[i], h=a[i];
      if(h===0n)continue;
      if(h%d===0n){const q=h/d;a=a.map((x,j)=>x-q*b[j]);sample(a);continue;}
      const [g,u,w]=egcd(d,h);
      basis[i]=b.map((x,j)=>u*x+w*a[j]);
      a=a.map((x,j)=>(d/g)*x-(h/g)*b[j]);
      sample(a);sample(basis[i]);v+=val(g)-val(d);
      if(basis[i][i]!==g||a[i]!==0n)throw Error("pivot");
    }
    if(normalize)for(let k=0;k<rank;k++)for(let j=k+1;j<rank;j++){
      let h=basis[k][j],b=basis[j],d=b[j],rem=(h%d+d)%d,q=(h-rem)/d;
      if(q)for(let t=j;t<rank;t++)basis[k][t]-=q*b[t];
    }
    return Math.min(C,v);
  }
  return {append,stats:()=>({maxBits,volume:v,basis:basis.map(row=>row.slice())})};
}
function hugeTest(){
 let seed=120903,peak={raw:0,bounded:0},times={raw:0,bounded:0},compared=0;
 const draw=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return BigInt((seed>>>14)%4093-2046);};
 for(const p of [2n,3n,5n])for(let r=2;r<=7;r++)for(let k=0;k<10;k++){
   const C=12+k,cap=p**BigInt(C);
   const cols=Array.from({length:18},(_,j)=>Array.from({length:r},(_,i)=>draw()*p**BigInt((i+2*j+k)%8)+cap*(draw()<<(512n+BigInt(64*k)))));
   const a=createBoundedIndex(r,p,C,false), b=createBoundedIndex(r,p,C,true),y=[],z=[];
   let t=Date.now();for(const c of cols)y.push(a.append(c));times.raw+=Date.now()-t;
   t=Date.now();for(const c of cols)z.push(b.append(c));times.bounded+=Date.now()-t;
   if(y.some((x,j)=>x!==z[j]))throw Error("threshold");
   const A=a.stats(),B=b.stats();
   if(A.volume!==B.volume)throw Error("volume");
   for(let i=0;i<r;i++)for(let j=i+1;j<r;j++)if(B.basis[i][j]<0n||B.basis[i][j]>=B.basis[j][j])throw Error("normalization");
   peak.raw=Math.max(peak.raw,A.maxBits);peak.bounded=Math.max(peak.bounded,B.maxBits);
   compared+=cols.length;
 }
 return {compared,peak,times};
}

console.log(JSON.stringify(hugeTest(),null,2));
