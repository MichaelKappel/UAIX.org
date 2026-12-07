-- UAIX Persona Storage Binding v1 non-normative relational example.
-- Files remain the primary portable representation. This schema is only one
-- possible normalized storage design for uaix.persona.storage-binding.v1.

CREATE TABLE uaix_persona_package (
  package_id TEXT PRIMARY KEY,
  profile_id TEXT NOT NULL CHECK (profile_id = 'uaix.persona.storage-binding.v1'),
  storage_mode TEXT NOT NULL,
  package_manifest_sha256 CHAR(64) NOT NULL,
  source_persona_sha256 CHAR(64) NOT NULL,
  storage_manifest_sha256 CHAR(64) NOT NULL,
  created_at_utc TEXT NOT NULL
);

CREATE TABLE uaix_persona_subject (
  persona_id TEXT PRIMARY KEY,
  package_id TEXT NOT NULL REFERENCES uaix_persona_package(package_id),
  stable_label TEXT NOT NULL
);

CREATE TABLE uaix_persona_path_registry (
  package_id TEXT NOT NULL REFERENCES uaix_persona_package(package_id),
  logical_path TEXT NOT NULL,
  record_class TEXT NOT NULL,
  role TEXT NOT NULL,
  required_status TEXT NOT NULL CHECK (required_status IN ('universal_required', 'profile_required', 'content_triggered_required', 'configuration_specific_required', 'out_of_scope')),
  trigger_state TEXT NOT NULL CHECK (trigger_state IN ('not_triggered_required', 'trigger_false_out_of_scope', 'trigger_true_materialized', 'trigger_true_missing')),
  materialized INTEGER NOT NULL CHECK (materialized IN (0, 1)),
  canonical_sort_order INTEGER NOT NULL,
  PRIMARY KEY (package_id, logical_path)
);

CREATE TABLE uaix_persona_trigger_state (
  package_id TEXT NOT NULL,
  logical_path TEXT NOT NULL,
  trigger_state TEXT NOT NULL CHECK (trigger_state IN ('not_triggered_required', 'trigger_false_out_of_scope', 'trigger_true_materialized', 'trigger_true_missing')),
  trigger_evidence_path TEXT,
  materialized INTEGER NOT NULL CHECK (materialized IN (0, 1)),
  reviewed_at_utc TEXT NOT NULL,
  PRIMARY KEY (package_id, logical_path),
  FOREIGN KEY (package_id, logical_path) REFERENCES uaix_persona_path_registry(package_id, logical_path)
);

CREATE TABLE uaix_persona_record_revision (
  package_id TEXT NOT NULL REFERENCES uaix_persona_package(package_id),
  persona_id TEXT NOT NULL REFERENCES uaix_persona_subject(persona_id),
  logical_path TEXT NOT NULL,
  revision TEXT NOT NULL,
  predecessor_revision TEXT,
  record_class TEXT NOT NULL,
  role TEXT NOT NULL,
  required_status TEXT NOT NULL,
  trigger_state TEXT NOT NULL,
  canonical_sort_order INTEGER NOT NULL,
  content_utf8 TEXT NOT NULL,
  content_sha256 CHAR(64) NOT NULL,
  source_authority TEXT NOT NULL,
  source_reference TEXT,
  source_confidence TEXT NOT NULL,
  disclosure_boundary TEXT NOT NULL,
  depth_level_0_to_10 INTEGER CHECK (depth_level_0_to_10 BETWEEN 0 AND 10),
  validation_state TEXT NOT NULL,
  created_by_actor TEXT NOT NULL,
  created_at_utc TEXT NOT NULL,
  PRIMARY KEY (package_id, logical_path, revision),
  FOREIGN KEY (package_id, logical_path) REFERENCES uaix_persona_path_registry(package_id, logical_path)
);

CREATE TABLE uaix_persona_evidence_link (
  package_id TEXT NOT NULL,
  logical_path TEXT NOT NULL,
  revision TEXT NOT NULL,
  evidence_path TEXT NOT NULL,
  evidence_sha256 CHAR(64),
  review_status TEXT NOT NULL,
  PRIMARY KEY (package_id, logical_path, revision, evidence_path),
  FOREIGN KEY (package_id, logical_path, revision) REFERENCES uaix_persona_record_revision(package_id, logical_path, revision)
);

CREATE TABLE uaix_persona_import_export_receipt (
  receipt_id TEXT PRIMARY KEY,
  package_id TEXT NOT NULL REFERENCES uaix_persona_package(package_id),
  operation TEXT NOT NULL CHECK (operation IN ('import', 'export', 'round_trip')),
  idempotency_key_hash TEXT NOT NULL,
  source_package_sha256 CHAR(64),
  exported_package_sha256 CHAR(64),
  record_count INTEGER NOT NULL,
  missing_paths_json TEXT NOT NULL,
  extra_paths_json TEXT NOT NULL,
  exact_equivalence INTEGER NOT NULL CHECK (exact_equivalence IN (0, 1)),
  created_at_utc TEXT NOT NULL
);
