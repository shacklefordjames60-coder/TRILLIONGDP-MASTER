import { simulate, scenarios } from './spiking_network.mjs';
function regression(){
 const b=scenarios(), checks=[];
 const check=(name,ok)=>{if(!ok)throw Error("failed: "+name);checks.push(name);};
 const reject=f=>{try{f();return false;}catch{return true;}};
 check("silent baseline",simulate({kinds:["E","I"],drive:[0,0]}).counts.every(x=>x===0));
 check("excitation reaches postsynaptic neuron",b.excitation.counts[1]>0&&b.excitation.events>0);
 check("inhibition reduces postsynaptic firing",b.inhibition.counts[1]<b.excitation.counts[1]);
 check("adaptation changes bounded thresholds",b.adaptive.threshold.some(x=>x!==-50)&&b.adaptive.threshold.every(x=>x>=-55&&x<=-40));
 check("equal pulse counts, distinct temporal trace",b.early.counts[0]===b.late.counts[0]&&b.early.counts[0]>0&&b.late.trace[0]>b.early.trace[0]);
 check("deterministic replay",JSON.stringify(b)===JSON.stringify(scenarios()));
 check("refractory spacing",Object.values(b).every(r=>r.spikes.every(s=>s.every((t,i)=>!i||t-s[i-1]>=2))));
 check("sign constraint",reject(()=>simulate({kinds:["I","E"],drive:[0,0],edges:[{pre:0,post:1,w:1}]})));
 check("time grid rejection",reject(()=>simulate({kinds:["E"],drive:[0],dt:0})));
 check("combined drive rejection",reject(()=>simulate({kinds:["E"],drive:[40],pulses:[{node:0,start:0,end:10,amplitude:40}]})));
 check("duplicate edge rejection",reject(()=>simulate({kinds:["E"],drive:[0],edges:[{pre:0,post:0,w:1},{pre:0,post:0,w:2}]})));
 check("bounded finite state",Object.values(b).every(r=>r.voltage.every(Number.isFinite)&&r.trace.every(x=>Number.isFinite(x)&&x>=0)));
 return {checks,benchmarks:Object.fromEntries(Object.entries(b).map(([k,r])=>[k,{counts:r.counts,trace:r.trace,threshold:r.threshold,events:r.events,neuronUpdates:r.neuronUpdates}]))};
}
console.log(JSON.stringify(regression(),null,2));
