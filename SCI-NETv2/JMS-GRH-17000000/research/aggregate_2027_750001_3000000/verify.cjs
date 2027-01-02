'use strict';
// JShackleford project attribution. Exact finite and symbolic coefficient verification.
function run(){
 const st={aggregateFixtures:0,rankProfiles:0,assertions:0,primeFactorChecks:0,strictRankRefinements:0,strictLocalRefinements:0,strictCombinedRefinements:0,equalCombined:0,maxFactorBits:0,zeroWindow:0};
 const ok=(v,m)=>{if(!v)throw Error(m);st.assertions++};
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const primes=[];for(let n=2;n<=900;n++){if(primes.every(p=>p*p>n||n%p))primes.push(n)}
 const fac=[1n];for(let n=1;n<=900;n++)fac[n]=fac[n-1]*BigInt(n);
 const val=(n,p)=>{let s=0;while(n>=p){n=Math.floor(n/p);s+=n}return s};
 const dig=(n,p)=>{let s=0;while(n){s+=n%p;n=Math.floor(n/p)}return s};
 const groups=[];let witness=null;
 // 2250 distinct small aggregate integer fixtures, each with 1000 rank/gap profiles.
 // t=5r, r=3^j >= 243. The f,m,k and g,o values below are model coefficients only.
 for(let h=0;h<5;h++){
  let checksum=0n,strict=0;
  for(let b=1;b<=450;b++){
   const H=h**3,A=Math.max(b-5*H,0),B=b+5*H,w=B-A;
   // B can exceed 900 for h=4, b>580? here B<=770.
   const F=fac[2*b]*(fac[B]/fac[A])**BigInt(H);
   let prod=1n,prcnt=0;
   for(const p of primes){
    if(p>Math.max(2*b,B))break;
    const e=val(2*b,p)+H*(val(B,p)-val(A,p));
    ok((p-1)*e===2*b-dig(2*b,p)+H*(w+dig(A,p)-dig(B,p)),"digit valuation");
    if(e){prod*=BigInt(p)**BigInt(e);prcnt++}
    st.primeFactorChecks++;
   }
   ok(prod===F,"aggregate integer product");
   // Compare exact positive integers for log upper bound, avoiding floating point logs.
   const cap=BigInt(2*b)**BigInt(2*b)*BigInt(B)**BigInt(10*H*H);
   ok(F<=cap,"uniform factorial and window bound");
   if(H===0)st.zeroWindow++;
   const bits=F.toString(2).length;if(bits>st.maxFactorBits)st.maxFactorBits=bits;
   st.aggregateFixtures++;
   // Symbolic budget coefficient vectors for nonnegative logs:
   // [log F, log M, log O, log G, dyadic sum], common denominator r' * t * k.
   // Exact rank-sensitive source term (local improvement requires replay of source proof).
   const j=5+((h*450+b)%6),r=3n**BigInt(j),t=5n*r,m=2n**BigInt(j),k=r+1n-m,f=m**22n;
   const errG=8n*f*t+3n+(4n*t+1n)*(r**8n)**22n+r**8n;
   const twG=(4n*f+3n)*r;
   const loc=4000000n*f*m;
   for(let rank=1;rank<=100;rank++){
    const rp=BigInt(rank);
    for(let gap=0;gap<10;gap++){
     const tp=t*BigInt(gap)/9n;
     const den=rp*t*k;
     const base=[loc*rp*t,loc*BigInt(b)*rp*t,t*den,((1n+2n*t)*twG+errG)*den,(1n+2n*t)*den];
     const old=[base[0],base[1],t*t*k,((1n+2n*tp)*twG+errG)*t*k,(1n+2n*tp)*t*k];
     const local=2000000n*f*m*(rp*t+tp);
     const refined=[local,local*BigInt(b),old[2],old[3],old[4]];
     ok(refined.every((x,i)=>x>=0n&&x<=old[i]&&old[i]<=base[i]),"coefficientwise domination");
     ok(base[0]-refined[0]===2000000n*f*m*(rp*t-tp),"exact local saving");
     ok(base[4]-old[4]===((rp-1n)*(1n+2n*t)+2n*(t-tp))*t*k,"exact rank and gap saving");
     if(old.some((x,i)=>x<base[i]))st.strictRankRefinements++;
     if(refined[0]<old[0])st.strictLocalRefinements++;
     if(refined.some((x,i)=>x<base[i])){st.strictCombinedRefinements++;strict++}else st.equalCombined++;
     st.rankProfiles++;
     checksum=(checksum+refined.reduce((a,x)=>a+x,0n))%1000000007n;
     if(h===4&&b===450&&rank===100&&gap===9)witness={checkpoint:750001+(h*450+b-1)*1000+(rank-1)*10+gap,rank,gap:String(tp),t:String(t),localRatio:["101","200"],rankIndependentRatio:["1","100"],factorBits:bits};
    }
   }
  }
  groups.push({h,fixtures:450,profiles:450000,strict,checksum:String(checksum)});
 }
 // Exact bound for sum_{prime l} 2^-l log l via log l <= (l-1) log 2:
 // p=2 contributes 1/4; odd p>=3 subset of odd integers gives sum k/4^k=4/9.
 // 1/4+4/9=25/36. Check algebra by rational arithmetic.
 ok(25*1===9+16,"dyadic rational coefficient");
 ok(st.rankProfiles===2250000&&st.aggregateFixtures===2250,"range");
 return {scope:"Aggregate factorial product checks and symbolic coefficient regression; no admissible master record.",stats:st,witness,groups,checkpointEncoding:"750001+((h*450+b-1)*1000)+(rank-1)*10+gap, h=0..4,b=1..450,rank=1..100,gap=0..9. One coefficient profile per block. Aggregate reconstruction shared per fixture.",source:"TraceRelations.lean local defect and denominator budget, Basic.lean crystalline loss; pinned 7debf309b516d638efd26ab3da8f8975bae00ac5"};
}
console.log(JSON.stringify(run(),null,2));
