/* Generated native Wizard core; immutable text lives in the string-pool JSON. */
(function () {
  "use strict";

  const wizardStrings = window.__uaixMemoryWizardStrings;

  if (!Array.isArray(wizardStrings) || wizardStrings.length !== 1883) {
    throw new Error("AI Memory Wizard string pool is missing or invalid.");
  }

  function parsePayload(root) {
    let serialized = root.getAttribute("data-wizard-payload") || "";
    const data = root.querySelector(".uaix-memory-wizard__data");

    if (!serialized && data) {
      serialized = data.textContent || "";
    }

    if (!serialized) {
      return { bundles: [] };
    }

    try {
      return JSON.parse(serialized);
    } catch (error) {
      return { bundles: [] };
    }
  }

  const PACKAGE_TARGET_LABELS = {
    "memory-only-starter": "Memory-only starter",
    "chatbot-personality-pack": "Manual chatbot personality bundle",
    "static-docs-bundle": "Static docs bundle",
    "standalone-php-site": "Standalone PHP site",
    "wordpress-theme": "WordPress theme",
    "wordpress-plugin": "WordPress plugin"
  };

  const ACTIVE_MEMORY_REORGANIZATION_RULE = wizardStrings[26];
  const REPORT_SYNTHESIS_RULE = wizardStrings[27];
  const LOCAL_DOCS_DISTRIBUTION_RULE = wizardStrings[28];
  const ACTIVE_INTAKE_BUCKET_PURITY_RULE = wizardStrings[29];
  const ACTIVE_MEMORY_CURRENT_STATE_RULE = wizardStrings[30];
  const ACTIVE_UAI_SUITE_RULE = wizardStrings[31];
  const ACTIVE_UAI_NO_CATCH_ALL_RULE = wizardStrings[32];
  const FORBIDDEN_ACTIVE_MEMORY_CATCH_ALL_PATHS = [
    ".uai/short-term-memory.uai",
    ".uai/active-memory.uai",
    ".uai/current-state.uai",
    ".uai/project-state.uai",
    ".uai/working-state.uai"
  ];
  const SPLIT_MEMORY_ARCHITECTURE_RULE = wizardStrings[33];
  const SPLIT_MEMORY_RECOVERY_RULE = wizardStrings[34];
  const CREDENTIAL_INVENTORY_PATH = ".uai/credential-inventory.uai";
  const CREDENTIAL_INVENTORY_USE_POLICY = wizardStrings[35];
  const CREDENTIAL_INVENTORY_BOUNDARY = wizardStrings[36];
  const AUTHORITY_REQUEST_STATUS_RULE = "review-pending only and applies no grants.";
  const SOURCE_OF_TRUTH_ORDER = [
    "workspace manifest / workspace.uai",
    "active .uai memory",
    "project docs and runbooks",
    "machine-readable manifests",
    wizardStrings[37],
    "live proof reports",
    "current web/API state"
  ];
  const STORAGE_WARNING_THRESHOLDS = [25, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0];
  const DEPLOYMENT_WIZARD_STEPS = [
    "Read workspace guidance.",
    "Inventory packages.",
    "Inventory credentials.",
    "Validate package freshness.",
    "Verify target roots.",
    "Deploy only when explicitly requested.",
    "Restart/reload app if applicable.",
    "Clear caches.",
    "Run live proof.",
    "Update audit evidence."
  ];
  const SPLIT_MEMORY_HARD_RULES = [
    wizardStrings[38],
    wizardStrings[39],
    wizardStrings[40],
    wizardStrings[41],
    wizardStrings[42],
    wizardStrings[43],
    wizardStrings[44]
  ];
  const SPLIT_MEMORY_AMBIGUOUS_PHRASES = [
    "retire `.uai`",
    "stop consulting `.uai`",
    "make `.uai` emergency-only",
    "replace `.uai` with LLM Wiki",
    "disconnect local memory after migration",
    "cut over away from `.uai`"
  ];
  const HOT_MEMORY_DATE_BLOCKING_ERROR = wizardStrings[45];
  const HOT_MEMORY_DATE_REPAIR_COMMAND = "uai repair-hot-memory --no-dates";
  const HOT_MEMORY_DATE_EXCEPTION_MARKER = "uaix-hot-date-allow:";
  const HOT_MEMORY_DATE_PATTERNS = [{
    id: "timestamp-utc",
    label: "UTC timestamp",
    pattern: /\b(?:19|20)\d{2}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z\b/
  }, {
    id: "iso-date",
    label: "ISO date",
    pattern: /\b(?:(?:19|20)\d{2}-\d{2}-\d{2}|YYYY-MM-DD)\b/
  }, {
    id: "compact-date",
    label: "compact date",
    pattern: /\b(?:(?:19|20)\d{6}|YYYYMMDD)\b/
  }, {
    id: "date-field",
    label: "date-bearing field",
    pattern: /\b(?:last_updated|updated_at|generatedAt|generated_at(?:_utc)?|created_at(?:_utc)?|observed_at_utc|current_utc_timestamp|timestampUtc|timestamp_utc|verification_date|valid_until_utc|stale_after_utc|do_not_assume_current_state_after_utc|review_due(?:_date)?|age_as_of_date|exported_at_utc)\b\s*[:=]/i
  }, {
    id: "dated-heading",
    label: "dated heading",
    pattern: /^\s{0,3}#{1,6}\s+.*(?:\b(?:19|20)\d{2}-\d{2}-\d{2}\b|\bYYYY-MM-DD\b|\b(?:19|20)\d{6}\b|\bYYYYMMDD\b)/
  }, {
    id: "date-stamped-filename",
    label: "date-stamped package or report filename",
    pattern: /\b[\w.-]*(?:package|report|deploy|deployment|release|changelog|archive)[\w.-]*(?:19|20)\d{2}[-_.]?\d{2}[-_.]?\d{2}[\w.-]*\.(?:zip|json|md|txt|log|uai|tar|gz|7z)\b/i
  }, {
    id: "chronological-section",
    label: "chronological section",
    pattern: /^\s{0,3}#{1,6}\s+(?:timeline|chronology|history|change log|changelog|release history|recently changed|recently completed)\b/i
  }];
  const LONG_TERM_POINTER_TYPES = [
    "local_md",
    "uai_archive",
    "remote_wiki",
    "aiwikis_record",
    "llmwiki_node",
    "matm_endpoint",
    "llms_txt_endpoint",
    "json_manifest",
    "knowledge_graph",
    "external_public_record"
  ];
  const LONG_TERM_POINTER_REQUIRED_FIELDS = [
    "stable_id",
    "memory_domain",
    "pointer_type",
    "path",
    "target_location",
    "label",
    "summary",
    "pointer_status",
    "authority",
    "source_authority",
    "review_status",
    "quarantine_status",
    "contextual_trigger",
    "checksum_hash",
    "review_evidence",
    "owner_or_reviewer",
    "current_truth_boundary"
  ];
  const LONG_TERM_POINTER_STATUSES = [
    "current",
    "retired",
    "superseded",
    "quarantined"
  ];
  const LONG_TERM_POINTER_SUMMARY_MAX_WORDS = 35;
  const FILE_HANDOFF_PROCESSED_OUTCOME_VALUES = [
    "incorporated",
    "adapted",
    "rejected-with-reason",
    "blocked-by-anchor",
    "preserved-to-durable-memory",
    "kept-active-with-reason"
  ];
  const FILE_HANDOFF_COMPACT_RULE = wizardStrings[46];
  const PROTECTED_ANCHOR_AUTHORITY_RULE = wizardStrings[47];
  const LONG_TERM_STORAGE_MODE_LABELS = {
    none: "None - no long-memory ledger generated",
    local_docs: "Local docs pointer ledger",
    uai_archives: ".uai archives pointer ledger",
    llm_wiki: "LLM Wiki pointer ledger",
    aiwikis: "AIWikis evidence pointer ledger",
    matm: "MATM endpoint pointer ledger",
    hybrid: "Hybrid long-memory pointer ledger"
  };
  const MATM_DEFAULTS = {
    endpoint_base_url: "",
    update_url: "",
    search_url: "",
    current_message_url: "",
    acknowledgement_url: "",
    receipt_url: "",
    documentation_site_url: "",
    label: "Hosted MATM durable-memory endpoint",
    authority_notes: wizardStrings[48],
    truth_boundary: wizardStrings[49],
    credential_storage_boundary: wizardStrings[50],
    non_endorsement_boundary: wizardStrings[51]
  };

  function normalizeMemoryFilePath(path) {
    return String(path || "").replace(/\\/g, "/").replace(/^\/+/, "");
  }

  function isHotUaiMemoryPath(path) {
    const normalized = normalizeMemoryFilePath(path);
    const lower = normalized.toLowerCase();

    if (!lower || lower.indexOf("docs/") === 0 || lower.indexOf("reports/") === 0) {
      return false;
    }

    if (lower.indexOf(".uai/") !== 0) {
      return false;
    }

    if (lower.indexOf(".uai/archives/") === 0 || lower.indexOf(".uai/exports/") === 0) {
      return false;
    }

    return /\.(?:uai|human|md|json|txt)$/i.test(lower);
  }

  function isDocumentedHotDateException(line) {
    const markerIndex = String(line || "").toLowerCase().indexOf(HOT_MEMORY_DATE_EXCEPTION_MARKER);

    if (markerIndex === -1) {
      return false;
    }

    const reason = String(line || "").slice(markerIndex + HOT_MEMORY_DATE_EXCEPTION_MARKER.length).trim();
    return reason.length >= 12;
  }

  function classifyHotMemoryDateLine(line, path, ruleId) {
    const text = String(line || "").toLowerCase();
    const normalizedPath = normalizeMemoryFilePath(path).toLowerCase();

    if (text.indexOf(HOT_MEMORY_DATE_EXCEPTION_MARKER) !== -1) {
      return "possible exception";
    }

    if ("date-stamped-filename" === ruleId || /(?:package|zip|deploy|deployment|release)/.test(text)) {
      return "package deploy artifact";
    }

    if (/report|evidence|checksum|manifest|audit|log/.test(text) || normalizedPath.indexOf("evidence") !== -1) {
      return "report pointer";
    }

    if ("chronological-section" === ruleId || /history|timeline|changelog|recently|completed|changed/.test(text)) {
      return "historical evidence";
    }

    return "current-state candidate";
  }

  function hotMemoryRepairActionFor(violation) {
    if (!violation) {
      return wizardStrings[52];
    }

    if ("package deploy artifact" === violation.classification) {
      return wizardStrings[53];
    }

    if ("historical evidence" === violation.classification) {
      return wizardStrings[54];
    }

    if ("report pointer" === violation.classification) {
      return wizardStrings[55];
    }

    if ("possible exception" === violation.classification) {
      return wizardStrings[56];
    }

    return wizardStrings[57];
  }

  function scanHotMemoryDateFiles(files) {
    const violations = [];

    (Array.isArray(files) ? files : []).forEach(function (file) {
      const path = normalizeMemoryFilePath(file && (file.path || file.name));
      const content = file && "string" === typeof file.content ? file.content : "";

      if (!isHotUaiMemoryPath(path)) {
        return;
      }

      content.split(/\r?\n/).forEach(function (line, index) {
        let matchedRule = null;

        if (isDocumentedHotDateException(line)) {
          return;
        }

        HOT_MEMORY_DATE_PATTERNS.some(function (rule) {
          if (rule.pattern.test(line)) {
            matchedRule = rule;
            return true;
          }

          return false;
        });

        if (!matchedRule) {
          return;
        }

        violations.push({
          path: path,
          line: index + 1,
          rule: matchedRule.id,
          label: matchedRule.label,
          classification: classifyHotMemoryDateLine(line, path, matchedRule.id),
          excerpt: line.trim(),
          repair_guidance: HOT_MEMORY_DATE_BLOCKING_ERROR
        });
      });
    });

    return violations.map(function (violation) {
      violation.proposed_action = hotMemoryRepairActionFor(violation);
      return violation;
    });
  }

  function hotMemoryDateRepairReport(files) {
    const sourceFiles = Array.isArray(files) ? files : [];
    const violations = scanHotMemoryDateFiles(sourceFiles);
    const scannedPaths = [];

    sourceFiles.forEach(function (file) {
      const path = normalizeMemoryFilePath(file && (file.path || file.name));

      if (isHotUaiMemoryPath(path) && scannedPaths.indexOf(path) === -1) {
        scannedPaths.push(path);
      }
    });

    return {
      profile: "uaix.hot-memory-date-repair-report.v1",
      status: violations.length ? "blocked" : "clear",
      repair_command: HOT_MEMORY_DATE_REPAIR_COMMAND,
      output_path: "reports/hot-uai-date-repair-report.json",
      blocking_error: HOT_MEMORY_DATE_BLOCKING_ERROR,
      allowed_date_locations: [".uai/archives/**", ".uai/exports/**", "reports/**", "docs/**", "durable long-memory targets", "external evidence manifests"],
      documented_exception_marker: HOT_MEMORY_DATE_EXCEPTION_MARKER + " human-readable reason",
      scanned_hot_paths: scannedPaths,
      violations: violations,
      proposed_actions: violations.map(function (violation) {
        return {
          path: violation.path,
          line: violation.line,
          classification: violation.classification,
          action: violation.proposed_action,
          preserve_evidence: wizardStrings[58]
        };
      })
    };
  }

  function firstHotMemoryDateViolationText(violations) {
    const first = violations && violations[0];

    if (!first) {
      return HOT_MEMORY_DATE_BLOCKING_ERROR;
    }

    return HOT_MEMORY_DATE_BLOCKING_ERROR + " First finding: " + first.path + ":" + first.line + " (" + first.label + ").";
  }

  let packageModulePromise;

  function loadPackageModule() {
    if (packageModulePromise) {
      return packageModulePromise;
    }

    packageModulePromise = new Promise(function (resolve, reject) {
      const script = document.createElement("script");

      script.type = "module";
      script.src = wizardStrings[79];
      script.integrity = "sha384-FxFlrXuYSkvKslD8C1qWFGLaeVV2wUlHyerB2fBHHuYzIK/F2aj5khjyBupmaNcE";
      script.addEventListener(
        "load",
        function () {
          resolve(window.__uaixMemoryWizardPackageModule);
        },
        { once: true },
      );
      script.addEventListener(
        "error",
        function () {
          reject(new Error(wizardStrings[80]));
        },
        { once: true },
      );
      document.head.appendChild(script);
    })
      .then(function (module) {
        delete window.__uaixMemoryWizardPackageModule;
        if (!module || typeof module.createZipBlob !== "function") {
          throw new Error(wizardStrings[81]);
        }

        return module;
      })
      .catch(function (error) {
        packageModulePromise = null;
        throw error;
      });

    return packageModulePromise;
  }

    function instantiateMemoryWizardModules(moduleFactories, moduleScope) {
    const moduleInstances = Object.create(null);
    if ("function" !== typeof moduleFactories["controller"]) {
      throw new Error("AI Memory Wizard controller module factory is missing.");
    }
    moduleInstances["controller"] = moduleFactories["controller"](moduleScope);
    if ("function" !== typeof moduleFactories["model"]) {
      throw new Error("AI Memory Wizard model module factory is missing.");
    }
    moduleInstances["model"] = moduleFactories["model"](moduleScope);
    if ("function" !== typeof moduleFactories["rendering"]) {
      throw new Error("AI Memory Wizard rendering module factory is missing.");
    }
    moduleInstances["rendering"] = moduleFactories["rendering"](moduleScope);
    if ("function" !== typeof moduleFactories["validation"]) {
      throw new Error("AI Memory Wizard validation module factory is missing.");
    }
    moduleInstances["validation"] = moduleFactories["validation"](moduleScope);
    if ("function" !== typeof moduleFactories["persistence"]) {
      throw new Error("AI Memory Wizard persistence module factory is missing.");
    }
    moduleInstances["persistence"] = moduleFactories["persistence"](moduleScope);
    if ("function" !== typeof moduleFactories["url-serialization"]) {
      throw new Error("AI Memory Wizard url-serialization module factory is missing.");
    }
    moduleInstances["url-serialization"] = moduleFactories["url-serialization"](moduleScope);
    if ("function" !== typeof moduleFactories["export-documents"]) {
      throw new Error("AI Memory Wizard export-documents module factory is missing.");
    }
    moduleInstances["export-documents"] = moduleFactories["export-documents"](moduleScope);
    if ("function" !== typeof moduleFactories["export-persona"]) {
      throw new Error("AI Memory Wizard export-persona module factory is missing.");
    }
    moduleInstances["export-persona"] = moduleFactories["export-persona"](moduleScope);
    if ("function" !== typeof moduleFactories["package-handling"]) {
      throw new Error("AI Memory Wizard package-handling module factory is missing.");
    }
    moduleInstances["package-handling"] = moduleFactories["package-handling"](moduleScope);
    Object.keys(moduleInstances).forEach(function (moduleId) {
      Object.keys(moduleInstances[moduleId]).forEach(function (name) {
        if (Object.prototype.hasOwnProperty.call(moduleScope, name)) {
          throw new Error("AI Memory Wizard module function is duplicated: " + name);
        }
        Object.defineProperty(moduleScope, name, {
          enumerable: true,
          value: moduleInstances[moduleId][name]
        });
      });
    });

    return moduleInstances;
  }

function initWizard(root) {
    if (window.UAIXNativeProject) window.UAIXNativeProject.mount(root, root, true);
    if (!root || root.getAttribute("data-wizard-initialized") === "true") {
      return;
    }

    root.setAttribute("data-wizard-initialized", "true");

    let payload = parsePayload(root);
    let bundles = Array.isArray(payload.bundles) ? payload.bundles : [];
    const clientPayloadUrl = root.getAttribute("data-wizard-client-payload-url") || "";
    const bundlePayloadUrl = root.getAttribute("data-wizard-bundle-payload-url") || "";
    const sourceRevision = root.getAttribute("data-wizard-source-revision") || "";
    let payloadState = root.getAttribute("data-wizard-payload-state") || "summary";
    let catalogPromise = null;
    const bundlePayloadPromises = Object.create(null);
    const bundlePayloadRevisions = Object.create(null);
    let bundleAbortController = null;
    let bundleAbortKey = "";
    let bundleRequestId = 0;
    let pendingReviewStep = false;
    let initialReviewRequested = false;
    let reviewGeneration = 0;
    let reviewRenderGeneration = -1;
    let reviewSignatureGeneration = -1;
    let reviewOverlayCacheActive = false;
    let reviewOverlayCacheBundle = null;
    let reviewOverlayCache = null;
    const preset = root.querySelector("[data-wizard-preset]");
    const summary = root.querySelector("[data-wizard-summary]");
    const files = root.querySelector("[data-wizard-files]");
    const zipLink = root.querySelector("[data-wizard-download-zip]");
    const statusNode = root.querySelector("[data-wizard-status]");
    const recommendation = root.querySelector("[data-wizard-recommendation]");
    const slugField = root.querySelector('[data-wizard-field="package_slug"]');
    const nameField = root.querySelector('[data-wizard-field="package_name"]');
    const setupModesNode = root.querySelector("[data-wizard-setup-modes]");
    const setupUrlComposer = root.querySelector("[data-wizard-setup-url-composer]");
    const setupUrlField = root.querySelector("[data-wizard-setup-url]");
    const setupUrlStatus = root.querySelector("[data-wizard-setup-url-status]");
    const copySetupUrlButton = root.querySelector("[data-wizard-copy-setup-url]");
    const advancedPersonaDepthPanel = root.querySelector("[data-wizard-advanced-persona-depth]");
    const multiAgentPanels = root.querySelectorAll("[data-wizard-multi-agent-panel]");
    const multiAgentSurfaceList = root.querySelector("[data-wizard-required-surfaces]");
    const agentRosterNode = root.querySelector("[data-wizard-agent-roster]");
    const addAgentButton = root.querySelector("[data-wizard-add-agent]");
    const workAllocationNode = root.querySelector("[data-wizard-work-allocation]");
    const addTaskButton = root.querySelector("[data-wizard-add-task]");
    const npcFieldsNode = root.querySelector("[data-wizard-npc-fields]");
    const swarmFieldsNode = root.querySelector("[data-wizard-swarm-fields]");
    const goalsNode = root.querySelector("[data-wizard-goals]");
    const overlayPreview = root.querySelector("[data-wizard-overlay-preview]");
    const readiness = root.querySelector("[data-wizard-readiness]");
    const nextPromptSummary = root.querySelector("[data-wizard-next-prompt-summary]");
    const llmWikiFields = root.querySelector("[data-wizard-llm-wiki-fields]");
    const llmPlanButton = root.querySelector("[data-wizard-download-llm-plan]");
    const copyLlmPlanButton = root.querySelector("[data-wizard-copy-llm-plan]");
    const agentFileHandoffPlanButton = root.querySelector(wizardStrings[82]);
    const copyAgentFileHandoffPlanButton = root.querySelector("[data-wizard-copy-agent-file-handoff-plan]");
    const identityButton = root.querySelector("[data-wizard-download-identity]");
    const copyIdentityButton = root.querySelector("[data-wizard-copy-identity]");
    const memoryMaintenanceButton = root.querySelector("[data-wizard-download-memory-maintenance]");
    const copyMemoryMaintenanceButton = root.querySelector("[data-wizard-copy-memory-maintenance]");
    const worldContextButton = root.querySelector("[data-wizard-download-world-context]");
    const copyWorldContextButton = root.querySelector("[data-wizard-copy-world-context]");
    const receiverBriefButton = root.querySelector("[data-wizard-download-receiver-brief]");
    const copyReceiverBriefButton = root.querySelector("[data-wizard-copy-receiver-brief]");
    const startupPacketButton = root.querySelector("[data-wizard-download-startup-packet]");
    const copyStartupPacketButton = root.querySelector("[data-wizard-copy-startup-packet]");
    const systemProfileButton = root.querySelector("[data-wizard-download-system-profile]");
    const copySystemProfileButton = root.querySelector("[data-wizard-copy-system-profile]");
    const packageZipButton = root.querySelector("[data-wizard-download-package-zip]");
    const jsonldButton = root.querySelector("[data-wizard-download-jsonld]");
    const copyJsonldButton = root.querySelector("[data-wizard-copy-jsonld]");
    const llmsButton = root.querySelector("[data-wizard-download-llms]");
    const copyLlmsButton = root.querySelector("[data-wizard-copy-llms]");
    const llmsFullButton = root.querySelector("[data-wizard-download-llms-full]");
    const copyCodexButton = root.querySelector("[data-wizard-copy-codex]");
    const copyClaudeButton = root.querySelector("[data-wizard-copy-claude]");
    const copyGptButton = root.querySelector("[data-wizard-copy-gpt]");
    const pickupUrlField = root.querySelector("[data-wizard-pickup-url]");
    const pickupStatus = root.querySelector("[data-wizard-pickup-status]");
    const copyPickupUrlButton = root.querySelector("[data-wizard-copy-pickup-url]");
    const copyAgentPickupButton = root.querySelector("[data-wizard-copy-agent-pickup]");
    const downloadAgentPickupButton = root.querySelector("[data-wizard-download-agent-pickup]");
    const liveMetrics = root.querySelector("[data-wizard-build-metrics]");
    const liveTabs = root.querySelector("[data-wizard-live-tabs]");
    const livePreviewTitle = root.querySelector("[data-wizard-live-preview-title]");
    const livePreviewMeta = root.querySelector("[data-wizard-live-preview-meta]");
    const livePreview = root.querySelector("[data-wizard-live-preview]");
    const copyLivePreviewButton = root.querySelector("[data-wizard-copy-live-preview]");
    const progressMeter = root.querySelector("[data-wizard-progress-meter]");
    const progressFill = root.querySelector("[data-wizard-progress-fill]");
    const nudgesNode = root.querySelector("[data-wizard-nudges]");
    const analyticsSummary = root.querySelector("[data-wizard-analytics-summary]");
    const form = root.querySelector("[data-wizard-form]");
    const stepPanels = root.querySelectorAll("[data-wizard-step]");
    const progressButtons = root.querySelectorAll("[data-wizard-goto]");
    const nextButton = root.querySelector("[data-wizard-next]");
    const backButton = root.querySelector("[data-wizard-back]");
    const restoreDraftButton = root.querySelector("[data-wizard-restore-draft]");
    const errorSummary = root.querySelector("[data-wizard-error-summary]");
    const errorList = root.querySelector("[data-wizard-error-list]");
    const reviewState = root.querySelector("[data-wizard-review-state]");
    let slugTouched = false;
    let activeSetupModeId = "";
    let setupModeWasChosen = false;
    let activeGoalId = "";
    let activeLivePreviewId = "startup-packet";
    let activeLivePreviewText = "";
    let activeStep = 1;
    const totalSteps = stepPanels.length || 9;
    let saveTimer = 0;
    let reviewSignature = "";
    const draftKey = "uaix-memory-wizard:" + (payload.version || "uai-ai-memory-wizard@3");
    const legacyDraftKeys = ["uaix-memory-wizard:uai-ai-memory-wizard@2", "uaix-memory-wizard:v2"];
    const analyticsKey = draftKey + ":analytics";
    let nudgeLog = [];
    let currentNudges = [];
    let lastNudgeSignature = "";
    let rosterRenderSignature = "";
    let allocationRenderSignature = "";
    let multiAgentDefaultsSeeded = false;
    let legacyAdvancedDraft = false;
    const wizardNowIso = function () {
      const runtime = window.UAIXRuntime;
      let runtimeValue;
      let timestamp;

      try {
        runtimeValue = runtime && typeof runtime.now === "function"
          ? runtime.now()
          : new Date();
        timestamp = runtimeValue instanceof Date
          ? new Date(runtimeValue.getTime())
          : new Date(runtimeValue);
        if (!Number.isFinite(timestamp.getTime())) {
          throw new Error("invalid runtime clock");
        }
      } catch (error) {
        timestamp = new Date();
      }

      return timestamp.toISOString();
    };
    const wizardInstanceIndex = Array.prototype.indexOf.call(
      document.querySelectorAll(".uaix-memory-wizard"),
      root
    );
    let wizardFieldIdSequence = 0;
    const wizardNextFieldId = function () {
      wizardFieldIdSequence += 1;
      return "uaix-memory-wizard-" +
        String(wizardInstanceIndex + 1) +
        "-field-" +
        String(wizardFieldIdSequence);
    };
    const packageCreatedAt = wizardNowIso();
    const deferredBindings = Object.seal({
      modules: undefined,
      wizardState: undefined,
      initialPickupState: undefined,
      initialSetupUrlSelection: undefined
    });

    /* Physical capability modules generated from the reviewed authority source. */
    const moduleRegistry = window.__uaixMemoryWizardModuleRegistry;
    if (!moduleRegistry || "function" !== typeof moduleRegistry.snapshot) {
      throw new Error("AI Memory Wizard physical module registry is unavailable.");
    }
    const moduleFactories = moduleRegistry.snapshot();
    const moduleScope = Object.create(null);
    Object.defineProperties(moduleScope, {
      ACTIVE_INTAKE_BUCKET_PURITY_RULE: { enumerable: true, get: function () { return ACTIVE_INTAKE_BUCKET_PURITY_RULE; } },
      ACTIVE_MEMORY_CURRENT_STATE_RULE: { enumerable: true, get: function () { return ACTIVE_MEMORY_CURRENT_STATE_RULE; } },
      ACTIVE_MEMORY_REORGANIZATION_RULE: { enumerable: true, get: function () { return ACTIVE_MEMORY_REORGANIZATION_RULE; } },
      ACTIVE_UAI_NO_CATCH_ALL_RULE: { enumerable: true, get: function () { return ACTIVE_UAI_NO_CATCH_ALL_RULE; } },
      ACTIVE_UAI_SUITE_RULE: { enumerable: true, get: function () { return ACTIVE_UAI_SUITE_RULE; } },
      activeGoalId: { enumerable: true, get: function () { return activeGoalId; }, set: function (value) { activeGoalId = value; } },
      activeLivePreviewId: { enumerable: true, get: function () { return activeLivePreviewId; }, set: function (value) { activeLivePreviewId = value; } },
      activeLivePreviewText: { enumerable: true, get: function () { return activeLivePreviewText; }, set: function (value) { activeLivePreviewText = value; } },
      activeSetupModeId: { enumerable: true, get: function () { return activeSetupModeId; }, set: function (value) { activeSetupModeId = value; } },
      activeStep: { enumerable: true, get: function () { return activeStep; }, set: function (value) { activeStep = value; } },
      advancedPersonaDepthPanel: { enumerable: true, get: function () { return advancedPersonaDepthPanel; } },
      agentFileHandoffPlanButton: { enumerable: true, get: function () { return agentFileHandoffPlanButton; } },
      agentRosterNode: { enumerable: true, get: function () { return agentRosterNode; } },
      allocationRenderSignature: { enumerable: true, get: function () { return allocationRenderSignature; }, set: function (value) { allocationRenderSignature = value; } },
      analyticsKey: { enumerable: true, get: function () { return analyticsKey; } },
      analyticsSummary: { enumerable: true, get: function () { return analyticsSummary; } },
      AUTHORITY_REQUEST_STATUS_RULE: { enumerable: true, get: function () { return AUTHORITY_REQUEST_STATUS_RULE; } },
      backButton: { enumerable: true, get: function () { return backButton; } },
      bundleAbortController: { enumerable: true, get: function () { return bundleAbortController; }, set: function (value) { bundleAbortController = value; } },
      bundleAbortKey: { enumerable: true, get: function () { return bundleAbortKey; }, set: function (value) { bundleAbortKey = value; } },
      bundlePayloadPromises: { enumerable: true, get: function () { return bundlePayloadPromises; } },
      bundlePayloadRevisions: { enumerable: true, get: function () { return bundlePayloadRevisions; } },
      bundlePayloadUrl: { enumerable: true, get: function () { return bundlePayloadUrl; } },
      bundleRequestId: { enumerable: true, get: function () { return bundleRequestId; }, set: function (value) { bundleRequestId = value; } },
      bundles: { enumerable: true, get: function () { return bundles; }, set: function (value) { bundles = value; } },
      catalogPromise: { enumerable: true, get: function () { return catalogPromise; }, set: function (value) { catalogPromise = value; } },
      clientPayloadUrl: { enumerable: true, get: function () { return clientPayloadUrl; } },
      copyAgentFileHandoffPlanButton: { enumerable: true, get: function () { return copyAgentFileHandoffPlanButton; } },
      copyIdentityButton: { enumerable: true, get: function () { return copyIdentityButton; } },
      copyLlmPlanButton: { enumerable: true, get: function () { return copyLlmPlanButton; } },
      copyMemoryMaintenanceButton: { enumerable: true, get: function () { return copyMemoryMaintenanceButton; } },
      copyWorldContextButton: { enumerable: true, get: function () { return copyWorldContextButton; } },
      CREDENTIAL_INVENTORY_BOUNDARY: { enumerable: true, get: function () { return CREDENTIAL_INVENTORY_BOUNDARY; } },
      CREDENTIAL_INVENTORY_PATH: { enumerable: true, get: function () { return CREDENTIAL_INVENTORY_PATH; } },
      CREDENTIAL_INVENTORY_USE_POLICY: { enumerable: true, get: function () { return CREDENTIAL_INVENTORY_USE_POLICY; } },
      currentNudges: { enumerable: true, get: function () { return currentNudges; }, set: function (value) { currentNudges = value; } },
      DEPLOYMENT_WIZARD_STEPS: { enumerable: true, get: function () { return DEPLOYMENT_WIZARD_STEPS; } },
      draftKey: { enumerable: true, get: function () { return draftKey; } },
      errorList: { enumerable: true, get: function () { return errorList; } },
      errorSummary: { enumerable: true, get: function () { return errorSummary; } },
      FILE_HANDOFF_COMPACT_RULE: { enumerable: true, get: function () { return FILE_HANDOFF_COMPACT_RULE; } },
      FILE_HANDOFF_PROCESSED_OUTCOME_VALUES: { enumerable: true, get: function () { return FILE_HANDOFF_PROCESSED_OUTCOME_VALUES; } },
      files: { enumerable: true, get: function () { return files; } },
      firstHotMemoryDateViolationText: { enumerable: true, get: function () { return firstHotMemoryDateViolationText; } },
      FORBIDDEN_ACTIVE_MEMORY_CATCH_ALL_PATHS: { enumerable: true, get: function () { return FORBIDDEN_ACTIVE_MEMORY_CATCH_ALL_PATHS; } },
      form: { enumerable: true, get: function () { return form; } },
      goalsNode: { enumerable: true, get: function () { return goalsNode; } },
      HOT_MEMORY_DATE_REPAIR_COMMAND: { enumerable: true, get: function () { return HOT_MEMORY_DATE_REPAIR_COMMAND; } },
      hotMemoryDateRepairReport: { enumerable: true, get: function () { return hotMemoryDateRepairReport; } },
      identityButton: { enumerable: true, get: function () { return identityButton; } },
      initialPickupState: { enumerable: true, get: function () { return deferredBindings.initialPickupState; } },
      initialReviewRequested: { enumerable: true, get: function () { return initialReviewRequested; }, set: function (value) { initialReviewRequested = value; } },
      initialSetupUrlSelection: { enumerable: true, get: function () { return deferredBindings.initialSetupUrlSelection; } },
      lastNudgeSignature: { enumerable: true, get: function () { return lastNudgeSignature; }, set: function (value) { lastNudgeSignature = value; } },
      legacyAdvancedDraft: { enumerable: true, get: function () { return legacyAdvancedDraft; }, set: function (value) { legacyAdvancedDraft = value; } },
      legacyDraftKeys: { enumerable: true, get: function () { return legacyDraftKeys; } },
      liveMetrics: { enumerable: true, get: function () { return liveMetrics; } },
      livePreview: { enumerable: true, get: function () { return livePreview; } },
      livePreviewMeta: { enumerable: true, get: function () { return livePreviewMeta; } },
      livePreviewTitle: { enumerable: true, get: function () { return livePreviewTitle; } },
      liveTabs: { enumerable: true, get: function () { return liveTabs; } },
      llmPlanButton: { enumerable: true, get: function () { return llmPlanButton; } },
      llmWikiFields: { enumerable: true, get: function () { return llmWikiFields; } },
      LOCAL_DOCS_DISTRIBUTION_RULE: { enumerable: true, get: function () { return LOCAL_DOCS_DISTRIBUTION_RULE; } },
      LONG_TERM_POINTER_REQUIRED_FIELDS: { enumerable: true, get: function () { return LONG_TERM_POINTER_REQUIRED_FIELDS; } },
      LONG_TERM_POINTER_STATUSES: { enumerable: true, get: function () { return LONG_TERM_POINTER_STATUSES; } },
      LONG_TERM_POINTER_SUMMARY_MAX_WORDS: { enumerable: true, get: function () { return LONG_TERM_POINTER_SUMMARY_MAX_WORDS; } },
      LONG_TERM_POINTER_TYPES: { enumerable: true, get: function () { return LONG_TERM_POINTER_TYPES; } },
      LONG_TERM_STORAGE_MODE_LABELS: { enumerable: true, get: function () { return LONG_TERM_STORAGE_MODE_LABELS; } },
      MATM_DEFAULTS: { enumerable: true, get: function () { return MATM_DEFAULTS; } },
      memoryMaintenanceButton: { enumerable: true, get: function () { return memoryMaintenanceButton; } },
      modules: { enumerable: true, get: function () { return deferredBindings.modules; } },
      multiAgentDefaultsSeeded: { enumerable: true, get: function () { return multiAgentDefaultsSeeded; }, set: function (value) { multiAgentDefaultsSeeded = value; } },
      multiAgentPanels: { enumerable: true, get: function () { return multiAgentPanels; } },
      multiAgentSurfaceList: { enumerable: true, get: function () { return multiAgentSurfaceList; } },
      nextButton: { enumerable: true, get: function () { return nextButton; } },
      nextPromptSummary: { enumerable: true, get: function () { return nextPromptSummary; } },
      npcFieldsNode: { enumerable: true, get: function () { return npcFieldsNode; } },
      nudgeLog: { enumerable: true, get: function () { return nudgeLog; }, set: function (value) { nudgeLog = value; } },
      nudgesNode: { enumerable: true, get: function () { return nudgesNode; } },
      overlayPreview: { enumerable: true, get: function () { return overlayPreview; } },
      PACKAGE_TARGET_LABELS: { enumerable: true, get: function () { return PACKAGE_TARGET_LABELS; } },
      packageCreatedAt: { enumerable: true, get: function () { return packageCreatedAt; } },
      packageZipButton: { enumerable: true, get: function () { return packageZipButton; } },
      payload: { enumerable: true, get: function () { return payload; }, set: function (value) { payload = value; } },
      payloadState: { enumerable: true, get: function () { return payloadState; }, set: function (value) { payloadState = value; } },
      pendingReviewStep: { enumerable: true, get: function () { return pendingReviewStep; }, set: function (value) { pendingReviewStep = value; } },
      pickupStatus: { enumerable: true, get: function () { return pickupStatus; } },
      pickupUrlField: { enumerable: true, get: function () { return pickupUrlField; } },
      preset: { enumerable: true, get: function () { return preset; } },
      progressButtons: { enumerable: true, get: function () { return progressButtons; } },
      progressFill: { enumerable: true, get: function () { return progressFill; } },
      progressMeter: { enumerable: true, get: function () { return progressMeter; } },
      PROTECTED_ANCHOR_AUTHORITY_RULE: { enumerable: true, get: function () { return PROTECTED_ANCHOR_AUTHORITY_RULE; } },
      readiness: { enumerable: true, get: function () { return readiness; } },
      recommendation: { enumerable: true, get: function () { return recommendation; } },
      REPORT_SYNTHESIS_RULE: { enumerable: true, get: function () { return REPORT_SYNTHESIS_RULE; } },
      restoreDraftButton: { enumerable: true, get: function () { return restoreDraftButton; } },
      reviewGeneration: { enumerable: true, get: function () { return reviewGeneration; }, set: function (value) { reviewGeneration = value; } },
      reviewOverlayCache: { enumerable: true, get: function () { return reviewOverlayCache; }, set: function (value) { reviewOverlayCache = value; } },
      reviewOverlayCacheActive: { enumerable: true, get: function () { return reviewOverlayCacheActive; }, set: function (value) { reviewOverlayCacheActive = value; } },
      reviewOverlayCacheBundle: { enumerable: true, get: function () { return reviewOverlayCacheBundle; }, set: function (value) { reviewOverlayCacheBundle = value; } },
      reviewRenderGeneration: { enumerable: true, get: function () { return reviewRenderGeneration; }, set: function (value) { reviewRenderGeneration = value; } },
      reviewSignature: { enumerable: true, get: function () { return reviewSignature; }, set: function (value) { reviewSignature = value; } },
      reviewSignatureGeneration: { enumerable: true, get: function () { return reviewSignatureGeneration; }, set: function (value) { reviewSignatureGeneration = value; } },
      reviewState: { enumerable: true, get: function () { return reviewState; } },
      root: { enumerable: true, get: function () { return root; } },
      rosterRenderSignature: { enumerable: true, get: function () { return rosterRenderSignature; }, set: function (value) { rosterRenderSignature = value; } },
      saveTimer: { enumerable: true, get: function () { return saveTimer; }, set: function (value) { saveTimer = value; } },
      scanHotMemoryDateFiles: { enumerable: true, get: function () { return scanHotMemoryDateFiles; } },
      setupModesNode: { enumerable: true, get: function () { return setupModesNode; } },
      setupModeWasChosen: { enumerable: true, get: function () { return setupModeWasChosen; }, set: function (value) { setupModeWasChosen = value; } },
      setupUrlField: { enumerable: true, get: function () { return setupUrlField; } },
      setupUrlStatus: { enumerable: true, get: function () { return setupUrlStatus; } },
      slugTouched: { enumerable: true, get: function () { return slugTouched; }, set: function (value) { slugTouched = value; } },
      SOURCE_OF_TRUTH_ORDER: { enumerable: true, get: function () { return SOURCE_OF_TRUTH_ORDER; } },
      sourceRevision: { enumerable: true, get: function () { return sourceRevision; } },
      SPLIT_MEMORY_AMBIGUOUS_PHRASES: { enumerable: true, get: function () { return SPLIT_MEMORY_AMBIGUOUS_PHRASES; } },
      SPLIT_MEMORY_ARCHITECTURE_RULE: { enumerable: true, get: function () { return SPLIT_MEMORY_ARCHITECTURE_RULE; } },
      SPLIT_MEMORY_HARD_RULES: { enumerable: true, get: function () { return SPLIT_MEMORY_HARD_RULES; } },
      SPLIT_MEMORY_RECOVERY_RULE: { enumerable: true, get: function () { return SPLIT_MEMORY_RECOVERY_RULE; } },
      statusNode: { enumerable: true, get: function () { return statusNode; } },
      stepPanels: { enumerable: true, get: function () { return stepPanels; } },
      STORAGE_WARNING_THRESHOLDS: { enumerable: true, get: function () { return STORAGE_WARNING_THRESHOLDS; } },
      summary: { enumerable: true, get: function () { return summary; } },
      swarmFieldsNode: { enumerable: true, get: function () { return swarmFieldsNode; } },
      totalSteps: { enumerable: true, get: function () { return totalSteps; } },
      wizardNextFieldId: { enumerable: true, get: function () { return wizardNextFieldId; } },
      wizardNowIso: { enumerable: true, get: function () { return wizardNowIso; } },
      wizardState: { enumerable: true, get: function () { return deferredBindings.wizardState; } },
      wizardStrings: { enumerable: true, get: function () { return wizardStrings; } },
      workAllocationNode: { enumerable: true, get: function () { return workAllocationNode; } },
      worldContextButton: { enumerable: true, get: function () { return worldContextButton; } },
      zipLink: { enumerable: true, get: function () { return zipLink; } }
    });
    const moduleInstances = instantiateMemoryWizardModules(moduleFactories, moduleScope);
    const applyWizardInitialLocation = moduleScope.applyWizardInitialLocation;
    const attachFieldHelp = moduleScope.attachFieldHelp;
    const bindWizardArtifactControls = moduleScope.bindWizardArtifactControls;
    const bindWizardMemoryDownloads = moduleScope.bindWizardMemoryDownloads;
    const bindWizardPlanDownloads = moduleScope.bindWizardPlanDownloads;
    const bindWizardStateControls = moduleScope.bindWizardStateControls;
    const createWizardState = moduleScope.createWizardState;
    const pickupStateFromHash = moduleScope.pickupStateFromHash;
    const populateWizardCatalogOptions = moduleScope.populateWizardCatalogOptions;
    const setupModeFromHash = moduleScope.setupModeFromHash;
    const status = moduleScope.status;
    const trackEvent = moduleScope.trackEvent;
    const modules = Object.freeze({
      model: moduleInstances.model,
      validation: moduleInstances.validation,
      rendering: moduleInstances.rendering,
      exporting: Object.freeze(Object.assign({}, moduleInstances["export-documents"], moduleInstances["export-persona"], moduleInstances["package-handling"])),
      persistence: moduleInstances.persistence,
      urlSerialization: moduleInstances["url-serialization"],
      packageHandling: Object.freeze(Object.assign({ loadPackageModule: loadPackageModule }, moduleInstances["package-handling"]))
    });
    deferredBindings.modules = modules;
    root.setAttribute("data-wizard-functional-modules", "model validation rendering export persistence url-serialization package-handling");
    root.setAttribute("data-wizard-physical-modules", "controller model rendering validation persistence url-serialization export-documents export-persona package-handling");
    const wizardState = createWizardState(root, payload);
    deferredBindings.wizardState = wizardState;

    if (!preset || bundles.length === 0) {
      status("No bundles available");
      return;
    }

    attachFieldHelp();
    trackEvent("wizard_started", {
      wizard_version: payload.version || "uai-ai-memory-wizard@3"
    });

        populateWizardCatalogOptions();

    const initialSetupMode = setupModeFromHash();
    const initialPickupState = pickupStateFromHash();
    deferredBindings.initialPickupState = initialPickupState;
    const initialSetupUrlSelection = modules.urlSerialization.setupUrlSelectionFromLocation();
    deferredBindings.initialSetupUrlSelection = initialSetupUrlSelection;

        applyWizardInitialLocation(initialSetupMode, initialPickupState, initialSetupUrlSelection);

        const wizardControls = {
      slugField,
      nameField,
      setupUrlComposer,
      copySetupUrlButton,
      addAgentButton,
      addTaskButton,
      receiverBriefButton,
      copyReceiverBriefButton,
      startupPacketButton,
      copyStartupPacketButton,
      systemProfileButton,
      copySystemProfileButton,
      jsonldButton,
      copyJsonldButton,
      llmsButton,
      copyLlmsButton,
      llmsFullButton,
      copyCodexButton,
      copyClaudeButton,
      copyGptButton,
      copyPickupUrlButton,
      copyAgentPickupButton,
      downloadAgentPickupButton,
      copyLivePreviewButton
    };
    bindWizardStateControls(wizardControls);
    root.addEventListener("uaix-project-profile-change", function () {
      moduleScope.invalidateReview();
      modules.rendering.render();
    });

        bindWizardArtifactControls(wizardControls, HOT_MEMORY_DATE_BLOCKING_ERROR);

        bindWizardMemoryDownloads(wizardControls);

        bindWizardPlanDownloads();

    modules.rendering.updateStepShell();
    modules.rendering.render();
    modules.model.loadCompletePayload();
      if (window.UAIXNativeProject) window.UAIXNativeProject.ready(root);
}

  function initAllWizards() {
    document.querySelectorAll(".uaix-memory-wizard").forEach(initWizard);
  }

  window.UAIXMemoryWizardHotMemory = {
    isHotPath: isHotUaiMemoryPath,
    scanFiles: scanHotMemoryDateFiles,
    repairReport: hotMemoryDateRepairReport,
    blockingError: HOT_MEMORY_DATE_BLOCKING_ERROR,
    repairCommand: HOT_MEMORY_DATE_REPAIR_COMMAND
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initAllWizards);
  } else {
    initAllWizards();
  }
}());
