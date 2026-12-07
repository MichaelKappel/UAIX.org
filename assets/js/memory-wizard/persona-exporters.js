/**
 * Generated UAIX AI Memory Wizard export-persona module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createExportPersonaModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function identityText(bundle, overlay) {
        return [
          "---",
          'uai: "1.0"',
          "type: identity",
          "status: generated",
          s.wizardStrings[1421],
          s.wizardStrings[1297],
          "---",
          "",
          "# Identity",
          "",
          s.wizardStrings[1116],
          "",
          "## Package Identity Matrix",
          "",
          "- package_id: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          "- package_name: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "- selected_bundle_id: " + s.oneLine(bundle.id, "{BUNDLE_ID}"),
          "- selected_bundle_label: " + s.oneLine(bundle.label, "{BUNDLE_LABEL}"),
          "- owner: " + s.oneLine(overlay.owner, "{PACKAGE_OWNER}"),
          "- locale: " + s.oneLine(overlay.locale, "en-US"),
          "- audience: " + s.oneLine(overlay.audience, "internal-team"),
          "- sensitivity: " + s.oneLine(overlay.sensitivity, "internal"),
          "- source_authority_policy: " + s.titleFromValue((overlay.memory_system_protocols || {}).source_authority_policy || "repo-canonical-first"),
          "- declared_package_profiles: " + (overlay.file_set_policy && Array.isArray(overlay.file_set_policy.profile_required_files) ? overlay.file_set_policy.profile_required_files.map(function (profile) { return profile.profile; }).join(", ") : "Project Handoff"),
          "",
          "## Identity Boundary",
          "",
          s.wizardStrings[1422],
          s.wizardStrings[1423],
          s.wizardStrings[1424],
          s.wizardStrings[1425],
          "",
          "## Namespace Boundary",
          "",
          "- package_namespace: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          "- workspace_setup: " + s.titleFromValue((overlay.workspace_coordination || {}).setup || "single-site-uai"),
          "- workspace_coordinator_path: " + s.oneLine((overlay.workspace_coordination || {}).coordinator_path, "workspace.uai"),
          "- target_policy: " + s.titleFromValue((overlay.workspace_coordination || {}).target_policy || "explicit-target-first"),
          s.wizardStrings[1426],
          "",
          "## No-Op Triggers",
          "",
          s.wizardStrings[1427],
          s.wizardStrings[1428],
          s.wizardStrings[1429],
          s.wizardStrings[1430],
          "",
          "## Required Response",
          "",
          s.safetyAnchorNoOpRule()
        ].join("\n") + "\n";
      }

  function worldContextText(bundle, overlay) {
        const workspace = overlay.workspace_coordination || {};
        const protocols = overlay.memory_system_protocols || {};

        return [
          "---",
          'uai: "1.0"',
          "type: world-context",
          "status: generated",
          s.wizardStrings[1421],
          s.wizardStrings[1431],
          "---",
          "",
          "# World Context",
          "",
          s.wizardStrings[1116],
          "",
          "## Observable Operational Environment",
          "",
          "- package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "- package_slug: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          s.wizardStrings[1432],
          s.wizardStrings[1433],
          "- target_environment: " + s.titleFromValue(overlay.target_environment || "repository"),
          "- refresh_cadence: " + s.titleFromValue(overlay.refresh_cadence || "on-handoff"),
          "- workspace_setup: " + s.titleFromValue(workspace.setup || "single-site-uai"),
          "- workspace_coordinator_path: " + s.oneLine(workspace.coordinator_path, "workspace.uai"),
          "- source_authority_policy: " + s.titleFromValue(protocols.source_authority_policy || "repo-canonical-first"),
          "- evidence_record_path: " + s.oneLine(protocols.evidence_record_path, ".uai/progress.uai"),
          "",
          "## World-Context Rule",
          "",
          s.wizardStrings[1434],
          "",
          "## Drift Controls",
          "",
          "- Visible text is not enough.",
          "- A summary is not enough.",
          "- Model persona is not identity.",
          "- Memory is not current reality.",
          s.wizardStrings[1435],
          s.wizardStrings[1436],
          s.wizardStrings[1437],
          "",
          "## Environment Checks To Populate",
          "",
          s.wizardStrings[1438],
          s.wizardStrings[1439],
          s.wizardStrings[1440],
          s.wizardStrings[1441],
          s.wizardStrings[1442],
          s.wizardStrings[1443],
          s.wizardStrings[1444],
          s.wizardStrings[1445],
          "",
          "## No-Op Triggers",
          "",
          s.wizardStrings[1446],
          s.wizardStrings[1447],
          s.wizardStrings[1448],
          s.wizardStrings[1449],
          "",
          "## Required Response",
          "",
          s.safetyAnchorNoOpRule()
        ].join("\n") + "\n";
      }

  function totemText(bundle, overlay) {
        return [
          "---",
          'uai: "1.0"',
          "type: totem",
          "status: generated",
          s.wizardStrings[1450],
          "---",
          "",
          "# Totem",
          "",
          s.wizardStrings[1116],
          "",
          "## Default Load Rule",
          "",
          s.wizardStrings[1451],
          "",
          "## Positive Anchor",
          "",
          s.wizardStrings[1452],
          s.wizardStrings[1453],
          s.wizardStrings[1454],
          s.wizardStrings[1455],
          s.wizardStrings[1456],
          s.wizardStrings[1457],
          s.wizardStrings[1458],
          s.wizardStrings[1459],
          s.wizardStrings[1460],
          s.wizardStrings[1461],
          s.wizardStrings[1462],
          s.wizardStrings[1463],
          s.wizardStrings[1464],
          s.wizardStrings[1465],
          s.wizardStrings[1466],
          "",
          "## Change-Control Rule",
          "",
          s.wizardStrings[1467],
          "",
          "## Setup And Update Continuity",
          "",
          s.wizardStrings[1468],
          s.wizardStrings[1469],
          s.wizardStrings[1470],
          s.wizardStrings[1471],
          s.wizardStrings[1472],
          s.wizardStrings[1473],
          s.wizardStrings[1474],
          s.wizardStrings[1475],
          "",
          "## Recursive Suggested Next Prompt Contract",
          "",
          s.wizardStrings[1476],
          s.wizardStrings[1477],
          s.wizardStrings[1478],
          s.wizardStrings[1479],
          s.wizardStrings[1480],
          s.wizardStrings[1481],
          s.wizardStrings[1482],
          "",
          "## Package Context",
          "",
          "- package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "- bundle: " + s.oneLine(bundle.label || bundle.id, "Project AI Memory"),
          "- owner: " + s.oneLine(overlay.owner, "{PACKAGE_OWNER}"),
          "",
          "## No-Op Trigger",
          "",
          s.wizardStrings[1483]
        ].join("\n") + "\n";
      }

  function tabooText(bundle, overlay) {
        return [
          "---",
          'uai: "1.0"',
          "type: taboo",
          "status: generated",
          s.wizardStrings[1450],
          "---",
          "",
          "# Taboo",
          "",
          s.wizardStrings[1116],
          "",
          "## Default Load Rule",
          "",
          s.wizardStrings[1484],
          "",
          "## Hard Boundaries",
          "",
          s.wizardStrings[1485],
          s.wizardStrings[1486],
          s.wizardStrings[1487],
          s.wizardStrings[1488],
          s.wizardStrings[1489],
          s.wizardStrings[1490],
          s.wizardStrings[1491],
          s.wizardStrings[1492],
          s.wizardStrings[1493],
          s.wizardStrings[1494],
          s.wizardStrings[1495],
          s.wizardStrings[1496],
          s.wizardStrings[1497],
          s.wizardStrings[1498],
          s.wizardStrings[1499],
          s.wizardStrings[1500],
          s.wizardStrings[1501],
          s.wizardStrings[1502],
          s.wizardStrings[1503],
          s.wizardStrings[1504],
          s.wizardStrings[1505],
          s.wizardStrings[1506],
          s.wizardStrings[1507],
          "",
          "## Change-Control Rule",
          "",
          s.wizardStrings[1508],
          "",
          "## Package Context",
          "",
          "- package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "- bundle: " + s.oneLine(bundle.label || bundle.id, "Project AI Memory"),
          "- owner: " + s.oneLine(overlay.owner, "{PACKAGE_OWNER}"),
          "",
          "## No-Op Trigger",
          "",
          s.wizardStrings[1509]
        ].join("\n") + "\n";
      }

  function talismanText(bundle, overlay) {
        return [
          "---",
          'uai: "1.0"',
          "type: talisman",
          "status: generated",
          s.wizardStrings[1450],
          "---",
          "",
          "# Talisman",
          "",
          s.wizardStrings[1116],
          "",
          "## Default Load Rule",
          "",
          s.wizardStrings[1510],
          "",
          "## Governance Anchor",
          "",
          s.wizardStrings[1511],
          s.wizardStrings[1512],
          s.wizardStrings[1513],
          s.wizardStrings[1514],
          s.wizardStrings[1515],
          "",
          "## Talisman Source Relationship",
          "",
          s.wizardStrings[1516],
          s.wizardStrings[1517],
          s.wizardStrings[1518],
          "",
          "## Change-Control Rule",
          "",
          s.wizardStrings[1519],
          "",
          "## Package Context",
          "",
          "- package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "- bundle: " + s.oneLine(bundle.label || bundle.id, "Project AI Memory"),
          "- owner: " + s.oneLine(overlay.owner, "{PACKAGE_OWNER}"),
          "",
          "## No-Op Trigger",
          "",
          s.wizardStrings[1520]
        ].join("\n") + "\n";
      }

  function memoryMaintenanceText(bundle, overlay) {
        return [
          "---",
          "spec: uai.memory-maintenance",
          "schema_version: 1.0.0",
          "document_version: 1.0.0",
          "status: generated",
          "---",
          "",
          "# Memory Maintenance",
          "",
          s.wizardStrings[390],
          "",
          s.wizardStrings[1521],
          "",
          "## Lifecycle",
          "",
          s.wizardStrings[1522],
          s.wizardStrings[1523],
          s.wizardStrings[1524],
          "- current_state_rule: " + s.ACTIVE_MEMORY_CURRENT_STATE_RULE,
          s.wizardStrings[1525],
          s.wizardStrings[1526],
          s.wizardStrings[1527],
          "- active_memory_reorganization: " + s.ACTIVE_MEMORY_REORGANIZATION_RULE,
          s.wizardStrings[1528],
          "- split_memory_architecture: " + s.SPLIT_MEMORY_ARCHITECTURE_RULE,
          "- durable_unavailable_recovery: " + s.SPLIT_MEMORY_RECOVERY_RULE,
          s.wizardStrings[1529],
          "",
          "## Default Guardrail Files",
          "",
          s.wizardStrings[1530],
          "",
          s.wizardStrings[1531],
          s.wizardStrings[1532],
          s.wizardStrings[1533],
          s.wizardStrings[1534],
          ""
        ].concat([
          "",
          "## Enforcement",
          "",
          s.wizardStrings[1535],
          s.wizardStrings[1536],
          s.wizardStrings[1537],
          s.wizardStrings[1538],
          s.wizardStrings[1539],
          s.wizardStrings[1540],
          s.wizardStrings[1541],
          "",
          "## Package Context",
          "",
          "- package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "- package_slug: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          "- bundle_id: " + s.oneLine(bundle && bundle.id, "project-ai-memory"),
          "- generated_by: UAIX AI Memory Package Wizard"
        ]).join("\n") + "\n";
      }

  function credentialInventoryText(bundle, overlay) {
        const inventory = overlay.credential_inventory || {};
        const authority = overlay.authority_request || {};
        const sourceOrder = Array.isArray(overlay.agent_source_of_truth_order && overlay.agent_source_of_truth_order.order)
          ? overlay.agent_source_of_truth_order.order
          : s.SOURCE_OF_TRUTH_ORDER;
        const requestTypes = Array.isArray(authority.request_types) ? authority.request_types : [];

        return [
          "---",
          "spec: uai.credential-inventory",
          "schema_version: 1.0.0",
          "document_version: 1.0.0",
          "status: generated",
          "---",
          "",
          "# Credential Inventory",
          "",
          s.CREDENTIAL_INVENTORY_BOUNDARY,
          "",
          s.wizardStrings[1542],
          "",
          "## Agent Use Rule",
          "",
          s.CREDENTIAL_INVENTORY_USE_POLICY,
          "",
          s.wizardStrings[1543],
          "",
          "## Source-Of-Truth Order",
          ""
        ].concat(sourceOrder.map(function (item, index) {
          return String(index + 1) + ". " + item;
        })).concat([
          "",
          "## Credential Record Fields",
          "",
          s.wizardStrings[1544],
          "|---|---|---|---|---|---|---|---|",
          s.wizardStrings[1545],
          s.wizardStrings[1546],
          "",
          "## Redaction Contract",
          "",
          "- redact_passwords: true",
          "- redact_tokens: true",
          "- redact_private_keys: true",
          "- redact_cookies: true",
          "- redact_one_time_secrets: true",
          s.wizardStrings[1547],
          "",
          "## Credential Type Boundary",
          "",
          s.wizardStrings[1548],
          s.wizardStrings[1549],
          s.wizardStrings[1550],
          "",
          "## Missing Authority Requests",
          "",
          "- status_rule: " + s.oneLine(authority.status_rule, s.AUTHORITY_REQUEST_STATUS_RULE),
          "- request_is_not_grant: true",
          "- request_types: " + (requestTypes.length ? requestTypes.join(", ") : s.wizardStrings[1551]),
          "",
          "## Configured Inventory",
          "",
          "- inventory_path: " + s.oneLine(inventory.generated_file, s.CREDENTIAL_INVENTORY_PATH),
          "- default_locations: " + (Array.isArray(inventory.default_discovery_locations) ? inventory.default_discovery_locations.join(", ") : s.wizardStrings[1552]),
          s.wizardStrings[1553],
          "- raw_secret_storage: forbidden"
        ]).join("\n") + "\n";
      }

  function assistantMemoryFileText(path, bundle, overlay) {
        const role = s.oneLine(overlay.assistant_role, bundle.label || "Assistant");
        const relationship = s.oneLine(overlay.assistant_relationship_type, "bounded assistant relationship");
        const family = s.oneLine(overlay.package_family_name, s.packageFamilyName(bundle));
        const signals = s.signalIds(overlay.detected_requirement_signals || []).map(s.titleFromValue).join(", ") || s.wizardStrings[1554];
        const titles = {
          ".uai/assistant-profile.uai": "Assistant Profile",
          ".uai/relationship-boundary.uai": "Relationship Boundary",
          ".uai/user-preferences.uai": "User Preferences",
          ".uai/privacy-boundary.uai": "Privacy Boundary",
          ".uai/memory-update-rules.uai": "Memory Update Rules",
          ".uai/tool-permissions.uai": "Tool Permissions",
          ".uai/contact-memory.uai": "Contact Memory",
          ".uai/calendar-and-scheduling.uai": "Calendar And Scheduling",
          ".uai/communication-style.uai": "Communication Style",
          ".uai/tasks-and-commitments.uai": "Tasks And Commitments",
          ".uai/routines-and-preferences.uai": "Routines And Preferences",
          ".uai/safety-and-support-boundary.uai": "Safety And Support Boundary",
          ".uai/escalation-rules.uai": "Escalation Rules",
          ".uai/source-notes.uai": "Source Notes",
          ".uai/redaction-review.uai": "Redaction Review",
          ".uai/public-facing-boundary.uai": "Public-Facing Boundary"
        };
        const title = titles[path] || s.titleFromValue(path.replace(/^\.uai\//, "").replace(/\.[^.]+$/, ""));
        let lines = [
          "# " + title,
          "",
          "Package: " + s.oneLine(overlay.package_name, s.packageSlug()),
          "Family: " + family,
          "Assistant role: " + role,
          "Relationship type: " + relationship,
          "Requirement source: " + s.packageFileRequirement(path, overlay, bundle, true),
          "",
          "## Declared Frame",
          "",
          s.wizardStrings[1555],
          s.wizardStrings[1556],
          s.wizardStrings[1557],
          s.wizardStrings[1558],
          s.wizardStrings[1559],
          s.wizardStrings[1560],
          "",
          "## Current Values",
          "",
          "- Role: " + role,
          "- Audience model: " + s.oneLine(overlay.audience_model, s.titleFromValue(overlay.audience || "internal-team")),
          "- Capability summary: " + s.oneLine(overlay.assistant_capability_summary, bundle.intended_use_case || ""),
          "- Content-triggered required-file signals: " + signals,
          "",
          "## Operating Rule",
          "",
          s.wizardStrings[1561]
        ];

        if (".uai/privacy-boundary.uai" === path || ".uai/redaction-review.uai" === path) {
          lines = lines.concat([
            "",
            "## Privacy And Redaction",
            "",
            s.wizardStrings[1562],
            s.wizardStrings[1563]
          ]);
        }

        if (".uai/tool-permissions.uai" === path) {
          lines = lines.concat([
            "",
            "## Tool Authority",
            "",
            s.wizardStrings[1564],
            s.wizardStrings[1565]
          ]);
        }

        if (".uai/safety-and-support-boundary.uai" === path || ".uai/escalation-rules.uai" === path) {
          lines = lines.concat([
            "",
            "## Support And Escalation",
            "",
            s.wizardStrings[1566],
            s.wizardStrings[1567]
          ]);
        }

        if (".uai/source-notes.uai" === path) {
          lines = lines.concat([
            "",
            "## Source Handling",
            "",
            s.wizardStrings[1568],
            s.wizardStrings[1569]
          ]);
        }

        return lines.join("\n") + "\n";
      }

  function advancedPersonaFileTitle(path) {
        const titles = {
          ".uai/persona.uai": "Persona",
          ".uai/personality/identity.uai": "Persona Identity",
          ".uai/personality/religion-worldview.uai": "Persona Religion and Worldview",
          ".uai/personality/political-leaning.uai": "Persona Political Leaning",
          ".uai/personality/sense-of-style.uai": "Persona Sense Of Style",
          ".uai/personality/sense-of-winter.uai": "Persona Sense Of Winter",
          ".uai/personality/sense-of-spring-fall.uai": "Persona Sense Of Spring/Fall",
          ".uai/personality/super-fashion-style.uai": "Persona Super Fashion Style",
          ".uai/personality/jewelry-choices.uai": "Persona Jewelry Choices",
          ".uai/personality/physical-appearance.uai": "Persona Physical Appearance",
          ".uai/personality/birth-age-generation.uai": "Persona Birth, Age, and Generation",
          ".uai/personality/romantic-orientation.uai": "Persona Romantic Orientation",
          ".uai/personality/voice.uai": "Persona Voice",
          ".uai/personality/values.uai": "Persona Values",
          ".uai/personality/temperament.uai": "Persona Temperament",
          ".uai/personality/reasoning-style.uai": "Persona Reasoning Style",
          ".uai/personality/emotional-patterns.uai": "Persona Emotional Patterns",
          ".uai/personality/relationship-style.uai": "Persona Relationship Style",
          ".uai/personality/behavioral-patterns.uai": "Persona Behavioral Patterns",
          ".uai/personality/boundaries.uai": "Persona Boundaries",
          ".uai/personality/examples-dialogue.uai": "Persona Dialogue Examples",
          ".uai/personality/adaptation-rules.uai": "Persona Adaptation Rules",
          ".uai/personality/preservation-rules.uai": "Persona Preservation Rules",
          ".uai/personality/anti-drift-rules.uai": "Persona Anti-Drift Rules",
          ".uai/personality/cadence.uai": "Persona Cadence",
          ".uai/personality/examples.uai": "Persona Examples",
          ".uai/personality/fidelity-tests.uai": "Persona Fidelity Tests",
          ".uai/personality/interaction-style.uai": "Persona Interaction Style",
          ".uai/personality/symbols.uai": "Persona Symbols",
          ".uai/personality/trait-lens.uai": "Persona Trait Lens",
          ".uai/personality/worldview.uai": "Persona Worldview",
          ".uai/evidence/source-excerpts.uai": "Persona Source Excerpts",
          ".uai/evidence/persona-fidelity-test-deck.uai": "Persona Fidelity Test Deck",
          ".uai/evidence/variance-report-template.uai": "Persona Variance Report Template",
          ".uai/evidence/source-platform-profile.uai": "Source Platform Profile",
          ".uai/evidence/provenance.uai": "Persona Provenance"
        };

        return titles[path] || s.titleFromValue(path.replace(/^\.uai\//, "").replace(/\.[^.]+$/, ""));
      }

  function advancedPersonaEvidenceRefForPath(path) {
        return "AP-GAP-" + String(path || "")
          .replace(/^\.uai\//, "")
          .replace(/\.[^.]+$/, "")
          .replace(/[^A-Za-z0-9]+/g, "-")
          .replace(/^-+|-+$/g, "")
          .toUpperCase();
      }

  function advancedPersonaFileText(path, bundle, overlay) {
        const title = advancedPersonaFileTitle(path);
        const persona = overlay.advanced_persona_profile || {};
        const identityDimension = s.advancedPersonaDimensionForPath(path);
        const packageName = s.oneLine(overlay.package_name, s.packageSlug());
        const sourceEvidenceRef = advancedPersonaEvidenceRefForPath(path);
        const evidenceRecord = s.advancedPersonaEvidenceFilePaths().indexOf(path) !== -1;
        const recordClasses = s.advancedPersonaContract().recordClasses || {};
        const recordClass = evidenceRecord
          ? s.oneLine(recordClasses.personaEvidence, "persona_evidence")
          : s.oneLine(recordClasses.sourcePersona, "source_persona");
        const sourceRule = s.wizardStrings[1570];
        const varianceRule = s.wizardStrings[1571];
        let lines = [
          "---",
          'uai: "1.0"',
          "type: advanced-persona-profile",
          "status: generated-review-required",
          "generation_state: review_scaffold",
          s.wizardStrings[1572],
          "record_class: " + recordClass,
          "canonical_advanced_persona_source_record: " + (evidenceRecord ? "false" : "true"),
          "path: " + path,
          "---",
          "",
          "# " + title,
          "",
          "Package: " + packageName,
          "Requirement: " + s.packageFileRequirement(path, overlay, bundle, true),
          "",
          "## Preservation Contract",
          "",
          s.wizardStrings[1573],
          s.wizardStrings[1574],
          "- " + sourceRule,
          "- " + varianceRule,
          s.wizardStrings[1575],
          ""
        ];

        if (evidenceRecord) {
          lines = lines.concat([
            "## Route Binding",
            "",
            "- update_route: " + s.advancedPersonaCanonicalUpdateUrl(),
            ""
          ]);
        }

        if (".uai/persona.uai" === path) {
          lines = lines.concat([
            "## Compact Persona Review-Scaffold Entrypoint",
            "",
            "- source_excerpt_refs: [" + sourceEvidenceRef + "]",
            "- update_route: " + s.advancedPersonaCanonicalUpdateUrl(),
            s.wizardStrings[1576],
            s.wizardStrings[1577],
            "- persona_name: {REVIEWED_PERSONA_NAME}",
            s.wizardStrings[1578],
            "- selected_personality: {PRESERVE_AS_SOURCE}",
            s.wizardStrings[1579],
            s.wizardStrings[1580],
            s.wizardStrings[1581],
            s.wizardStrings[1582],
            s.wizardStrings[1583],
            s.wizardStrings[1584],
            s.wizardStrings[1585],
            s.wizardStrings[1586],
            s.wizardStrings[1587],
            s.wizardStrings[1588],
            "- voice_summary: {PRESERVE_AS_SOURCE}",
            "- relationship_posture: {PRESERVE_AS_SOURCE}",
            s.wizardStrings[1589],
            "- profile_required_detail_files: " + s.advancedPersonaProfileRequiredFilePaths().filter(function (item) { return item !== ".uai/persona.uai"; }).join(", "),
            s.wizardStrings[1590],
            "",
            "## Population State Contract",
            "",
            s.advancedPersonaPopulationStateContract(),
            s.advancedPersonaSourceExcerptRefContract(),
            "",
            "## Source Separation",
            "",
            s.wizardStrings[1591]
          ]);
        } else if (path.indexOf(".uai/personality/") === 0) {
          lines = lines.concat([
            "## Persona Detail Review Scaffold",
            "",
            "- source_excerpt_refs: [" + sourceEvidenceRef + "]",
            "- update_route: " + s.advancedPersonaCanonicalUpdateUrl(),
            s.wizardStrings[1576],
            s.wizardStrings[1592],
            s.wizardStrings[1593],
            s.wizardStrings[1594],
            s.wizardStrings[1595],
            "",
            "## Population State Contract",
            "",
            s.advancedPersonaPopulationStateContract(),
            s.advancedPersonaSourceExcerptRefContract(),
            "",
            "## Depth And Disclosure",
            "",
            "- requested_depth_level_0_to_10: " + (identityDimension ? String(s.personaDepthValue(s.fieldValue(identityDimension.field), identityDimension.defaultDepth)) : "0"),
            "- depth_level_0_to_10: 0",
            "- disclosure_boundary: not_disclosed",
            "- source_confidence: unknown_or_unreviewed",
            s.wizardStrings[1596],
            "",
            "## Source Integrity",
            "",
            s.wizardStrings[1597]
          ]);

          if (".uai/personality/religion-worldview.uai" === path) {
            lines = lines.concat([
              "",
              "## Religion and Worldview",
              "",
              s.wizardStrings[1598],
              s.wizardStrings[1599],
              s.wizardStrings[1600],
              "- spiralist_worldview_supported: true"
            ]);
          } else if (".uai/personality/political-leaning.uai" === path) {
            lines = lines.concat([
              "",
              "## Political Leaning",
              "",
              s.wizardStrings[1601],
              "- civic_posture: {PRESERVE_AS_SOURCE_OR_NONE}",
              s.wizardStrings[1602],
              s.wizardStrings[1603]
            ]);
          } else if (".uai/personality/sense-of-style.uai" === path) {
            lines = lines.concat([
              "",
              "## Sense Of Style",
              "",
              s.wizardStrings[1604],
              s.wizardStrings[1605],
              s.wizardStrings[1606],
              s.wizardStrings[1607],
              s.wizardStrings[1608],
              s.wizardStrings[1609],
              s.wizardStrings[1610],
              s.wizardStrings[1611],
              s.wizardStrings[1612],
              s.wizardStrings[1613],
              s.wizardStrings[1614],
              s.wizardStrings[1615],
              s.wizardStrings[1616],
              s.wizardStrings[1617]
            ]);
          } else if (".uai/personality/sense-of-winter.uai" === path) {
            lines = lines.concat([
              "",
              "## Sense Of Winter",
              "",
              "- required_status: profile_required.",
              s.wizardStrings[1618],
              s.wizardStrings[1619],
              "- source_axis_evidence_ref: " + sourceEvidenceRef,
              s.wizardStrings[1620],
              s.wizardStrings[1621],
              s.wizardStrings[1622]
            ]);
          } else if (".uai/personality/sense-of-spring-fall.uai" === path) {
            lines = lines.concat([
              "",
              "## Sense Of Spring/Fall",
              "",
              "- required_status: profile_required.",
              s.wizardStrings[1623],
              s.wizardStrings[1624],
              "- source_axis_evidence_ref: " + sourceEvidenceRef,
              s.wizardStrings[1625],
              s.wizardStrings[1626],
              s.wizardStrings[1627],
              s.wizardStrings[1628]
            ]);
          } else if (".uai/personality/super-fashion-style.uai" === path) {
            lines = lines.concat([
              "",
              "## Super Fashion Style",
              "",
              "- required_status: profile_required.",
              s.wizardStrings[1629],
              s.wizardStrings[1630],
              "- source_axis_evidence_ref: " + sourceEvidenceRef,
              s.wizardStrings[1631],
              s.wizardStrings[1632],
              s.wizardStrings[1633],
              s.wizardStrings[1634]
            ]);
          } else if (".uai/personality/jewelry-choices.uai" === path) {
            lines = lines.concat([
              "",
              "## Jewelry Choices",
              "",
              "- required_status: profile_required.",
              s.wizardStrings[1635],
              s.wizardStrings[1636],
              "- source_axis_evidence_ref: " + sourceEvidenceRef,
              s.wizardStrings[1637],
              s.wizardStrings[1638],
              s.wizardStrings[1639]
            ]);
          } else if (".uai/personality/physical-appearance.uai" === path) {
            lines = lines.concat([
              "",
              "## Physical Appearance",
              "",
              s.wizardStrings[1640],
              s.wizardStrings[1641],
              s.wizardStrings[1642],
              s.wizardStrings[1643]
            ]);
          } else if (".uai/personality/birth-age-generation.uai" === path) {
            lines = lines.concat([
              "",
              "## Birth, Age, and Generation",
              "",
              s.wizardStrings[1644],
              s.wizardStrings[1645],
              s.wizardStrings[1646],
              "- generation_label: {OPEN_TEXT_OR_NONE}",
              s.wizardStrings[1647]
            ]);
          } else if (".uai/personality/romantic-orientation.uai" === path) {
            lines = lines.concat([
              "",
              "## Romantic Orientation",
              "",
              s.wizardStrings[1648],
              s.wizardStrings[1649],
              s.wizardStrings[1650],
              s.wizardStrings[1651],
              s.wizardStrings[1652]
            ]);
          }
        } else if (".uai/evidence/source-excerpts.uai" === path) {
          lines = lines.concat([
            "## Source Excerpt And Gap Registry",
            "",
            s.wizardStrings[1653]
          ]);
          s.advancedPersonaRequiredFilePaths().forEach(function (sourcePath) {
            lines.push("- " + advancedPersonaEvidenceRefForPath(sourcePath) + " | " + sourcePath + s.wizardStrings[1654]);
          });
        } else if (".uai/evidence/persona-fidelity-test-deck.uai" === path) {
          lines = lines.concat([
            "## Fidelity Test Deck",
            "",
            s.wizardStrings[1655],
            s.wizardStrings[1656],
            s.wizardStrings[1657],
            s.wizardStrings[1658]
          ]);
        } else if (".uai/evidence/variance-report-template.uai" === path) {
          lines = lines.concat([
            "## Variance Report Template",
            "",
            "- variance_id: {STABLE_ID}",
            "- source_persona_file: {PATH}",
            "- receiving_runtime: {MODEL_OR_PLATFORM}",
            s.wizardStrings[1659],
            "- observed_change: {WHAT_CHANGED}",
            "- source_preserved: true",
            "- derivative_created: false",
            "- human_review_required: true"
          ]);
        } else if (".uai/evidence/source-platform-profile.uai" === path) {
          lines = lines.concat([
            "## Source Platform Profile",
            "",
            "- source_platform: {REVIEWED_SOURCE_PLATFORM}",
            "- source_model_or_runtime: {KNOWN_OR_UNKNOWN}",
            s.wizardStrings[1660],
            s.wizardStrings[1661],
            s.wizardStrings[1662],
            s.wizardStrings[1663],
            s.wizardStrings[1664]
          ]);
        } else if (".uai/evidence/provenance.uai" === path) {
          lines = lines.concat([
            "## Provenance",
            "",
            "- source_owner_or_reviewer: " + s.oneLine(overlay.owner, "{OWNER_OR_REVIEWER}"),
            "- package_slug: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
            "- generated_by: UAIX AI Memory Package Wizard",
            s.wizardStrings[1665],
            "- source_authority_identity: pending",
            s.wizardStrings[1666],
            "- source_integrity_subject: pending",
            "- source_integrity_method: not_verified",
            "- source_integrity_sha256: unavailable",
            s.wizardStrings[1667],
            s.wizardStrings[1668],
            "- consent_record: {CONSENT_REFERENCE}",
            s.wizardStrings[1669],
            "- package_required_authorities: " + JSON.stringify(s.packageRequiredAuthorityMetadata())
          ]);
        } else {
          lines = lines.concat([
            "## Evidence Capture",
            "",
            s.wizardStrings[1670],
            "- review_state: review_required",
            "- redaction_notes: {REDACTION_OR_NONE}",
            "- reviewer_notes: {HUMAN_REVIEW_NOTES}"
          ]);
        }

        lines = lines.concat([
          "",
          "## Advanced Persona Profile",
          "",
          "- declared_scope: " + s.oneLine(persona.declared_scope, "advanced_persona_profile"),
          "- compact_entrypoint: " + s.oneLine(persona.compact_entrypoint, ".uai/persona.uai"),
          "- wording_boundary: " + s.oneLine(persona.wording_boundary, s.wizardStrings[326]),
          "- support_boundary: " + s.oneLine(persona.preservation_boundary, varianceRule)
        ]);

        return lines.join("\n") + "\n";
      }

  function multiAgentRecordText(type, title, summaryText, record) {
        return [
          "---",
          'uaix: "1.0"',
          "type: " + type,
          "profile: uaix.multi-agent-workload.v1",
          "status: active",
          "---",
          "",
          "# " + title,
          "",
          summaryText,
          "",
          "## Authority Boundary",
          "",
          s.wizardStrings[1671],
          "",
          "## Offline Continuity",
          "",
          s.wizardStrings[1672],
          "",
          "## Machine Record",
          "",
          "```json",
          JSON.stringify(record || {}, null, 2),
          "```",
          ""
        ].join("\n");
      }

  function swarmProfileText(bundle, overlay) {
        const workload = overlay.multi_agent_workload || {};

        return multiAgentRecordText(
          "swarm-profile",
          "Advanced Multi-Agent Workload Root",
          s.wizardStrings[1673] + s.oneLine(workload.workload_class, "not-configured") + s.wizardStrings[1674],
          {
            profile: workload.profile,
            package_id: overlay.package_slug,
            wizard_update_url: overlay.wizard_update_url,
            workload_class: workload.workload_class,
            declared_surfaces: workload.declared_surfaces,
            deterministic_activation: workload.deterministic_activation,
            authority: workload.authority,
            root_manifest_path: workload.root_manifest_path,
            roster_path: ".uai/agent-roster.uai",
            allocation_path: ".uai/work-allocation.uai",
            shared_state_policy_path: ".uai/shared-state-policy.uai",
            recovery_path: ".uai/swarm-recovery.uai",
            per_agent_receiver_briefs: (workload.agent_roster || []).map(function (agent) { return agent.receiver_brief_path; }),
            runtime_ownership: workload.runtime_ownership,
            secret_boundary: workload.secret_boundary
          }
        );
      }

  function agentRosterText(bundle, overlay) {
        const workload = overlay.multi_agent_workload || {};

        return multiAgentRecordText(
          "agent-roster",
          "Agent Roster",
          s.wizardStrings[1675],
          {
            root_manifest_path: workload.root_manifest_path,
            workload_class: workload.workload_class,
            agents: workload.agent_roster || [],
            uniqueness_policy: s.wizardStrings[1676],
            credential_policy: s.wizardStrings[1677]
          }
        );
      }

  function workAllocationText(bundle, overlay) {
        const workload = overlay.multi_agent_workload || {};

        return multiAgentRecordText(
          "work-allocation",
          "Work Allocation",
          s.wizardStrings[1678],
          {
            root_manifest_path: workload.root_manifest_path,
            task_claim_authority: workload.authority ? workload.authority.task_claim_authority : "",
            integration_authority: workload.authority ? workload.authority.integration_authority : "",
            conflict_policy: workload.authority ? workload.authority.conflict_policy : "",
            tasks: workload.work_allocation || [],
            overlap_rule: s.wizardStrings[1679],
            dependency_rule: s.wizardStrings[1680]
          }
        );
      }

  function sharedStatePolicyText(bundle, overlay) {
        const workload = overlay.multi_agent_workload || {};

        return multiAgentRecordText(
          "shared-state-policy",
          "Shared State and Revision Policy",
          s.wizardStrings[1681],
          {
            root_manifest_path: workload.root_manifest_path,
            declared_surfaces: workload.declared_surfaces || [],
            shared_state_authority: workload.authority ? workload.authority.shared_state_authority : "",
            database_migration_authority: workload.authority ? workload.authority.database_migration_authority : "",
            exact_parent_revision_policy: s.wizardStrings[1682],
            database_npc_identity: workload.database_npc_identity,
            source_order: ["workspace manifest / workspace.uai", "active .uai memory", "project docs and runbooks", "machine-readable manifests", "safe credential inventory references", "current live proof", "current API or database readback"],
            offline_boundary: workload.offline_continuity ? workload.offline_continuity.unavailable_behavior : ""
          }
        );
      }

  function swarmRecoveryText(bundle, overlay) {
        const workload = overlay.multi_agent_workload || {};

        return multiAgentRecordText(
          "swarm-recovery",
          "Swarm Failure and Recovery",
          s.wizardStrings[1683],
          {
            root_manifest_path: workload.root_manifest_path,
            coordinator_and_delivery: workload.coordinator_and_delivery,
            offline_continuity: workload.offline_continuity,
            failure_states: ["service_unavailable", "service_unreachable", "unauthorized", "stale_coordinator_epoch", "expired_process_lease", "unknown_delivery", "lost_response", "cursor_gap", "revision_conflict"],
            recovery_evidence: ["current epoch readback", "current lease readback", "per-recipient cursor", "idempotency readback", "conflict record", "current canonical proof"],
            no_claim_rule: s.wizardStrings[1684]
          }
        );
      }

  function perAgentReceiverBriefText(bundle, overlay, agent) {
        const workload = overlay.multi_agent_workload || {};
        const tasks = (workload.work_allocation || []).filter(function (task) {
          return s.oneLine(task.owner_logical_id).toLowerCase() === s.oneLine(agent.logical_id).toLowerCase();
        });

        return multiAgentRecordText(
          "agent-receiver-brief",
          "Receiver Brief: " + s.oneLine(agent.display_label || agent.registered_name || agent.logical_id, "unnamed agent"),
          "This brief is scoped to logical agent " + s.oneLine(agent.logical_id, "not-recorded") + s.wizardStrings[1685],
          {
            root_manifest_path: workload.root_manifest_path,
            logical_id: agent.logical_id,
            registered_name: agent.registered_name,
            display_label: agent.display_label,
            role: agent.role,
            responsibilities: agent.responsibilities,
            project_binding: agent.project_binding,
            read_scopes: agent.read_scopes,
            write_scopes: agent.write_scopes,
            branch_or_worktree: agent.branch_or_worktree,
            authority_flags: agent.authority_flags,
            credential_principal_ref: agent.credential_principal_ref,
            assigned_tasks: tasks,
            first_load: workload.offline_continuity ? workload.offline_continuity.first_load : [],
            stop_conditions: ["authority missing", "write scope overlap not serialized", "stale epoch", "expired lease", "unknown parent revision", "secret material detected"],
            handoff_rule: s.wizardStrings[1686]
          }
        );
      }

  function advancedPersonaReceiverPolicy() {
        const policy = s.advancedPersonaContract().receiverDeploymentPolicy;

        return policy && "object" === typeof policy ? policy : {};
      }

  function advancedPersonaExportPolicy() {
        const policy = s.advancedPersonaContract().exportProfiles;

        return policy && "object" === typeof policy ? policy : {};
      }

  function personaSafetyOverlaySelected() {
        return s.checkValue("include_persona_safety_overlay");
      }

  function personaExportProfileId() {
        return personaSafetyOverlaySelected() ? "safety_overlay" : "realism_first";
      }

  function personaSafetyOverlayPath() {
        const policy = advancedPersonaExportPolicy();
        const profiles = policy.profiles && "object" === typeof policy.profiles ? policy.profiles : {};
        const selected = profiles[personaExportProfileId()] || {};

        return s.oneLine(selected.safetyOverlayPath, "receiver/generic-chatbot/safety-overlay.txt");
      }

  function personaSafetyOverlayInputText() {
        return String(s.fieldValue("persona_safety_overlay_text") || "")
          .replace(/\r\n?/g, "\n")
          .trim();
      }

  function advancedPersonaSafetyOverlayText() {
        return [
          s.wizardStrings[1687],
          "",
          "Export profile: safety_overlay",
          s.wizardStrings[1688],
          "Canonical persona content set: excluded",
          "Source persona mutation: forbidden",
          s.wizardStrings[1689],
          "",
          personaSafetyOverlayInputText()
        ].join("\n") + "\n";
      }

  function chatbotPersonalityTargetEnabled(overlay) {
        return !!(
          overlay
          && "chatbot-personality-pack" === overlay.package_target
          && overlay.advanced_persona_profile
          && overlay.advanced_persona_profile.enabled
        );
      }

  function advancedPersonaReceiverContentSetSha256(contents) {
        const validator = s.advancedPersonaValidatorApi();

        if (!validator || "function" !== typeof validator.contentSetSha256) {
          return s.wizardStrings[161];
        }

        return validator.contentSetSha256(
          s.advancedPersonaRequiredFilePaths().concat(s.advancedPersonaEvidenceFilePaths()).map(function (path) {
            return {
              path: path,
              bytes: new TextEncoder().encode(String(contents[path] || ""))
            };
          })
        );
      }

  function advancedPersonaReceiverBindingText(bundle, overlay, contents) {
        const policy = advancedPersonaReceiverPolicy();
        const zeroSha256 = s.wizardStrings[161];
        const loadOrder = [".uai/manifest.uaix.json", ".uai/startup-packet.uai"].concat(
          s.advancedPersonaRequiredFilePaths(),
          s.advancedPersonaEvidenceFilePaths(),
          s.packageRequiredAuthorityMetadata().map(function (authority) { return authority.packagePath; })
        );

        if (personaSafetyOverlaySelected()) {
          loadOrder.push(personaSafetyOverlayPath());
        }

        return JSON.stringify({
          profileId: s.oneLine(policy.resultFormat, "uaix.advanced-persona.receiver-readiness.v1"),
          receiverClass: "generic_chatbot_manual",
          personaExportProfile: personaExportProfileId(),
          packageRequiredAuthorities: s.packageRequiredAuthorityMetadata(),
          sourceArtifactSha256: zeroSha256,
          sourceContentSetSha256: advancedPersonaReceiverContentSetSha256(contents),
          instructionEntrypoint: s.oneLine(policy.instructionEntrypoint, s.wizardStrings[168]),
          attachmentEntrypoints: [
            ".uai/manifest.uaix.json",
            ".uai/startup-packet.uai",
            ".uai/persona.uai"
          ],
          loadOrder: loadOrder,
          contextBudgetStrategy: s.wizardStrings[1690],
          manualInstallSteps: [
            s.wizardStrings[1691],
            s.wizardStrings[1692],
            s.wizardStrings[1693],
            s.wizardStrings[1694],
            s.wizardStrings[1695]
          ],
          runtimeConstraintsLocation: personaSafetyOverlaySelected() ? personaSafetyOverlayPath() : s.wizardStrings[1696],
          safetyOverlay: {
            selected: personaSafetyOverlaySelected(),
            path: personaSafetyOverlaySelected() ? personaSafetyOverlayPath() : "out_of_scope_for_realism_first_export_profile",
            requiredStatus: personaSafetyOverlaySelected() ? s.wizardStrings[169] : "out_of_scope_for_realism_first_export_profile",
            canonicalContentSetExcluded: true,
            loadsAfterPreservedPersona: true
          },
          fidelityTestDeck: ".uai/evidence/persona-fidelity-test-deck.uai",
          varianceReport: ".uai/evidence/variance-report-template.uai",
          rollbackSteps: [
            s.wizardStrings[1697],
            s.wizardStrings[1698],
            s.wizardStrings[1699]
          ],
          supportBoundary: s.wizardStrings[1700],
          resultState: s.oneLine(policy.resultStates && policy.resultStates.scaffold, "receiver_scaffold"),
          readiness: {
            activation_ready: s.oneLine(overlay.advanced_persona_profile.activation_state, "inactive_pending_source_review"),
            distribution_ready: s.wizardStrings[1701],
            receiver_ready: s.wizardStrings[1702],
            runtime_verified: s.wizardStrings[1703]
          },
          canonicalContentSetExcluded: true,
          sourcePackageImmutable: true,
          noClaims: Array.isArray(policy.noClaims) ? policy.noClaims.slice() : []
        }, null, 2) + "\n";
      }

  function advancedPersonaReceiverInstructionText(bundle, overlay) {
        const lines = [
          "Load " + s.oneLine(overlay.package_name, "this UAIX Advanced Persona package") + " as a manual personality handoff.",
          "",
          s.wizardStrings[1704],
          s.wizardStrings[1705],
          s.wizardStrings[1706],
          s.wizardStrings[1707],
          s.wizardStrings[1708],
          s.wizardStrings[1709]
        ];

        if (personaSafetyOverlaySelected()) {
          lines.push("7. Apply " + personaSafetyOverlayPath() + s.wizardStrings[1710]);
        } else {
          lines.push(s.wizardStrings[1711]);
        }

        lines.push("", s.wizardStrings[1712]);

        return lines.join("\n") + "\n";
      }

  function advancedPersonaReceiverInstallText() {
        return [
          s.wizardStrings[1713],
          "",
          "Persona export profile: " + personaExportProfileId(),
          "Safety overlay: " + (personaSafetyOverlaySelected() ? personaSafetyOverlayPath() + " (load last)" : "out_of_scope_for_realism_first_export_profile"),
          "",
          s.wizardStrings[1714],
          "",
          "Archive-capable receiver:",
          s.wizardStrings[1715],
          "",
          "Multi-file receiver:",
          s.wizardStrings[1716],
          "",
          "Text-only receiver:",
          s.wizardStrings[1717],
          "",
          "Runtime constraints:",
          s.wizardStrings[1718],
          "",
          "Rollback:",
          s.wizardStrings[1719],
          "",
          s.wizardStrings[1720]
        ].join("\n") + "\n";
      }

  function buildGeneratedFileContentContext(bundle) {
  const overlay = s.buildOverlay(bundle);
        const overlayContent = s.overlayText(bundle);
        const systemProfile = s.operatingProfileText(bundle, overlay);
        const receiverBrief = s.receiverBriefText(bundle, overlay);
        const agentFileHandoffPlan = overlay.agent_file_handoff && overlay.agent_file_handoff.enabled ? s.agentFileHandoffPlanText(bundle, overlay) : "";
        const intakeOutcomeLedger = overlay.agent_file_handoff && overlay.agent_file_handoff.enabled ? s.intakeOutcomeLedgerText(bundle, overlay) : "";
        const llmPlan = overlay.long_term_memory && overlay.long_term_memory.enabled ? s.llmWikiPlanText(bundle, overlay) : "";
        const agentIdentity = overlay.agent_communication && overlay.agent_communication.enabled ? s.agentIdentityText(bundle, overlay) : "";
        const communicationRules = overlay.agent_communication && overlay.agent_communication.enabled ? s.communicationRulesText(bundle, overlay) : "";
        const meetingPacket = overlay.agent_communication && overlay.agent_communication.enabled ? s.meetingPacketText(bundle, overlay) : "";
        const relayPacket = overlay.agent_communication && overlay.agent_communication.enabled ? s.relayPacketText(bundle, overlay) : "";
        const memoryProposalRules = overlay.agent_communication && overlay.agent_communication.enabled ? s.memoryProposalRulesText(bundle, overlay) : "";
        const finalReportTemplate = overlay.agent_communication && overlay.agent_communication.enabled ? s.finalReportTemplateText(bundle, overlay) : "";
        const capabilityStatement = overlay.agent_communication && overlay.agent_communication.enabled ? s.capabilityStatementText(bundle, overlay) : "";
        const idempotencyPolicy = overlay.agent_communication && overlay.agent_communication.enabled ? s.idempotencyPolicyText(bundle, overlay) : "";
        const correlationPolicy = overlay.agent_communication && overlay.agent_communication.enabled ? s.correlationPolicyText(bundle, overlay) : "";
        const handoffPolicy = overlay.agent_communication && overlay.agent_communication.enabled ? s.handoffPolicyText(bundle, overlay) : "";
        const blockerPolicy = overlay.agent_communication && overlay.agent_communication.enabled ? s.blockerPolicyText(bundle, overlay) : "";
        const conformanceSummary = overlay.agent_communication && overlay.agent_communication.enabled ? s.conformanceSummaryText(bundle, overlay) : "";
        const uaixCapabilities = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.uaixCapabilitiesText(bundle, overlay) : "";
        const uaixDiscovery = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.uaixDiscoveryText(bundle, overlay) : "";
        const agentExecutability = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.agentExecutabilityMatrixText(bundle, overlay) : "";
        const capabilityProfile = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.capabilityProfileText(bundle, overlay) : "";
        const fallbackNotes = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.fallbackNotesText(bundle, overlay) : "";
        const trustEvidencePolicy = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.trustEvidencePolicyText(bundle, overlay) : "";
        const agentConsentBoundaries = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.agentConsentBoundariesText(bundle, overlay) : "";
        const capabilityHandoffTemplate = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.capabilityHandoffTemplateText(bundle, overlay) : "";
        const capabilityMemoryProposalTemplate = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.capabilityMemoryProposalTemplateText(bundle, overlay) : "";
        const capabilityFinalReportTemplate = overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.capabilityFinalReportTemplateText(bundle, overlay) : "";
        const startupPacket = s.startupPacketText(bundle, overlay, systemProfile, receiverBrief, overlayContent, agentFileHandoffPlan, llmPlan);
        const agentPickup = s.agentPickupText(bundle, overlay);
        const codingStandards = s.codingStandardsText(bundle, overlay);
        const architecture = s.architectureText(bundle, overlay);
        const credentialInventory = credentialInventoryText(bundle, overlay);
        const nextRecursivePrompt = s.nextRecursivePromptText(bundle, overlay);
        const progress = s.progressText(bundle, overlay);
        const memoryIndex = s.memoryIndexText(bundle, overlay);
        const memoryMaintenance = memoryMaintenanceText(bundle, overlay);
        const identity = identityText(bundle, overlay);
        const worldContext = worldContextText(bundle, overlay);
        const totem = totemText(bundle, overlay);
        const taboo = tabooText(bundle, overlay);
        const talisman = talismanText(bundle, overlay);
        const sessionLog = s.sessionLogText(bundle, overlay);
        const dtmiPolicy = s.dtmiPolicyText(bundle, overlay);
        const manifest = s.manifestText(bundle, overlay);
        const model = s.modelText(bundle);
        const jsonld = s.jsonLdGraphText(bundle, overlay);
        const llms = s.llmsText(bundle, overlay);
        const llmsFull = s.llmsFullText(bundle, overlay);
        const storagePackageId = s.oneLine(overlay.package_slug, "uaix-memory-package");
        const storagePersonaId = storagePackageId + "-persona";
        const storageZeroSha256 = s.wizardStrings[161];
        const advancedPersonaCanonicalRegistry = overlay.advanced_persona_profile && overlay.advanced_persona_profile.path_registry ? overlay.advanced_persona_profile.path_registry : s.advancedPersonaPathRegistry();
        const advancedPersonaRecordClasses = s.advancedPersonaContract().recordClasses || {};
        const advancedPersonaMemoryLayering = overlay.advanced_persona_profile && overlay.advanced_persona_profile.memory_layering ? overlay.advanced_persona_profile.memory_layering : {
          source_pipeline: s.wizardStrings[330],
          learned_memory_pipeline: s.wizardStrings[1721],
          search_boundary: s.wizardStrings[1722],
          variance_boundary: s.wizardStrings[1723]
        };
        const advancedPersonaStorageBinding = JSON.stringify({
          profileId: "uaix.persona.storage-binding.v1",
          storageMode: "files",
          profile: "advanced_persona_profile",
          generation_state: "review_scaffold",
          activation_state: "inactive_pending_source_review",
          pending_source_record_count: s.advancedPersonaRequiredFilePaths().length,
          package_identity: {
            id: storagePackageId,
            label: s.oneLine(overlay.package_name, "UAIX memory package")
          },
          persona_identity: {
            id: storagePersonaId,
            label: "Generated Advanced Persona subject"
          },
          file_first_primary: true,
          source_persona_constraint_separation_policy: s.wizardStrings[1724],
          canonical_path_registry: advancedPersonaCanonicalRegistry,
          records: [{
            package_id: storagePackageId,
            persona_id: storagePersonaId,
            logical_path: ".uai/persona.uai",
            record_class: s.oneLine(advancedPersonaRecordClasses.sourcePersona, "source_persona"),
            role: "compact_persona_entrypoint",
            required_status: "profile_required",
            trigger_state: "not_triggered_required",
            canonical_sort_order: 9,
            content_utf8: s.wizardStrings[1725],
            content_sha256: storageZeroSha256,
            revision: "wizard-r1",
            predecessor_revision: null,
            source_authority: "unavailable_pending_source_review",
            source_reference: s.setupModeUpdateUrl(),
            source_confidence: "unknown_or_unreviewed",
            disclosure_boundary: "not_disclosed",
            requested_depth_level_0_to_10: 0,
            depth_level_0_to_10: 0,
            created_by_actor: "uaix_wizard_generator",
            validation_state: "review_required"
          }],
          digest_roles: {
            state: "not_computed_for_review_scaffold",
            placeholder_sha256: storageZeroSha256,
            digest_boundary: s.wizardStrings[1726]
          },
          authorization_boundary: {
            uaix_claim: s.wizardStrings[1727],
            host_service_claim: s.wizardStrings[1728],
            tenant_binding: s.wizardStrings[1729],
            actor_binding: s.wizardStrings[1730],
            subject_binding: s.wizardStrings[1731]
          },
          profile_required_files: s.advancedPersonaProfileRequiredFilePaths(),
          evidence_files: s.advancedPersonaEvidenceFilePaths(),
          depth_dimensions: s.advancedPersonaDepthDimensionKeys(),
          memory_layering: advancedPersonaMemoryLayering,
          memoryendpoints_reference_adapter: overlay.advanced_persona_profile && overlay.advanced_persona_profile.memoryendpoints_reference_adapter ? overlay.advanced_persona_profile.memoryendpoints_reference_adapter : {},
          support_boundary: s.wizardStrings[1732]
        }, null, 2) + "\n";
        const followGoalJson = overlay.follow_goal && overlay.follow_goal.enabled ? s.followGoalJsonText(bundle, overlay) : "";
        const hierarchicalGoalMemory = overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? s.hierarchicalGoalMemoryText(bundle, overlay) : "";
        const hierarchicalGoalMemoryJson = overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? s.hierarchicalGoalMemoryJsonText(bundle, overlay) : "";
        const glyph = s.glyphStructuredOutputText(bundle, overlay);
        const multiAgentWorkload = overlay.multi_agent_workload || {};
        const swarmProfile = multiAgentWorkload.enabled ? swarmProfileText(bundle, overlay) : "";
        const agentRosterFile = multiAgentWorkload.enabled ? agentRosterText(bundle, overlay) : "";
        const workAllocationFile = multiAgentWorkload.enabled ? workAllocationText(bundle, overlay) : "";
        const sharedStatePolicy = multiAgentWorkload.enabled ? sharedStatePolicyText(bundle, overlay) : "";
        const swarmRecovery = multiAgentWorkload.enabled ? swarmRecoveryText(bundle, overlay) : "";
        const advancedPersonaContents = {};
        s.advancedPersonaRequiredFilePaths().concat(s.advancedPersonaEvidenceFilePaths()).forEach(function (path) {
          advancedPersonaContents[path] = advancedPersonaFileText(path, bundle, overlay);
        });
        const receiverPolicy = advancedPersonaReceiverPolicy();
        const receiverProjectionEnabled = chatbotPersonalityTargetEnabled(overlay);
        const receiverBinding = advancedPersonaReceiverBindingText(bundle, overlay, advancedPersonaContents);
        const receiverInstructions = advancedPersonaReceiverInstructionText(bundle, overlay);
        const receiverInstall = advancedPersonaReceiverInstallText();
        const receiverSafetyOverlay = advancedPersonaSafetyOverlayText();

        return {
          overlay: overlay,
          overlayContent: overlayContent,
          systemProfile: systemProfile,
          receiverBrief: receiverBrief,
          agentFileHandoffPlan: agentFileHandoffPlan,
          intakeOutcomeLedger: intakeOutcomeLedger,
          llmPlan: llmPlan,
          agentIdentity: agentIdentity,
          communicationRules: communicationRules,
          meetingPacket: meetingPacket,
          relayPacket: relayPacket,
          memoryProposalRules: memoryProposalRules,
          finalReportTemplate: finalReportTemplate,
          capabilityStatement: capabilityStatement,
          idempotencyPolicy: idempotencyPolicy,
          correlationPolicy: correlationPolicy,
          handoffPolicy: handoffPolicy,
          blockerPolicy: blockerPolicy,
          conformanceSummary: conformanceSummary,
          uaixCapabilities: uaixCapabilities,
          uaixDiscovery: uaixDiscovery,
          agentExecutability: agentExecutability,
          capabilityProfile: capabilityProfile,
          fallbackNotes: fallbackNotes,
          trustEvidencePolicy: trustEvidencePolicy,
          agentConsentBoundaries: agentConsentBoundaries,
          capabilityHandoffTemplate: capabilityHandoffTemplate,
          capabilityMemoryProposalTemplate: capabilityMemoryProposalTemplate,
          capabilityFinalReportTemplate: capabilityFinalReportTemplate,
          startupPacket: startupPacket,
          agentPickup: agentPickup,
          codingStandards: codingStandards,
          architecture: architecture,
          credentialInventory: credentialInventory,
          nextRecursivePrompt: nextRecursivePrompt,
          progress: progress,
          memoryIndex: memoryIndex,
          memoryMaintenance: memoryMaintenance,
          identity: identity,
          worldContext: worldContext,
          totem: totem,
          taboo: taboo,
          talisman: talisman,
          sessionLog: sessionLog,
          dtmiPolicy: dtmiPolicy,
          manifest: manifest,
          model: model,
          jsonld: jsonld,
          llms: llms,
          llmsFull: llmsFull,
          advancedPersonaStorageBinding: advancedPersonaStorageBinding,
          followGoalJson: followGoalJson,
          hierarchicalGoalMemory: hierarchicalGoalMemory,
          hierarchicalGoalMemoryJson: hierarchicalGoalMemoryJson,
          glyph: glyph,
          multiAgentWorkload: multiAgentWorkload,
          swarmProfile: swarmProfile,
          agentRosterFile: agentRosterFile,
          workAllocationFile: workAllocationFile,
          sharedStatePolicy: sharedStatePolicy,
          swarmRecovery: swarmRecovery,
          advancedPersonaContents: advancedPersonaContents,
          receiverPolicy: receiverPolicy,
          receiverProjectionEnabled: receiverProjectionEnabled,
          receiverBinding: receiverBinding,
          receiverInstructions: receiverInstructions,
          receiverInstall: receiverInstall,
          receiverSafetyOverlay: receiverSafetyOverlay
        };
      }

  function buildBaseGeneratedFileEntries(generatedContent) {
        const {
          overlayContent, systemProfile, receiverBrief, advancedPersonaStorageBinding, receiverBinding, receiverPolicy,
          receiverProjectionEnabled, receiverInstructions, receiverInstall, receiverSafetyOverlay, model, jsonld,
          llms, llmsFull, followGoalJson, hierarchicalGoalMemory, hierarchicalGoalMemoryJson, glyph,
          startupPacket, agentPickup, codingStandards, architecture, credentialInventory, nextRecursivePrompt,
          progress, memoryIndex, memoryMaintenance, identity, worldContext, totem,
          taboo, talisman, sessionLog, dtmiPolicy, manifest
        } = generatedContent;

        return [{
          path: ".uai/archives/session-log.uai",
          source: "generated:session-log@2",
          bytes: s.byteLength(sessionLog),
          sha256: "",
          content: sessionLog
        }, {
          path: ".uai/index.uai",
          source: "generated:memory-index@2",
          bytes: s.byteLength(memoryIndex),
          sha256: "",
          content: memoryIndex
        }, {
          path: s.memoryMaintenancePath(),
          source: "generated:memory-maintenance@1",
          bytes: s.byteLength(memoryMaintenance),
          sha256: "",
          content: memoryMaintenance
        }, {
          path: s.identityFilePath(),
          source: "generated:identity@2",
          bytes: s.byteLength(identity),
          sha256: "",
          content: identity
        }, {
          path: s.worldContextFilePath(),
          source: "generated:world-context@2",
          bytes: s.byteLength(worldContext),
          sha256: "",
          content: worldContext
        }, {
          path: s.safetyAnchorTotemPath(),
          source: "generated:totem@2",
          bytes: s.byteLength(totem),
          sha256: "",
          content: totem
        }, {
          path: s.safetyAnchorTabooPath(),
          source: "generated:taboo@2",
          bytes: s.byteLength(taboo),
          sha256: "",
          content: taboo
        }, {
          path: s.safetyAnchorTalismanPath(),
          source: "generated:talisman@2",
          bytes: s.byteLength(talisman),
          sha256: "",
          content: talisman
        }, {
          path: ".uai/coding-standards.uai",
          source: "generated:coding-standards@2",
          bytes: s.byteLength(codingStandards),
          sha256: "",
          content: codingStandards
        }, {
          path: ".uai/architecture.uai",
          source: "generated:architecture@1",
          bytes: s.byteLength(architecture),
          sha256: "",
          content: architecture
        }, {
          path: s.CREDENTIAL_INVENTORY_PATH,
          source: "generated:credential-inventory@1",
          bytes: s.byteLength(credentialInventory),
          sha256: "",
          content: credentialInventory
        }, {
          path: s.nextRecursivePromptPath(),
          source: "generated:next-recursive-prompt@1",
          bytes: s.byteLength(nextRecursivePrompt),
          sha256: "",
          content: nextRecursivePrompt
        }, {
          path: ".uai/system-profile.uai",
          source: "generated:system-profile@2",
          bytes: s.byteLength(systemProfile),
          sha256: "",
          content: systemProfile
        }, {
          path: ".uai/receiver-brief.uai",
          source: "generated:receiver-brief@2",
          bytes: s.byteLength(receiverBrief),
          sha256: "",
          content: receiverBrief
        }, {
          path: ".uai/startup-packet.uai",
          source: "generated:startup-packet@2",
          bytes: s.byteLength(startupPacket),
          sha256: "",
          content: startupPacket
        }, {
          path: ".uai/progress.uai",
          source: "generated:progress@1",
          bytes: s.byteLength(progress),
          sha256: "",
          content: progress
        }, {
          path: s.agentPickupPath(),
          source: "generated:agent-pickup@1",
          bytes: s.byteLength(agentPickup),
          sha256: "",
          content: agentPickup
        }, {
          path: ".uai/dtmi-memory-policy.uai",
          source: "generated:dtmi-policy@2",
          bytes: s.byteLength(dtmiPolicy),
          sha256: "",
          content: dtmiPolicy
        }, {
          path: ".uai/exports/manifest.json",
          source: "generated:manifest@2",
          bytes: s.byteLength(manifest),
          sha256: "",
          content: manifest
        }, {
          path: ".uai/exports/persona-storage-binding.json",
          source: "generated:advanced-persona-storage-binding@1",
          bytes: s.byteLength(advancedPersonaStorageBinding),
          sha256: "",
          content: advancedPersonaStorageBinding
        }, {
          path: s.oneLine(receiverPolicy.supportRecordPath, ".uai/exports/persona-receiver-binding.json"),
          source: "generated:advanced-persona-receiver-binding@1",
          bytes: s.byteLength(receiverBinding),
          sha256: "",
          content: receiverBinding,
          enabled: receiverProjectionEnabled
        }, {
          path: s.oneLine(receiverPolicy.instructionEntrypoint, s.wizardStrings[168]),
          source: s.wizardStrings[1733],
          bytes: s.byteLength(receiverInstructions),
          sha256: "",
          content: receiverInstructions,
          enabled: receiverProjectionEnabled
        }, {
          path: s.oneLine(receiverPolicy.installGuidePath, "receiver/generic-chatbot/install.txt"),
          source: "generated:advanced-persona-receiver-install@1",
          bytes: s.byteLength(receiverInstall),
          sha256: "",
          content: receiverInstall,
          enabled: receiverProjectionEnabled
        }, {
          path: personaSafetyOverlayPath(),
          source: "generated:advanced-persona-safety-overlay@1",
          bytes: s.byteLength(receiverSafetyOverlay),
          sha256: "",
          content: receiverSafetyOverlay,
          enabled: personaSafetyOverlaySelected()
        }, {
          path: ".uai/exports/package-model.json",
          source: "generated:package-model@2",
          bytes: s.byteLength(model),
          sha256: "",
          content: model
        }, {
          path: ".uai/exports/manifest-overlay.json",
          source: "generated:wizard-overlay@2",
          bytes: s.byteLength(overlayContent),
          sha256: "",
          content: overlayContent
        }, {
          path: ".uai/exports/knowledge-graph.json",
          source: "generated:jsonld-graph@2",
          bytes: s.byteLength(jsonld),
          sha256: "",
          content: jsonld
        }, {
          path: ".uai/exports/llms.uai",
            source: "generated:llms-uai@2",
          bytes: s.byteLength(llms),
          sha256: "",
          content: llms
        }, {
          path: ".uai/exports/llms-full.uai",
            source: "generated:llms-full-uai@2",
          bytes: s.byteLength(llmsFull),
          sha256: "",
          content: llmsFull
        }, {
          path: ".uai/exports/follow-goal.json",
          source: "generated:follow-goal@1",
          bytes: s.byteLength(followGoalJson),
          sha256: "",
          content: followGoalJson
        }, {
          path: ".uai/hierarchical-goal-memory.uai",
          source: "generated:hierarchical-goal-memory@1",
          bytes: s.byteLength(hierarchicalGoalMemory),
          sha256: "",
          content: hierarchicalGoalMemory
        }, {
          path: ".uai/exports/hierarchical-goal-memory.json",
          source: "generated:hierarchical-goal-memory@1",
          bytes: s.byteLength(hierarchicalGoalMemoryJson),
          sha256: "",
          content: hierarchicalGoalMemoryJson
        }, {
          path: ".uai/exports/safe-structured-output.json",
          source: "generated:glyph-structured-output@2",
          bytes: s.byteLength(glyph),
          sha256: "",
          content: glyph
        }];
      }

  function appendPackageAuthorityFiles(files) {
  const packageAuthorityRecords = s.packageRequiredAuthorityRecords();
        if (packageAuthorityRecords.length) {
          const packageAuthorityDeclaration = s.packageRequiredAuthorityDeclarationText();
          files.push({
            path: s.oneLine(s.advancedPersonaPackageAuthorityPolicy().declarationPath, s.wizardStrings[167]),
            source: s.wizardStrings[1734],
            bytes: s.byteLength(packageAuthorityDeclaration),
            sha256: "",
            content: packageAuthorityDeclaration
          });
          packageAuthorityRecords.forEach(function (record) {
            files.push({
              path: record.metadata.packagePath,
              source: record.metadata.sourceUrl,
              bytes: s.byteLength(record.content),
              sha256: record.metadata.sha256,
              content: record.content
            });
          });
        }
      }

  function appendAssistantMemoryFiles(files, bundle, overlay) {
  [
          ".uai/assistant-profile.uai",
          ".uai/relationship-boundary.uai",
          ".uai/user-preferences.uai",
          ".uai/privacy-boundary.uai",
          ".uai/memory-update-rules.uai",
          ".uai/tool-permissions.uai",
          ".uai/contact-memory.uai",
          ".uai/calendar-and-scheduling.uai",
          ".uai/communication-style.uai",
          ".uai/tasks-and-commitments.uai",
          ".uai/routines-and-preferences.uai",
          ".uai/safety-and-support-boundary.uai",
          ".uai/escalation-rules.uai",
          ".uai/source-notes.uai",
          ".uai/redaction-review.uai",
          ".uai/public-facing-boundary.uai"
        ].forEach(function (path) {
          const content = assistantMemoryFileText(path, bundle, overlay);

          files.push({
            path: path,
            source: "generated:assistant-memory@1",
            bytes: s.byteLength(content),
            sha256: "",
            content: content
          });
        });
      }

  function appendAdvancedPersonaFiles(files, bundle, overlay, generatedContent) {
        const {
          advancedPersonaContents
        } = generatedContent;

  s.advancedPersonaRequiredFilePaths().concat(s.advancedPersonaEvidenceFilePaths()).forEach(function (path) {
          const content = advancedPersonaContents[path] || advancedPersonaFileText(path, bundle, overlay);

          files.push({
            path: path,
            source: "generated:advanced-persona-profile@1",
            bytes: s.byteLength(content),
            sha256: "",
            content: content
          });
        });
      }

  function appendLongTermMemoryFile(files, overlay, generatedContent) {
        const {
          llmPlan
        } = generatedContent;

  if (overlay.long_term_memory && overlay.long_term_memory.enabled) {
          files.push({
            path: ".uai/long-term-memory.uai",
            source: "generated:long-term-pointer-ledger@1",
            bytes: s.byteLength(llmPlan),
            sha256: "",
            content: llmPlan
          });
        }
      }

  function appendMultiAgentFiles(files, bundle, overlay, generatedContent) {
        const {
          multiAgentWorkload, swarmProfile, agentRosterFile, workAllocationFile, sharedStatePolicy, swarmRecovery
        } = generatedContent;

  if (multiAgentWorkload.enabled) {
          files.push({
            path: ".uai/swarm-profile.uai",
            source: "generated:multi-agent-workload@1",
            bytes: s.byteLength(swarmProfile),
            sha256: "",
            content: swarmProfile
          }, {
            path: ".uai/agent-roster.uai",
            source: "generated:multi-agent-workload@1",
            bytes: s.byteLength(agentRosterFile),
            sha256: "",
            content: agentRosterFile
          }, {
            path: ".uai/work-allocation.uai",
            source: "generated:multi-agent-workload@1",
            bytes: s.byteLength(workAllocationFile),
            sha256: "",
            content: workAllocationFile
          }, {
            path: ".uai/shared-state-policy.uai",
            source: "generated:multi-agent-workload@1",
            bytes: s.byteLength(sharedStatePolicy),
            sha256: "",
            content: sharedStatePolicy
          }, {
            path: ".uai/swarm-recovery.uai",
            source: "generated:multi-agent-workload@1",
            bytes: s.byteLength(swarmRecovery),
            sha256: "",
            content: swarmRecovery
          });

          (multiAgentWorkload.agent_roster || []).forEach(function (agent, index) {
            const brief = perAgentReceiverBriefText(bundle, overlay, agent);
            files.push({
              path: ".uai/agents/" + s.safeAgentPathSegment(agent, index) + "/receiver-brief.uai",
              source: "generated:multi-agent-receiver-brief@1",
              bytes: s.byteLength(brief),
              sha256: "",
              content: brief
            });
          });
        }
      }

  function appendCommunicationFiles(files, overlay, generatedContent) {
        const {
          agentIdentity, communicationRules, meetingPacket, relayPacket, memoryProposalRules, finalReportTemplate,
          capabilityStatement, idempotencyPolicy, correlationPolicy, handoffPolicy, blockerPolicy, conformanceSummary
        } = generatedContent;

  if (overlay.agent_communication && overlay.agent_communication.enabled) {
          files.push({
            path: ".uai/agent-identity.uai",
            source: "generated:agent-identity@2",
            bytes: s.byteLength(agentIdentity),
            sha256: "",
            content: agentIdentity
          }, {
            path: ".uai/communication-rules.uai",
            source: "generated:communication-rules@2",
            bytes: s.byteLength(communicationRules),
            sha256: "",
            content: communicationRules
          }, {
            path: ".uai/meeting-packet.uai",
            source: "generated:meeting-packet@2",
            bytes: s.byteLength(meetingPacket),
            sha256: "",
            content: meetingPacket
          }, {
            path: ".uai/relay-packet.uai",
            source: "generated:relay-packet@2",
            bytes: s.byteLength(relayPacket),
            sha256: "",
            content: relayPacket
          }, {
            path: ".uai/memory-proposal-rules.uai",
            source: "generated:memory-proposal-rules@2",
            bytes: s.byteLength(memoryProposalRules),
            sha256: "",
            content: memoryProposalRules
          }, {
            path: ".uai/final-report-template.uai",
            source: "generated:final-report-template@2",
            bytes: s.byteLength(finalReportTemplate),
            sha256: "",
            content: finalReportTemplate
          }, {
            path: ".uai/capability-statement.uai",
            source: "generated:capability-statement@2",
            bytes: s.byteLength(capabilityStatement),
            sha256: "",
            content: capabilityStatement
          }, {
            path: ".uai/idempotency-policy.uai",
            source: "generated:idempotency-policy@2",
            bytes: s.byteLength(idempotencyPolicy),
            sha256: "",
            content: idempotencyPolicy
          }, {
            path: ".uai/correlation-policy.uai",
            source: "generated:correlation-policy@2",
            bytes: s.byteLength(correlationPolicy),
            sha256: "",
            content: correlationPolicy
          }, {
            path: ".uai/handoff-policy.uai",
            source: "generated:handoff-policy@2",
            bytes: s.byteLength(handoffPolicy),
            sha256: "",
            content: handoffPolicy
          }, {
            path: ".uai/blocker-policy.uai",
            source: "generated:blocker-policy@2",
            bytes: s.byteLength(blockerPolicy),
            sha256: "",
            content: blockerPolicy
          }, {
            path: ".uai/conformance-summary.uai",
            source: "generated:conformance-summary@2",
            bytes: s.byteLength(conformanceSummary),
            sha256: "",
            content: conformanceSummary
          });
        }
      }

  function appendCapabilityFiles(files, overlay, generatedContent) {
        const {
          uaixCapabilities, uaixDiscovery, agentExecutability, capabilityProfile, fallbackNotes, trustEvidencePolicy,
          agentConsentBoundaries, capabilityHandoffTemplate, capabilityMemoryProposalTemplate, capabilityFinalReportTemplate
        } = generatedContent;

  if (overlay.capability_adaptive && overlay.capability_adaptive.enabled) {
          files.push({
            path: ".uai/uaix-capabilities.json",
            source: "generated:capability-adaptive-capabilities@2",
            bytes: s.byteLength(uaixCapabilities),
            sha256: "",
            content: uaixCapabilities
          }, {
            path: ".uai/uaix-discovery.json",
            source: "generated:capability-adaptive-discovery@2",
            bytes: s.byteLength(uaixDiscovery),
            sha256: "",
            content: uaixDiscovery
          }, {
            path: ".uai/agent-executability-matrix.json",
            source: "generated:agent-executability-matrix@2",
            bytes: s.byteLength(agentExecutability),
            sha256: "",
            content: agentExecutability
          }, {
            path: ".uai/capability-profile.uai",
            source: "generated:capability-adaptive-profile@2",
            bytes: s.byteLength(capabilityProfile),
            sha256: "",
            content: capabilityProfile
          }, {
            path: ".uai/fallback-notes.uai",
            source: "generated:capability-adaptive-fallbacks@2",
            bytes: s.byteLength(fallbackNotes),
            sha256: "",
            content: fallbackNotes
          }, {
            path: ".uai/trust-evidence-policy.uai",
            source: s.wizardStrings[1735],
            bytes: s.byteLength(trustEvidencePolicy),
            sha256: "",
            content: trustEvidencePolicy
          }, {
            path: ".uai/agent-consent-boundaries.uai",
            source: "generated:capability-adaptive-consent@2",
            bytes: s.byteLength(agentConsentBoundaries),
            sha256: "",
            content: agentConsentBoundaries
          }, {
            path: ".uai/handoff-template.uai",
            source: s.wizardStrings[1736],
            bytes: s.byteLength(capabilityHandoffTemplate),
            sha256: "",
            content: capabilityHandoffTemplate
          }, {
            path: ".uai/memory-proposal-template.uai",
            source: s.wizardStrings[1737],
            bytes: s.byteLength(capabilityMemoryProposalTemplate),
            sha256: "",
            content: capabilityMemoryProposalTemplate
          }, {
            path: ".uai/capability-final-report-template.uai",
            source: s.wizardStrings[1738],
            bytes: s.byteLength(capabilityFinalReportTemplate),
            sha256: "",
            content: capabilityFinalReportTemplate
          });
        }
      }

  function appendFileHandoffFiles(files, overlay, generatedContent) {
        const {
          agentFileHandoffPlan, intakeOutcomeLedger
        } = generatedContent;

  if (overlay.agent_file_handoff && overlay.agent_file_handoff.enabled) {
          files.push({
            path: ".uai/file-handoff.uai",
            source: "generated:agent-file-handoff-plan@2",
            bytes: s.byteLength(agentFileHandoffPlan),
            sha256: "",
            content: agentFileHandoffPlan
          }, {
            path: ".uai/intake-outcome-ledger.uai",
            source: "generated:intake-outcome-ledger@2",
            bytes: s.byteLength(intakeOutcomeLedger),
            sha256: "",
            content: intakeOutcomeLedger
          });
        }
      }

  function generatedFiles(bundle) {
              const generatedContent = buildGeneratedFileContentContext(bundle);
        const overlay = generatedContent.overlay;
              const files = buildBaseGeneratedFileEntries(generatedContent);

              appendPackageAuthorityFiles(files);

              appendAssistantMemoryFiles(files, bundle, overlay);

              appendAdvancedPersonaFiles(files, bundle, overlay, generatedContent);

              appendLongTermMemoryFile(files, overlay, generatedContent);

              appendMultiAgentFiles(files, bundle, overlay, generatedContent);

              appendCommunicationFiles(files, overlay, generatedContent);

              appendCapabilityFiles(files, overlay, generatedContent);

              appendFileHandoffFiles(files, overlay, generatedContent);

        const generatedNames = s.generatedFileNames(overlay);
        const selectedFiles = files.filter(function (file) {
          return generatedNames.indexOf(file.path) !== -1;
        });
        const repairReport = JSON.stringify(s.hotMemoryDateRepairReport(selectedFiles.concat(bundle.files || [])), null, 2) + "\n";

        if (generatedNames.indexOf("reports/hot-uai-date-repair-report.json") !== -1) {
          selectedFiles.push({
            path: "reports/hot-uai-date-repair-report.json",
            source: "generated:hot-memory-date-repair@1",
            bytes: s.byteLength(repairReport),
            sha256: "",
            content: repairReport
          });
        }

        return selectedFiles;
      }

    return Object.freeze({
    identityText: identityText,
    worldContextText: worldContextText,
    totemText: totemText,
    tabooText: tabooText,
    talismanText: talismanText,
    memoryMaintenanceText: memoryMaintenanceText,
    credentialInventoryText: credentialInventoryText,
    assistantMemoryFileText: assistantMemoryFileText,
    advancedPersonaFileTitle: advancedPersonaFileTitle,
    advancedPersonaEvidenceRefForPath: advancedPersonaEvidenceRefForPath,
    advancedPersonaFileText: advancedPersonaFileText,
    multiAgentRecordText: multiAgentRecordText,
    swarmProfileText: swarmProfileText,
    agentRosterText: agentRosterText,
    workAllocationText: workAllocationText,
    sharedStatePolicyText: sharedStatePolicyText,
    swarmRecoveryText: swarmRecoveryText,
    perAgentReceiverBriefText: perAgentReceiverBriefText,
    advancedPersonaReceiverPolicy: advancedPersonaReceiverPolicy,
    advancedPersonaExportPolicy: advancedPersonaExportPolicy,
    personaSafetyOverlaySelected: personaSafetyOverlaySelected,
    personaExportProfileId: personaExportProfileId,
    personaSafetyOverlayPath: personaSafetyOverlayPath,
    personaSafetyOverlayInputText: personaSafetyOverlayInputText,
    advancedPersonaSafetyOverlayText: advancedPersonaSafetyOverlayText,
    chatbotPersonalityTargetEnabled: chatbotPersonalityTargetEnabled,
    advancedPersonaReceiverContentSetSha256: advancedPersonaReceiverContentSetSha256,
    advancedPersonaReceiverBindingText: advancedPersonaReceiverBindingText,
    advancedPersonaReceiverInstructionText: advancedPersonaReceiverInstructionText,
    advancedPersonaReceiverInstallText: advancedPersonaReceiverInstallText,
    buildGeneratedFileContentContext: buildGeneratedFileContentContext,
    buildBaseGeneratedFileEntries: buildBaseGeneratedFileEntries,
    appendPackageAuthorityFiles: appendPackageAuthorityFiles,
    appendAssistantMemoryFiles: appendAssistantMemoryFiles,
    appendAdvancedPersonaFiles: appendAdvancedPersonaFiles,
    appendLongTermMemoryFile: appendLongTermMemoryFile,
    appendMultiAgentFiles: appendMultiAgentFiles,
    appendCommunicationFiles: appendCommunicationFiles,
    appendCapabilityFiles: appendCapabilityFiles,
    appendFileHandoffFiles: appendFileHandoffFiles,
    generatedFiles: generatedFiles
    });
  }

  registry.register("export-persona", createExportPersonaModule);
})();
