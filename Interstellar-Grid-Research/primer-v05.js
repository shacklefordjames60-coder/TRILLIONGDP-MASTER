// JShackleford Mathematical Primer v0.5, offline synthetic experiment.
// No shared glyph dictionary: random six-symbol codebook, learned from repeated unary examples.
// Receiver DOES assume grid boundaries, quadrant layout, sevenfold glyph repetition, triple tally cells, marker polarity,
// and the hypothesis that three decoded values form an addition relation.
// No claim of universal semantics, extraterrestrial contact, or actual signal transmission.
// Noise: at most one flipped cell per quadrant per frame; same unknown orientation throughout packet.
function makePrimer(){
  // Synthetic grammar: each 8x8 grid is four 4x4 quadrants.
  // Calibration: arbitrary glyph, unary tally with triples, zero marker, one marker.
  // Seven frames per glyph, six glyphs, unknown mapping. Shared layout hypothesis only.
  const bit=(n,i)=>(n>>>i)&1;
  const pop=n=>{let c=0;for(;n;n&=n-1)c++;return c};
  const transform=(a,t)=>{let b=Array(64).fill(0);for(let r=0;r<8;r++)for(let c=0;c<8;c++){let x=r,y=c;if(t&4)y=7-y;for(let i=0;i<(t&3);i++)[x,y]=[y,7-x];b[x*8+y]=a[r*8+c]^((t>>>3)&1);}return b};
  const pack=q=>Array.from({length:64},(_,i)=>{let r=i>>>3,c=i&7;return bit(q[(r>>>2)*2+(c>>>2)],(r&3)*4+(c&3))});
  const split=a=>{const q=[0,0,0,0];for(let i=0;i<64;i++){let r=i>>>3,c=i&7;q[(r>>>2)*2+(c>>>2)]|=a[i]<<((r&3)*4+(c&3));}return q};
  const rng=seed=>()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0};
  const tally=n=>(1<<(3*n))-1;
  const readTally=q=>{let n=0;for(let i=0;i<5;i++){const votes=pop((q>>>(3*i))&7);if(votes>=2)n++;else break;}return pop(q^tally(n))<=1?n:-1};
  function transmitter(seed,t,noise){
    const next=rng(seed),book=[];
    while(book.length<6){const x=next()&65535;if(pop(x)>=4&&pop(x)<=12&&book.every(y=>pop(x^y)>=6))book.push(x)}
    const send=q=>{const a=pack(q);if(noise)for(let k=0;k<4;k++){const r=4*(k>>>1)+(next()%4),c=4*(k&1)+(next()%4);a[8*r+c]^=1}return transform(a,t)};
    const order=[0,1,2,3,4,5];for(let i=5;i>0;i--){const j=next()%(i+1);[order[i],order[j]]=[order[j],order[i]]}
    const training=order.flatMap(n=>Array.from({length:7},()=>send([book[n],tally(n),0,65535])));
    const payload=Array.from({length:3},(_,i)=>i===0?2:i===1?3:5);
    return {training,query:payload.map(n=>send([book[n],0,0,65535])),payload};
  }
  const validFrame=a=>Array.isArray(a)&&a.length===64&&a.every(x=>x===0||x===1);
  function receiver(training,query){
    if(!Array.isArray(training)||training.length!==42||!Array.isArray(query)||!query.length||[...training,...query].some(x=>!validFrame(x)))return {status:"REJECT"};
    const candidates=[];
    for(let t=0;t<16;t++){
      const quadrants=training.map(a=>split(transform(a,t)));
      if(quadrants.some(q=>pop(q[2])>1||pop(q[3]^65535)>1))continue;
      const book=new Map();let ok=true;
      for(let i=0;i<42;i+=7){
        const rows=quadrants.slice(i,i+7);const n=readTally(rows[0][1]);if(n<0||rows.some(q=>readTally(q[1])!==n)||book.has(n)){ok=false;break;}
        let word=0;for(let j=0;j<16;j++)if(rows.reduce((s,q)=>s+bit(q[0],j),0)>=4)word|=1<<j;
        if(rows.some(q=>pop(word^q[0])>1)){ok=false;break;}
        book.set(n,word);
      }
      if(!ok||book.size!==6||[...book].some(([n,w])=>[...book].some(([m,v])=>n!==m&&pop(w^v)<4)))continue;
      const values=[];
      for(const a of query){const q=split(transform(a,t));if(pop(q[2])>1||pop(q[3]^65535)>1||pop(q[1])>1){ok=false;break;}const matches=[...book].filter(([n,w])=>pop(w^q[0])<=2);if(matches.length!==1){ok=false;break;}values.push(matches[0][0]);}
      if(ok)candidates.push(values);
    }
    if(candidates.length!==1)return {status:"REJECT",hypotheses:candidates.length};
    const values=candidates[0];return {status:"DECODED",values,addition_relation:values.length===3&&values[0]+values[1]===values[2]};
  }
  function benchmark(){
    let trials=0,correct=0,rejected=0,wrong=0,negative=0,negativeAccepted=0;
    for(let seed=1;seed<=24;seed++)for(let t=0;t<16;t++)for(let noise=0;noise<=1;noise++){
      const data=transmitter(seed*7393,t,noise),d=receiver(data.training,data.query);trials++;
      if(d.status==="REJECT")rejected++;else if(d.addition_relation&&JSON.stringify(d.values)===JSON.stringify(data.payload))correct++;else wrong++;
      if(noise===0){negative++;if(receiver(data.training.slice(1),data.query).status!=="REJECT")negativeAccepted++;}
    }
    return {trials,correct,rejected,wrong,negative,negativeAccepted};
  }
  return {transmitter,receiver,benchmark};
}
const primer=makePrimer();if(typeof module!=="undefined"){module.exports=primer;if(require.main===module)console.log(JSON.stringify(primer.benchmark(),null,2));}

// Hosted benchmark {"trials":768,"correct":752,"rejected":16,"wrong":0,"negative":384,"negativeAccepted":0}
