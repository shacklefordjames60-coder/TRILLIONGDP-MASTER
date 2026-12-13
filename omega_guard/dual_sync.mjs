// OMEGA-GUARD dual synchronization reference. Project attribution: JShackleford.
// Planning only: no application merger or runtime authorization.
export const CAPABILITIES = Object.freeze([
  "JMIE_INTERVAL_RISK",
  "JMIE_GRAM_TOEPLITZ",
  "JMIE_SPECTRAL_ANALYSIS",
  "JMIE_ADAPTIVE_PRECISION",
  "JMIE_RESIDUAL_BOUNDS",
  "JMIE_EVIDENCE_CONVERGENCE",
  "MERKLE_EVIDENCE_REGISTRY",
  "JIPDE_SIGNED_DEPLOYMENT",
  "JIPDE_HA_REPLAY_PROTECTION",
  "G0_G7_GOVERNANCE",
  "DUAL_ADMIN_POLICY_EDITOR",
  "PROVENANCE_DAG",
  "WATCHDOG_THRESHOLDS",
  "VOICE_SENTINEL",
  "INTERACTION_ACCESSIBILITY",
  "RESPONSIVE_NAVIGATION"
]);

export function capabilityPlan(target, peer) {
  if (
    !target || !peer ||
    typeof target.id !== "string" ||
    typeof peer.id !== "string" ||
    !target.id.trim() || !peer.id.trim() ||
    target.id === peer.id
  ) {
    throw new Error("Distinct application IDs required");
  }

  const status = (app, key) => {
    const value = Object.hasOwn(app.capabilities ?? {}, key)
      ? app.capabilities[key]
      : "UNKNOWN";
    return ["VERIFIED", "MISSING", "DEFECTIVE"].includes(value)
      ? value : "UNKNOWN";
  };

  return CAPABILITIES.map(key => {
    const local = status(target, key);
    const remote = status(peer, key);

    return {
      capability: key,
      target: target.id,
      peer: peer.id,
      action:
        local === "VERIFIED" ? "KEEP" :
        local === "UNKNOWN" ? "AUDIT_FIRST" :
        remote === "VERIFIED" ? "PORT_FOR_REVIEW" :
        "REVIEW_REFERENCE"
    };
  });
}

export function omegaEligible(s) {
  if (!s || !Array.isArray(s.gates)) return false;

  return [
    s.ipVerified,
    s.licenseValid,
    s.deploymentAuthentic,
    s.generationValid,
    s.nonceReserved,
    s.requestFresh,
    s.requestHashMatch,
    s.humanAuthorized,
    s.safetyPassed
  ].every(v => v === true)

    && s.gates.length === 8
    && Array.from(s.gates).every(v => v === true)
    && s.simulation === false
    && s.emergencyStop === false;
}
