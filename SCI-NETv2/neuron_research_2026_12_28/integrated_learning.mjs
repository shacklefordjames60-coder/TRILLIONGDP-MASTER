// SCI-NETv2.5: finite epoch feedback and frozen temporal readout.
import { simulate } from './spiking_network.mjs';
import { replaySTDP, fitCentroids, predict } from './temporal_learning.mjs';
function trainEpochs({initial=.2,epochs=8,learn=true}={}){
 if(!Number.isFinite(initial)||initial<0||initial>1||!Number.isInteger(epochs)||epochs<1||epochs>32||typeof learn!=="boolean")throw Error("invalid bounded experiment");
 let w=initial;const history=[];
 const run=weight=>simulate({kinds:["E","E"],drive:[25,13],duration:400,edges:weight>0?[{pre:0,post:1,w:30*weight}]:[]});
 for(let e=0;e<epochs;e++){
  const s=run(w),p=learn?replaySTDP(s.spikes,[{pre:0,post:1,w}],400):null;
  const after=p?p.weights[0].w:w;
  history.push({epoch:e+1,before:w,after,spikes:s.counts,updates:p?.updates??0});
  w=after;
 }
 return {initial,final:w,learn,history,initialProbe:run(initial).counts,finalProbe:run(w).counts};
}

function networkPattern(label,shift,amplitude,noise){
 if(![0,1].includes(label)||!Number.isInteger(shift)||Math.abs(shift)>20||!Number.isFinite(amplitude)||amplitude<25||amplitude>40||!Number.isFinite(noise)||Math.abs(noise)>5)throw Error("invalid pattern");
 const early=25+shift,late=125+shift;
 const pulses=[{node:label,start:early,end:early+60,amplitude},{node:1-label,start:late,end:late+60,amplitude}];
 const r=simulate({kinds:["E","E"],drive:[noise,-noise],duration:240,pulses});
 return {label,spikes:r.spikes};
}

function readoutBenchmark(){
 const train=[0,1].flatMap(label=>[-5,0,5].flatMap(shift=>[32,36].map(a=>networkPattern(label,shift,a,0))));
 const model=fitCentroids(train,240);
 const seen=new Set(train.map(s=>JSON.stringify(s)));
 const stress=[0,2,5].map(noise=>{
  const test=[0,1].flatMap(label=>[-20,-15,10,15,20].flatMap(shift=>[29,39].map(a=>networkPattern(label,shift,a,noise))));
  const novel=test.filter(s=>!seen.has(JSON.stringify(s)));
  const cm=[[0,0],[0,0]];for(const s of novel)cm[s.label][predict(model,s.spikes)]++;
  return {noise,examples:novel.length,duplicatesExcluded:test.length-novel.length,correct:cm[0][0]+cm[1][1],confusion:cm};
 });
 return {training:train.length,stress};
}
export { trainEpochs, networkPattern, readoutBenchmark };
