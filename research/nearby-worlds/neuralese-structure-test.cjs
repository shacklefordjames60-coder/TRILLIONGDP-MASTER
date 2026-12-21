"use strict";
// Synthetic-only checkpoint. Run locally: node <this file>.
const run=()=>{
let seed=61031;
const draw=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
const samples=n=>Array.from({length:n},()=>{const a=1+draw(6),b=1+draw(6);return [a,b,a+b];});
const pack=(rows,gap=2,frame=5)=>rows.map(r=>r.map(v=>"1".repeat(v)).join("0".repeat(gap))).join("0".repeat(frame));
function unpack(s,gap,frame) {
 const tokens=s.match(/1+|0+/g)??[];let triples=[],v=[];
 for(const t of tokens){
  if(t[0]==="1")v.push(t.length);
  else if(t.length===frame){if(v.length!==3)return [];triples.push(v);v=[];}
  else if(t.length!==gap)return [];
 }
 return v.length===3?triples.concat([v]):[];
}
const rules={sum:(a,b)=>a+b,max:Math.max,product:(a,b)=>a*b,first:a=>a,secondPlusOne:(_,b)=>b+1};
function rate(rows,f){return rows.filter(([a,b,c])=>f(a,b)===c).length;}
const train=samples(64),future=samples(500);
const wire=pack(train), options=[];
for(let gap=1;gap<=3;gap++)for(let frame=4;frame<=6;frame++){
 const X=unpack(wire,gap,frame);if(X.length!==train.length)continue;
 for(const [rule,f] of Object.entries(rules))options.push({gap,frame,rule,matches:rate(X,f)});
}
options.sort((a,b)=>b.matches-a.matches);
const best=options[0],parse=s=>unpack(s,best.gap,best.frame),f=rules[best.rule];
let c=future.map(x=>x[2]);for(let i=c.length-1;i>0;i--){const j=draw(i+1);[c[i],c[j]]=[c[j],c[i]];}
const shuffled=future.map(([a,b],i)=>[a,b,c[i]]);
const machineOnly=future.map(()=>[2,3,5]); // Structured telemetry can obey exactly the same rule.
const corrupted=pack(future).replace(/00000/,"0000");
const result={best,training:train.length,heldOutMatched:rate(parse(pack(future)),f),heldOut:future.length,shuffledMatched:rate(parse(pack(shuffled)),f),machineOnlyMatched:rate(parse(pack(machineOnly)),f),corruptedRejected:parse(corrupted).length===0,meaning:"UNKNOWN",sender:"UNKNOWN",actions:"NONE"};
if(best.rule!=="sum"||best.gap!==2||best.frame!==5||result.heldOutMatched!==500||!result.corruptedRejected)throw Error("unexpected demo");
return result;
};
console.log(JSON.stringify(run(),null,2));
