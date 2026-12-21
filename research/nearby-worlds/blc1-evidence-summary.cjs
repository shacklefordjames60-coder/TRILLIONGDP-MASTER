"use strict";
// Evidence-summary replay only. No telescope files or reanalysis of spectra.
function policy(o){
 if(!o.provenance||o.controlCoverage!=="adequate")return "UNDERSAMPLED";
 if(o.sameLineInOffTarget||(o.linkedLookalikes&&o.equipmentSpacing&&o.linkedOffTarget))return "INTERFERENCE_LIKELY";
 if(o.independentInstruments<2||!o.skyPositionConsistent)return "CANDIDATE_UNVERIFIED";
 return "CANDIDATE_FOR_EXPERT_REVIEW";
}
const base={provenance:"synthetic",controlCoverage:"adequate",sameLineInOffTarget:false,linkedLookalikes:false,equipmentSpacing:false,linkedOffTarget:false,independentInstruments:1,skyPositionConsistent:true};
const fixtures=[
 ["published BLC1 summary",{provenance:"published_summary",linkedLookalikes:true,equipmentSpacing:true,linkedOffTarget:true},"INTERFERENCE_LIKELY"],
 ["single instrument",{},"CANDIDATE_UNVERIFIED"],["suggestive spacing",{equipmentSpacing:true},"CANDIDATE_UNVERIFIED"],
 ["repeated same receiver",{repeatCount:100},"CANDIDATE_UNVERIFIED"],
 ["disagreement on direction",{independentInstruments:2,skyPositionConsistent:false},"CANDIDATE_UNVERIFIED"],
 ["shallow controls",{controlCoverage:"unknown",independentInstruments:2},"UNDERSAMPLED"],
 ["matching off-target",{sameLineInOffTarget:true,independentInstruments:2},"INTERFERENCE_LIKELY"],
 ["independent review",{independentInstruments:2},"CANDIDATE_FOR_EXPERT_REVIEW"]];
console.log(JSON.stringify(fixtures.map(([name,x,want])=>{const r=policy({...base,...x});if(r!==want)throw Error(name);return {name,result:r};}),null,2));
