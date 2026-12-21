"use strict";
// Synthetic-only checkpoint. Run locally: node <this file>.
const run=()=>{
let h=824730;
const U=()=>((h=(Math.imul(h,1664525)+1013904223)>>>0)+.5)/4294967296;
const jitter=a=>a+(U()-.5)*.45;
function trace(n){
 let s=Array.from({length:4},()=>jitter(0));
 for(let k=0;k<n;k++){
  s.push(...Array.from({length:2+Math.floor(3*U())},()=>jitter(1)));
  s.push(...Array.from({length:2+Math.floor(3*U())},()=>jitter(0)));
 }
 s.push(...Array.from({length:4},()=>jitter(0)));return s;
}
function fromPulses(x,scheme){
 if(!Array.isArray(x)||x.length<3||x.length>1024||!x.every(Number.isFinite))return {status:"INVALID"};
 if(x.some(z=>z>=.3&&z<=.7))return {status:"AMBIGUOUS"};
 const b=x.map(z=>z>.7?1:0); if(b[0]||b[b.length-1])return {status:"UNFRAMED"};
 const N=b.slice(1).reduce((a,z,i)=>a+(z===1&&b[i]===0?1:0),0);
 return {status:N?"COUNTED":"NO_PULSES",N,symbol:scheme==="LATIN_ALPHABET_1_TO_26"&&N>=1&&N<=26?String.fromCharCode(64+N):"UNKNOWN",origin:"UNKNOWN",transmit:false};
}
function bits(b){
 if(!/^[01]{8}$/.test(b))return null;
 return [...b].reduce((a,z)=>2*a+Number(z),0);
}
let nines=0,other=0,ambiguous=0,unknown=0;
for(let i=0;i<500;i++){
 const t=trace(9),x=fromPulses(t,"LATIN_ALPHABET_1_TO_26"),y=fromPulses(t,null);
 if(x.N!==9||x.symbol!=="I"||y.symbol!=="UNKNOWN")throw Error("I");
 nines++;unknown++;
 const r=1+(i%25),m=r>=9?r+1:r,z=fromPulses(trace(m),"LATIN_ALPHABET_1_TO_26");
 if(z.N!==m||z.symbol==="I")throw Error("non-I");other++;
 t[t.findIndex(q=>q>.7)]=.5;if(fromPulses(t,"LATIN_ALPHABET_1_TO_26").status!=="AMBIGUOUS")throw Error("uncertain");ambiguous++;
}
if(bits("01001001")!==73||bits("00001001")!==9||String.fromCharCode(73)!=="I")throw Error("ASCII mismatch");
return {nines,other,ambiguous,unknown,asciiI:bits("01001001"),ordinalI:bits("00001001")};
};
console.log(JSON.stringify(run(),null,2));
