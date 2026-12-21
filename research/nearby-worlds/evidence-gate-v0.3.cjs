"use strict";
/*
  Nearby Worlds v0.3 - local, synthetic evidence-gate prototype.
  Canonical capture IDs, independence keys, and signed-off control coverage
  are inputs for the prototype, not independently verified by it.
  This module does not ingest telescope files, connect, transmit, or execute inputs.
*/
const label=(state,why,independentCount=0,structure="NOT_ASSESSED")=>({
 state,why,independentCount,structure,origin:"UNKNOWN",meaning:"UNKNOWN",transmit:false,execute:false
});
const ids=(s)=>typeof s==="string"&&/^[a-zA-Z0-9_.-]{1,64}$/.test(s);
function inspect(b){
 if(!b||b.source!=="synthetic"||!Array.isArray(b.observations)||b.observations.length>2000)
   return label("INPUT_NOT_ENABLED","Only bounded synthetic input is enabled");
 const captures=new Map(), group=new Map();
 for(const r of b.observations){
  if(!r||!ids(r.capture)||!ids(r.site)||!ids(r.chain)||!ids(r.feed)||!ids(r.group)||
     !["target","control"].includes(r.role)||typeof r.hit!=="boolean"||typeof r.locationMatch!=="boolean"||
     typeof r.comparable!=="boolean"||typeof r.knownInterference!=="boolean"||
     typeof r.detectability!=="number"||!Number.isFinite(r.detectability)||r.detectability<0)
    return label("INVALID_INPUT","Missing or invalid observation provenance or coverage");
  const key=JSON.stringify([r.site,r.chain,r.feed,r.group,r.role,r.hit,r.locationMatch,r.comparable,r.detectability,r.knownInterference]);
  if(captures.has(r.capture)){
    if(captures.get(r.capture)!==key)return label("PROVENANCE_CONFLICT","One capture has conflicting records");
    continue;
  }
  captures.set(r.capture,key);
  if(!group.has(r.group))group.set(r.group,[]);
  const G=group.get(r.group), first=G[0];
  if(first&&(first.site!==r.site||first.chain!==r.chain||first.feed!==r.feed))
    return label("PROVENANCE_CONFLICT","A declared group mixes different provenance");
  G.push(r);
 }
 // When all candidates are from one target localization bin, require the same
 // absolute sensitivity scale across target and control before this ratio is used.
 if(typeof b.candidateLevel!=="number"||!(b.candidateLevel>0)||!Number.isFinite(b.candidateLevel))
    return label("INVALID_INPUT","Candidate amplitude is not defined on a finite positive scale");
 const usable=new Map(), weak=new Map();
 let targetCount=0;
 const structure=b.heldOutRule==="REPRODUCED"?"RULE_REPRODUCED_ON_SUPPLIED_TESTS":"NOT_ASSESSED";
 for(const [g,rows] of group){
   let target=rows.filter(x=>x.role==="target"&&x.hit&&x.locationMatch);
   targetCount+=target.length;
   if(target.length===0)continue;
   if(target.some(t=>t.knownInterference))return label("INTERFERENCE","Target record carries confirmed interference",0,structure);
   const controls=rows.filter(q=>q.role==="control"&&q.comparable);
   // A detected matching track is adverse evidence even if an absence there
   // would have carried little weight.
   if(controls.some(q=>q.hit&&q.locationMatch))return label("INTERFERENCE","Comparable off-target record contains the track",0,structure);
   if(controls.some(q=>!q.hit&&q.detectability<=b.candidateLevel))usable.set(g,target[0]);
   else weak.set(g,true);
 }
 if(!targetCount)return label("NO_CANDIDATE_IN_INPUT","No matching target report; absence of a source is not established",0,structure);
 if(!usable.size||weak.size)return label("INADEQUATE_CONTROLS","A target group lacks a sensitive matched control",0,structure);
 // The gate needs a witness pair, not a maximal independent-set count.
 // Use the union size of equal-site, equal-chain, or equal-feed groups.
 // A pair is independent only if all three provenance keys differ.
 const indices=new Map(), ns=[new Map(),new Map(),new Map()], ps=[new Map(),new Map(),new Map()], ts=new Map();
 const keys=r=>[r.site,r.chain,r.feed];
 const add=(M,k)=>M.set(k,(M.get(k)||0)+1);
 const get=(M,k)=>M.get(k)||0;
 const pair=(a,b)=>JSON.stringify([a,b]);
 for(const [g,t] of usable){
    const [s,c,f]=keys(t);const k=JSON.stringify([s,c,f]);
    const same=get(ns[0],s)+get(ns[1],c)+get(ns[2],f)-get(ps[0],pair(s,c))-get(ps[1],pair(s,f))-get(ps[2],pair(c,f))+get(ts,k);
    if(indices.size>same)return label("EXPERT_REVIEW_ONLY","Two registered provenance groups support a follow-up, not a discovery",2,structure);
    indices.set(g,t);
    add(ns[0],s);add(ns[1],c);add(ns[2],f);
    add(ps[0],pair(s,c));add(ps[1],pair(s,f));add(ps[2],pair(c,f));add(ts,k);
 }
 return label("NO_INDEPENDENT_CORROBORATION","No pair separates sites, receiver chains, and data feeds",1,structure);
}
module.exports = { inspect };
if (require.main === module) {
function session(g,site,chain,feed){
 const base={group:g,site,chain,feed,locationMatch:true,comparable:true,detectability:2,knownInterference:false};
 return [{...base,capture:g+"-on",role:"target",hit:true},{...base,capture:g+"-off",role:"control",hit:false}];
}
const a=session("a","siteA","chainA","feedA"), b=session("b","siteB","chainB","feedB");
const report=(obs,over={})=>inspect({source:"synthetic",candidateLevel:3,observations:obs,...over});
const patch=(a,i,x)=>a.map((z,j)=>j===i?{...z,...x}:z);
const cases=[
 ["no rows",[],{},"NO_CANDIDATE_IN_INPUT"],
 ["no raw input",a,{source:"observed"},"INPUT_NOT_ENABLED"],
 ["finite positive level",a,{candidateLevel:NaN},"INVALID_INPUT"],
 ["one group",a,{},"NO_INDEPENDENT_CORROBORATION"],
 ["exact duplicates",[...a,...a],{},"NO_INDEPENDENT_CORROBORATION"],
 ["conflicting capture",[...a,{...a[0],hit:false}],{},"PROVENANCE_CONFLICT"],
 ["two independent",[...a,...b],{},"EXPERT_REVIEW_ONLY"],
 ["same site",[...a,...session("b","siteA","chainB","feedB")],{},"NO_INDEPENDENT_CORROBORATION"],
 ["same chain",[...a,...session("b","siteB","chainA","feedB")],{},"NO_INDEPENDENT_CORROBORATION"],
 ["same feed",[...a,...session("b","siteB","chainB","feedA")],{},"NO_INDEPENDENT_CORROBORATION"],
 ["weak controls",[...a,...patch(b,1,{detectability:4})],{},"INADEQUATE_CONTROLS"],
 ["control equality",[...a,...patch(b,1,{detectability:3})],{},"EXPERT_REVIEW_ONLY"],
 ["missing control",[...a,b[0]],{},"INADEQUATE_CONTROLS"],
 ["wrong frequency window",[...a,...patch(b,1,{comparable:false})],{},"INADEQUATE_CONTROLS"],
 ["control wrong feed",[...a,...patch(b,1,{feed:"feedA"})],{},"PROVENANCE_CONFLICT"],
 ["same pattern off target",[...a,...patch(b,1,{hit:true})],{},"INTERFERENCE"],
 ["matching off-target hit even if control too weak for absence",[...a,...patch(b,1,{hit:true,detectability:9})],{},"INTERFERENCE"],
 ["off target different pattern",[...a,...patch(b,1,{hit:true,locationMatch:false})],{},"INADEQUATE_CONTROLS"],
 ["target source localization mismatches",[...a,...patch(b,0,{locationMatch:false})],{},"NO_INDEPENDENT_CORROBORATION"],
 ["known interference",[...a,...patch(b,0,{knownInterference:true})],{},"INTERFERENCE"],
 ["structure not meaning",[...a,...b],{heldOutRule:"REPRODUCED",meaning:"hello",transmit:true},"EXPERT_REVIEW_ONLY"],
 ["invalid chain",[...a,...patch(b,0,{chain:null})],{},"INVALID_INPUT"]
];
for(const [name,data,meta,expect] of cases){
 const r=report(data,meta);
 if(r.state!==expect||r.origin!=="UNKNOWN"||r.meaning!=="UNKNOWN"||r.transmit||r.execute)throw Error(name+": "+JSON.stringify(r));
}
let exact=0,seed=77037;
const draw=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
for(let i=0;i<2500;i++){
 const n=1+draw(20), rows=Array.from({length:n},(_,j)=>session("g"+j,"s"+draw(5),"c"+draw(5),"f"+draw(5)));
 const brute=rows.some(([t],j)=>rows.slice(j+1).some(([u])=>t.site!==u.site&&t.chain!==u.chain&&t.feed!==u.feed));
 const got=report(rows.flat()).state==="EXPERT_REVIEW_ONLY";
 if(got!==brute)throw Error("indexed/brute mismatch");exact++;
}
const out={fixtureTests:cases.length,indexedComparisons:exact,mode:"SYNTHETIC",example:report([...a,...b],{heldOutRule:"REPRODUCED"})};
console.log(JSON.stringify(out,null,2));
}
