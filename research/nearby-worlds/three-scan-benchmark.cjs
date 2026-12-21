"use strict";
// Synthetic-only checkpoint. Run locally: node <this file>.
const run=()=>{
let seed=1297;const U=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)+0.5)/4294967296;
function gaussian(a){for(let i=0;i<a.length;i+=2){const r=Math.sqrt(-2*Math.log(U())),t=2*Math.PI*U();a[i]=r*Math.cos(t);a[i+1]=r*Math.sin(t);}return a;}
const T=24,F=72,N=3,ds=[-.5,-.25,0,.25,.5],starts=Array.from({length:48},(_,i)=>i+12), tracks=[];
for(const j of starts)for(const d of ds)tracks.push(Array.from({length:T},(_,t)=>t*F+j+Math.round(t*d)));
const build=(track,amp)=>{const a=gaussian(new Float64Array(T*F));if(track!==null)for(const c of tracks[track])a[c]+=amp;return a;};
function best(a,b,c){let v1=-Infinity,k1=-1,v3=-Infinity,k3=-1;const root=Math.sqrt(T),root3=Math.sqrt(3*T);
 for(let k=0;k<tracks.length;k++){let x=0,y=0;for(const i of tracks[k]){x+=a[i];y+=b[i]+c[i];}const s=x/root,t=(x+y)/root3;
 if(s>v1){v1=s;k1=k;}if(t>v3){v3=t;k3=k;}}
 return [[v1,k1],[v3,k3]];
}
function ctrl(a,k){let x=0;for(const i of tracks[k])x+=a[i];return x/Math.sqrt(T);}
const train=[[],[]];for(let i=0;i<1000;i++){const y=best(build(null,0),build(null,0),build(null,0));y.forEach(([v],j)=>train[j].push(v));}
const cuts=train.map(a=>a.sort((x,y)=>x-y)[990]);
let result={};
for(const [label,amp,offamp] of [["noise",0,0],["weak",.8,0],["faint",1,0],["strong",1.6,0],["commonInterference",1.6,1.6],["targetOnlyInterference",1.6,0]]){
 const count=Array.from({length:2},()=>({raw:0,kept:0,recovered:0,flaggedControl:0}));
 for(let j=0;j<500;j++){
   const track=amp?Math.floor(U()*tracks.length):null;
   const off=[build(track,offamp),build(track,offamp)];
   const out=best(build(track,amp),build(track,amp),build(track,amp));
   out.forEach(([v,k],i)=>{if(v<cuts[i])return;count[i].raw++;
   const veto=(ctrl(off[0],k)+ctrl(off[1],k))/Math.sqrt(2)>=3.5;
   if(veto){count[i].flaggedControl++;return;}count[i].kept++;if(k===track)count[i].recovered++;});
 }
 result[label]=count;
}
return {cuts,result};
};
console.log(JSON.stringify(run(),null,2));
