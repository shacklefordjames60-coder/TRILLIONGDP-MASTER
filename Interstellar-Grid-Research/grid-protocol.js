// JShackleford Grid Communication Simulator v0.1
// Educational offline experiment; not an extraterrestrial detection system.
// No network, hardware or AI self-modification. Deterministic synthetic codebook.
// 8x8 cells; four payload bits; D4 * polarity; d_H(a,b)=popcount(a XOR b).
// Unique recovery when errors <= floor((d_min-1)/2); larger errors may misdecode.
// Shared codebook is required; mathematical patterns alone do not teach semantics.
// Run: node grid-protocol.js
function buildGridProtocol(){
  // 64 cells, 4 bits per symbol. D4 rotations/reflections and bit complement.
  const pop=x=>{x=x>>>0;x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24};
  const distance=(a,b)=>pop(a[0]^b[0])+pop(a[1]^b[1]);
  const bit=(a,i)=>(a[i>>>5]>>>(i&31))&1;
  const put=(a,i)=>{a[i>>>5]=(a[i>>>5]|(1<<(i&31)))>>>0;};
  const flip=(a,i)=>{a[i>>>5]=(a[i>>>5]^(1<<(i&31)))>>>0;};
  const transform=(a,t)=>{
    if(!Number.isInteger(t)||t<0||t>15)throw Error("Invalid orientation");
    const b=[0,0];
    for(let r=0;r<8;r++)for(let c=0;c<8;c++){
      let x=r,y=c;
      if(t&4)y=7-y;
      for(let k=0;k<(t&3);k++)[x,y]=[y,7-x];
      if(bit(a,8*r+c)^((t>>>3)&1))put(b,8*x+y);
    }
    return b;
  };
  let state=0x1234abcd;
  const rand=()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return state>>>0};
  const book=[];const entries=[];let attempts=0;
  while(book.length<16&&attempts++<100000){
    const a=[rand(),rand()],orbit=Array.from({length:16},(_,t)=>transform(a,t));
    if(orbit.some((x,i)=>orbit.slice(0,i).some(y=>distance(x,y)<18)||entries.some(y=>distance(x,y.frame)<18)))continue;
    const symbol=book.length;book.push(a);
    orbit.forEach((frame,orientation)=>entries.push({frame,symbol,orientation}));
  }
  if(book.length!==16)throw Error("Codebook generation failed");
  let dmin=64;
  for(let i=0;i<entries.length;i++)for(let j=0;j<i;j++)dmin=Math.min(dmin,distance(entries[i].frame,entries[j].frame));
  const radius=Math.floor((dmin-1)/2);
  const encode=(n,t=0)=>{if(!Number.isInteger(n)||n<0||n>=16)throw Error("Symbol must be 0..15");return transform(book[n],t)};
  const decode=a=>{
    if(!Array.isArray(a)||a.length!==2||a.some(x=>!Number.isInteger(x)||x<0||x>0xffffffff))throw Error("Expected two unsigned 32-bit words");
    let best=65,winner=null,ties=0;
    for(const e of entries){const d=distance(a,e.frame);if(d<best){best=d;winner=e;ties=1;}else if(d===best)ties++;}
    if(best>radius||ties!==1)return {status:"REJECT",distance:best};
    return {status:"DECODED",symbol:winner.symbol,orientation:winner.orientation,distance:best};
  };
  const render=a=>Array.from({length:8},(_,r)=>Array.from({length:8},(_,c)=>bit(a,r*8+c)).join("")).join("\n");
  function benchmark(){
    let checked=0;let failures=0;
    const verify=(a,n,t,d)=>{checked++;const b=decode(a);if(b.status!=="DECODED"||b.symbol!==n||b.orientation!==t||b.distance!==d)failures++};
    for(let n=0;n<16;n++)for(let t=0;t<16;t++){
      const a=encode(n,t);verify(a,n,t,0);
      for(let i=0;i<64;i++){const b=a.slice();flip(b,i);verify(b,n,t,1);}
      // All two-cell corruptions for every orientation.
      for(let i=0;i<64;i++)for(let j=i+1;j<64;j++){const b=a.slice();flip(b,i);flip(b,j);verify(b,n,t,2);}
    }
    let rng=0x49a71a31;
    const next=()=>{rng^=rng<<13;rng^=rng>>>17;rng^=rng<<5;return rng>>>0};
    for(let n=0;n<16;n++)for(let t=0;t<16;t++)for(let e=3;e<=radius;e++)for(let sample=0;sample<16;sample++){
      const a=encode(n,t),used=new Set();while(used.size<e)used.add(next()%64);for(const i of used)flip(a,i);verify(a,n,t,e);
    }
    let rejected=0;const noise=4096;
    for(let i=0;i<noise;i++)if(decode([next(),next()]).status==="REJECT")rejected++;
    return {symbols:16,orientations_and_polarities:16,codebook_pairs:entries.length*(entries.length-1)/2,minimum_hamming_distance:dmin,guaranteed_error_radius:radius,decode_cases:checked,failures,random_noise_cases:noise,random_noise_rejections:rejected,random_noise_false_accepts:noise-rejected,rate_bits_per_cell:4/64};
  }
  return {encode,decode,render,benchmark,distance,dmin,radius};
}
const protocol=buildGridProtocol();
if(typeof module!=="undefined"){module.exports=protocol;if(require.main===module){const results=protocol.benchmark();console.log(JSON.stringify(results,null,2));if(results.failures)process.exitCode=1;}}

// Verified hosted benchmark (synthetic): {"symbols":16,"orientations_and_polarities":16,"codebook_pairs":32640,"minimum_hamming_distance":18,"guaranteed_error_radius":8,"decode_cases":557312,"failures":0,"random_noise_cases":4096,"random_noise_rejections":4096,"random_noise_false_accepts":0,"rate_bits_per_cell":0.0625}
