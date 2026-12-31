// JShackleford Grid Message Protocol v0.2
// Offline synthetic packets only; no radio transmission or contact claims.
// Requires agreed grid codebook, frame boundaries, serialization and vocabulary.
// CRC-16/CCITT-FALSE detects accidental errors; it is not authentication.
// Grammar: magic bytes, version, kind, payload length, payload, CRC16.
// Geometry payload is four ordered (x,y) pairs; type 3 is an addition statement.
// Numeric sequences are conventional examples, not evidence of universal comprehension.
// Run: node message-protocol.js
function createMessages(grid){
  const crc=bytes=>{let v=0xffff;for(const b of bytes){v^=b<<8;for(let i=0;i<8;i++)v=((v&0x8000)?(v<<1)^0x1021:v<<1)&0xffff;}return v};
  const checkPayload=(kind,payload)=>{
    if(!Array.isArray(payload)||payload.length>255||payload.some(n=>!Number.isInteger(n)||n<0||n>255))throw Error("Invalid payload");
    // Explicitly conventional types, not universal or self-describing semantics.
    if(kind===1){if(payload.length<1)throw Error("Empty number sequence");}
    else if(kind===2){if(payload.length!==8||payload.some(x=>x>7))throw Error("Geometry: four ordered coordinate pairs 0..7");}
    else if(kind===3){if(payload.length!==3||payload[0]+payload[1]!==payload[2])throw Error("Invalid addition relation");}
    else throw Error("Unknown message kind");
  };
  function encode(kind,payload){
    checkPayload(kind,payload);const b=[0x47,0x52,1,kind,payload.length,...payload];
    const c=crc(b);b.push(c>>>8,c&255);
    return b.flatMap(x=>[grid.encode(x>>>4),grid.encode(x&15)]);
  }
  function decode(frames){
    try{
      if(!Array.isArray(frames)||frames.length<14||frames.length>524||frames.length%2)return {status:"REJECT",reason:"frame_count"};
      const n=frames.map(f=>grid.decode(f));
      if(n.some(x=>x.status!=="DECODED"))return {status:"REJECT",reason:"grid_distance"};
      const b=[];for(let i=0;i<n.length;i+=2)b.push(n[i].symbol*16+n[i+1].symbol);
      if(b[0]!==0x47||b[1]!==0x52||b[2]!==1||b.length!==7+b[4])return {status:"REJECT",reason:"header_or_length"};
      if(crc(b.slice(0,-2))!==256*b[b.length-2]+b[b.length-1])return {status:"REJECT",reason:"crc"};
      const kind=b[3],payload=b.slice(5,-2);checkPayload(kind,payload);
      return {status:"DECODED",kind,payload};
    }catch{return {status:"REJECT",reason:"invalid_frame_or_payload"};}
  }
  function benchmark(){
    const tests=[[1,[1,2,3,4,5]],[1,[2,3,5,7,11,13,17,19]],[2,[1,1,6,1,6,6,1,6]],[3,[2,3,5]],[3,[127,128,255]]];
    let valid=0,rejected=0,failures=0;let state=0xabcdef12;
    const rnd=()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return state>>>0};
    for(const [kind,payload] of tests){
      const packet=encode(kind,payload);
      for(let sample=0;sample<128;sample++){
        const frames=packet.map(f=>{const a=grid.encode(grid.decode(f).symbol,rnd()%16),used=new Set(),count=rnd()%9;while(used.size<count)used.add(rnd()%64);for(const i of used)a[i>>>5]=(a[i>>>5]^(1<<(i&31)))>>>0;return a;});
        const d=decode(frames);valid++;if(d.status!=="DECODED"||d.kind!==kind||JSON.stringify(d.payload)!==JSON.stringify(payload))failures++;
      }
      for(let i=0;i<packet.length;i++){
        rejected++;if(decode(packet.slice(0,i)).status!=="REJECT")failures++;
        for(let j=0;j<16;j++){if(j===grid.decode(packet[i]).symbol)continue;const m=packet.slice();m[i]=grid.encode(j);rejected++;if(decode(m).status!=="REJECT")failures++;}
      }
    }
    return {valid_packets:valid,invalid_packets_expected_rejected:rejected,failures,examples:tests.length};
  }
  return {encode,decode,benchmark,crc};
}
const messages=createMessages(require("./grid-protocol.js"));
module.exports=messages;
if(require.main===module){const result=messages.benchmark();console.log(JSON.stringify(result,null,2));if(result.failures)process.exitCode=1;}
// Hosted synthetic benchmark: {"valid_packets":640,"invalid_packets_expected_rejected":1984,"failures":0,"examples":5}
