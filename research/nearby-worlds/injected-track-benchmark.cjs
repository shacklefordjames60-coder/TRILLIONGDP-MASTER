"use strict";
// Synthetic-only checkpoint. Run locally: node <this file>.
const run=()=>{
let seed=4289171;const U=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)+0.5)/4294967296;
const normal=()=>Math.sqrt(-2*Math.log(U()))*Math.cos(2*Math.PI*U());
const T=24,F=96, starts=Array.from({length:64},(_,i)=>i+16),drifts=[-0.5,-0.25,0,.25,.5], root=Math.sqrt(T);
function frame(hit){const a=Array.from({length:T},()=>Float64Array.from({length:F},normal));if(hit)for(let t=0;t<T;t++)a[t][hit.j+Math.round(t*hit.d)]+=hit.amp;return a;}
function at(a,j,d){let v=0;for(let t=0;t<T;t++)v+=a[t][j+Math.round(t*d)];return v/root;}
function best(a){let val=-Infinity,j,d;for(const k of starts)for(const e of drifts){const s=at(a,k,e);if(s>val){val=s;j=k;d=e;}}return {val,j,d};}
function trial(amp,type,cut){
 const h={j:starts[Math.floor(U()*starts.length)],d:drifts[Math.floor(U()*drifts.length)],amp},on=frame(type==="quiet"?null:h),off=frame(type==="matchedRFI"?h:null);
 const a=best(on),c=at(off,a.j,a.d);
 const hit=a.val>=cut, veto=c>=3.5, match=a.j===h.j&&a.d===h.d;
 return {hit,veto,match};
}
const train=Array.from({length:1000},()=>best(frame(null)).val).sort((a,b)=>a-b),cut=train[990];
const stats={};
for(const [id,amp,type] of [["noise",0,"quiet"],["veryFaint",0.8,"signal"],["faint",1.0,"signal"],["moderate",1.3,"signal"],["strong",1.6,"signal"],["sameTrackRFI",1.6,"matchedRFI"]]){
 let flagged=0,retained=0,recovered=0,matchedFlags=0,vetoed=0;
 for(let i=0;i<500;i++){const r=trial(amp,type,cut);if(r.hit){flagged++;if(r.match)matchedFlags++;if(r.veto)vetoed++;if(!r.veto){retained++;if(r.match)recovered++;}}}
 stats[id]={flagged,retained,recovered,matchedFlags,vetoed};
}
return {cut,stats};
};
console.log(JSON.stringify(run(),null,2));
