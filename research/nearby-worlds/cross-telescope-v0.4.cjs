"use strict";
/* Nearby Worlds v0.4, SYNTHETIC ONLY: compare a registered sky-motion
   model against one simple null (same frequency in both observatories).
   Inputs in integer millihertz and milliseconds. Frequency offsets and
   uncertainty bounds are supplied by the caller, not measured here.
   No networking, command execution, source identification or decoding. */
const key=x=>typeof x==="string"&&/^[A-Za-z0-9_.-]{1,64}$/.test(x);
const bounded=(x,max)=>Number.isSafeInteger(x)&&Math.abs(x)<=max;
function compare(input){
 const y=(state,details={})=>({state,...details,origin:"UNKNOWN",meaning:"UNKNOWN",transmit:false,execute:false});
 if(!input||input.mode!=="synthetic")return y("INPUT_NOT_ENABLED");
 const {a,b,clockBound,localTolerance,maxSkewMs,gate}=input;
 if(!a||!b||!["EXPERT_REVIEW_ONLY","NO_INDEPENDENT_CORROBORATION","INADEQUATE_CONTROLS","INTERFERENCE"].includes(gate)||
    ![clockBound,localTolerance,maxSkewMs].every(z=>bounded(z,100000000)&&z>=0))return y("INVALID_INPUT");
 for(const o of [a,b])if(![o.site,o.chain,o.feed,o.capture,o.frame].every(key)||
   !bounded(o.t,9000000000000)||!bounded(o.rf,1e14)||o.rf<=0||!bounded(o.offset,1e10)||
   !bounded(o.err,100000000)||o.err<0||!bounded(o.offsetErr,100000000)||o.offsetErr<0)return y("INVALID_INPUT");
 if(gate!=="EXPERT_REVIEW_ONLY")return y("UPSTREAM_REVIEW_REQUIRED");
 if(a.site===b.site||a.chain===b.chain||a.feed===b.feed||a.capture===b.capture)return y("NOT_INDEPENDENT");
 if(a.frame!==b.frame||Math.abs(a.t-b.t)>maxSkewMs)return y("NOT_COMPARABLE");
 const delta=a.rf-b.rf, expected=a.offset-b.offset;
 const measurement=a.err+b.err+clockBound;
 const skyRadius=measurement+a.offsetErr+b.offsetErr,localRadius=measurement+localTolerance;
 const compatibleSky=Math.abs(delta-expected)<=skyRadius,compatibleLocal=Math.abs(delta)<=localRadius;
 const d={delta,expected,skyRadius,localRadius,compatibleSky,compatibleLocal};
 if(!compatibleSky&&!compatibleLocal)return y("NEITHER_MODEL_FITS",d);
 // Require model intervals to be disjoint before claiming that the check
 // actually differentiates them. Low-leverage pairs need better observations.
 if(Math.abs(expected)<=skyRadius+localRadius)return y("NON_DISCRIMINATING_GEOMETRY",d);
 if(compatibleLocal)return y("SIMPLE_LOCAL_MODEL_FITS",d);
 return y("SKY_MODEL_FITS_EXPERT_REVIEW_ONLY",d);
}
module.exports={compare};
if(require.main===module){
const f=982000000000;
const a={site:"A",chain:"chainA",feed:"feedA",capture:"capA",frame:"ICRS-test",t:0,rf:f+12000,offset:12000,err:50,offsetErr:100};
const b={site:"B",chain:"chainB",feed:"feedB",capture:"capB",frame:"ICRS-test",t:0,rf:f-8000,offset:-8000,err:50,offsetErr:100};
const base={mode:"synthetic",a,b,clockBound:25,localTolerance:100,maxSkewMs:1000,gate:"EXPERT_REVIEW_ONLY"};
const tests=[
 ["sky",{},"SKY_MODEL_FITS_EXPERT_REVIEW_ONLY"],
 ["mimic",{}, "SKY_MODEL_FITS_EXPERT_REVIEW_ONLY"],
 ["local",{a:{...a,rf:f},b:{...b,rf:f}},"SIMPLE_LOCAL_MODEL_FITS"],
 ["neither",{a:{...a,rf:f+5000}},"NEITHER_MODEL_FITS"],
 ["duplicate site",{b:{...b,site:a.site}},"NOT_INDEPENDENT"],
 ["duplicate feed",{b:{...b,feed:a.feed}},"NOT_INDEPENDENT"],
 ["duplicate capture",{b:{...b,capture:a.capture}},"NOT_INDEPENDENT"],
 ["wrong reference frame",{b:{...b,frame:"other"}},"NOT_COMPARABLE"],
 ["unsynchronized",{b:{...b,t:2000}},"NOT_COMPARABLE"],
 ["insensitive control",{gate:"INADEQUATE_CONTROLS"},"UPSTREAM_REVIEW_REQUIRED"],
 ["off-target interference",{gate:"INTERFERENCE"},"UPSTREAM_REVIEW_REQUIRED"],
 ["raw",{mode:"observed"},"INPUT_NOT_ENABLED"],
 ["no uncertainty",{b:{...b,offsetErr:undefined}},"INVALID_INPUT"],
 ["overlap",{a:{...a,rf:f+50,offset:50},b:{...b,rf:f,offset:0}},"NON_DISCRIMINATING_GEOMETRY"],
 ["bad calibration cannot distinguish",{clockBound:20000},"NON_DISCRIMINATING_GEOMETRY"]
];
for(const [name,x,s] of tests){const r=compare({...base,...x});if(r.state!==s||r.origin!=="UNKNOWN"||r.meaning!=="UNKNOWN"||r.execute||r.transmit)throw Error(name);}
let n=0;
for(let d=0;d<400;d++){
 const jA=(d%101)-50,jB=((d*83)%101)-50;
 const sky=compare({...base,a:{...a,rf:a.rf+jA},b:{...b,rf:b.rf+jB}});
 const local=compare({...base,a:{...a,rf:f+jA},b:{...b,rf:f+jB}});
 const overlap=compare({...base,a:{...a,rf:f+jA,offset:50},b:{...b,rf:f+jB,offset:0}});
 if(sky.state!=="SKY_MODEL_FITS_EXPERT_REVIEW_ONLY"||local.state!=="SIMPLE_LOCAL_MODEL_FITS"||overlap.state!=="NON_DISCRIMINATING_GEOMETRY")throw Error("bounded sweep");
 n+=3;
}
console.log(JSON.stringify({fixed:tests.length,sweep:n,example:compare(base)},null,2));
}