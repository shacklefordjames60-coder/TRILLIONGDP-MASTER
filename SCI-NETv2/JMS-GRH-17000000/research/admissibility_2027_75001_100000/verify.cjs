'use strict';
// JShackleford attribution; necessary parameter screening only.
function run(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 // Verify log(10) < 2303/1000 by a positive Taylor partial sum for exp.
 const u=2303n,v=1000n,k=12n;
 let fac=1n;for(let j=1n;j<=k;j++)fac*=j;
 const den=fac*v**k;let num=0n,f=1n;for(let j=0n;j<=k;j++){if(j)f*=j;num+=fac/f*u**j*v**(k-j)}
 ok(num>10n*den,"exp lower bound");
 const q0=18480,limit=25000,first=q0/2-1,last=first+q0*(limit-1);
 // Exact sieve of possible divisors. Verify primality independently via trial division over odd integers
 // only for candidates surviving the sieve of primes.
 const max=Math.floor(Math.sqrt(last)),sieve=new Uint8Array(max+1);sieve.fill(1,2);for(let i=2;i*i<=max;i++)if(sieve[i])for(let j=i*i;j<=max;j+=i)sieve[j]=0;
 const primes=[];for(let i=2;i<=max;i++)if(sieve[i])primes.push(i);
 const records=[];let primeCount=0,composites=0,trialOps=0,checks=1,firstPrime=null,largestPrime=null;
 function lower(d){
  const c=BigInt(q0)+2n*BigInt(d)+6n,T=10000n*c,L=100n*c;
  const floor10=x=>1000n*x/2303n;
  return {C:String(c),logXLower:String(T),logLogBLower:String(L),xDigitsMin:String(floor10(T)+1n),rDigitsMin:String(floor10(5n*T)+1n),mDigitsMin:String(floor10(T/2n)+1n),fDigitsMin:String(floor10(11n*T)+1n),pDigitsExceedPower10:String(floor10(L)),bDigitsExceedPower10:String(floor10(L)-1n)};
 }
 for(let i=0;i<limit;i++){
  const d=first+q0*i;let div=0;
  for(const p of primes){if(p*p>d)break;trialOps++;if(d%p===0){div=p;break}}
  const isPrime=div===0;
  ok(d%q0===q0/2-1&&d>0,"congruence");checks++;
  if(isPrime){let other=0;for(let t=3;t*t<=d;t+=2){if(d%t===0){other=t;break}}ok(d%2===1&&other===0,"independent trial prime");checks++;primeCount++;if(firstPrime===null)firstPrime=d;largestPrime=d}
  else{ok(div>1&&div<d&&d%div===0,"proper divisor witness");checks++;composites++}
  const b=lower(d);
  // Monotone lower bound and minimum scale. Rank-two unitary example cannot satisfy r>=x^5.
  ok(BigInt(b.logXLower)>=369640000n&&BigInt(b.rDigitsMin)>1n,"scale exclusion");checks++;
  records.push([75001+i,d,isPrime,div,String(b.logXLower),b.rDigitsMin]);
 }
 ok(primeCount+composites===limit&&records.at(-1)[0]===100000,"range");checks++;
 return {scope:"Necessary base parameter screening, not full admissibility or RH proof. q0 fixed at minimum 18480. No explicit D constructed.",stats:{candidateCount:limit,primeCount,composites,firstPrime,largestPrime,largestCandidate:last,checks,trialOps},globalLower:lower(first),firstPrimeLower:lower(firstPrime),log10Certificate:{taylorDegree:Number(k),num:String(num),den:String(den)},records,columns:["checkpoint","candidate_d","prime","properDivisorOrZero","logXLower","rDigitsMin"]};
}
console.log(JSON.stringify(run(),null,2));
