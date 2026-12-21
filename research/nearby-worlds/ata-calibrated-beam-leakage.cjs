'use strict';
const assert = require('node:assert/strict');
const interval = x => Array.isArray(x) && x.length===2 && x.every(Number.isFinite) && x[0]>0 && x[0]<=x[1];
const overlap = (a,b) => a[0]<=b[1] && b[0]<=a[1];
const within = (a,b) => b[0]<=a[0] && a[1]<=b[1];
const result = (status, reason) => ({status,reason,sourceIdentified:false,meaningInferred:false});
function compare(x, p) {
  if(x.knownAlternative===true) return result('hold-for-alternative','human or instrumental rival documented');
  if(!(p?.verified===true && typeof p.id==='string' && p.id.length>0 &&
      p.id===x.calibrationId && p.mode===x.mode && typeof p.mode==='string' &&
      p.mode.length>0 && p.scopeVerified===true && x.goodControl===true &&
      x.sameAlignedTrack===true && interval(x.ratio) && interval(p.shared) &&
      interval(p.directional))) return result('unresolved','missing or inapplicable beam calibration, track match or control');
  const shared=overlap(x.ratio,p.shared), direction=overlap(x.ratio,p.directional);
  if(shared && !direction && within(x.ratio,p.shared))
    return result('shared-beam-consistent','compatible with shared pickup, not localized by this comparison');
  if(direction && !shared && within(x.ratio,p.directional))
    return result('directional-evidence-only','off-beam leakage is compatible; independent confirmation still needed');
  return result('unresolved','both hypotheses, partial coverage, or neither hypothesis fits');
}
function replay() {
  // Deliberately synthetic calibration envelopes, never inferred from these figure labels.
  const p={verified:true,scopeVerified:true,id:'demo',mode:'paired',shared:[0.8,1.2],directional:[4,8]};
  const x={mode:'paired',calibrationId:'demo',goodControl:true,sameAlignedTrack:true};
  const summaries=[
    {id:'3I/ATLAS Fig. 8',link:'https://arxiv.org/html/2512.18142v2#S4.F8',ratio:[1.055,1.065],expected:'shared-beam-consistent'},
    {id:'Emirates Hope Fig. 7',link:'https://iopscience.iop.org/article/10.3847/1538-3881/ad823c/pdf#page=9',ratio:[5.685,5.695],expected:'directional-evidence-only'},
    {id:'STEREO-A Fig. 7',link:'https://iopscience.iop.org/article/10.3847/1538-3881/ad823c/pdf#page=9',knownAlternative:true,expected:'hold-for-alternative'},
  ];
  // First two are observed figure labels through a synthetic gate; the third exercises
  // the human-alternative hold from the authors' identification, not from our own data.
  for(const z of summaries) assert.equal(compare({...x,...z},p).status,z.expected);
  const y={...x,ratio:[5,6]};
  for(const v of [{mode:'different'},{calibrationId:'different'},{goodControl:false},
    {sameAlignedTrack:false},{ratio:[3,5]},{ratio:[1,5]},{ratio:[-1,5]},
    {ratio:[6,5]},{ratio:[1,Infinity]},{ratio:null}]) assert.equal(compare({...y,...v},p).status,'unresolved');
  assert.equal(compare(y,{...p,scopeVerified:false}).status,'unresolved');
  assert.equal(compare(y,{...p,shared:[1,7]}).status,'unresolved');
  assert.equal(compare({...y,knownAlternative:true},p).status,'hold-for-alternative');
  let modelChecks=0;
  const ends=[0.5,0.8,1,1.2,2,4,5,8,9];
  for(const a of ends)for(const b of ends)if(a<=b)
  for(const l of ends)for(const h of ends)if(l<=h)
  for(const u of ends)for(const v of ends)if(u<=v) {
    const q={...p,shared:[l,h],directional:[u,v]};
    const z=compare({...x,ratio:[a,b]},q);
    assert.equal(z.sourceIdentified,false);
    assert.equal(z.meaningInferred,false);
    const inter=(r,s)=>[...new Set([...ends,a,b,...r,...s])].some(t=>r[0]<=t&&t<=r[1]&&s[0]<=t&&t<=s[1]);
    const state=(u<=a&&b<=v&&!inter([a,b],[l,h]))?'directional-evidence-only':
      (l<=a&&b<=h&&!inter([a,b],[u,v]))?'shared-beam-consistent':'unresolved';
    assert.equal(z.status,state);
    modelChecks++;
  }
  return {modelChecks,syntheticFixedChecks:13,publishedSummaryCases:summaries.length,
          hardwareCalibrationReproduced:false,rawBeamDataReplayed:false};
}
if(require.main===module)console.log(JSON.stringify(replay()));
module.exports={compare,replay};
