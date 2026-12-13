-- Proposed MySQL/TiDB schema; adapt to existing migrations and managed fence.
-- No automatic provisioning. Use canonical ASCII IDs and binary collation.
CREATE TABLE omega_sync_state (
 app_id VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
 generation VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 revision BIGINT UNSIGNED NOT NULL,
 release_hash CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL
);
CREATE TABLE omega_sync_allowed_releases (
 app_id VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 release_hash CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 revoked TINYINT NOT NULL DEFAULT 0,
 PRIMARY KEY(app_id,release_hash)
);
CREATE TABLE omega_sync_approvals (
 app_id VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 approval_id VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 admin_id VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 generation VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 patch_hash CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 expires_at BIGINT UNSIGNED NOT NULL,
 consumed TINYINT NOT NULL DEFAULT 0,
 revoked TINYINT NOT NULL DEFAULT 0,
 PRIMARY KEY(app_id,approval_id),
 UNIQUE KEY distinct_admin_patch(app_id,generation,patch_hash,admin_id)
);
CREATE TABLE omega_sync_receipts (
 app_id VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 patch_id VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 generation VARCHAR(128) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 patch_hash CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 revision BIGINT UNSIGNED NOT NULL,
 release_hash CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
 PRIMARY KEY(app_id,patch_id),
 UNIQUE KEY distinct_revision(app_id,revision)
);
