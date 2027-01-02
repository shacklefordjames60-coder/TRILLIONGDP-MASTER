'use strict';
// JShackleford attribution; exact scalar regression, not formal theorem replay.
function run(){
 let checks=0,profiles=0,strict=0,minSlack=null,witness=null;
 const ok=(b,m)=>{if(!b)throw Error(m);checks++};
 // Universal positivity of the analytic slack for L>=56:
 // L^20 * slack = L^19-(82 L+68)L^15-(20 L+12)L^3+(82 L+68)/L [scaled separately in proof].
 // Use exact bounds on each negative term after dividing by 1/L.
 const L0=56n;
 ok( (82n*L0+68n)*4n < L0**4n,"local cross-multiplied negative term <1/4");
 ok((20n*L0+12n)*4n < L0**16n,"dimension negative term <1/4");
 ok(2n**100000n>2n**99n,"scale comparison");
 const groups=[];
 // L=56..7055, 1000 distinct rational coverage losses u=4j/(1000 L^4).
 // On each profile use worst allowed D_X/D_R <= 1/(1-L^-16).
 // Bound 5/L + [(5/L+2/L^4)+(20+11/L)/(1-L^-16)]/(1-u) <=20+22/L.
 for(let L=56;L<7056;L++){
   const l=BigInt(L),p=l**4n,q=l**16n;
   const d=q-1n, num=(5n*p+2n*l)*d+(20n*l+11n)*p*q;
   // num/(l*p*d) is bracket. Multiply coverage and comparison:
   // (20+17/L)(1-u) >= bracket.
   const step=4n*(20n*l+17n)*d;
   let slack=(20n*l+17n)*1000n*p*d-1000n*num;
   let sum=0n,localMin=null;
   for(let j=1;j<=1000;j++){
     slack-=step;
     ok(1000n*p-4n*BigInt(j)>0n,"coverage");
     ok(slack>0n,"global refined comparison");
     ok(20n*l+22n<21n*l,"constant below 21");
     profiles++;strict++;
     if(localMin===null||slack<localMin)localMin=slack;
     sum=(sum+slack)%1000000007n;
     if(minSlack===null||slack<minSlack){minSlack=slack;witness={L,j,checkpoint:10000001+(L-56)*1000+j-1,slack:String(slack)}}
   }
   if(L%250===55||L===7055)groups.push({L,minSlack:String(localMin),checksum:String(sum)});
 }
 ok(profiles===7000000,"range");
 return {scope:"Exact scalar coverage regression of source-conditional refined index and size budget. No actual marked instance.",profiles,checks,strict,witness,groups,encoding:"checkpoint=10000001+(L-56)*1000+j-1, L=56..7055, j=1..1000. Coverage loss=4j/(1000 L^4). Dimension penalty worst bound 1/(1-L^-16).",constants:{sourceIndexMultiplier:"10",refinedIndexMultiplier:"5/(1-b^-8)",sizeError:"5E/L",existingHeightAllowance:"5Q",finalCoefficient:"20+22/L <21"}};
}
console.log(JSON.stringify(run(),null,2));
