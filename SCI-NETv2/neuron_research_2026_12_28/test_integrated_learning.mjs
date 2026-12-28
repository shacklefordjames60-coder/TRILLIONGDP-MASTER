import { trainEpochs, readoutBenchmark } from './integrated_learning.mjs';
function regression(){
 const learned=trainEpochs(),control=trainEpochs({learn:false}),readout=readoutBenchmark(),checks=[];
 const ck=(name,ok)=>{if(!ok)throw Error("failed "+name);checks.push(name);};
 const reject=f=>{try{f();return false}catch{return true}};
 ck("epoch feedback continuity",learned.history.every((e,i)=>i===0?e.before===learned.initial:e.before===learned.history[i-1].after));
 ck("learned weight changes",learned.final>learned.initial);
 ck("frozen control unchanged",control.final===control.initial&&control.history.every(e=>e.updates===0&&e.before===e.after));
 ck("matched initial conditions",JSON.stringify(learned.initialProbe)===JSON.stringify(control.initialProbe));
 ck("learned weight changes final probe",learned.finalProbe[1]>control.finalProbe[1]);
 ck("presynaptic count invariant in feed-forward fixture",learned.initialProbe[0]===learned.finalProbe[0]);
 ck("bounded weights",learned.history.every(e=>e.after>=0&&e.after<=1));
 ck("zero weight supported",trainEpochs({initial:0,epochs:1}).final===0);
 ck("deterministic replay",JSON.stringify(learned)===JSON.stringify(trainEpochs()));
 ck("epoch limit rejects",reject(()=>trainEpochs({epochs:33})));
 ck("nonfinite weight rejects",reject(()=>trainEpochs({initial:NaN})));
 ck("heldout network readout",readout.stress[0].examples>0&&readout.stress[0].correct===readout.stress[0].examples);
 ck("stress fixtures retained",readout.stress.every(s=>s.examples>0));
 return {checks,learned,control,readout};
}
console.log(JSON.stringify(regression(),null,2));
