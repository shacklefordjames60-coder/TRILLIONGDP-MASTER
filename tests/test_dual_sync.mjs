import { CAPABILITIES, capabilityPlan, omegaEligible } from "../omega_guard/dual_sync.mjs";
function runTests() {
  const k = CAPABILITIES[0];
  const app = (id, value) => ({id, capabilities:{[k]:value}});
  const a = (x,y) => capabilityPlan(app("A",x),app("B",y))[0].action;
  const valid = {ipVerified:true,licenseValid:true,deploymentAuthentic:true,generationValid:true,nonceReserved:true,requestFresh:true,requestHashMatch:true,humanAuthorized:true,safetyPassed:true,gates:Array(8).fill(true),simulation:false,emergencyStop:false};
  const cases = [
    ["keep verified",()=>a("VERIFIED","DEFECTIVE")==="KEEP"],
    ["audit unknown",()=>a(undefined,"VERIFIED")==="AUDIT_FIRST"],
    ["missing from verified peer",()=>a("MISSING","VERIFIED")==="PORT_FOR_REVIEW"],
    ["defective from verified peer",()=>a("DEFECTIVE","VERIFIED")==="PORT_FOR_REVIEW"],
    ["no verified source",()=>a("MISSING","UNKNOWN")==="REVIEW_REFERENCE"],
    ["reject invalid status",()=>a("PASS","VERIFIED")==="AUDIT_FIRST"],
    ["distinct identities",()=>{try{capabilityPlan(app("A","VERIFIED"),app("A","MISSING"));return false}catch{return true}}],
    ["all capabilities covered",()=>capabilityPlan(app("A","MISSING"),app("B","VERIFIED")).length===16],
    ["eligible trusted flags",()=>omegaEligible(valid)],
    ["null state",()=>!omegaEligible(null)],
    ["missing gates",()=>!omegaEligible({...valid,gates:undefined})],
    ["sparse gates",()=>!omegaEligible({...valid,gates:Array(8)})],
    ["short gates",()=>!omegaEligible({...valid,gates:Array(7).fill(true)})],
    ["failed gate",()=>!omegaEligible({...valid,gates:[false,...Array(7).fill(true)]})],
    ["simulation",()=>!omegaEligible({...valid,simulation:true})],
    ["emergency stop",()=>!omegaEligible({...valid,emergencyStop:true})],
    ["nonboolean gate",()=>!omegaEligible({...valid,gates:Array(8).fill(1)})],
    ...Object.keys(valid).filter(k=>valid[k]===true).map(k=>["reject "+k,()=>!omegaEligible({...valid,[k]:false})]),
    ["missing human authorization",()=>!omegaEligible({...valid,humanAuthorized:undefined})]
  ];
  return cases.map(([name,fn])=>({name,passed:fn()===true}));
}
const results=runTests();
for (const result of results) console.log(result.passed ? "PASS" : "FAIL", result.name);
if (results.some(r=>!r.passed)) throw new Error("Regression failure");
