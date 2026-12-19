// JShackleford VXR-HIV Omega: synthetic evidence governance only.
export const DOMAINS=Object.freeze(["off_target","on_target","healthy_cell","host_function","immune_function","immunogenicity","distribution","long_term","persistence","ethics"]);
export function assess(evidence){
  const output=(status)=>Object.freeze({status,classification:"SIMULATED",clinical_authorized:false,laboratory_authorized:false});
  if(!Array.isArray(evidence)||evidence.length!==DOMAINS.length)return output("HOLD_INVALID");
  const seen=new Map();
  for(const row of evidence){
    if(!row||typeof row!=="object"||!DOMAINS.includes(row.domain)||seen.has(row.domain)||!["UNKNOWN","CONCERN","REVIEWED"].includes(row.state)||row.classification!=="SIMULATED")return output("HOLD_INVALID");
    seen.set(row.domain,row.state);
  }
  if([...seen.values()].includes("CONCERN"))return output("BLOCKED");
  if([...seen.values()].includes("UNKNOWN"))return output("HOLD");
  return output("INDEPENDENT_REVIEW_REQUIRED");
}
export function selfTest(){
 const counts={BLOCKED:0,HOLD:0,INDEPENDENT_REVIEW_REQUIRED:0};
 const states=["UNKNOWN","CONCERN","REVIEWED"];
 for(let n=0;n<3**DOMAINS.length;n++){
   let x=n; const rows=DOMAINS.map(domain=>{const state=states[x%3];x=Math.floor(x/3);return {domain,state,classification:"SIMULATED"};});
   const r=assess(rows);
   const expected=rows.some(x=>x.state==="CONCERN")?"BLOCKED":rows.some(x=>x.state==="UNKNOWN")?"HOLD":"INDEPENDENT_REVIEW_REQUIRED";
   if(r.status!==expected||r.clinical_authorized!==false||r.laboratory_authorized!==false)throw Error("state invariant");
   counts[r.status]++;
 }
 const good=DOMAINS.map(domain=>({domain,state:"REVIEWED",classification:"SIMULATED"}));
 const malformed=[null,{},[],good.slice(1),[...good,good[0]],good.map((r,i)=>i? r:{...r,domain:"bad"}),good.map((r,i)=>i?r:{...r,state:"PASS"}),good.map((r,i)=>i?r:{...r,classification:"OBSERVED"}),good.map((r,i)=>i?r:good[1]),good.map((r,i)=>i?r:null)];
 for(const x of malformed){const r=assess(x);if(r.status!=="HOLD_INVALID"||r.clinical_authorized||r.laboratory_authorized)throw Error("invalid input invariant");}
 return {classification:"SIMULATED",combinations:3**DOMAINS.length,counts,malformed_cases:malformed.length,authorization_count:0};
}
