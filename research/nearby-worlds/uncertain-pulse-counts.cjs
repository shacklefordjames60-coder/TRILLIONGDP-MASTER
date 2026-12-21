"use strict";
// Synthetic-only checkpoint. Run locally: node <this file>.
const run=()=>{
// Exact possible rising-edge counts for a framed ternary trace.
// ? means the sample could be 0 or 1. Ends must be known low.
function counts(s){
 if(typeof s!=="string"||s.length<2||s.length>4096||!/^0[01?]*0$/.test(s))return null;
 let a=[new Set([0]),new Set()];
 for(const ch of s.slice(1)){
   const b=[new Set(),new Set()],values=ch==="?"?[0,1]:[Number(ch)];
   for(let p=0;p<2;p++)for(const k of a[p])for(const q of values)b[q].add(k+(p===0&&q===1?1:0));
   a=b;
 }
 return [...a[0]].sort((x,y)=>x-y);
}
function replay(scans,alphabet){
 const seen=new Set(),captures=new Map();let C;
 if(!Array.isArray(scans)||!scans.length)return {status:"NO_FRAME",symbol:"UNKNOWN"};
 for(const x of scans){
   if(x.sameRepeatedFrame!==true)return {status:"FRAME_NOT_COMPARABLE",symbol:"UNKNOWN"};
   if(typeof x.capture!=="string"||!x.capture||typeof x.group!=="string"||!x.group)return {status:"MISSING_PROVENANCE",symbol:"UNKNOWN"};
   if(captures.has(x.capture)&&captures.get(x.capture)!==x.group+"|"+x.trace)return {status:"PROVENANCE_CONFLICT",symbol:"UNKNOWN"};
   captures.set(x.capture,x.group+"|"+x.trace);
   if(seen.has(x.group))continue;
   seen.add(x.group);
   const N=counts(x.trace);if(!N)return {status:"UNFRAMED",symbol:"UNKNOWN"};
   C=C?C.filter(k=>N.includes(k)):N;
 }
 if(!C.length)return {status:"CONFLICT",symbol:"UNKNOWN",support:[...seen]};
 return {status:C.length===1?"COUNT_RESOLVED":"COUNT_AMBIGUOUS",counts:C,symbol:C.length===1&&alphabet==="A1Z26"&&C[0]>0&&C[0]<=26?String.fromCharCode(64+C[0]):"UNKNOWN",support:[...seen]};
}
function brute(s){
 const out=new Set();
 function step(i,p,k){if(i===s.length){out.add(k);return;}for(const q of s[i]==="?"?[0,1]:[Number(s[i])])step(i+1,q,k+(p===0&&q===1?1:0));}
 step(1,0,0);return [...out].sort((a,b)=>a-b);
}
let n=0;
for(let len=0;len<=8;len++)for(let v=0;v<3**len;v++){
 let x=v, s="0";for(let i=0;i<len;i++){s+="01?"[x%3];x=Math.floor(x/3);} s+="0";
 if(counts(s).join()!==brute(s).join())throw Error(s);n++;
}
const group=(id,pulses)=>({group:id,capture:id,sameRepeatedFrame:true,trace:"0"+"10".repeat(pulses)+"?0"});
const A=group("A",9),B=group("B",8), D=group("D",10), E=group("E",11);
const demo=[replay([A],null),replay([A,{...B,group:"A"}],null),replay([A,B],null),replay([A,B],"A1Z26"),replay([A,E],"A1Z26"),replay([{...D,sameRepeatedFrame:false}],"A1Z26"),replay([A,{...B,group:"A",capture:"A"}],"A1Z26")];
const statuses=["COUNT_AMBIGUOUS","COUNT_AMBIGUOUS","COUNT_RESOLVED","COUNT_RESOLVED","CONFLICT","FRAME_NOT_COMPARABLE","PROVENANCE_CONFLICT"];
if(demo.some((r,i)=>r.status!==statuses[i])||demo[2].symbol!=="UNKNOWN"||demo[3].symbol!=="I")throw Error("control");
return {n,demo};
};
console.log(JSON.stringify(run(),null,2));
