'use strict';
// JShackleford attribution; exact scalar regression, not formal theorem replay.
function run(){
 let checks=0;const ok=(b,m)=>{if(!b)throw Error(m);checks++};
 // Coarse rational constants used in symbolic proof, with L>=10^6 and x>=2.
 const S=1000000n;
 ok(6n*S<2n**30n&&48n*S<2n**30n,"untwisted scale");
 ok((6n+48n)*S<2n**30n,"combined untwisted scale");
 ok(4n*S< S**3n/2n && 36n*S<2n**30n,"test multiplier scale");
 ok(6n*S<2n**30n,"x1 scale");
 // 12/L + 3/1250 + 15/1e6 <= 1/400.
 const coefficientNumerator=12n+2400n+15n;
 ok(coefficientNumerator*400n<S,"lift height coefficient");
 // Baseline coefficient without tightening any denominator theorem.
 ok(4n*S+12n+14n<5n*S,"baseline lift height coefficient");
 const groups=[];let minSlack=null,witness=null,profiles=0,strict=0,baseStrict=0;
 // Coverage u in [0,4/L^4], with rational grid for L=56..4055.
 // Bound 1+(40+(22+1/400)/L+2/L^4)/(1-u) <= 41+23/L.
 // Baseline using 5/L instead: <= 41+28/L.
 for(let L=56;L<4056;L++){
  const l=BigInt(L),l4=l**4n;
  const refinedNum=16000n*l*l4+8801n*l4+800n*l;
  const baseNum=40n*l*l4+27n*l4+2n*l;
  let cs=0n,min=null;
  for(let j=1;j<=1000;j++){
   const cover=1000n*l4-4n*BigInt(j);
   ok(cover>0n,"coverage");
   const slack=400n*(40n*l+23n)*cover-1000n*refinedNum;
   const bs=(40n*l+28n)*cover-1000n*baseNum;
   ok(slack>0n,"refined comparison");ok(bs>0n,"baseline comparison");
   ok(41n*l+23n<42n*l,"bound below 42");
   strict++;baseStrict++;profiles++;cs=(cs+slack)%1000000007n;
   if(min===null||slack<min)min=slack;
   if(minSlack===null||slack<minSlack){minSlack=slack;witness={L,j,checkpoint:6000001+(L-56)*1000+j-1,slack:String(slack)}}
  }
  if(L%100===55||L===4055)groups.push({L,minSlack:String(min),checksum:String(cs)});
 }
 ok(profiles===4000000,"range");
 return {scope:"Exact rational final-comparison regression and scalar constant checks, not a Lean replay or master instance.",profiles,checks,strict,baseStrict,witness,groups,constants:{projectionAllowance:"Q/1250",untwistedAllowance:"x^33+8f",conditionalLiftCoefficient:"1/400",unchangedSourceLiftCoefficient:"5",conditionalFinalCoefficient:"41+23/L",unchangedSourceFinalCoefficient:"41+28/L"},encoding:"checkpoint 6000001+(L-56)*1000+j-1; L=56..4055, j=1..1000, u=4j/(1000 L^4). L values are rational surrogates, not admissible source parameters. Each profile tests both comparison coefficients."};
}
console.log(JSON.stringify(run(),null,2));
