/*
Model-only benchmark. Measured using the same deterministic inputs, alternating
the execution order, five repetitions after warmup. Timings are environmental.
{"checkpoints":18,"rebuild":{"eliminations":10947,"rows":1072},"incremental":{"eliminations":3848,"rows":288},"redundant":216,"ms":{"rebuild":[195,190,190,194,190],"incremental":[68,74,68,67,70]}}
Median: rebuild 190 ms; incremental 68 ms (~2.8x). The incremental method
processed 288 vs 1,072 rows and 3,848 vs 10,947 pivot eliminations.
The transformation y*row-x*pivot is exact in the rational row space; dividing
by a common gcd is also exact there. This preserves the zero-constraint kernel,
not individual integral determinantal ideals. Do not interpret its normalized
pivot values as source valuations. Keep raw arithmetic input for source and
integral-lattice checks. Rows must be exact, and finite model agreement is not
a native pairing check. For removals, basis changes or modified input, rebuild.
*/
// Exact incremental row-basis benchmark for finite false-lift model constraints.
// Run: node filling_incremental_rows.js. No native pairing or valuation is computed.
"use strict";
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;};
function primitive(row) {
  let d=0n; for(const a of row) d=gcd(d,a);
  if(!d) return row;
  if(row.find(a=>a!==0n)<0n)d=-d;
  return d===1n?row:row.map(x=>x/d);
}
function add(basis,input,m) {
  let row=primitive(input.slice());
  for(const {p,w} of basis) if(row[p]!==0n) {
    const x=row[p], y=w[p];
    row=primitive(row.map((a,j)=> y*a-x*w[j]));
    m.eliminations++;
  }
  const p=row.findIndex(a=>a!==0n);
  if(p<0)return false;
  const pos=basis.findIndex(x=>x.p>p);
  if(pos<0)basis.push({p,w:row});else basis.splice(pos,0,{p,w:row});
  return true;
}
const serial=b=>b.map(x=>x.p+":"+x.w.join(",")).join("|");
function stream(seed,k,width){
  let state=seed>>>0;
  const draw=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return BigInt((state>>>16)%13-6);};
  const vectors=Array.from({length:k},()=>Array.from({length:width},draw)), rows=[];
  const expected=[];
  for(let start=0;start<k;start+=4){
    const end=Math.min(k,start+4);
    for(let i=start;i<end;i++)rows.push(vectors[i]);
    for(let i=0;i<12;i++)rows.push(vectors[start+i%(end-start)].map((v,j)=>2n*v-3n*vectors[(start+i+1)%end][j]));
    expected.push(end);
  }
  return {rows,expected};
}
function run(repeat=5){
  const test=[{seed:81,k:16,width:24},{seed:97,k:24,width:32},{seed:127,k:32,width:44}].map(({seed,k,width})=>stream(seed,k,width));
  function pass(incremental){
    const m={eliminations:0,rows:0}, snapshots=[];
    let redundant=0;
    for(const {rows,expected} of test){
      let basis=[];
      for(let q=0;q<expected.length;q++){
        const hi=(q+1)*16;
        if(!incremental) basis=[];
        for(let i=incremental?q*16:0;i<hi;i++){
          m.rows++;if(!add(basis,rows[i],m))redundant++;
        }
        if(basis.length!==expected[q])throw Error("unexpected rank");
        snapshots.push(serial(basis));
      }
    }
    return {m,snapshots,redundant};
  }
  const a=pass(false), b=pass(true);
  if(a.snapshots.some((s,i)=>s!==b.snapshots[i]))throw Error("model checkpoint mismatch");
  for(const {rows} of test){
    const basis=[],m={eliminations:0};
    for(const row of rows) add(basis,row,m);
    if(rows.some(row=>add(basis,row,m)))throw Error("row outside retained span");
  }
  const times={rebuild:[],incremental:[]};
  for(let i=0;i<repeat;i++)for(const mode of i%2?["incremental","rebuild"]:["rebuild","incremental"]){
    const t=Date.now();pass(mode==="incremental");times[mode].push(Date.now()-t);
  }
  return {checkpoints:a.snapshots.length,rebuild:a.m,incremental:b.m,redundant:b.redundant,ms:times};
}
console.log(JSON.stringify(run(),null,2));
