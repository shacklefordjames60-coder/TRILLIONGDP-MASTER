'use strict';
const assert = require('node:assert/strict');
const threshold = Math.sqrt(28); // ATA comparison in Sheikh et al.; not a universal threshold
const valid = (a, allowZero = false) => Array.isArray(a) && a.length === 2 && a.every(Number.isFinite)
  && (allowZero ? a[0] >= 0 : a[0] > 0) && a[0] <= a[1];

// Ranges are uncertainty bounds, not probability distributions.
// Absolute on-beam signal and calibration are separate upstream requirements.
function evaluate(x) {
  if (x.sameAlignedTrack === true && x.geometryVerified === true &&
      valid(x.ratio) && x.ratio[1] < threshold) {
    return 'shared-track-not-localized';
  }
  if (x.morphology === 'broad-or-modulated') {
    return 'not-narrowband-review-case';
  }
  if (x.geometryVerified !== true || x.controlSensitive !== true || !valid(x.ratio) ||
      x.sameAlignedTrack !== false || x.morphology !== 'narrow' ||
      x.onTrackVerified !== true || x.ratio[0] <= threshold) {
    return 'unresolved';
  }
  // A quiet control and narrow morphology do not establish source or meaning.
  return 'eligible-for-independent-review';
}

function ratioBounds(on, off) {
  if (!valid(on) || !valid(off, true) || !off[0]) return null;
  const low=on[0]/off[1], high=on[1]/off[0];
  return Number.isFinite(low) && Number.isFinite(high) ? [low,high] : null;
}

function replay() {
  const src = 'https://arxiv.org/html/2512.18142v2';
  const controls = [
    {label:'Figure 8', source:src+'#S4.F8', ratio:[1.055,1.065],
     sameAlignedTrack:true, geometryVerified:true, morphology:'narrow',
     expected:'shared-track-not-localized'},
    {label:'Figure 7', source:src+'#S4.F7', ratio:[6.075,6.085],
     geometryVerified:true, morphology:'broad-or-modulated',
     expected:'not-narrowband-review-case'}
  ]; // Rounded figure labels + authors' observations, not measurements by this script.
  for (const x of controls) assert.equal(evaluate(x), x.expected);
  const x={sameAlignedTrack:false,geometryVerified:true,controlSensitive:true,
    morphology:'narrow',onTrackVerified:true,ratio:[6,7]};
  assert.equal(evaluate(x),'eligible-for-independent-review');
  for(const patch of [{sameAlignedTrack:undefined},{sameAlignedTrack:true},{geometryVerified:false},
    {controlSensitive:false},{onTrackVerified:false},{morphology:undefined},
    {ratio:[5,6]},{ratio:[threshold,8]},{ratio:[6,5]},{ratio:[6,Infinity]},
    {ratio:[NaN,8]}]) assert.equal(evaluate({...x,...patch}),'unresolved');
  assert.deepEqual(ratioBounds([12,16],[2,3]),[4,8]);
  assert.equal(ratioBounds([12,16],[0,3]),null);
  assert.equal(ratioBounds([0,16],[1,3]),null);
  assert.equal(evaluate({...x,ratio:ratioBounds([12,16],[0,3])}),'unresolved');
  assert.equal(evaluate({...x,sameAlignedTrack:true,geometryVerified:false,ratio:[1,2]}),'unresolved');
  assert.equal(evaluate({...x,sameAlignedTrack:true,ratio:[threshold,threshold]}),'unresolved');
  return {publishedSummaryCases:2, syntheticChecks:18, rawBeamDataReplayed:false,
    outcomes:controls.map(x=>({label:x.label,source:x.source,disposition:evaluate(x)}))};
}

if (require.main === module) console.log(JSON.stringify(replay(),null,2));
module.exports={evaluate,ratioBounds,replay};
