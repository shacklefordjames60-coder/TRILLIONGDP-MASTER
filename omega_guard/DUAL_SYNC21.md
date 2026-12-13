# OMEGA Dual Sync v2.1
Generic MySQL/TiDB transaction reference. Do not deploy unreviewed.
Use the existing managed database generation manager, authenticated admin workflow,
release entitlement verifier, emergency-stop and execution guard. The registry
is not the deployment engine and grants no execution rights. The transaction
manager must fence transitions, check recovery readiness and commit before
returning, with no automatic retry after an ambiguous commit. Admin identities
must be canonical authenticated principals, not aliases or request-supplied IDs.
Admin revocation, release revocation and approvals must share the locking/fencing
contract. Receipts are read-only on recovery; never repeat external actions.
Use one database per application, preserve tenant isolation, and scope app IDs
to authorized server-side identity. Approval expiry uses trusted DB time.
The SQL is a proposed schema, not a migration applied to either Manus app.
Mock tests do not verify MySQL/TiDB locking, restart persistence or failover.
Run real multi-connection tests, process restart, revocation races, restore and
ambiguous commit fault injection before deployment. No secrets included.
Run: node --test omega_guard/test_dual_sync21.mjs
