import { replaySTDP, prunePreview, features, fitCentroids, predict, fixture, benchmark } from './temporal_learning.mjs';
function regression(){
  const b=benchmark(),checks=[];
  const ck=(name,ok)=>{if(!ok)throw Error("failed: "+name);checks.push(name);};
  const rejects=f=>{try{f();return false}catch{return true}};
  const e=[{pre:0,post:1,w:.5}];
  ck("causal potentiation",b.causal>.5);
  ck("anti-causal depression",b.antiCausal<.5);
  ck("isolated simultaneous pair neutral",b.simultaneous===.5);
  ck("upper weight saturation",replaySTDP([[10],[11]],[{pre:0,post:1,w:.999}]).weights[0].w===1);
  ck("lower weight saturation",replaySTDP([[11],[10]],[{pre:0,post:1,w:.001}]).weights[0].w===0);
  replaySTDP([[10],[20]],e);ck("input edge immutability",e[0].w===.5);
  ck("pruning preview partitions",prunePreview([{w:.01},{w:.05},{w:.7}]).kept.length===2&&prunePreview([{w:.01},{w:.05},{w:.7}]).removed.length===1);
  ck("identical counts obscure order",JSON.stringify(features(fixture(0,0,0).spikes,220,"count"))===JSON.stringify(features(fixture(1,0,0).spikes,220,"count")));
  ck("held-out temporal classification",b.temporal.correct===40);
  ck("count baseline chance level",b.countBaseline.correct===20);
  ck("deterministic replay",JSON.stringify(b)===JSON.stringify(benchmark()));
  ck("invalid time ordering rejected",rejects(()=>features([[20,10]],100)));
  ck("invalid signed weight rejected",rejects(()=>replaySTDP([[10],[20]],[{pre:0,post:1,w:-.1}])));
  ck("missing class rejected",rejects(()=>fitCentroids([fixture(0,0,0),fixture(0,1,0)],220)));
  ck("distinct train/test fixtures",[0,1].every(y=>Array.from({length:20},(_,i)=>fixture(y,i<10?-20+i:8+i-10,3+i%4)).every(t=>!Array.from({length:12},(_,i)=>fixture(y,i-6,i%3-1)).some(s=>JSON.stringify(s)===JSON.stringify(t)))));
  return {checks,benchmark:b};
}
console.log(JSON.stringify(regression(),null,2));
