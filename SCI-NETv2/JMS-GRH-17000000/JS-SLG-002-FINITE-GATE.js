// Run with: node JS-SLG-002-FINITE-GATE.js
// Exact rational-place model only: one embedding per prime, supplied finite support and integer valuations.
// Signed indicator compares 2*n*sum(e) minus minor exponent sum across supplied places to zero.
// Neither the gate nor a passing fixture verifies the provenance of supplied arithmetic inputs or the global estimate.
// Upstream source audit found the single joint choice in grh/src/New/Congruences/FitTwistsExist.lean,
// with its aggregation in grh/src/New/OneLift/LiftVolumeHeight.lean and New/Determinant/Twist/LongForms.lean,
// pinned at lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. No Lean replay was performed here.
"use strict";
// JShackleford JS-SLG-002: finite evidence gate, never a proof gate.
const assert=(condition,message)=>{if(!condition)throw new Error(message);};
function prime(n){
  if(!Number.isSafeInteger(n)||n<2||n>1000000)return false;
  for(let i=2;i*i<=n;i++)if(n%i===0)return false;
  return true;
}
// For bounded fixtures, compare sum(a_p log p) to zero without floats.
function expSign(pairs){
  let up=1n,down=1n,work=0;
  for(const [p,a] of pairs){
    assert(prime(p)&&Number.isSafeInteger(a),"invalid log term");
    work+=Math.abs(a);assert(work<=10000,"finite exact replay budget exceeded");
    if(a>=0)up*=BigInt(p)**BigInt(a);else down*=BigInt(p)**BigInt(-a);
  }
  return up>down?1:up<down?-1:0;
}
function finiteGate(contract,rows){
  const {rank,stages,places,budget}=contract;
  assert(Number.isSafeInteger(rank)&&rank>0,"invalid requested rank");
  assert(Array.isArray(stages)&&stages.length>0&&new Set(stages).size===stages.length,"invalid required stages");
  assert(Array.isArray(places)&&places.length>0&&places.every(prime)&&new Set(places).size===places.length,"invalid required places");
  assert(Array.isArray(rows)&&rows.length===places.length&&new Set(rows.map(x=>x.p)).size===places.length&&rows.every(x=>places.includes(x.p)),"wrong place coverage");
  for(const row of rows){
    assert(typeof row.twist==="string"&&row.twist.length>0,"missing twist");
    const {minor,tests}=row;
    assert(Array.isArray(minor)&&minor.length===rank&&minor.every(Number.isSafeInteger)&&minor.every((a,i)=>i===0||minor[i-1]<=a),"rank or minor data invalid");
    assert(Array.isArray(tests)&&tests.length===stages.length&&new Set(tests.map(t=>t.stage)).size===stages.length,"stage coverage incomplete");
    assert(tests.every(t=>stages.includes(t.stage)&&t.twist===row.twist&&Number.isSafeInteger(t.e)&&Number.isSafeInteger(t.denom)&&t.denom>=0),"stage, twist or valuation mismatch");
  }
  assert(budget instanceof Map&&budget.size===stages.length&&stages.every(j=>Array.isArray(budget.get(j))&&budget.get(j).every(([p,a])=>prime(p)&&Number.isSafeInteger(a)&&a>=0)),"missing or invalid denominator budget");
  const denominatorOK=stages.every(j=>expSign([...rows.map(row=>[row.p,row.tests.find(t=>t.stage===j).denom]),...budget.get(j).map(([p,a])=>[p,-a])])<=0);
  const signedMinorCost=expSign(rows.map(row=>[row.p,2*rank*row.tests.reduce((s,t)=>s+t.e,0)-row.minor.reduce((s,t)=>s+t,0)]));
  return {scope:"FINITE_FIXTURE_ONLY",denominatorOK,signedMinorCost,globalProof:false};
}
function selftest(){
  const c={rank:2,stages:[0,1],places:[2,3],budget:new Map([[0,[[2,2]]],[1,[[3,1]]]])};
  const rows=[{p:2,twist:"A",minor:[0,1],tests:[{stage:0,twist:"A",e:1,denom:2},{stage:1,twist:"A",e:0,denom:0}]},
  {p:3,twist:"B",minor:[0,3],tests:[{stage:0,twist:"B",e:0,denom:0},{stage:1,twist:"B",e:0,denom:1}]}];
  const copy=()=>JSON.parse(JSON.stringify(rows));
  const good=finiteGate(c,rows);
  assert(good.denominatorOK&&good.signedMinorCost===-1&&!good.globalProof,"wrong fixture outcome");
  let bad=copy();bad[1].tests[0].denom=1;assert(!finiteGate(c,bad).denominatorOK,"bad budget passed");
  const mutators=[
    a=>{a[0].tests[1].twist="B";},
    a=>{a[0].tests.pop();},
    a=>{a[0].minor.pop();},
    a=>{a[0].minor.reverse();},
    a=>{a[1].p=2;},
    a=>{a[1].tests[0].denom=-1;},
    a=>{a[1].tests[0].stage=7;},
  ];
  for(const mutate of mutators){bad=copy();mutate(bad);let rejected=false;try{finiteGate(c,bad);}catch{rejected=true;}assert(rejected,"bad fixture accepted");}
  console.log(JSON.stringify({clean:good,rejectedSchema:mutators.length,overBudgetRejected:true}));
}
selftest();
