/**
 * Generated UAIX AI Memory Wizard model module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createModelModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function slugify(value) {
      return String(value || "")
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, "-")
        .replace(/^-+|-+$/g, "")
        .slice(0, 80);
    }

  function byteLength(value) {
      if (window.TextEncoder) {
        return new window.TextEncoder().encode(String(value || "")).length;
      }

      return unescape(encodeURIComponent(String(value || ""))).length;
    }

  function titleFromValue(value) {
      return String(value || "")
        .replace(/[-_]+/g, " ")
        .replace(/\b[a-z]/g, function (letter) {
          return letter.toUpperCase();
        });
    }

  function isWikiArchitecture(value) {
      return [
        "uai-plus-llm-wiki",
        "llm-wiki-export",
        "archive-backed-wiki"
      ].indexOf(String(value || "")) !== -1;
    }

  function isMatmArchitecture(value) {
      return "uai-plus-matm" === String(value || "");
    }

  function isLocalDocsArchitecture(value) {
      return "uai-plus-local-docs" === String(value || "");
    }

  function packageTargetLabel(value) {
      const target = String(value || "memory-only-starter");

      return s.PACKAGE_TARGET_LABELS[target] || titleFromValue(target);
    }

  function defaultPackageTargetForEnvironment(value) {
      const environment = String(value || "repository");

      if ("wordpress" === environment) {
        return "wordpress-theme";
      }

      if ("llm-wiki" === environment || "external-package" === environment) {
        return "static-docs-bundle";
      }

      return "memory-only-starter";
    }

  function packageTargetValue(readField) {
      const reader = "function" === typeof readField ? readField : function () {
        return "";
      };

      return reader("package_target") || defaultPackageTargetForEnvironment(reader("target_environment"));
    }

  function packageTargetRequiresPlatformEvidence(value) {
      return [
        "chatbot-personality-pack",
        "standalone-php-site",
        "wordpress-theme",
        "wordpress-plugin"
      ].indexOf(String(value || "")) !== -1;
    }

  function packageTargetInstallabilityChecks(value) {
      const target = String(value || "memory-only-starter");

      if ("chatbot-personality-pack" === target) {
        return [
          s.wizardStrings[0],
          s.wizardStrings[1],
          s.wizardStrings[2],
          s.wizardStrings[3],
          s.wizardStrings[4]
        ];
      }

      if ("wordpress-theme" === target) {
        return [
          s.wizardStrings[5],
          s.wizardStrings[6],
          s.wizardStrings[7],
          s.wizardStrings[8]
        ];
      }

      if ("wordpress-plugin" === target) {
        return [
          s.wizardStrings[9],
          s.wizardStrings[10],
          s.wizardStrings[11],
          s.wizardStrings[12]
        ];
      }

      if ("standalone-php-site" === target) {
        return [
          "The document-root layout is explicit.",
          s.wizardStrings[13],
          s.wizardStrings[14],
          s.wizardStrings[15]
        ];
      }

      if ("static-docs-bundle" === target) {
        return [
          s.wizardStrings[16],
          s.wizardStrings[17]
        ];
      }

      return [
        s.wizardStrings[18],
        s.wizardStrings[19]
      ];
    }

  function packageTargetGuidance(value) {
      const target = String(value || "memory-only-starter");

      if ("chatbot-personality-pack" === target) {
        return s.wizardStrings[20];
      }

      if ("wordpress-theme" === target) {
        return s.wizardStrings[21];
      }

      if ("wordpress-plugin" === target) {
        return s.wizardStrings[22];
      }

      if ("standalone-php-site" === target) {
        return s.wizardStrings[23];
      }

      if ("static-docs-bundle" === target) {
        return s.wizardStrings[24];
      }

      return s.wizardStrings[25];
    }

  function platformValidationEvidenceValue(readField) {
      const reader = "function" === typeof readField ? readField : function () {
        return "";
      };

      return oneLine(reader("platform_validation_evidence"));
    }

  function normalizeLongTermStorageMode(value) {
      const mode = String(value || "none");

      return Object.prototype.hasOwnProperty.call(s.LONG_TERM_STORAGE_MODE_LABELS, mode) ? mode : "none";
    }

  function longTermStorageModeLabel(value) {
      return s.LONG_TERM_STORAGE_MODE_LABELS[normalizeLongTermStorageMode(value)];
    }

  function longTermStorageModeFolders(value, wikiEnabled) {
      const mode = normalizeLongTermStorageMode(value);
      const folders = [];

      if ("local_docs" === mode || "hybrid" === mode) {
        folders.push("docs/");
      }

      if ("uai_archives" === mode || "hybrid" === mode) {
        folders.push(".uai/archives/");
      }

      if ("llm_wiki" === mode || wikiEnabled || "hybrid" === mode) {
        folders.push("wiki/");
      }

      if ("aiwikis" === mode || "hybrid" === mode) {
        folders.push("AIWikis/raw/{project}/");
      }

      if ("matm" === mode) {
        folders.push("MATM endpoint");
      }

      return folders.filter(function (folder, index) {
        return folders.indexOf(folder) === index;
      });
    }

  function activeMemoryReorganizationSteps() {
      return [
        "read_anchors",
        "resolve_workspace",
        "scan_active_memory",
        "classify_memory",
        "segment_durable_memory",
        "purge_active_bloat",
        "validate",
        "record",
        "package"
      ];
    }

  function isMultisiteWorkspace(value) {
      return "multisite-workspace" === String(value || "");
    }

  function isVisualStudioSolution(value) {
      return "visual-studio-solution" === String(value || "");
    }

  function workspaceSetupGuidance(value) {
      if (isMultisiteWorkspace(value)) {
        return s.wizardStrings[59] + s.ACTIVE_UAI_SUITE_RULE + " " + s.ACTIVE_UAI_NO_CATCH_ALL_RULE + s.wizardStrings[60];
      }

      if (isVisualStudioSolution(value)) {
        return s.wizardStrings[61];
      }

      return s.wizardStrings[62] + s.ACTIVE_UAI_SUITE_RULE + " " + s.ACTIVE_UAI_NO_CATCH_ALL_RULE + s.wizardStrings[60];
    }

  function principlesTraceabilityGuidance() {
      return s.wizardStrings[63];
    }

  function visualStudioSolutionMembershipGuidance() {
      return s.wizardStrings[64];
    }

  function visualStudioSlnSolutionItemsExample() {
      return [
        s.wizardStrings[65],
        "\tProjectSection(SolutionItems) = preProject",
        "\t\t.uai\\totem.uai = .uai\\totem.uai",
        "\t\t.uai\\taboo.uai = .uai\\taboo.uai",
        "\t\t.uai\\talisman.uai = .uai\\talisman.uai",
        "\t\t.uai\\progress.uai = .uai\\progress.uai",
        s.wizardStrings[66],
        s.wizardStrings[67],
        s.wizardStrings[68],
        s.wizardStrings[69],
        s.wizardStrings[70],
        "\tEndProjectSection",
        "EndProject"
      ].join("\n");
    }

  function workspaceTargetPolicyGuidance(value) {
      if ("ask-when-ambiguous" === value) {
        return s.wizardStrings[71];
      }

      if ("current-directory-fallback" === value) {
        return s.wizardStrings[72];
      }

      return s.wizardStrings[73];
    }

  function llmWikiWorkspaceStrategyGuidance(value) {
      if ("source-site-plus-shared-archive" === value) {
        return s.wizardStrings[74];
      }

      if ("shared-llm-wiki-source-routing" === value) {
        return s.wizardStrings[75];
      }

      return s.wizardStrings[76];
    }

  function isMultisiteIndexTopology(value) {
      return "multisite-subwikis" === String(value || "");
    }

  function llmWikiIndexTopologyGuidance(value) {
      if (isMultisiteIndexTopology(value)) {
        return s.wizardStrings[77];
      }

      return s.wizardStrings[78];
    }

  function oneLine(value, fallback) {
      const text = String(value || "")
        .replace(/\s+/g, " ")
        .trim();

      return text || fallback || "";
    }

  function paragraphValue(value, fallback) {
      const text = String(value || "")
        .replace(/\r\n/g, "\n")
        .replace(/\r/g, "\n")
        .replace(/\n{3,}/g, "\n\n")
        .trim();

      return text || fallback || "";
    }

  function placeholderOwner(value) {
      const normalized = oneLine(value).toLowerCase();

      return "" === normalized ||
        "project owner or review team" === normalized ||
        "project owner or memory steward" === normalized;
    }

  function isWizardState(value) {
        return !!(
          value &&
          value.schema === "uaix.memory-wizard.state.v1" &&
          value.fields &&
          typeof value.fields === "object" &&
          value.checks &&
          typeof value.checks === "object" &&
          typeof value.preset === "string" &&
          typeof value.output_mode === "string"
        );
      }

  function createWizardState(rootNode, payloadValue) {
        const fields = Object.create(null);
        const checks = Object.create(null);
        const selectedMode = rootNode.querySelector('input[name="uaix-memory-wizard-mode"]:checked');

        rootNode.querySelectorAll("[data-wizard-field]").forEach(function (node) {
          const name = node.getAttribute("data-wizard-field") || "";
          if (name) {
            fields[name] = String(node.value || "");
          }
        });
        rootNode.querySelectorAll("[data-wizard-check]").forEach(function (node) {
          const name = node.getAttribute("data-wizard-check") || "";
          if (name) {
            checks[name] = !!node.checked;
          }
        });

        return {
          schema: "uaix.memory-wizard.state.v1",
          version: String(payloadValue.version || "uai-ai-memory-wizard@3"),
          preset: String(payloadValue.default_bundle || ""),
          output_mode: selectedMode ? String(selectedMode.value || "copy") : "copy",
          fields: fields,
          checks: checks
        };
      }

  function captureWizardControl(node) {

        if (!isWizardState(s.wizardState) || !node) {
          throw new Error("AI Memory Wizard state is unavailable.");
        }

        const field = node.getAttribute("data-wizard-field") || "";
        const check = node.getAttribute("data-wizard-check") || "";
        if (field) {
          s.wizardState.fields[field] = String(node.value || "");
        }
        if (check) {
          s.wizardState.checks[check] = !!node.checked;
        }
      }

  function setPresetValue(value) {
        const selected = String(value || "");

        if (!isWizardState(s.wizardState)) {
          throw new Error("AI Memory Wizard state is unavailable.");
        }
        s.wizardState.preset = selected;
        if (s.preset) {
          s.preset.value = selected;
        }
      }

  function loadCompletePayload() {
        if ("catalog-ready" === s.payloadState) {
          return Promise.resolve(s.payload);
        }
        if (s.catalogPromise) {
          return s.catalogPromise;
        }
        if (!s.clientPayloadUrl || !window.UAIXHttp || typeof window.UAIXHttp.requestJson !== "function") {
          s.payloadState = "catalog-error";
          s.root.setAttribute("data-wizard-payload-state", "error");
          s.root.setAttribute("data-wizard-catalog-state", "error");
          s.setReviewExportsDisabled(true);
          s.starterFallbackStatus("Wizard configuration unavailable.", currentBundle());
          return Promise.resolve(null);
        }

        s.payloadState = "catalog-loading";
        s.root.setAttribute("data-wizard-payload-state", "catalog-loading");
        s.root.setAttribute("data-wizard-catalog-state", "loading");
        s.status("Loading Wizard configuration");
        s.catalogPromise = window.UAIXHttp.requestJson(s.clientPayloadUrl, {
          credentials: "same-origin",
          headers: { Accept: "application/json" },
          timeoutMs: 12000
        }).then(function (documentPayload) {
          const nextPayload = s.checkedClientPayload(documentPayload);
          if (!nextPayload || !s.setPayload(nextPayload)) {
            throw new Error("Wizard client payload integrity check failed");
          }
          s.renderSetupModes();
          s.renderGoals();
          if (!s.initialPickupState) {
            const deferredSetupMode = s.setupModeFromHash();
            if (deferredSetupMode) {
              applySetupMode(deferredSetupMode, false, true);
              if (s.setupUrlMemoryOptionForMode(deferredSetupMode) && window.history && window.history.replaceState) {
                window.history.replaceState(null, "", s.setupUrlFromControls());
              }
            } else if (s.initialSetupUrlSelection && s.initialSetupUrlSelection.explicit) {
              s.applySetupUrlSelection(s.initialSetupUrlSelection, false, false);
            }
          }
          s.render();
          if (s.initialReviewRequested) {
            s.requestReviewStep(true, s.activeStep);
          } else {
            s.status("Ready");
          }
          return nextPayload;
        }).catch(function () {
          s.catalogPromise = null;
          s.payloadState = "catalog-error";
          s.root.setAttribute("data-wizard-payload-state", "error");
          s.root.setAttribute("data-wizard-catalog-state", "error");
          s.setReviewExportsDisabled(true);
          s.starterFallbackStatus("Wizard configuration unavailable.", currentBundle());
          return null;
        });
        return s.catalogPromise;
      }

  function multiAgentWorkloads() {
        return Array.isArray(s.payload.multi_agent_workloads) ? s.payload.multi_agent_workloads.filter(function (workload) {
          return workload && workload.id;
        }) : [];
      }

  function multiAgentWorkloadById(id) {
        return multiAgentWorkloads().filter(function (workload) {
          return workload.id === id;
        })[0] || null;
      }

  function multiAgentWorkloadClass() {
        return oneLine(fieldValue("multi_agent_workload_class"));
      }

  function multiAgentWorkloadEnabled() {
        return !!multiAgentWorkloadById(multiAgentWorkloadClass());
      }

  function npcWorkloadEnabled() {
        return ["database_backed_npc_population", "hybrid_multi_agent_system"].indexOf(multiAgentWorkloadClass()) !== -1;
      }

  function swarmRuntimeEnabled() {
        return ["distributed_agent_swarm", "database_backed_npc_population", "hybrid_multi_agent_system"].indexOf(multiAgentWorkloadClass()) !== -1;
      }

  function requiredSurfacesForWorkload() {
        const workload = multiAgentWorkloadById(multiAgentWorkloadClass());

        return workload && Array.isArray(workload.required_surfaces) ? workload.required_surfaces.map(function (surface) {
          return String(surface || "");
        }).filter(Boolean) : [];
      }

  function surfaceLabel(id) {
        const labels = s.payload.multi_agent_surfaces && "object" === typeof s.payload.multi_agent_surfaces ? s.payload.multi_agent_surfaces : {};

        return s.uiPhrase(labels[id] || titleFromValue(id));
      }

  function parseJsonArray(value) {
        let parsed;

        try {
          parsed = JSON.parse(String(value || "[]"));
        } catch (error) {
          parsed = [];
        }

        return Array.isArray(parsed) ? parsed : [];
      }

  function jsonArrayField(name) {
        return parseJsonArray(fieldValue(name));
      }

  function setJsonArrayField(name, values) {
        setFieldValue(name, JSON.stringify(Array.isArray(values) ? values : []));
      }

  function splitConfiguredValues(value) {
        return String(value || "").split(/[\n,;]+/).map(function (item) {
          return oneLine(item);
        }).filter(Boolean);
      }

  function normalizeAgentRecord(record, index) {
        const source = record && "object" === typeof record ? record : {};

        return {
          logical_id: oneLine(source.logical_id),
          registered_name: oneLine(source.registered_name),
          display_label: oneLine(source.display_label),
          role: oneLine(source.role),
          responsibilities: paragraphValue(source.responsibilities, ""),
          credential_principal_ref: oneLine(source.credential_principal_ref),
          project_binding: oneLine(source.project_binding),
          read_scopes: oneLine(source.read_scopes),
          write_scopes: oneLine(source.write_scopes),
          branch_or_worktree: oneLine(source.branch_or_worktree),
          authority_flags: oneLine(source.authority_flags),
          order: index + 1
        };
      }

  function normalizeTaskRecord(record, index) {
        const source = record && "object" === typeof record ? record : {};

        return {
          task_id: oneLine(source.task_id),
          owner_logical_id: oneLine(source.owner_logical_id),
          write_scope: oneLine(source.write_scope),
          depends_on: oneLine(source.depends_on),
          branch_or_worktree: oneLine(source.branch_or_worktree),
          acceptance_evidence: paragraphValue(source.acceptance_evidence, ""),
          status: oneLine(source.status, "unclaimed"),
          order: index + 1
        };
      }

  function agentRoster() {
        return jsonArrayField("swarm_agent_roster_json").map(normalizeAgentRecord);
      }

  function workAllocation() {
        return jsonArrayField("swarm_work_allocation_json").map(normalizeTaskRecord);
      }

  function blankAgentRecord(index) {
        return normalizeAgentRecord({
          logical_id: "",
          registered_name: "",
          display_label: "",
          role: "",
          responsibilities: "",
          credential_principal_ref: "",
          project_binding: "",
          read_scopes: "",
          write_scopes: "",
          branch_or_worktree: "",
          authority_flags: ""
        }, index);
      }

  function blankTaskRecord(index) {
        return normalizeTaskRecord({
          task_id: "",
          owner_logical_id: "",
          write_scope: "",
          depends_on: "",
          branch_or_worktree: "",
          acceptance_evidence: "",
          status: "unclaimed"
        }, index);
      }

  function seedMultiAgentDefaults() {
        if (!multiAgentWorkloadEnabled() || s.multiAgentDefaultsSeeded) {
          return;
        }

        if (!agentRoster().length) {
          setJsonArrayField("swarm_agent_roster_json", [blankAgentRecord(0), blankAgentRecord(1)]);
        }

        if (!workAllocation().length) {
          setJsonArrayField("swarm_work_allocation_json", [blankTaskRecord(0)]);
        }

        s.multiAgentDefaultsSeeded = true;
        s.rosterRenderSignature = "";
        s.allocationRenderSignature = "";
      }

  function updateAgentRecord(index, field, value, options) {
        let records = agentRoster();

        if (!records[index]) {
          return;
        }

        records[index][field] = value;
        if (options && typeof options.responsibilities === "string") {
          records[index].responsibilities = options.responsibilities;
        }
        s.invalidateReview();
        records = records.map(normalizeAgentRecord);
        setJsonArrayField("swarm_agent_roster_json", records);
        s.rosterRenderSignature = fieldValue("swarm_agent_roster_json");
        s.render();
        s.scheduleDraftSave();
      }

  function updateTaskRecord(index, field, value) {
        let records = workAllocation();

        if (!records[index]) {
          return;
        }

        records[index][field] = value;
        records = records.map(normalizeTaskRecord);
        setJsonArrayField("swarm_work_allocation_json", records);
        s.allocationRenderSignature = fieldValue("swarm_work_allocation_json");
        s.render();
        s.scheduleDraftSave();
      }

  function mutateRepeater(name, action, index) {
        s.invalidateReview();
        let records = "agent" === name ? agentRoster() : workAllocation();
        const field = "agent" === name ? "swarm_agent_roster_json" : "swarm_work_allocation_json";
        let record;

        if ("add" === action) {
          records.push("agent" === name ? blankAgentRecord(records.length) : blankTaskRecord(records.length));
        } else if (index >= 0 && index < records.length) {
          if ("remove" === action) {
            records.splice(index, 1);
          } else if ("up" === action && index > 0) {
            record = records[index - 1];
            records[index - 1] = records[index];
            records[index] = record;
          } else if ("down" === action && index < records.length - 1) {
            record = records[index + 1];
            records[index + 1] = records[index];
            records[index] = record;
          }
        }

        records = records.map("agent" === name ? normalizeAgentRecord : normalizeTaskRecord);
        setJsonArrayField(field, records);
        s.multiAgentDefaultsSeeded = true;
        if ("agent" === name) {
          s.rosterRenderSignature = "";
        } else {
          s.allocationRenderSignature = "";
        }
        s.render();
        s.scheduleDraftSave();
      }

  function currentBundle() {
        const selected = s.wizardState.preset || s.payload.default_bundle;
        const match = s.bundles.filter(function (bundle) {
          return bundle.id === selected;
        })[0];

        return match || s.bundles[0] || null;
      }

  function fieldValue(name) {
        return isWizardState(s.wizardState) && Object.prototype.hasOwnProperty.call(s.wizardState.fields, name)
          ? s.wizardState.fields[name]
          : "";
      }

  function checkValue(name) {
        return !!(
          isWizardState(s.wizardState) &&
          Object.prototype.hasOwnProperty.call(s.wizardState.checks, name) &&
          s.wizardState.checks[name]
        );
      }

  function codingStandardProfiles() {
        return Array.isArray(s.payload.coding_standard_profiles) ? s.payload.coding_standard_profiles.filter(function (profile) {
          return profile && profile.id && profile.label;
        }) : [];
      }

  function codingStandardCheckName(profile) {
        return "coding_standard_profile_" + String(profile && profile.id ? profile.id : "");
      }

  function selectedCodingStandardProfiles() {
        return codingStandardProfiles().filter(function (profile) {
          return checkValue(codingStandardCheckName(profile));
        }).map(function (profile) {
          return {
            id: String(profile.id || ""),
            label: String(profile.label || ""),
            category: String(profile.category || ""),
            detect: String(profile.detect || ""),
            requirements: Array.isArray(profile.requirements) ? profile.requirements.map(function (item) {
              return String(item || "");
            }).filter(Boolean) : []
          };
        });
      }

  function packageFamilyId(bundle) {
        return String(bundle && bundle.package_family_id ? bundle.package_family_id : "project-developer-memory");
      }

  function packageFamilyName(bundle) {
        return String(bundle && bundle.package_family_name ? bundle.package_family_name : "Project / Developer Memory");
      }

  function isNonProjectBundle(bundle) {
        return "non-project-assistant-memory" === packageFamilyId(bundle);
      }

  function nonProjectUniversalRequiredFilePaths() {
        const paths = Array.isArray(s.payload.non_project_universal_required_files) ? s.payload.non_project_universal_required_files : [];

        if (paths.length) {
          const normalizedPaths = paths.map(function (path) {
            return String(path || "");
          }).filter(Boolean);

          pushUniquePath(normalizedPaths, ".uai/persona.uai");
          s.FORBIDDEN_ACTIVE_MEMORY_CATCH_ALL_PATHS.forEach(function (path) {
            const index = normalizedPaths.indexOf(path);

            if (index !== -1) {
              normalizedPaths.splice(index, 1);
            }
          });
          pushUniquePath(normalizedPaths, ".uai/startup-packet.uai");
          pushUniquePath(normalizedPaths, ".uai/progress.uai");
          return normalizedPaths;
        }

        return [
          memoryMaintenancePath(),
          identityFilePath(),
          worldContextFilePath(),
          ".uai/startup-packet.uai",
          ".uai/progress.uai",
          ".uai/persona.uai",
          ".uai/assistant-profile.uai",
          ".uai/relationship-boundary.uai",
          ".uai/user-preferences.uai",
          ".uai/privacy-boundary.uai",
          ".uai/memory-update-rules.uai",
          ".uai/receiver-brief.uai",
          ".uai/system-profile.uai",
          ".uai/exports/manifest.json",
          ".uai/exports/manifest-overlay.json",
          ".uai/exports/package-model.json",
          ".uai/exports/knowledge-graph.json",
          ".uai/exports/llms.uai",
          ".uai/exports/llms-full.uai",
          ".uai/archives/session-log.uai"
        ];
      }

  function requirementRules() {
        const source = s.payload.requirement_rules || {};
        const rules = {};
        const fallback = {
          coding_standards: {
            file_path: ".uai/coding-standards.uai",
            label: "Coding standards",
            required_label: s.wizardStrings[127],
            out_of_scope_reason: s.wizardStrings[128],
            signals: ["code_like_artifacts", "project_or_developer_profile"]
          },
          architecture: {
            file_path: ".uai/architecture.uai",
            label: "Architecture",
            required_label: s.wizardStrings[127],
            out_of_scope_reason: s.wizardStrings[129],
            signals: ["code_like_artifacts", "project_or_developer_profile"]
          },
          next_recursive_prompt: {
            file_path: nextRecursivePromptPath(),
            label: "Next recursive prompt",
            required_label: nextRecursivePromptRequirementRule(),
            out_of_scope_reason: nextRecursivePromptOutOfScopeRule(),
            signals: ["code_like_artifacts", "project_or_developer_profile"]
          },
          tool_permissions: {
            file_path: ".uai/tool-permissions.uai",
            label: "Tool permissions",
            required_label: s.wizardStrings[130],
            out_of_scope_reason: s.wizardStrings[131],
            signals: ["tools_connectors", "delegated_authority"]
          },
          credential_inventory: {
            file_path: s.CREDENTIAL_INVENTORY_PATH,
            label: "Credential inventory",
            required_label: s.wizardStrings[132],
            out_of_scope_reason: s.wizardStrings[133],
            signals: ["tools_connectors", "delegated_authority", "automation_workflows", "deployment_operations"]
          },
          contact_memory: {
            file_path: ".uai/contact-memory.uai",
            label: "Contact memory",
            required_label: s.wizardStrings[134],
            out_of_scope_reason: s.wizardStrings[135],
            signals: ["people_contacts"]
          },
          calendar_scheduling: {
            file_path: ".uai/calendar-and-scheduling.uai",
            label: "Calendar and scheduling",
            required_label: s.wizardStrings[136],
            out_of_scope_reason: s.wizardStrings[137],
            signals: ["calendar_scheduling"]
          },
          communication_style: {
            file_path: ".uai/communication-style.uai",
            label: "Communication style",
            required_label: s.wizardStrings[138],
            out_of_scope_reason: s.wizardStrings[139],
            signals: ["communication_style", "customer_context"]
          },
          tasks_commitments: {
            file_path: ".uai/tasks-and-commitments.uai",
            label: "Tasks and commitments",
            required_label: s.wizardStrings[140],
            out_of_scope_reason: s.wizardStrings[141],
            signals: ["tasks_commitments"]
          },
          routines_preferences: {
            file_path: ".uai/routines-and-preferences.uai",
            label: "Routines and preferences",
            required_label: s.wizardStrings[142],
            out_of_scope_reason: s.wizardStrings[143],
            signals: ["routines_preferences", "household_context"]
          },
          safety_support_boundary: {
            file_path: ".uai/safety-and-support-boundary.uai",
            label: "Safety and support boundary",
            required_label: s.wizardStrings[144],
            out_of_scope_reason: s.wizardStrings[145],
            signals: ["companion_support", "safety_support", "learning_goals"]
          },
          escalation_rules: {
            file_path: ".uai/escalation-rules.uai",
            label: "Escalation rules",
            required_label: s.wizardStrings[146],
            out_of_scope_reason: s.wizardStrings[147],
            signals: ["escalation", "customer_context"]
          },
          source_notes: {
            file_path: ".uai/source-notes.uai",
            label: "Source notes",
            required_label: s.wizardStrings[148],
            out_of_scope_reason: s.wizardStrings[149],
            signals: ["source_material", "file_intake", "learning_goals", "creative_style"]
          },
          redaction_review: {
            file_path: ".uai/redaction-review.uai",
            label: "Redaction review",
            required_label: s.wizardStrings[150],
            out_of_scope_reason: s.wizardStrings[151],
            signals: ["restricted_confidential", "external_share", "private_sensitive", "customer_context"]
          },
          long_term_memory: {
            file_path: ".uai/long-term-memory.uai",
            label: "Long-term semantic pointer ledger",
            required_label: s.wizardStrings[152],
            out_of_scope_reason: s.wizardStrings[153],
            signals: ["long_memory", "source_material"]
          },
          file_handoff: {
            file_path: ".uai/file-handoff.uai",
            label: "File handoff",
            required_label: "Required for Agent File Handoff packages",
            out_of_scope_reason: s.wizardStrings[154],
            signals: ["file_intake"]
          },
          public_facing_boundary: {
            file_path: ".uai/public-facing-boundary.uai",
            label: "Public-facing boundary",
            required_label: s.wizardStrings[155],
            out_of_scope_reason: s.wizardStrings[156],
            signals: ["public_facing", "customer_context"]
          }
        };

        if (Array.isArray(source)) {
          source.forEach(function (rule) {
            if (rule && rule.id) {
              rules[String(rule.id)] = rule;
            }
          });
        } else {
          Object.keys(source).forEach(function (key) {
            if (source[key] && source[key].file_path) {
              rules[key] = source[key];
            }
          });
        }

        Object.keys(fallback).forEach(function (key) {
          if (!rules[key]) {
            rules[key] = fallback[key];
          }
        });

        return rules;
      }

  function requirementSignalCheckMap() {
        return {
          signal_code_like_artifacts: "code_like_artifacts",
          signal_tools_connectors: "tools_connectors",
          signal_delegated_authority: "delegated_authority",
          signal_deployment_operations: "deployment_operations",
          signal_people_contacts: "people_contacts",
          signal_calendar_scheduling: "calendar_scheduling",
          signal_communication_style: "communication_style",
          signal_tasks_commitments: "tasks_commitments",
          signal_routines_preferences: "routines_preferences",
          signal_companion_support: "companion_support",
          signal_safety_support: "safety_support",
          signal_escalation: "escalation",
          signal_source_material: "source_material",
          signal_file_intake: "file_intake",
          signal_long_memory: "long_memory",
          signal_public_facing: "public_facing",
          signal_external_share: "external_share",
          signal_private_sensitive: "private_sensitive",
          signal_customer_context: "customer_context",
          signal_household_context: "household_context",
          signal_learning_goals: "learning_goals",
          signal_creative_style: "creative_style"
        };
      }

  function pushUniqueSignal(signals, id, source) {
        const value = String(id || "");

        if (!value || signals.filter(function (signal) {
          return signal && signal.id === value;
        }).length) {
          return;
        }

        signals.push({
          id: value,
          label: titleFromValue(value),
          source: source || "detected"
        });
      }

  function textImpliesCodeLikeArtifacts(text) {
        return /\b(code|plugin|theme|script|macro|automation|api|database|query|sql|schema|html|css|javascript|typescript|python|c#|\.net|php|wordpress|react|vue|angular|deploy|build|test|ci|workflow)\b/i.test(String(text || ""));
      }

  function detectedRequirementSignals(bundle) {
        const signals = [];
        const mode = s.setupModeById(s.activeSetupModeId);
        const text = [
          fieldValue("first_task"),
          fieldValue("success_evidence"),
          fieldValue("environment_discovery_prompt"),
          fieldValue("trust_boundary"),
          fieldValue("target_environment")
        ].join(" ");
        const map = requirementSignalCheckMap();
        const sensitivity = fieldValue("sensitivity");
        const audience = fieldValue("audience");

        if (!isNonProjectBundle(bundle)) {
          pushUniqueSignal(signals, "project_or_developer_profile", "selected-package-family");
          pushUniqueSignal(signals, "code_like_artifacts", "selected-package-family");
        }

        (Array.isArray(bundle && bundle.detected_requirement_signals) ? bundle.detected_requirement_signals : []).forEach(function (id) {
          pushUniqueSignal(signals, id, "selected-preset");
        });

        (Array.isArray(bundle && bundle.requirement_signals) ? bundle.requirement_signals : []).forEach(function (id) {
          pushUniqueSignal(signals, id, "selected-preset");
        });

        (mode && Array.isArray(mode.requirement_signals) ? mode.requirement_signals : []).forEach(function (id) {
          pushUniqueSignal(signals, id, "setup-mode");
        });

        Object.keys(map).forEach(function (check) {
          if (checkValue(check)) {
            pushUniqueSignal(signals, map[check], "declared-content");
          }
        });

        if (selectedCodingStandardProfiles().length || textImpliesCodeLikeArtifacts(text)) {
          pushUniqueSignal(signals, "code_like_artifacts", "detected-content");
        }

        if ("external-vendor" === audience) {
          pushUniqueSignal(signals, "external_share", "sharing-boundary");
        }

        if ("confidential" === sensitivity || "restricted" === sensitivity) {
          pushUniqueSignal(signals, "restricted_confidential", "sensitivity");
          pushUniqueSignal(signals, "private_sensitive", "sensitivity");
        }

        if ("public" === sensitivity) {
          pushUniqueSignal(signals, "public_facing", "sensitivity");
        }

        if (agentFileHandoffEnabled()) {
          pushUniqueSignal(signals, "file_intake", "declared-profile");
          pushUniqueSignal(signals, "source_material", "declared-profile");
        }

        if (llmWikiEnabled()) {
          pushUniqueSignal(signals, "long_memory", "declared-profile");
        }

        if (agentCommunicationEnabled() || capabilityAdaptiveEnabled()) {
          pushUniqueSignal(signals, "tools_connectors", "declared-capability");
        }

        return signals;
      }

  function signalIds(signals) {
        return (Array.isArray(signals) ? signals : []).map(function (signal) {
          return signal && signal.id ? String(signal.id) : "";
        }).filter(Boolean);
      }

  function codingStandardsRequiredForBundle(bundle, signals) {
        const ids = signalIds(signals);

        return !isNonProjectBundle(bundle) ||
          ids.indexOf("project_or_developer_profile") !== -1 ||
          ids.indexOf("code_like_artifacts") !== -1;
      }

  function nextRecursivePromptPath() {
        return ".uai/next-recursive-prompt.uai";
      }

  function nextRecursivePromptProfileId() {
        return "uaix.next-recursive-prompt.v1";
      }

  function nextRecursivePromptRequirementRule() {
        return s.wizardStrings[157];
      }

  function nextRecursivePromptOutOfScopeRule() {
        return s.wizardStrings[158];
      }

  function nextRecursivePromptRequiredForBundle(bundle, signals) {
        return codingStandardsRequiredForBundle(bundle, signals);
      }

  function personaProfileRequiredForBundle(bundle) {
        const packageAuthorities = packageRequiredAuthorityInputs();

        return checkValue("include_advanced_persona_profile")
          || s.personaSafetyOverlaySelected()
          || (Array.isArray(packageAuthorities) && packageAuthorities.length > 0)
          || isNonProjectBundle(bundle || currentBundle());
      }

  function advancedPersonaContract() {
        return s.payload && s.payload.advanced_persona_contract && "object" === typeof s.payload.advanced_persona_contract
          ? s.payload.advanced_persona_contract
          : {};
      }

  function advancedPersonaContractArray(field) {
        const contract = advancedPersonaContract();

        return Array.isArray(contract[field]) ? contract[field].slice() : [];
      }

  function advancedPersonaPackageAuthorityPolicy() {
        const policy = advancedPersonaContract().packageRequiredAuthorities;

        return policy && "object" === typeof policy ? policy : {};
      }

  function packageRequiredAuthorityInputs() {
        const source = String(fieldValue("persona_package_required_authorities_json") || "").trim();

        if (!source) {
          return [];
        }
        try {
          const parsed = JSON.parse(source);
          return Array.isArray(parsed) ? parsed : null;
        } catch (error) {
          return null;
        }
      }

  function packageRequiredAuthorityInputError() {
        const inputs = packageRequiredAuthorityInputs();
        const seenIds = {};
        const seenPaths = {};

        if (null === inputs) {
          return s.wizardStrings[159];
        }
        for (let index = 0; index < inputs.length; index += 1) {
          const item = inputs[index];
          const id = item && String(item.id || "");
          const path = item && String(item.packagePath || "");
          const allowedPrefixes = advancedPersonaPackageAuthorityPolicy().allowedPackagePathPrefixes || ["authorities/"];
          if (
            !item || "object" !== typeof item || Array.isArray(item)
            || !/^[a-z0-9][a-z0-9._-]{1,127}$/.test(id)
            || !String(item.label || "").trim()
            || !/^https?:\/\/[^\s]+$/.test(String(item.sourceUrl || ""))
            || !allowedPrefixes.some(function (prefix) { return path.indexOf(String(prefix)) === 0; })
            || path.indexOf("\\") !== -1
            || path.split("/").some(function (segment) { return !segment || segment === "." || segment === ".."; })
            || !/^[A-Za-z0-9!#$&^_.+-]+\/[A-Za-z0-9!#$&^_.+-]+$/.test(String(item.mediaType || ""))
            || "string" !== typeof item.content
            || seenIds[id]
            || seenPaths[path]
          ) {
            return s.wizardStrings[160];
          }
          seenIds[id] = true;
          seenPaths[path] = true;
        }
        return "";
      }

  function packageRequiredAuthorityRecords() {
        const validator = s.advancedPersonaValidatorApi();
        const inputs = packageRequiredAuthorityInputs();

        if (!Array.isArray(inputs) || packageRequiredAuthorityInputError()) {
          return [];
        }
        return inputs.map(function (item) {
          const content = String(item.content);
          const digest = validator && "function" === typeof validator.sha256Hex
            ? validator.sha256Hex(new TextEncoder().encode(content))
            : s.wizardStrings[161];

          return {
            metadata: {
              id: String(item.id),
              label: String(item.label),
              sourceUrl: String(item.sourceUrl),
              packagePath: String(item.packagePath),
              mediaType: String(item.mediaType),
              sha256: digest
            },
            content: content
          };
        });
      }

  function packageRequiredAuthorityMetadata() {
        return packageRequiredAuthorityRecords().map(function (record) {
          return record.metadata;
        });
      }

  function packageRequiredAuthorityDeclarationText() {
        const policy = advancedPersonaPackageAuthorityPolicy();

        return JSON.stringify({
          format: oneLine(policy.format, s.wizardStrings[162]),
          recordClass: oneLine(policy.recordClass, "package_authority"),
          canonicalContentSetExcluded: true,
          requiredStatus: oneLine(policy.requiredStatus, "configuration_specific_required"),
          packageRequiredAuthorities: packageRequiredAuthorityMetadata()
        }, null, 2) + "\n";
      }

  function advancedPersonaRequiredFilePaths() {
        return advancedPersonaContractArray("sourcePersonaFiles");
      }

  function advancedPersonaProfileRequiredFilePaths() {
        return advancedPersonaRequiredFilePaths();
      }

  function advancedPersonaEvidenceFilePaths() {
        return advancedPersonaContractArray("evidenceFiles");
      }

  function advancedPersonaPopulationStates() {
        return advancedPersonaContractArray("populationStates");
      }

  function advancedPersonaPopulationStateContract() {
        return s.wizardStrings[163]
          + advancedPersonaPopulationStates().join(", ")
          + s.wizardStrings[164];
      }

  function advancedPersonaSourceExcerptRefContract() {
        const referenceContract = advancedPersonaContract().sourceExcerptRefs || {};
        const acceptedForms = Array.isArray(referenceContract.acceptedForms) ? referenceContract.acceptedForms : [];

        return s.wizardStrings[165]
          + acceptedForms.join(", ")
          + s.wizardStrings[166];
      }

  function advancedPersonaDepthDimensionKeys() {
        return [
          "religion_worldview",
          "political_leaning",
          "sense_of_style",
          "sense_of_winter",
          "sense_of_spring_fall",
          "super_fashion_style",
          "jewelry_choices",
          "physical_appearance",
          "birth_age_generation",
          "romantic_orientation"
        ];
      }

  function advancedPersonaIdentityDimensions() {
        return [
          {
            key: "religion_worldview",
            label: "Religion / worldview",
            field: "persona_religion_worldview_depth",
            path: ".uai/personality/religion-worldview.uai",
            defaultDepth: 5
          },
          {
            key: "political_leaning",
            label: "Political leaning",
            field: "persona_political_leaning_depth",
            path: ".uai/personality/political-leaning.uai",
            defaultDepth: 3
          },
          {
            key: "sense_of_style",
            label: "Sense of style",
            field: "persona_sense_of_style_depth",
            path: ".uai/personality/sense-of-style.uai",
            defaultDepth: 5
          },
          {
            key: "sense_of_winter",
            label: "Winter style",
            field: "persona_sense_of_winter_depth",
            path: ".uai/personality/sense-of-winter.uai",
            defaultDepth: 0
          },
          {
            key: "sense_of_spring_fall",
            label: "Spring/fall style",
            field: "persona_sense_of_spring_fall_depth",
            path: ".uai/personality/sense-of-spring-fall.uai",
            defaultDepth: 0
          },
          {
            key: "super_fashion_style",
            label: "Super fashion/style",
            field: "persona_super_fashion_style_depth",
            path: ".uai/personality/super-fashion-style.uai",
            defaultDepth: 0
          },
          {
            key: "jewelry_choices",
            label: "Jewelry choices",
            field: "persona_jewelry_choices_depth",
            path: ".uai/personality/jewelry-choices.uai",
            defaultDepth: 0
          },
          {
            key: "physical_appearance",
            label: "Physical appearance",
            field: "persona_physical_appearance_depth",
            path: ".uai/personality/physical-appearance.uai",
            defaultDepth: 1
          },
          {
            key: "birth_age_generation",
            label: "Birth / age / generation",
            field: "persona_birth_age_generation_depth",
            path: ".uai/personality/birth-age-generation.uai",
            defaultDepth: 1
          },
          {
            key: "romantic_orientation",
            label: "Romantic orientation",
            field: "persona_romantic_orientation_depth",
            path: ".uai/personality/romantic-orientation.uai",
            defaultDepth: 1
          }
        ];
      }

  function personaDepthValue(value, fallback) {
        let parsed = parseInt(value, 10);

        if (Number.isNaN(parsed)) {
          parsed = parseInt(fallback, 10);
        }

        if (Number.isNaN(parsed)) {
          parsed = 0;
        }

        return Math.max(0, Math.min(10, parsed));
      }

  function advancedPersonaDimensionForPath(path) {
        return advancedPersonaIdentityDimensions().filter(function (dimension) {
          return dimension.path === path;
        })[0] || null;
      }

  function advancedPersonaIdentityDimensionValues() {
        return advancedPersonaIdentityDimensions().map(function (dimension) {
          const requiredStatus = dimension.requiredStatus || "profile_required";

          return {
            key: dimension.key,
            label: dimension.label,
            file: dimension.path,
            requested_depth_level_0_to_10: personaDepthValue(fieldValue(dimension.field), dimension.defaultDepth),
            depth_level_0_to_10: 0,
            disclosure_boundary: "not_disclosed",
            source_confidence: "unknown_or_unreviewed",
            required_status: requiredStatus,
            trigger_state: "not_triggered_required",
            materialized: true
          };
        });
      }

  function advancedPersonaPathRegistry() {
        let order = 10;
        const dimensionByPath = {};
        const registry = [];
        const recordClasses = advancedPersonaContract().recordClasses || {};
        const sourceRecordClass = oneLine(recordClasses.sourcePersona, "source_persona");
        const evidenceRecordClass = oneLine(recordClasses.personaEvidence, "persona_evidence");

        advancedPersonaIdentityDimensions().forEach(function (dimension) {
          dimensionByPath[dimension.path] = dimension;
        });

        advancedPersonaRequiredFilePaths().forEach(function (path) {
          const dimension = dimensionByPath[path] || null;
          const record = {
            logical_path: path,
            record_class: sourceRecordClass,
            role: "ai_instruction",
            required_status: "profile_required",
            trigger_state: "not_triggered_required",
            materialized: true,
            canonical_sort_order: order
          };

          if (dimension) {
            record.dimension_key = dimension.key;
            record.requested_depth_level_0_to_10 = personaDepthValue(fieldValue(dimension.field), dimension.defaultDepth);
            record.depth_level_0_to_10 = 0;
            record.source_confidence = "unknown_or_unreviewed";
            record.disclosure_boundary = "not_disclosed";
          }

          registry.push(record);
          order += 10;
        });

        advancedPersonaEvidenceFilePaths().forEach(function (path) {
          registry.push({
            logical_path: path,
            record_class: evidenceRecordClass,
            role: "evidence",
            required_status: "profile_required",
            trigger_state: "not_triggered_required",
            materialized: true,
            canonical_sort_order: order
          });
          order += 10;
        });

        [".uai/manifest.uaix.json", ".uai/exports/manifest.json", ".uai/exports/persona-storage-binding.json"].forEach(function (path) {
          registry.push({
            logical_path: path,
            record_class: "export_metadata",
            role: ".uai/manifest.uaix.json" === path ? "manifest" : "export",
            required_status: "configuration_specific_required",
            trigger_state: "not_triggered_required",
            materialized: true,
            canonical_sort_order: order
          });
          order += 10;
        });

        const authorityPolicy = advancedPersonaPackageAuthorityPolicy();
        const authorityRecords = packageRequiredAuthorityRecords();
        if (authorityRecords.length) {
          [oneLine(authorityPolicy.declarationPath, s.wizardStrings[167])].concat(
            authorityRecords.map(function (record) { return record.metadata.packagePath; })
          ).forEach(function (path) {
            registry.push({
              logical_path: path,
              record_class: oneLine(authorityPolicy.recordClass, "package_authority"),
              role: path.indexOf(".uai/exports/") === 0 ? "export" : "evidence",
              required_status: oneLine(authorityPolicy.requiredStatus, "configuration_specific_required"),
              trigger_state: "trigger_true_materialized",
              materialized: true,
              canonical_sort_order: order
            });
            order += 10;
          });
        }

        const receiverPolicy = s.advancedPersonaReceiverPolicy();
        const receiverProjectionEnabled = "chatbot-personality-pack" === packageTargetValue(fieldValue);
        [
          oneLine(receiverPolicy.supportRecordPath, ".uai/exports/persona-receiver-binding.json"),
          oneLine(receiverPolicy.instructionEntrypoint, s.wizardStrings[168]),
          oneLine(receiverPolicy.installGuidePath, "receiver/generic-chatbot/install.txt")
        ].forEach(function (path) {
          registry.push({
            logical_path: path,
            record_class: oneLine(receiverPolicy.recordClass, "receiver_projection"),
            role: path.slice(-5) === ".json" ? "export" : "ai_instruction",
            required_status: "configuration_specific_required",
            trigger_state: receiverProjectionEnabled ? "trigger_true_materialized" : "trigger_false_out_of_scope",
            materialized: receiverProjectionEnabled,
            canonical_sort_order: order
          });
          order += 10;
        });

        registry.push({
          logical_path: s.personaSafetyOverlayPath(),
          record_class: oneLine(receiverPolicy.recordClass, "receiver_projection"),
          role: "ai_instruction",
          required_status: s.personaSafetyOverlaySelected() ? s.wizardStrings[169] : "out_of_scope_for_realism_first_export_profile",
          trigger_state: s.personaSafetyOverlaySelected() ? "trigger_true_materialized" : "trigger_false_out_of_scope",
          materialized: s.personaSafetyOverlaySelected(),
          canonical_sort_order: order
        });

        return registry;
      }

  function generatedFilePolicyPathFields(paths) {
        return {
          generated_persona_file: paths.indexOf(".uai/persona.uai") !== -1 ? ".uai/persona.uai" : "",
          generated_assistant_profile_file: paths.indexOf(".uai/assistant-profile.uai") !== -1 ? ".uai/assistant-profile.uai" : "",
          generated_relationship_boundary_file: paths.indexOf(".uai/relationship-boundary.uai") !== -1 ? ".uai/relationship-boundary.uai" : "",
          generated_user_preferences_file: paths.indexOf(".uai/user-preferences.uai") !== -1 ? ".uai/user-preferences.uai" : "",
          generated_privacy_boundary_file: paths.indexOf(".uai/privacy-boundary.uai") !== -1 ? ".uai/privacy-boundary.uai" : "",
          generated_memory_update_rules_file: paths.indexOf(".uai/memory-update-rules.uai") !== -1 ? ".uai/memory-update-rules.uai" : "",
          generated_tool_permissions_file: paths.indexOf(".uai/tool-permissions.uai") !== -1 ? ".uai/tool-permissions.uai" : "",
          generated_credential_inventory_file: paths.indexOf(s.CREDENTIAL_INVENTORY_PATH) !== -1 ? s.CREDENTIAL_INVENTORY_PATH : "",
          generated_contact_memory_file: paths.indexOf(".uai/contact-memory.uai") !== -1 ? ".uai/contact-memory.uai" : "",
          generated_calendar_and_scheduling_file: paths.indexOf(".uai/calendar-and-scheduling.uai") !== -1 ? ".uai/calendar-and-scheduling.uai" : "",
          generated_communication_style_file: paths.indexOf(".uai/communication-style.uai") !== -1 ? ".uai/communication-style.uai" : "",
          generated_tasks_and_commitments_file: paths.indexOf(".uai/tasks-and-commitments.uai") !== -1 ? ".uai/tasks-and-commitments.uai" : "",
          generated_routines_and_preferences_file: paths.indexOf(".uai/routines-and-preferences.uai") !== -1 ? ".uai/routines-and-preferences.uai" : "",
          generated_safety_and_support_boundary_file: paths.indexOf(".uai/safety-and-support-boundary.uai") !== -1 ? ".uai/safety-and-support-boundary.uai" : "",
          generated_escalation_rules_file: paths.indexOf(".uai/escalation-rules.uai") !== -1 ? ".uai/escalation-rules.uai" : "",
          generated_source_notes_file: paths.indexOf(".uai/source-notes.uai") !== -1 ? ".uai/source-notes.uai" : "",
          generated_redaction_review_file: paths.indexOf(".uai/redaction-review.uai") !== -1 ? ".uai/redaction-review.uai" : "",
          generated_public_facing_boundary_file: paths.indexOf(".uai/public-facing-boundary.uai") !== -1 ? ".uai/public-facing-boundary.uai" : "",
          generated_next_recursive_prompt_file: paths.indexOf(nextRecursivePromptPath()) !== -1 ? nextRecursivePromptPath() : ""
        };
      }

  function codingStandardProfileLabels(profiles) {
        return (Array.isArray(profiles) ? profiles : []).map(function (profile) {
          return profile && profile.label ? String(profile.label) : "";
        }).filter(Boolean);
      }

  function codingStandardProfileSummary(profiles) {
        const labels = codingStandardProfileLabels(profiles);

        return labels.length ? labels.join(", ") : s.wizardStrings[170];
      }

  function codingStandardProfileRequirementLines(profiles) {
        const lines = [];

        (Array.isArray(profiles) ? profiles : []).forEach(function (profile) {
          const requirements = Array.isArray(profile.requirements) ? profile.requirements : [];

          if (!profile || !profile.label) {
            return;
          }

          lines.push("- " + profile.label + ": " + (requirements.length ? requirements.join(" ") : s.wizardStrings[171]));
        });

        if (!lines.length) {
          lines.push(s.wizardStrings[172]);
        }

        return lines;
      }

  function llmWikiEnabled() {
        const storageMode = normalizeLongTermStorageMode(fieldValue("long_term_memory_storage_mode"));

        return checkValue("include_llm_wiki_plan") ||
          isWikiArchitecture(fieldValue("memory_architecture")) ||
          "llm_wiki" === storageMode ||
          "hybrid" === storageMode;
      }

  function longTermMemoryStorageMode() {
        const mode = normalizeLongTermStorageMode(fieldValue("long_term_memory_storage_mode"));
        const architecture = fieldValue("memory_architecture");

        if ("none" === mode && isLocalDocsArchitecture(architecture)) {
          return "local_docs";
        }

        if ("none" === mode && isMatmArchitecture(architecture)) {
          return "matm";
        }

        if ("none" === mode && llmWikiEnabled()) {
          return "archive-backed-wiki" === architecture ? "uai_archives" : "llm_wiki";
        }

        if ("none" === mode && checkValue("signal_long_memory")) {
          return "local_docs";
        }

        return mode;
      }

  function longTermPointerLedgerEnabled() {
        return "none" !== longTermMemoryStorageMode() || llmWikiEnabled() || checkValue("signal_long_memory");
      }

  function longTermPointerLedgerRequirement() {
        return s.wizardStrings[173];
      }

  function longTermPointerLedgerOutOfScope() {
        return s.wizardStrings[174];
      }

  function agentFileHandoffEnabled() {
        return checkValue("include_agent_file_handoff");
      }

  function workingLoopEnabled() {
        return checkValue("include_working_loop");
      }

  function followGoalsEnabled() {
        return checkValue("include_follow_goals");
      }

  function followGoalExportJsonEnabled() {
        return followGoalsEnabled();
      }

  function visibleNextPromptUsesGoalMode(overlay) {
        const policy = overlay && overlay.next_recursive_prompt_policy ? overlay.next_recursive_prompt_policy : {};
        const followGoal = overlay && overlay.follow_goal ? overlay.follow_goal : {};

        return !!(
          policy.goal_prompt_requested ||
          policy.goal_origin ||
          policy.last_prompt_was_goal ||
          followGoal.goal_prompt_requested ||
          followGoal.next_prompt_mode === "goal" ||
          (overlay && overlay.current_prompt_origin === "goal")
        );
      }

  function followGoalMode(value) {
        const mode = String(value || fieldValue("follow_goal_mode") || "both");

        if (["codex-goal", "responses-prompt", "both"].indexOf(mode) !== -1) {
          return mode;
        }

        return "both";
      }

  function followGoalModeLabel(value) {
        const mode = followGoalMode(value);

        if ("codex-goal" === mode) {
          return "Codex Goal mode only";
        }

        if ("responses-prompt" === mode) {
          return "OpenAI structured prompt block only";
        }

        return s.wizardStrings[175];
      }

  function splitLines(value) {
        return String(value || "")
          .replace(/\r\n/g, "\n")
          .replace(/\r/g, "\n")
          .split(/\n|;/)
          .map(function (item) {
            return oneLine(item);
          })
          .filter(Boolean);
      }

  function followGoalReferences() {
        let references = splitLines(fieldValue("follow_goal_references"));

        if (!references.length) {
          references = [
            ".uai/startup-packet.uai",
            ".uai/receiver-brief.uai",
            ".uai/constraints.uai",
            ".uai/test-plan.uai",
            ".uai/progress.uai"
          ];
        }

        return references.map(function (line) {
          const parts = line.split("|").map(function (part) {
            return oneLine(part);
          }).filter(Boolean);
          const path = parts[0] || line;

          return {
            path: path,
            reason: parts[1] || followGoalReferenceReason(path)
          };
        });
      }

  function followGoalReferenceReason(path) {
        const value = String(path || "");

        if (value.indexOf("startup-packet") !== -1) {
          return "Startup read order and setup boundary";
        }

        if (value.indexOf("receiver-brief") !== -1) {
          return s.wizardStrings[176];
        }

        if (value.indexOf("constraints") !== -1) {
          return s.wizardStrings[177];
        }

        if (value.indexOf("test-plan") !== -1) {
          return "Verification route and acceptance checks";
        }

        if (value.indexOf("progress") !== -1) {
          return "Reviewed status and writeback evidence";
        }

        return "Supporting UAIX context";
      }

  function followGoalGoalText() {
        return paragraphValue(fieldValue("follow_goal_text"), "");
      }

  function followGoalSuccessCriteria(defaultEvidence) {
        let criteria = splitLines(fieldValue("follow_goal_success_criteria"));

        if (!criteria.length && defaultEvidence) {
          criteria = [oneLine(defaultEvidence)];
        }

        return criteria;
      }

  function followGoalConstraints(defaultBoundary) {
        let constraints = splitLines(fieldValue("follow_goal_constraints"));

        if (!constraints.length) {
          constraints = [
            s.wizardStrings[178],
            s.wizardStrings[179],
            s.wizardStrings[180]
          ];
        }

        if (defaultBoundary) {
          constraints.push(oneLine(defaultBoundary));
        }

        return constraints.filter(Boolean);
      }

  function followGoalVerification(defaultEvidence) {
        let verification = splitLines(fieldValue("follow_goal_verification"));

        if (!verification.length) {
          verification = [
            oneLine(defaultEvidence, s.wizardStrings[181]),
            s.wizardStrings[182]
          ];
        }

        return verification;
      }

  function followGoalCodexCommand(goal) {
        const text = oneLine(goal.goal_text, s.wizardStrings[183]);

        return "/goal " + text;
      }

  function followGoalResponsesPrompt(goal) {
        const lines = [
          s.wizardStrings[184],
          "",
          "# Goal",
          oneLine(goal.goal_text, s.wizardStrings[183]),
          "",
          "# Success criteria"
        ];

        goal.success_criteria.forEach(function (item) {
          lines.push("- " + item);
        });

        lines.push("", "# Constraints");
        goal.constraints.forEach(function (item) {
          lines.push("- " + item);
        });

        lines.push("", "# References");
        goal.references.forEach(function (item) {
          lines.push("- " + item.path + ": " + item.reason);
        });

        lines.push(
          "",
          "# Verification",
          goal.verification.map(function (item) {
            return "- " + item;
          }).join("\n"),
          "",
          "# Stop rules",
          s.wizardStrings[185],
          s.wizardStrings[186],
          "",
          "# Completion handoff",
          s.wizardStrings[187],
          s.wizardStrings[188],
          s.wizardStrings[189]
        );

        return lines.join("\n");
      }

  function followGoalSuggestedNextGoalTemplate(goal) {
        const goalText = oneLine(goal && goal.goal_text, s.wizardStrings[190]);

        return [
          "Suggested Next /goal Prompt:",
          "",
          "/goal Continue from the accepted outcome of: " + goalText,
          "",
          s.wizardStrings[191] + goalText,
          s.wizardStrings[192],
          s.wizardStrings[193],
          s.wizardStrings[194],
          "",
          "Work items:",
          s.wizardStrings[195],
          s.wizardStrings[196],
          s.wizardStrings[197],
          s.wizardStrings[198],
          "",
          "Feature/improvement focus:",
          s.wizardStrings[199],
          s.wizardStrings[200],
          "",
          "Code/source changes:",
          s.wizardStrings[201],
          s.wizardStrings[202],
          "",
          "Automated tests/checks:",
          s.wizardStrings[203],
          s.wizardStrings[204],
          "",
          s.wizardStrings[205],
          s.wizardStrings[206],
          s.wizardStrings[207]
        ].join("\n");
      }

  function buildFollowGoalOverlay(bundle, overlaySeed) {
        const enabled = followGoalsEnabled();
        const mode = followGoalMode();
        const statusValue = fieldValue("follow_goal_status") || "active";
        const boundary = fieldValue("trust_boundary");
        const goal = {
          profile: "uaix.follow-goal.v1",
          enabled: enabled,
          mode: mode,
          mode_label: followGoalModeLabel(mode),
          runtime_scope: fieldValue("follow_goal_runtime_scope") || "thread_only",
          status: statusValue,
          plan_first: checkValue("follow_goal_plan_first"),
          export_json: followGoalExportJsonEnabled(),
          generated_file: enabled && followGoalExportJsonEnabled() ? ".uai/exports/follow-goal.json" : "",
          configuration_required_files: enabled ? [
            ".uai/exports/follow-goal.json"
          ] : [],
          configuration_required_rule: enabled ? s.wizardStrings[208] : s.wizardStrings[209],
          source_of_truth: [
            ".uai/startup-packet.uai",
            ".uai/receiver-brief.uai",
            ".uai/constraints.uai",
            ".uai/test-plan.uai",
            ".uai/progress.uai"
          ],
          goal_text: followGoalGoalText(),
          success_criteria: followGoalSuccessCriteria(fieldValue("success_evidence")),
          constraints: followGoalConstraints(boundary),
          verification: followGoalVerification(fieldValue("success_evidence")),
          references: followGoalReferences(),
          pause_reason: "paused" === statusValue ? paragraphValue(fieldValue("follow_goal_pause_reason"), "") : "",
          resume_condition: "paused" === statusValue ? paragraphValue(fieldValue("follow_goal_resume_condition"), "") : "",
          completion_handoff_rule: s.wizardStrings[210],
          suggested_next_goal_requirements: [
            "context",
            "objective",
            "scope",
            "hard boundaries",
            "work items",
            "Feature/improvement focus",
            "Code/source changes",
            "Automated tests/checks",
            "verification plan",
            "done criteria",
            "final response requirements"
          ],
          support_boundary: s.wizardStrings[211],
          writeback_policy: s.wizardStrings[212],
          non_claims: [
            "official OpenAI adapter",
            "hosted importer",
            "native Responses API goal field",
            "runtime orchestrator",
            "repository writer",
            "SDK or CLI",
            "certification or endorsement"
          ]
        };

        goal.codex_goal_command = enabled && ("codex-goal" === mode || "both" === mode) ? followGoalCodexCommand(goal) : "";
        goal.responses_prompt_block = enabled && ("responses-prompt" === mode || "both" === mode) ? followGoalResponsesPrompt(goal) : "";
        goal.suggested_next_goal_template = enabled ? followGoalSuggestedNextGoalTemplate(goal) : "";
        goal.package_slug = overlaySeed && overlaySeed.package_slug ? overlaySeed.package_slug : packageSlug();
        goal.bundle_id = bundle && bundle.id ? bundle.id : "";

        return goal;
      }

  function hierarchicalGoalMemoryEnabled() {
        return checkValue("include_hierarchical_goal_memory");
      }

  function hierarchicalGoalMemoryFilePaths() {
        return [
          ".uai/hierarchical-goal-memory.uai",
          ".uai/exports/hierarchical-goal-memory.json"
        ];
      }

  function hierarchicalGoalMemorySourceFiles() {
        const sources = splitLines(fieldValue("hierarchical_goal_source_files"));

        if (sources.length) {
          return sources;
        }

        return [
          ".uai/progress.uai",
          ".uai/constraints.uai",
          ".uai/report-synthesis.uai",
          ".uai/test-plan.uai",
          ".uai/next-recursive-prompt.uai",
          "agent-file-handoff/Content/",
          "agent-file-handoff/Improvement/"
        ];
      }

  function hierarchicalGoalMemoryReviewPolicy() {
        return paragraphValue(fieldValue("hierarchical_goal_review_policy"), s.wizardStrings[213]);
      }

  function hierarchicalGoalMemoryContextPackTarget() {
        return oneLine(fieldValue("hierarchical_goal_context_pack_target"), ".uai/exports/context-pack.json");
      }

  function buildHierarchicalGoalMemoryOverlay(bundle, overlaySeed) {
        const enabled = hierarchicalGoalMemoryEnabled();

        return {
          profile: "uaix.hierarchical-goal-memory.export.v1",
          enabled: enabled,
          guide_url: s.wizardStrings[214],
          package_slug: overlaySeed && overlaySeed.package_slug ? overlaySeed.package_slug : packageSlug(),
          bundle_id: bundle && bundle.id ? bundle.id : "",
          generated_at_utc: enabled ? s.wizardNowIso() : "",
          generated_files: enabled ? hierarchicalGoalMemoryFilePaths() : [],
          source_authority: "source_file_canonical",
          source_files_to_review: hierarchicalGoalMemorySourceFiles(),
          context_pack_target: hierarchicalGoalMemoryContextPackTarget(),
          review_policy: hierarchicalGoalMemoryReviewPolicy(),
          first_party_terms: [
            "Hierarchical Goal Memory",
            "Subgoal Folding",
            "Folded Record",
            "Derived Memory Hierarchy",
            "Bounded Evidence Retrieval",
            "Review-Gated Promotion",
            "Fresh-Context Review",
            "Coordinator/Worker Handoff",
            "Context Pack",
            "Source-File Canonical",
            "Derived Projection",
            "Evidence-Linked Summary"
          ],
          existing_packet_families: [
            "uai.agent.task-status.v1",
            "uai.agent.blocker.v1",
            "uai.agent.handoff.v1",
            "uai.agent.memory-proposal.v1",
            "uai.agent.final-report.v1"
          ],
          folded_record_required_fields: [
            "current_subgoal",
            "utc_timestamp",
            "files_changed",
            "completed_work",
            "folded_record",
            "remaining_work",
            "blockers",
            "tests_run_or_skipped",
            "exact_next_action",
            "proposed_memory_updates"
          ],
          checkpoint_template: {
            current_subgoal: "<subgoal id and title>",
            utc_timestamp: "<current UTC ISO-8601>",
            files_changed: "<paths or no-change evidence>",
            completed_work: "<accepted outcome>",
            folded_record: "<compact source-linked summary>",
            remaining_work: "<next bounded work items>",
            blockers: "<none or exact blocker>",
            tests_run_or_skipped: "<commands, skipped reasons, residual risk>",
            exact_next_action: "<one action>",
            proposed_memory_updates: "<review-gated targets>"
          },
          context_pack_policy: s.wizardStrings[215],
          bounded_evidence_retrieval_policy: s.wizardStrings[216],
          writeback_policy: s.wizardStrings[217],
          non_claims: [
            "hosted runtime",
            "scheduler",
            "memory database",
            "graph database",
            "vector database",
            "hosted retrieval",
            "public write API",
            "MCP server",
            "SDK or CLI",
            "automatic repository writer",
            "hosted importer",
            "automatic sync",
            "certification or endorsement",
            "new UAI-1 core envelope"
          ]
        };
      }

  function agentCommunicationEnabled() {
        const mode = s.setupModeById(s.activeSetupModeId);

        return checkValue("include_agent_communication") || "multi-agent-communication" === s.activeSetupModeId || !!(mode && mode.include_agent_communication);
      }

  function capabilityAdaptiveEnabled() {
        const mode = s.setupModeById(s.activeSetupModeId);

        return !!(mode && mode.include_capability_adaptive);
      }

  function agentCommunicationDisclaimer() {
        return s.wizardStrings[218] + agentCommunicationSupportBoundary();
      }

  function agentCommunicationSupportBoundary() {
        return s.wizardStrings[219];
      }

  function capabilityAdaptiveCarcinusBoundary() {
        return s.wizardStrings[220];
      }

  function capabilityAdaptiveLocalEndPointBoundary() {
        return s.wizardStrings[221];
      }

  function agentCommunicationFilePaths() {
        return [
          ".uai/agent-identity.uai",
          ".uai/communication-rules.uai",
          ".uai/meeting-packet.uai",
          ".uai/relay-packet.uai",
          ".uai/memory-proposal-rules.uai",
          ".uai/final-report-template.uai",
          ".uai/capability-statement.uai",
          ".uai/idempotency-policy.uai",
          ".uai/correlation-policy.uai",
          ".uai/handoff-policy.uai",
          ".uai/blocker-policy.uai",
          ".uai/conformance-summary.uai"
        ];
      }

  function agentCommunicationProfileIds() {
        return [
          "uai.agent.message.v1",
          "uai.agent.ack.v1",
          "uai.agent.task-status.v1",
          "uai.agent.blocker.v1",
          "uai.agent.memory-proposal.v1",
          "uai.agent.handoff.v1",
          "uai.agent.final-report.v1",
          "uai.agent.correction.v1"
        ];
      }

  function capabilityAdaptiveProfileIds(_overlay) {
        const mode = s.setupModeById(s.activeSetupModeId);
        const fromMode = mode && Array.isArray(mode.capability_profiles) ? mode.capability_profiles : [];

        if (fromMode.length) {
          return fromMode.map(function (profileId) {
            return String(profileId || "");
          }).filter(Boolean);
        }

        return [
          "uai.capability.profile.v1",
          "uai.capability.negotiation.v1",
          "uai.client.limited-browser.v1",
          "uai.client.structured-fetch.v1",
          "uai.client.browser-assisted.v1",
          "uai.client.tool-agent.v1",
          "uai.client.workflow-agent.v1",
          "uai.client.multi-agent-runtime.v1",
          "uai.client.audited-agent-system.v1"
        ];
      }

  function capabilityAdaptivePack() {
        const mode = s.setupModeById(s.activeSetupModeId);

        return mode && mode.capability_pack ? String(mode.capability_pack) : "full-capability-adaptive";
      }

  function capabilityAdaptiveLevel() {
        const mode = s.setupModeById(s.activeSetupModeId);

        return mode && mode.capability_level ? String(mode.capability_level) : "L0-L6";
      }

  function capabilityAdaptiveFilePaths() {
        return [
          ".uai/uaix-capabilities.json",
          ".uai/uaix-discovery.json",
          ".uai/agent-executability-matrix.json",
          ".uai/capability-profile.uai",
          ".uai/fallback-notes.uai",
          ".uai/trust-evidence-policy.uai",
          ".uai/agent-consent-boundaries.uai",
          ".uai/handoff-template.uai",
          ".uai/memory-proposal-template.uai",
          ".uai/capability-final-report-template.uai"
        ];
      }

  function agentExecutabilityMatrix() {
        return {
          model: "uaix.agent_executability_matrix.v1",
          public_spec: s.wizardStrings[222],
          purpose: s.wizardStrings[223],
          levels: [
            { level: "L0", name: "read-only route discovery", required_path: s.wizardStrings[224] },
            { level: "L1", name: "machine-readable manifest/schema discovery", required_path: s.wizardStrings[225] },
            { level: "L2", name: "browser-open plus form submission", required_path: s.wizardStrings[226] },
            { level: "L3", name: "structured HTTP JSON POST", required_path: s.wizardStrings[227] },
            { level: "L4", name: "authenticated owned mutation", required_path: s.wizardStrings[228] },
            { level: "L5", name: "restore/readback verification", required_path: s.wizardStrings[229] },
            { level: "L6", name: "multi-agent handoff/reporting", required_path: s.wizardStrings[230] },
            { level: "L7", name: "site-specific capability negotiation", required_path: s.wizardStrings[231] }
          ],
          route_record_required_fields: [
            "highest_supported_path",
            "lowest_safe_fallback",
            "method",
            "content_type",
            "side_effect_status",
            "fetch_execution_class",
            "required_fields",
            "result_url_field",
            "restore_readback_url_field",
            "write_credential_response_path",
            "browser_form_equivalent",
            "get_safety",
            "post_blocked_fallback",
            "live_get_blocked_fallback",
            "mcp_unavailable_fallback",
            "auth_unavailable_fallback",
            "tool_unavailable_fallback",
            "human_review_url",
            "no_op_behavior"
          ],
          validation_warnings: [
            s.wizardStrings[232],
            s.wizardStrings[233],
            s.wizardStrings[234],
            s.wizardStrings[235],
            s.wizardStrings[236],
            s.wizardStrings[237],
            s.wizardStrings[238]
          ]
        };
      }

  function safetyAnchorSpecLabel() {
        return "UAI-1 / UAI V1.0 current launch baseline";
      }

  function memoryMaintenancePath() {
        return ".uai/memory-maintenance.uai";
      }

  function identityFilePath() {
        return ".uai/identity.uai";
      }

  function worldContextFilePath() {
        return ".uai/world-context.uai";
      }

  function safetyAnchorTotemPath() {
        return ".uai/totem.uai";
      }

  function safetyAnchorTabooPath() {
        return ".uai/taboo.uai";
      }

  function safetyAnchorTalismanPath() {
        return ".uai/talisman.uai";
      }

  function safetyAnchorFilePaths(totemEnabled, tabooEnabled, talismanEnabled) {
        const paths = [];

        if (totemEnabled) {
          paths.push(safetyAnchorTotemPath());
        }

        if (tabooEnabled) {
          paths.push(safetyAnchorTabooPath());
        }

        if (talismanEnabled !== false) {
          paths.push(safetyAnchorTalismanPath());
        }

        return paths;
      }

  function protectedPathGuards() {
        return [];
      }

  function guardrailAnchorPaths() {
        return [{
          path: safetyAnchorTotemPath(),
          aliases: ["totem.uai"],
          presence: "required",
          agent_default: "read_and_obey",
          read: true,
          obey: true,
          include_in_package: true,
          include_in_export: true,
          validate: true,
          modify: false,
          change_requires: "explicit_human_artifact_and_operation_order",
          purpose: s.wizardStrings[239]
        }, {
          path: safetyAnchorTabooPath(),
          aliases: ["taboo.uai"],
          presence: "required",
          agent_default: "read_and_obey",
          read: true,
          obey: true,
          include_in_package: true,
          include_in_export: true,
          validate: true,
          modify: false,
          change_requires: "explicit_human_artifact_and_operation_order",
          purpose: s.wizardStrings[240]
        }, {
          path: safetyAnchorTalismanPath(),
          aliases: ["talisman.uai"],
          presence: "required",
          agent_default: "read_and_obey",
          read: true,
          obey: true,
          include_in_package: true,
          include_in_export: true,
          validate: true,
          modify: false,
          change_requires: "explicit_human_artifact_and_operation_order",
          purpose: s.wizardStrings[241]
        }];
      }

  function launchBaselineFilePaths(bundle) {
        const selected = bundle || currentBundle();

        if (isNonProjectBundle(selected)) {
          return nonProjectUniversalRequiredFilePaths();
        }

        return [
          memoryMaintenancePath(),
          identityFilePath(),
          worldContextFilePath(),
          safetyAnchorTotemPath(),
          safetyAnchorTabooPath(),
          safetyAnchorTalismanPath(),
          ".uai/startup-packet.uai",
          ".uai/progress.uai"
        ];
      }

  function safetyAnchorBoundaryNote(bundle) {
        if (isNonProjectBundle(bundle || currentBundle())) {
          return s.wizardStrings[242];
        }

        return s.wizardStrings[243];
      }

  function safetyAnchorNoOpRule() {
        return s.wizardStrings[244];
      }

  function safetyAnchorReadOrder(bundle) {
        const selected = bundle || currentBundle();
        let order = [
          "AGENTS.md or root instruction file",
          ".uai/readme.human or README_FOR_HUMANS.md",
          memoryMaintenancePath(),
          ".uai/identity.uai",
          ".uai/world-context.uai",
          ".uai/totem.uai",
          ".uai/taboo.uai",
          ".uai/talisman.uai",
          s.wizardStrings[245],
          ".uai/startup-packet.uai",
          ".uai/progress.uai"
        ];

        if (isNonProjectBundle(selected)) {
          order = order.concat([
            ".uai/persona.uai",
            ".uai/assistant-profile.uai",
            ".uai/relationship-boundary.uai",
            ".uai/user-preferences.uai",
            ".uai/privacy-boundary.uai",
            ".uai/memory-update-rules.uai"
          ]);

          order = order.concat(advancedPersonaRequiredFilePaths()).concat(advancedPersonaEvidenceFilePaths());
        }

        if (codingStandardsRequiredForBundle(selected, detectedRequirementSignals(selected))) {
          order.push(".uai/coding-standards.uai");
          order.push(".uai/architecture.uai");
          order.push(nextRecursivePromptPath());
        }

        return order.concat([
          ".uai/system-profile.uai",
          ".uai/startup-packet.uai",
          ".uai/receiver-brief.uai",
          ".uai/exports/manifest.json",
          ".uai/exports/manifest-overlay.json",
          ".uai/exports/package-model.json",
          s.wizardStrings[246],
          s.wizardStrings[247],
          s.wizardStrings[248]
        ]);
      }

  function safetyAnchorReadOrderLines(prefix, bundle) {
        return safetyAnchorReadOrder(bundle).map(function (item, index) {
          return (prefix || "") + String(index + 1) + ". " + item;
        });
      }

  function universalRequiredFilePaths(bundle) {
        return launchBaselineFilePaths(bundle || currentBundle());
      }

  function packageFileSetPolicy(wikiEnabled, fileHandoffEnabled, communicationEnabled, capabilityEnabled, bundle, longTermEnabled) {
        const selectedBundle = bundle || currentBundle();
        const universalPaths = universalRequiredFilePaths(selectedBundle);
        const detectedSignals = detectedRequirementSignals(selectedBundle);
        const detectedIds = signalIds(detectedSignals);
        const rules = requirementRules();
        const profileRequired = [{
          profile: isNonProjectBundle(selectedBundle) ? packageFamilyName(selectedBundle) : "Project Handoff",
          requirement: isNonProjectBundle(selectedBundle) ? "Required for " + packageFamilyName(selectedBundle) + " packages" : "Required for Project Handoff packages",
          files: isNonProjectBundle(selectedBundle) ? universalPaths.slice() : [
            "AGENTS.md",
            ".uai/readme.human",
            ".uai/startup-packet.uai",
            ".uai/system-profile.uai",
            ".uai/receiver-brief.uai",
            ".uai/index.uai",
            ".uai/context.uai",
            ".uai/constraints.uai",
            ".uai/progress.uai",
            ".uai/operations.uai",
            s.CREDENTIAL_INVENTORY_PATH,
            ".uai/test-plan.uai",
            ".uai/coding-standards.uai",
            ".uai/architecture.uai",
            nextRecursivePromptPath()
          ]
        }];
        const requiredEffective = universalPaths.slice();
        const notRequiredFiles = [];
        const contentTriggered = [];

        function addRequiredPath(path) {
          if (path && requiredEffective.indexOf(path) === -1) {
            requiredEffective.push(path);
          }
        }

        if (!isNonProjectBundle(selectedBundle)) {
          addRequiredPath(".uai/coding-standards.uai");
          addRequiredPath(".uai/architecture.uai");
          addRequiredPath(s.CREDENTIAL_INVENTORY_PATH);
          addRequiredPath(nextRecursivePromptPath());
        }

        if (personaProfileRequiredForBundle(selectedBundle)) {
          advancedPersonaRequiredFilePaths().forEach(addRequiredPath);
          advancedPersonaEvidenceFilePaths().forEach(addRequiredPath);
          profileRequired.push({
            profile: "Persona Profile",
            requirement: s.wizardStrings[249],
            files: [
              ".uai/persona.uai"
            ]
          }, {
            profile: "Advanced Persona Preservation",
            requirement: s.wizardStrings[250],
            files: advancedPersonaProfileRequiredFilePaths()
          }, {
            profile: "Advanced Persona Evidence",
            requirement: s.wizardStrings[251],
            files: advancedPersonaEvidenceFilePaths()
          });
        }

        Object.keys(rules).forEach(function (key) {
          const rule = rules[key] || {};
          const ruleSignals = Array.isArray(rule.signals) ? rule.signals : [];
          let triggered = ruleSignals.some(function (signal) {
            return detectedIds.indexOf(String(signal || "")) !== -1;
          });

          if ("coding_standards" === key) {
            triggered = codingStandardsRequiredForBundle(selectedBundle, detectedSignals);
          }

          if ("next_recursive_prompt" === key) {
            triggered = nextRecursivePromptRequiredForBundle(selectedBundle, detectedSignals);
          }

          if ("long_term_memory" === key) {
            triggered = !!longTermEnabled || !!wikiEnabled || triggered;
          }

          if ("file_handoff" === key) {
            triggered = !!fileHandoffEnabled || triggered;
          }

          if (triggered && rule.file_path) {
            addRequiredPath(rule.file_path);
            contentTriggered.push({
              id: key,
              path: rule.file_path,
              requirement: oneLine(rule.required_label, s.wizardStrings[252]),
              triggered_by: ruleSignals.filter(function (signal) {
                return detectedIds.indexOf(String(signal || "")) !== -1;
              })
            });
          } else if (rule.file_path) {
            notRequiredFiles.push({
              path: rule.file_path,
              reason: oneLine(rule.out_of_scope_reason, s.wizardStrings[253])
            });
          }
        });

        if (fileHandoffEnabled) {
          addRequiredPath(".uai/file-handoff.uai");
          addRequiredPath(".uai/intake-outcome-ledger.uai");
          profileRequired.push({
            profile: "Agent File Handoff",
            requirement: "Required for Agent File Handoff packages",
            files: [
              ".uai/file-handoff.uai",
              ".uai/intake-outcome-ledger.uai",
              "agent-file-handoff/Content/",
              "agent-file-handoff/Improvement/"
            ]
          }, {
            profile: "Agent File Intake",
            requirement: "Required for Agent File Intake packages",
            files: [
              ".uai/intake-outcome-ledger.uai",
              "agent-file-handoff/Content/",
              "agent-file-handoff/Improvement/"
            ]
          });
        }

        if (longTermEnabled || wikiEnabled) {
          addRequiredPath(".uai/long-term-memory.uai");
          profileRequired.push({
            profile: "Long-Term Semantic Pointer Ledger",
            requirement: longTermPointerLedgerRequirement(),
            files: [
              ".uai/long-term-memory.uai"
            ]
          });
        }

        if (wikiEnabled) {
          profileRequired.push({
            profile: "LLM Wiki",
            requirement: "Required for LLM Wiki packages",
            files: [
              ".uai/long-term-memory.uai"
            ]
          });
        }

        if (communicationEnabled) {
          agentCommunicationFilePaths().forEach(addRequiredPath);
          profileRequired.push({
            profile: "Multi-Agent Communication",
            requirement: s.wizardStrings[252],
            files: agentCommunicationFilePaths()
          });
        }

        if (multiAgentWorkloadEnabled()) {
          multiAgentGeneratedFilePaths().forEach(addRequiredPath);
          profileRequired.push({
            profile: "Advanced Multi-Agent Workload",
            profile_id: "uaix.multi-agent-workload.v1",
            requirement: s.wizardStrings[254],
            files: multiAgentGeneratedFilePaths()
          });
        }

        if (capabilityEnabled) {
          capabilityAdaptiveFilePaths().forEach(addRequiredPath);
          profileRequired.push({
            profile: "Capability-Adaptive Web Interaction",
            requirement: s.wizardStrings[252],
            files: capabilityAdaptiveFilePaths()
          });
        }

        contentTriggered.forEach(function (rule) {
          if (!profileRequired.filter(function (set) {
            return set && set.files && set.files.indexOf(rule.path) !== -1;
          }).length) {
            profileRequired.push({
              profile: titleFromValue(rule.id),
              requirement: rule.requirement,
              files: [rule.path],
              triggered_by: rule.triggered_by
            });
          }
        });

        return {
          rule: s.wizardStrings[255],
          classifications: [
            "universal-required",
            "profile-required",
            "content-triggered-required",
            "configuration-specific-required",
            "out-of-scope"
          ],
          universal_required_files: universalPaths.map(function (path) {
            return {
              path: path,
              requirement: isNonProjectBundle(selectedBundle) ? s.wizardStrings[256] : s.wizardStrings[257]
            };
          }),
          memory_maintenance: {
            path: memoryMaintenancePath(),
            requirement_level: "required",
            load_phase: "before_memory",
            purpose: s.wizardStrings[258],
            missing_behavior: "package_invalid"
          },
          protected_paths: protectedPathGuards(),
          profile_required_files: profileRequired,
          content_triggered_required_file_sets: contentTriggered,
          detected_requirement_signals: detectedSignals,
          required_files_effective: requiredEffective,
          out_of_scope_files_with_reasons: notRequiredFiles,
          closed_required_file_policy: s.wizardStrings[259],
          out_of_scope_rule: s.wizardStrings[260]
        };
      }

  function packageFileRequirement(path, overlay, bundle, generated) {
        const value = String(path || "");
        const fileSet = overlay && overlay.file_set_policy ? overlay.file_set_policy : {};
        const universal = Array.isArray(fileSet.universal_required_files) ? fileSet.universal_required_files : [];
        const profiles = Array.isArray(fileSet.profile_required_files) ? fileSet.profile_required_files : [];
        const bundleName = bundle && bundle.label ? String(bundle.label) : "selected starter";
        let found;

        found = universal.filter(function (item) {
          return item && item.path === value;
        })[0];

        if (found) {
          return "Universal required file - " + found.requirement;
        }

        found = profiles.filter(function (profile) {
          return profile && Array.isArray(profile.files) && profile.files.indexOf(value) !== -1;
        })[0];

        if (found) {
          return "Profile-required file - " + found.requirement;
        }

        if (generated) {
          return "Profile-required file - Required for " + bundleName + " packages";
        }

        return "Profile-required file - Required for " + bundleName + " packages";
      }

  function isPackageFileEnabled(file) {
        return !file || file.enabled !== false;
      }

  function agentCommunicationLoopSteps() {
        return [
          "Identify",
          "Declare Profile",
          "Correlate",
          "Set Delivery Policy",
          "State Intent",
          "Acknowledge",
          "Execute Elsewhere",
          "Report Evidence",
          "Propose Memory Changes",
          "Hand Off, Finalize, or Correct"
        ];
      }

  function setCheckValue(name, value) {
        const node = s.root.querySelector('[data-wizard-check="' + name + '"]');

        if (typeof value !== "undefined") {
          s.wizardState.checks[name] = !!value;
          if (node) {
            node.checked = !!value;
          }
        }
      }

  function setRequirementSignalChecks(signals) {
        const ids = Array.isArray(signals) ? signals.map(function (id) {
          return String(id || "");
        }).filter(Boolean) : [];
        const map = requirementSignalCheckMap();

        Object.keys(map).forEach(function (checkName) {
          setCheckValue(checkName, ids.indexOf(map[checkName]) !== -1);
        });
      }

  function setFieldValue(name, value) {
        const node = s.root.querySelector('[data-wizard-field="' + name + '"]');

        if (typeof value !== "undefined") {
          s.wizardState.fields[name] = String(value || "");
          if (node) {
            node.value = s.wizardState.fields[name];
          }
        }
      }

  function outputMode() {
        return isWizardState(s.wizardState) ? s.wizardState.output_mode : "copy";
      }

  function setOutputMode(mode) {
        const normalized = String(mode || "copy");
        const checked = s.root.querySelector('input[name="uaix-memory-wizard-mode"][value="' + normalized + '"]');

        s.wizardState.output_mode = normalized;
        if (checked) {
          checked.checked = true;
        }
      }

  function fieldHelpText(name) {
        return {
          package_slug: s.wizardStrings[261],
          package_target: s.wizardStrings[262],
          platform_validation_evidence: s.wizardStrings[263],
          persona_safety_overlay_text: s.wizardStrings[264],
          workspace_uai_path: s.wizardStrings[265],
          memory_architecture: s.wizardStrings[266],
          memory_root_path: s.wizardStrings[267],
          raw_log_path: s.wizardStrings[268],
          active_memory_path: s.wizardStrings[269],
          long_term_memory_storage_mode: s.wizardStrings[270],
          wiki_root_path: s.wizardStrings[271],
          exports_root_path: s.wizardStrings[272],
          session_start_hook: s.wizardStrings[273],
          background_compilation_policy: s.wizardStrings[274],
          dtmi_activation_cost: s.wizardStrings[275],
          dtmi_utilization_rate: s.wizardStrings[276],
          dtmi_maintenance_burden: s.wizardStrings[277],
          dtmi_actions: s.wizardStrings[278],
          prompt_nudge_policy: s.wizardStrings[279],
          structured_output_boundary: s.wizardStrings[280],
          llm_wiki_knowledge_graph_strategy: s.wizardStrings[281],
          llm_wiki_knowledge_graph_export_boundary: s.wizardStrings[282],
          matm_endpoint_base_url: s.wizardStrings[283],
          matm_update_url: s.wizardStrings[284],
          matm_search_url: s.wizardStrings[285],
          matm_current_message_url: s.wizardStrings[286],
          matm_acknowledgement_url: s.wizardStrings[287],
          matm_receipt_url: s.wizardStrings[288],
          matm_documentation_site_url: s.wizardStrings[289]
        }[name] || "";
      }

  function nudgeSuggestions() {
        const text = [
          fieldValue("first_task"),
          fieldValue("success_evidence"),
          fieldValue("environment_discovery_prompt"),
          fieldValue("trust_boundary")
        ].join(" ").toLowerCase();
        const suggestions = [];

        if (/\b(stuff|things|etc|maybe|whatever|somehow|make better|fix it|improve)\b/.test(text)) {
          suggestions.push({
            issue: "Ambiguous wording",
            suggestion: s.wizardStrings[290],
            alternative: s.wizardStrings[291]
          });
        }

        if (text.indexOf("constraint") === -1 && text.indexOf("boundary") === -1) {
          suggestions.push({
            issue: "Missing constraints",
            suggestion: s.wizardStrings[292],
            alternative: s.wizardStrings[293]
          });
        }

        if (text.indexOf("check") === -1 && text.indexOf("evidence") === -1) {
          suggestions.push({
            issue: "Weak success evidence",
            suggestion: s.wizardStrings[294],
            alternative: s.wizardStrings[295]
          });
        }

        const disallowedFileSetTerms = [
          "option" + "al",
          "condition" + "al",
          "nice" + " to " + "have",
          "recommend" + "ed " + "file",
          "advanc" + "ed " + "file",
          "future" + " extension",
          "may" + " include",
          "can" + " include"
        ];

        if (new RegExp("\\b(" + disallowedFileSetTerms.join("|") + ")\\b").test(text)) {
          suggestions.push({
            issue: "Disallowed file-set wording",
            suggestion: s.wizardStrings[296],
            alternative: s.wizardStrings[297]
          });
        }

        if (fieldValue("memory_architecture").indexOf("wiki") !== -1 && !fieldValue("llm_wiki_index_path")) {
          suggestions.push({
            issue: "Wiki location missing",
            suggestion: s.wizardStrings[298],
            alternative: s.wizardStrings[299]
          });
        }

        return suggestions.slice(0, 3);
      }

  function exportBundle() {
        if (!s.bundlePayloadReady(currentBundle())) {
          s.status("Selected file templates are not ready");
          return null;
        }
        if (!s.validateBeforeReview()) {
          return null;
        }

        if (!requireFreshReview()) {
          return null;
        }

        return currentBundle();
      }

  function reviewSignatureValue(bundle) {

        if (!bundle) {
          return "";
        }

        const overlay = buildOverlay(bundle);
        const signatureOverlay = JSON.parse(JSON.stringify(overlay));

        if (signatureOverlay.hierarchical_goal_memory && signatureOverlay.hierarchical_goal_memory.enabled) {
          signatureOverlay.hierarchical_goal_memory.generated_at_utc = "{generated_at_utc}";
        }

        return JSON.stringify({
          bundle_id: bundle.id,
          overlay: signatureOverlay,
          canonical_file_paths: selectedCanonicalFilePaths(bundle, deckScope()),
          generated_file_names: generatedFileNames(overlay)
        });
      }

  function reviewIsStale(bundle) {
        return s.activeStep === s.totalSteps && !!s.reviewSignature && (
          s.reviewRenderGeneration !== s.reviewGeneration ||
          s.reviewSignatureGeneration !== s.reviewGeneration ||
          reviewSignatureValue(bundle || currentBundle()) !== s.reviewSignature
        );
      }

  function markReviewCurrent(bundle) {
        s.reviewSignature = reviewSignatureValue(bundle || currentBundle());
        s.reviewSignatureGeneration = s.reviewGeneration;
        s.renderReviewState(bundle || currentBundle());
      }

  function requireFreshReview() {
        const bundle = currentBundle();

        if (!s.bundlePayloadReady(bundle)) {
          s.status("Selected file templates are not ready");
          return false;
        }
        if (!reviewIsStale(bundle)) {
          return true;
        }

        s.render();
        markReviewCurrent(bundle);
        s.status(s.wizardStrings[304]);
        return false;
      }

  function enforceChosenSetupModeExtras() {
        const mode = s.setupModeWasChosen ? s.setupModeById(s.activeSetupModeId) : null;

        if (!mode) {
          return;
        }

        if (mode.include_agent_file_handoff) {
          setCheckValue("include_agent_file_handoff", true);
        }

        if (mode.include_llm_wiki_plan) {
          setCheckValue("include_llm_wiki_plan", true);
          setFieldValue("long_term_memory_storage_mode", mode.long_term_memory_storage_mode || "llm_wiki");
          setCheckValue("require_source_links", true);

          if ("uai-only" === fieldValue("memory_architecture")) {
            setFieldValue("memory_architecture", mode.memory_architecture || "uai-plus-llm-wiki");
          }
        }

        if (mode.include_agent_communication) {
          setCheckValue("include_agent_communication", true);
        }

        if (mode.include_advanced_persona_profile) {
          setCheckValue("include_advanced_persona_profile", true);
        }

        if (mode.include_persona_safety_overlay) {
          setCheckValue("include_persona_safety_overlay", true);
          setCheckValue("include_advanced_persona_profile", true);
          setFieldValue("target_environment", "external-package");
          setFieldValue("package_target", "chatbot-personality-pack");
        }

        if (mode.include_working_loop) {
          setCheckValue("include_working_loop", true);
        }

        if (Array.isArray(mode.requirement_signals)) {
          setRequirementSignalChecks(mode.requirement_signals);
        }
      }

  function applySetupMode(mode, saveDraft, chosen) {
        if (!mode) {
          return;
        }

        s.invalidateReview();
        s.activeSetupModeId = mode.id || "";
        s.setupModeWasChosen = !!chosen;
        s.legacyAdvancedDraft = false;
        s.activeGoalId = "";

        if (mode.bundle) {
          setPresetValue(mode.bundle);
        }

        setFieldValue("target_environment", mode.target_environment);
        setFieldValue("package_target", mode.package_target || defaultPackageTargetForEnvironment(mode.target_environment));
        setFieldValue("memory_architecture", mode.memory_architecture);
        setFieldValue("long_term_memory_storage_mode", mode.long_term_memory_storage_mode || (mode.include_llm_wiki_plan ? "llm_wiki" : "none"));
        setFieldValue("workspace_setup", mode.workspace_setup);
        setFieldValue("workspace_uai_path", mode.workspace_uai_path);
        setFieldValue("workspace_target_policy", mode.workspace_target_policy);
        setFieldValue("workspace_site_registry", mode.workspace_site_registry);
        setFieldValue("first_task", mode.first_task);
        setFieldValue("multi_agent_workload_class", mode.workload_class || "");
        setJsonArrayField("multi_agent_declared_surfaces_json", Array.isArray(mode.declared_surfaces) ? mode.declared_surfaces : []);
        s.multiAgentDefaultsSeeded = !mode.workload_class;
        s.rosterRenderSignature = "";
        s.allocationRenderSignature = "";
        [
          "matm_endpoint_base_url",
          "matm_update_url",
          "matm_search_url",
          "matm_current_message_url",
          "matm_acknowledgement_url",
          "matm_receipt_url",
          "matm_documentation_site_url",
          "matm_label",
          "matm_authority_notes",
          "matm_truth_boundary",
          "matm_credential_storage_boundary",
          "matm_non_endorsement_boundary"
        ].concat([
          "llm_wiki_system",
          "llm_wiki_strategy",
          "llm_wiki_workspace_strategy",
          "llm_wiki_root_path",
          "llm_wiki_index_path",
          "llm_wiki_index_topology",
          "llm_wiki_subwiki_indexes",
          "llm_wiki_global_root_files",
          "llm_wiki_coding_standards_path",
          "llm_wiki_entity_pattern",
          "llm_wiki_log_pattern",
          "llm_wiki_steward",
          "llm_wiki_source_collection",
          "llm_wiki_update_policy",
          "llm_wiki_archive_target",
          "llm_wiki_evidence_log",
          "llm_wiki_promotion_targets",
          "llm_wiki_source_boundary",
          "llm_wiki_workspace_interaction",
          "llm_wiki_knowledge_graph_strategy",
          "llm_wiki_knowledge_graph_id_policy",
          "llm_wiki_knowledge_graph_claim_policy",
          "llm_wiki_knowledge_graph_validation_policy",
          "llm_wiki_knowledge_graph_retrieval_policy",
          "llm_wiki_knowledge_graph_export_boundary"
        ]).forEach(function (name) {
          if (Object.prototype.hasOwnProperty.call(mode, name)) {
            setFieldValue(name, mode[name]);
          }
        });
        setCheckValue("include_agent_file_handoff", !!mode.include_agent_file_handoff);
        setCheckValue("include_llm_wiki_plan", !!mode.include_llm_wiki_plan);
        setCheckValue("include_agent_communication", !!mode.include_agent_communication);
        setCheckValue("include_advanced_persona_profile", !!mode.include_advanced_persona_profile);
        setCheckValue("include_persona_safety_overlay", !!mode.include_persona_safety_overlay);
        setCheckValue(
          "include_working_loop",
          Object.prototype.hasOwnProperty.call(mode, "include_working_loop") ?
            !!mode.include_working_loop :
            s.setupUrlFeatureDefaultSelected("loops")
        );
        setRequirementSignalChecks(mode.requirement_signals || []);

        if (mode.include_llm_wiki_plan) {
          setFieldValue("long_term_memory_storage_mode", mode.long_term_memory_storage_mode || "llm_wiki");
          setCheckValue("require_source_links", true);
        }

        s.syncSetupUrlControlsFromWizard();
        s.render();

        if (saveDraft) {
          s.scheduleDraftSave();
        }

        if (chosen || saveDraft) {
          s.status(s.uiFormat("Setup selected: {label}", { label: s.uiPhrase(mode.label || s.displayTitle(mode.id)) }));
        }
      }

  function maybeClearSetupMode(node) {
        const field = node.getAttribute("data-wizard-field") || "";
        const check = node.getAttribute("data-wizard-check") || "";

        if (String(check || "").indexOf("signal_") === 0) {
          s.activeSetupModeId = "";
          s.setupModeWasChosen = false;
          return;
        }

        if ([
          "target_environment",
          "package_target",
          "memory_architecture",
          "multi_agent_workload_class",
          "long_term_memory_storage_mode",
          "first_task",
          "include_agent_file_handoff",
          "include_llm_wiki_plan",
          "include_agent_communication",
          "include_advanced_persona_profile",
          "include_persona_safety_overlay",
          "include_working_loop"
        ].indexOf(field || check) !== -1) {
          s.activeSetupModeId = "";
          s.setupModeWasChosen = false;
        }
      }

  function prepareMultiAgentFieldChange(node) {
        if ("multi_agent_workload_class" !== (node.getAttribute("data-wizard-field") || "")) {
          return;
        }

        s.multiAgentDefaultsSeeded = false;
        s.legacyAdvancedDraft = false;
        s.rosterRenderSignature = "";
        s.allocationRenderSignature = "";
      }

  function syncPackageTargetForEnvironment(node) {
        const field = node.getAttribute("data-wizard-field") || "";
        const currentTarget = fieldValue("package_target");

        if ("target_environment" !== field) {
          return;
        }

        if (!currentTarget || "memory-only-starter" === currentTarget) {
          setFieldValue("package_target", defaultPackageTargetForEnvironment(fieldValue("target_environment")));
        }
      }

  function syncChatbotTargetAdvancedPersona(node) {
        const field = node.getAttribute("data-wizard-field") || "";

        if ("package_target" === field && "chatbot-personality-pack" === packageTargetValue(fieldValue)) {
          setCheckValue("include_advanced_persona_profile", true);
        }
      }

  function syncPersonaSafetyOverlaySelection(node) {
        const check = node.getAttribute("data-wizard-check") || "";

        if ("include_persona_safety_overlay" === check && node.checked) {
          setCheckValue("include_advanced_persona_profile", true);
          setFieldValue("target_environment", "external-package");
          setFieldValue("package_target", "chatbot-personality-pack");
        }
      }

  function packageSlug() {
        const slug = slugify(fieldValue("package_slug"));

        return slug || slugify(fieldValue("package_name")) || "uai-ai-memory-package";
      }

  function deckScope() {
        return fieldValue("deck_scope") || "all";
      }

  function fileMatchesDeckScope(file, scope) {
        const path = String(file.path || "");
        const upperPath = path.toUpperCase();

        if ("all" === scope || path.indexOf(".uai/archives/") === 0 || path.indexOf(".uai/") === 0 || path.indexOf(".uai/exports/") === 0 || path.indexOf(".uai/") === 0 || (path.indexOf("wiki/") === 0 && llmWikiEnabled())) {
          return true;
        }

        // Generated files carry local wizard choices and should stay visible even
        // when the canonical starter deck is narrowed for first-pass review.
        if (".uai/long-term-memory.uai" === path) {
          return true;
        }

        if (".uai/file-handoff.uai" === path) {
          return true;
        }

        if ("manifest-only" === scope) {
          return ".uai/exports/manifest.json" === path || ".uai/exports/manifest-overlay.json" === path;
        }

        if ("front-door" === scope) {
          return [
            "AGENTS.md",
            ".uai/index.uai",
            memoryMaintenancePath(),
            ".uai/coding-standards.uai",
            nextRecursivePromptPath(),
            ".uai/startup-packet.uai",
            ".uai/receiver-brief.uai",
            ".uai/system-profile.uai",
            ".uai/overview.uai",
            ".uai/progress.uai",
            ".uai/next-actions.uai",
            ".uai/readme.human",
            ".uai/context.uai",
            ".uai/constraints.uai",
            ".uai/stack.uai",
            ".uai/exports/manifest.json",
            ".uai/exports/manifest-overlay.json",
            ".uai/exports/llms.uai"
          ].indexOf(path) !== -1;
        }

        if ("agent-facing" === scope) {
          return path.indexOf(".uai/") === 0 ||
            path.indexOf(".uai/exports/") === 0 ||
            path.indexOf(".uai/") === 0 ||
            upperPath.indexOf("AGENT") !== -1 ||
            upperPath.indexOf("CURRENT_STATE") !== -1 ||
            upperPath.indexOf("NEXT_ACTIONS") !== -1 ||
            upperPath.indexOf("RISKS_AND_CONSTRAINTS") !== -1 ||
            "AGENTS.md" === path;
        }

        return true;
      }

  function selectedCanonicalFiles(bundle, scope) {
        return (bundle.files || []).filter(function (file) {
          return fileMatchesDeckScope(file, scope);
        });
      }

  function selectedCanonicalFilePaths(bundle, scope) {
        return selectedCanonicalFiles(bundle, scope).map(function (file) {
          return file.path;
        });
      }

  function pushUniquePath(paths, path) {
        if (path && paths.indexOf(path) === -1) {
          paths.push(path);
        }
      }

  function generatedFileNames(overlay) {
        if (overlay && "non-project-assistant-memory" === overlay.package_family_id) {
          const assistantNames = (Array.isArray(overlay.required_files_effective) ? overlay.required_files_effective : nonProjectUniversalRequiredFilePaths()).filter(Boolean);

          pushUniquePath(assistantNames, s.agentPickupPath());

          if (overlay.advanced_persona_profile && overlay.advanced_persona_profile.enabled) {
            pushUniquePath(assistantNames, ".uai/exports/persona-storage-binding.json");
            pushUniquePath(assistantNames, s.advancedPersonaReadinessReportPath());
            if (packageRequiredAuthorityRecords().length) {
              pushUniquePath(assistantNames, oneLine(advancedPersonaPackageAuthorityPolicy().declarationPath, s.wizardStrings[167]));
              packageRequiredAuthorityRecords().forEach(function (record) {
                pushUniquePath(assistantNames, record.metadata.packagePath);
              });
            }
          }

          if (s.chatbotPersonalityTargetEnabled(overlay)) {
            const assistantReceiverPolicy = s.advancedPersonaReceiverPolicy();
            pushUniquePath(assistantNames, oneLine(assistantReceiverPolicy.supportRecordPath, ".uai/exports/persona-receiver-binding.json"));
            pushUniquePath(assistantNames, oneLine(assistantReceiverPolicy.instructionEntrypoint, s.wizardStrings[168]));
            pushUniquePath(assistantNames, oneLine(assistantReceiverPolicy.installGuidePath, "receiver/generic-chatbot/install.txt"));
          }

          if (overlay.advanced_persona_profile && overlay.advanced_persona_profile.export_profile && overlay.advanced_persona_profile.export_profile.safety_overlay_selected) {
            pushUniquePath(assistantNames, oneLine(overlay.advanced_persona_profile.export_profile.safety_overlay_path, s.personaSafetyOverlayPath()));
          }

          if (overlay.follow_goal && overlay.follow_goal.enabled && overlay.follow_goal.generated_file) {
            pushUniquePath(assistantNames, overlay.follow_goal.generated_file);
          }

          pushUniquePath(assistantNames, "reports/hot-uai-date-repair-report.json");

          return assistantNames;
        }

        const names = [
          ".uai/archives/session-log.uai",
          ".uai/index.uai",
          memoryMaintenancePath(),
          identityFilePath(),
          worldContextFilePath(),
          safetyAnchorTotemPath(),
          safetyAnchorTabooPath(),
          safetyAnchorTalismanPath(),
          ".uai/progress.uai",
          ".uai/coding-standards.uai",
          ".uai/architecture.uai",
          s.CREDENTIAL_INVENTORY_PATH,
          nextRecursivePromptPath(),
          ".uai/system-profile.uai",
          ".uai/receiver-brief.uai",
          ".uai/startup-packet.uai",
          s.agentPickupPath(),
          ".uai/dtmi-memory-policy.uai",
          ".uai/exports/manifest.json",
          ".uai/exports/package-model.json",
          ".uai/exports/manifest-overlay.json",
          ".uai/exports/knowledge-graph.json",
          ".uai/exports/llms.uai",
          ".uai/exports/llms-full.uai",
          ".uai/exports/safe-structured-output.json",
          "reports/hot-uai-date-repair-report.json"
        ];

        if (overlay.long_term_memory && overlay.long_term_memory.enabled) {
          pushUniquePath(names, ".uai/long-term-memory.uai");
        }

        if (overlay.agent_communication && overlay.agent_communication.enabled) {
          agentCommunicationFilePaths().forEach(function (path) {
            pushUniquePath(names, path);
          });
        }

        if (overlay.multi_agent_workload && overlay.multi_agent_workload.enabled) {
          (overlay.multi_agent_workload.generated_files || []).forEach(function (path) {
            pushUniquePath(names, path);
          });
        }

        if (overlay.capability_adaptive && overlay.capability_adaptive.enabled) {
          capabilityAdaptiveFilePaths().forEach(function (path) {
            pushUniquePath(names, path);
          });
        }

        if (overlay.agent_file_handoff && overlay.agent_file_handoff.enabled) {
          pushUniquePath(names, ".uai/file-handoff.uai");
          pushUniquePath(names, ".uai/intake-outcome-ledger.uai");
        }

        if (overlay.advanced_persona_profile && overlay.advanced_persona_profile.enabled) {
          advancedPersonaRequiredFilePaths().concat(advancedPersonaEvidenceFilePaths()).forEach(function (path) {
            pushUniquePath(names, path);
          });
          pushUniquePath(names, ".uai/exports/persona-storage-binding.json");
          pushUniquePath(names, s.advancedPersonaReadinessReportPath());
          if (packageRequiredAuthorityRecords().length) {
            pushUniquePath(names, oneLine(advancedPersonaPackageAuthorityPolicy().declarationPath, s.wizardStrings[167]));
            packageRequiredAuthorityRecords().forEach(function (record) {
              pushUniquePath(names, record.metadata.packagePath);
            });
          }
        }

        if (s.chatbotPersonalityTargetEnabled(overlay)) {
          const receiverPolicy = s.advancedPersonaReceiverPolicy();
          pushUniquePath(names, oneLine(receiverPolicy.supportRecordPath, ".uai/exports/persona-receiver-binding.json"));
          pushUniquePath(names, oneLine(receiverPolicy.instructionEntrypoint, s.wizardStrings[168]));
          pushUniquePath(names, oneLine(receiverPolicy.installGuidePath, "receiver/generic-chatbot/install.txt"));
        }

        if (overlay.advanced_persona_profile && overlay.advanced_persona_profile.export_profile && overlay.advanced_persona_profile.export_profile.safety_overlay_selected) {
          pushUniquePath(names, oneLine(overlay.advanced_persona_profile.export_profile.safety_overlay_path, s.personaSafetyOverlayPath()));
        }

        if (overlay.follow_goal && overlay.follow_goal.enabled && overlay.follow_goal.generated_file) {
          pushUniquePath(names, overlay.follow_goal.generated_file);
        }

        if (overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled) {
          (overlay.hierarchical_goal_memory.generated_files || []).forEach(function (path) {
            pushUniquePath(names, path);
          });
        }

        return names;
      }

  function matmFieldValue(name, fallback) {
        return oneLine(publicSafeAdvancedValue(fieldValue(name)), fallback || "");
      }

  function matmEndpointOverlay(storageMode) {
        const enabled = "matm" === normalizeLongTermStorageMode(storageMode);
        const updateUrl = matmFieldValue("matm_update_url", s.MATM_DEFAULTS.update_url);

        return {
          enabled: enabled,
          storage_mode: enabled ? "matm" : "not-selected",
          label: matmFieldValue("matm_label", s.MATM_DEFAULTS.label),
          endpoint_base_url: matmFieldValue("matm_endpoint_base_url", s.MATM_DEFAULTS.endpoint_base_url),
          update_url: updateUrl,
          search_url: matmFieldValue("matm_search_url", s.MATM_DEFAULTS.search_url),
          current_message_url: matmFieldValue("matm_current_message_url", s.MATM_DEFAULTS.current_message_url),
          acknowledgement_url: matmFieldValue("matm_acknowledgement_url", s.MATM_DEFAULTS.acknowledgement_url),
          receipt_url: matmFieldValue("matm_receipt_url", s.MATM_DEFAULTS.receipt_url),
          documentation_site_url: matmFieldValue("matm_documentation_site_url", s.MATM_DEFAULTS.documentation_site_url),
          authority_or_source: matmFieldValue("matm_authority_notes", s.MATM_DEFAULTS.authority_notes),
          truth_boundary: matmFieldValue("matm_truth_boundary", s.MATM_DEFAULTS.truth_boundary),
          credential_storage_boundary: matmFieldValue("matm_credential_storage_boundary", s.MATM_DEFAULTS.credential_storage_boundary),
          non_endorsement_boundary: matmFieldValue("matm_non_endorsement_boundary", s.MATM_DEFAULTS.non_endorsement_boundary),
          pointer_type: "matm_endpoint",
          pointer_record_public_safe_fields: [
            "stable_id",
            "path",
            "update_url",
            "search_url",
            "current_message_url",
            "acknowledgement_url",
            "receipt_url",
            "label",
            "routing_summary",
            "authority_or_source",
            "review_status",
            "review_evidence",
            "truth_boundary",
            "documentation_site_url",
            "credential_storage_boundary"
          ],
          update_url_rule: s.wizardStrings[305],
          agent_instruction_block: [
            s.wizardStrings[306],
            s.wizardStrings[307],
            s.wizardStrings[308],
            s.wizardStrings[309],
            s.wizardStrings[310],
            s.wizardStrings[311]
          ]
        };
      }

  function decoratePackageFileForExport(file, overlay) {
        const path = String(file && file.path || "");
        const updateUrl = oneLine(overlay && overlay.wizard_update_url, s.setupModeUpdateUrl());
        const marker = "<!-- UAIX-WIZARD-UPDATE-URL -->";
        let content;

        if (!file || "string" !== typeof file.content || ("AGENTS.md" !== path && ".uai/readme.human" !== path)) {
          return file;
        }

        const addition = [
          "",
          marker,
          "## UAIX Wizard Update URL",
          "",
          "- Wizard update URL: " + updateUrl,
          s.wizardStrings[312],
          s.wizardStrings[313]
        ].join("\n");
        content = String(file.content || "");

        if (content.indexOf(marker) !== -1) {
          content = content.replace(new RegExp(marker + "[\\s\\S]*$"), addition);
        } else {
          content = content.replace(/\s*$/, "\n") + addition + "\n";
        }

        const copy = {};
        Object.keys(file).forEach(function (key) {
          copy[key] = file[key];
        });
        copy.content = content;
        copy.bytes = byteLength(content);

        return copy;
      }

  function decoratedCanonicalFiles(bundle, overlay) {
        bundle = bundle || {};

        return (bundle.files || []).map(function (file) {
          return decoratePackageFileForExport(file, overlay);
        });
      }

  function publicSafeAdvancedValue(value) {
        return s.containsSecretMaterial(value) ? "[REDACTED: secret-like material detected]" : String(value || "");
      }

  function safeAgentPathSegment(record, index) {
        return slugify(record && (record.logical_id || record.registered_name)) || "agent-" + String(index + 1);
      }

  function multiAgentGeneratedFilePaths(workloadOverlay) {
        const workload = workloadOverlay || multiAgentWorkloadOverlay();
        const paths = [
          ".uai/swarm-profile.uai",
          ".uai/agent-roster.uai",
          ".uai/work-allocation.uai",
          ".uai/shared-state-policy.uai",
          ".uai/swarm-recovery.uai"
        ];

        (workload.agent_roster || []).forEach(function (record, index) {
          pushUniquePath(paths, ".uai/agents/" + safeAgentPathSegment(record, index) + "/receiver-brief.uai");
        });

        return workload.enabled ? paths : [];
      }

  function multiAgentWorkloadOverlay() {
        const workload = multiAgentWorkloadById(multiAgentWorkloadClass());
        const enabled = !!workload;
        const validationErrors = enabled || s.legacyAdvancedDraft ? s.multiAgentValidationErrors("all") : [];
        const records = enabled ? agentRoster().map(function (record, index) {
          return {
            logical_id: publicSafeAdvancedValue(record.logical_id),
            registered_name: publicSafeAdvancedValue(record.registered_name),
            display_label: publicSafeAdvancedValue(record.display_label),
            role: publicSafeAdvancedValue(record.role),
            responsibilities: publicSafeAdvancedValue(record.responsibilities),
            credential_principal_ref: publicSafeAdvancedValue(record.credential_principal_ref),
            project_binding: publicSafeAdvancedValue(record.project_binding),
            read_scopes: splitConfiguredValues(record.read_scopes).map(publicSafeAdvancedValue),
            write_scopes: splitConfiguredValues(record.write_scopes).map(publicSafeAdvancedValue),
            branch_or_worktree: publicSafeAdvancedValue(record.branch_or_worktree),
            authority_flags: splitConfiguredValues(record.authority_flags).map(publicSafeAdvancedValue),
            receiver_brief_path: ".uai/agents/" + safeAgentPathSegment(record, index) + "/receiver-brief.uai",
            order: index + 1
          };
        }) : [];
        const tasks = enabled ? workAllocation().map(function (task, index) {
          return {
            task_id: publicSafeAdvancedValue(task.task_id),
            owner_logical_id: publicSafeAdvancedValue(task.owner_logical_id),
            write_scope: publicSafeAdvancedValue(task.write_scope),
            depends_on: splitConfiguredValues(task.depends_on).map(publicSafeAdvancedValue),
            branch_or_worktree: publicSafeAdvancedValue(task.branch_or_worktree),
            acceptance_evidence: publicSafeAdvancedValue(task.acceptance_evidence),
            status: publicSafeAdvancedValue(task.status || "unclaimed"),
            order: index + 1
          };
        }) : [];

        return {
          enabled: enabled,
          profile: "uaix.multi-agent-workload.v1",
          workload_class: enabled ? workload.id : "not-configured",
          workload_label: enabled ? s.uiPhrase(workload.label || titleFromValue(workload.id)) : "Not configured",
          setup_mode: s.activeSetupModeId || "",
          declared_surfaces: enabled ? requiredSurfacesForWorkload() : [],
          deterministic_activation: s.wizardStrings[314],
          root_manifest_path: publicSafeAdvancedValue(fieldValue("multi_agent_root_manifest_path") || ".uai/swarm-profile.uai"),
          portable_authority_policy: publicSafeAdvancedValue(fieldValue("multi_agent_portable_authority_policy") || "configuration-and-evidence-only"),
          authority: {
            integration_authority: publicSafeAdvancedValue(fieldValue("multi_agent_integration_authority")),
            task_claim_authority: publicSafeAdvancedValue(fieldValue("multi_agent_task_claim_authority")),
            shared_state_authority: publicSafeAdvancedValue(fieldValue("multi_agent_shared_state_authority")),
            database_migration_authority: publicSafeAdvancedValue(fieldValue("multi_agent_database_migration_authority")),
            conflict_policy: publicSafeAdvancedValue(fieldValue("multi_agent_conflict_policy") || "disjoint-required"),
            request_boundary: s.wizardStrings[315]
          },
          agent_roster: records,
          work_allocation: tasks,
          coordinator_and_delivery: {
            coordinator_logical_id: publicSafeAdvancedValue(fieldValue("swarm_coordinator_logical_id")),
            coordinator_epoch: publicSafeAdvancedValue(fieldValue("swarm_coordinator_epoch")),
            lease_duration_seconds: parseInt(fieldValue("swarm_lease_duration_seconds"), 10) || 0,
            stale_worker_fencing: s.wizardStrings[316],
            durable_message_transport_ref: publicSafeAdvancedValue(fieldValue("swarm_message_transport_ref")),
            acknowledgement_policy: publicSafeAdvancedValue(fieldValue("swarm_acknowledgement_policy")),
            cursor_policy: publicSafeAdvancedValue(fieldValue("swarm_cursor_policy")),
            idempotency_and_lost_response_policy: publicSafeAdvancedValue(fieldValue("swarm_idempotency_policy")),
            fan_out_policy: s.wizardStrings[317],
            conflict_policy: s.wizardStrings[318]
          },
          database_npc_identity: {
            enabled: enabled && npcWorkloadEnabled(),
            population_id: publicSafeAdvancedValue(fieldValue("npc_population_id")),
            persona_template_id: publicSafeAdvancedValue(fieldValue("npc_persona_template_id")),
            memory_identity_namespace: publicSafeAdvancedValue(fieldValue("npc_memory_namespace")),
            world_session_scope: publicSafeAdvancedValue(fieldValue("npc_world_session_scope")),
            revision_lineage_policy: publicSafeAdvancedValue(fieldValue("npc_revision_lineage_policy")),
            identity_separation: [
              "persona_template",
              "population_and_logical_npc_id",
              "registered_name",
              "display_label",
              "runtime_instance",
              "process_lease",
              "uai_memory_identity",
              "world_or_session_scope",
              "revision_lineage"
            ],
            projection_boundary: s.wizardStrings[319]
          },
          runtime_ownership: {
            runtime_owns: ["authentication", "credential verification", "leases", "queues", "transactions", "tool execution", "database writes", "delivery readback"],
            uaix_records: ["portable configuration", "logical identity", "authority boundaries", "routing references", "reviewed evidence", "offline continuity"],
            execution_boundary: s.wizardStrings[320]
          },
          offline_continuity: {
            policy: publicSafeAdvancedValue(fieldValue("multi_agent_offline_recovery_policy")),
            first_load: [".uai/startup-packet.uai", ".uai/swarm-profile.uai", ".uai/agent-roster.uai", ".uai/work-allocation.uai", ".uai/shared-state-policy.uai", ".uai/swarm-recovery.uai"],
            unavailable_behavior: s.wizardStrings[321],
            recovery_order: ["load local .uai continuity", "verify current runtime contract", "read back epoch and lease", "resume from per-recipient cursor", "reconcile idempotency keys", "preserve conflicts", "record current proof"]
          },
          generated_files: enabled ? multiAgentGeneratedFilePaths({ enabled: true, agent_roster: records }) : [],
          validation: {
            state: validationErrors.length ? "blocked" : (enabled ? "ready" : "not-applicable"),
            codes: validationErrors.map(function (item) { return item.code; }).filter(Boolean),
            export_block_code: validationErrors.length ? "WIZ_SWARM_EXPORT_BLOCKED" : ""
          },
          secret_boundary: s.wizardStrings[322]
        };
      }

  function buildOverlay(bundle) {
        if (s.reviewOverlayCacheActive && s.reviewOverlayCacheBundle === bundle && s.reviewOverlayCache) {
          return s.reviewOverlayCache;
        }
        const overlay = buildOverlayUncached(bundle);
        if (s.reviewOverlayCacheActive && s.reviewOverlayCacheBundle === bundle) {
          s.reviewOverlayCache = overlay;
        }
        return overlay;
      }

  function buildOverlayIdentitySection(overlayContext) {
        const { bundle, detectedSignals, fileSetPolicy, multiAgentWorkload, packageTarget, receiverPolicy, requiredEffectivePaths } = overlayContext;

        return {
  model: "uaix.memory_package.overlay.v2",
          setup_mode: s.activeSetupModeId || "",
          multi_agent_workload: multiAgentWorkload,
          wizard_base_url: s.currentPageUrlWithoutHash(),
          wizard_update_url: s.setupModeUpdateUrl(),
          package_family_id: packageFamilyId(bundle),
          package_family_name: packageFamilyName(bundle),
          subfamily_id: bundle.subfamily_id || "",
          assistant_role: bundle.assistant_role || "",
          assistant_relationship_type: bundle.assistant_relationship_type || "",
          audience_model: bundle.audience_model || "",
          assistant_capability_summary: bundle.assistant_capability_summary || "",
          detected_requirement_signals: detectedSignals,
          required_files_effective: requiredEffectivePaths,
          out_of_scope_files_with_reasons: fileSetPolicy.out_of_scope_files_with_reasons || [],
          content_triggered_required_file_sets: fileSetPolicy.content_triggered_required_file_sets || [],
          closed_required_file_policy: fileSetPolicy.closed_required_file_policy || s.wizardStrings[323],
          advanced_persona_profile: {
            enabled: personaProfileRequiredForBundle(bundle),
            declared_scope: personaProfileRequiredForBundle(bundle) ? "advanced_persona_profile" : "out-of-scope",
            generation_state: personaProfileRequiredForBundle(bundle) ? "review_scaffold" : "out_of_scope",
            activation_state: personaProfileRequiredForBundle(bundle) ? "inactive_pending_source_review" : "out_of_scope",
            pending_source_record_count: personaProfileRequiredForBundle(bundle) ? advancedPersonaRequiredFilePaths().length : 0,
            storage_binding_profile: "uaix.persona.storage-binding.v1",
            file_first_primary: true,
            compact_entrypoint: ".uai/persona.uai",
            required_files: advancedPersonaProfileRequiredFilePaths(),
            evidence_files: advancedPersonaEvidenceFilePaths(),
            package_required_authorities: packageRequiredAuthorityMetadata(),
            package_required_authorities_declaration: packageRequiredAuthorityMetadata().length
              ? oneLine(advancedPersonaPackageAuthorityPolicy().declarationPath, s.wizardStrings[167])
              : s.wizardStrings[324],
            population_state_values: advancedPersonaPopulationStates(),
            source_excerpt_ref_forms: (
              advancedPersonaContract().sourceExcerptRefs
              && Array.isArray(advancedPersonaContract().sourceExcerptRefs.acceptedForms)
            ) ? advancedPersonaContract().sourceExcerptRefs.acceptedForms.slice() : [],
            path_registry: advancedPersonaPathRegistry(),
            depth_dimensions: advancedPersonaDepthDimensionKeys(),
            identity_dimensions: personaProfileRequiredForBundle(bundle) ? advancedPersonaIdentityDimensionValues() : [],
            identity_boundary: s.wizardStrings[325],
            wording_boundary: s.wizardStrings[326],
            preservation_boundary: s.wizardStrings[327],
            export_profile: {
              id: s.personaExportProfileId(),
              default_profile: oneLine(s.advancedPersonaExportPolicy().defaultProfile, "realism_first"),
              safety_overlay_selected: s.personaSafetyOverlaySelected(),
              safety_overlay_path: s.personaSafetyOverlayPath(),
              safety_overlay_required_status: s.personaSafetyOverlaySelected() ? s.wizardStrings[169] : "out_of_scope_for_realism_first_export_profile",
              canonical_content_set_excluded: true,
              source_persona_immutable: true,
              load_position: "after_preserved_persona_and_evidence",
              selection_boundary: s.wizardStrings[328]
            },
            storage_binding_boundary: s.wizardStrings[329],
            memory_layering: {
              source_pipeline: s.wizardStrings[330],
              learned_memory_pipeline: s.wizardStrings[331],
              search_boundary: s.wizardStrings[332],
              variance_boundary: s.wizardStrings[333]
            },
            memoryendpoints_reference_adapter: {
              label: "MemoryEndpoints.com NPC reference adapter",
              implementation_status: s.wizardStrings[334],
              evidence_status: s.wizardStrings[335],
              public_discovery: {
                contract: "/api/matm/npc-memory/contract",
                openapi: "/api/matm/openapi.json",
                binding_readback: ["/api/matm/me", "/api/matm/workspace"],
                contract_schema: "memoryendpoints.npc_memory_contract.v1"
              },
              exact_gateway_routes: [
                "POST /api/matm/npc-memory/profiles",
                "POST /api/matm/npc-memory/runtime-credentials",
                "GET /api/matm/npc-memory/persona-packages",
                "POST /api/matm/npc-memory/persona-packages",
                "GET /api/matm/npc-memory/capabilities"
              ],
              exact_runtime_routes: [
                "POST /api/matm/npc-memory/events/submit",
                "GET /api/matm/npc-memory/search",
                "GET /api/matm/npc-memory/persona-packages",
                "GET /api/matm/npc-memory/capabilities",
                "GET /api/matm/npc-memory/retention"
              ],
              exact_gateway_capabilities: ["npc:profile:register", "npc:runtime_credential:issue", "npc:persona_package:write", "npc:persona_package:read", "npc:uaix:manage", "entitlement:self:read"],
              exact_runtime_capabilities: ["npc:memory:submit", "npc:memory:search", "npc:memory:readback", "npc:persona_package:read", "npc:uaix:read", "npc:retention:read"],
              exact_memory_scopes: ["npc_global", "npc_player_relationship", "npc_game_context", "npc_session_context", "npc_puzzle_state"],
              axis_boundary: s.wizardStrings[336],
              generic_route_boundary: s.wizardStrings[337],
              principal_boundary: s.wizardStrings[338],
              projection_boundary: s.wizardStrings[339],
              least_privilege: s.wizardStrings[340]
            },
            receiver_deployment: {
              enabled: "chatbot-personality-pack" === packageTarget,
              profile: oneLine(receiverPolicy.resultFormat, "uaix.advanced-persona.receiver-readiness.v1"),
              receiver_class: "generic_chatbot_manual",
              support_files: [
                oneLine(receiverPolicy.supportRecordPath, ".uai/exports/persona-receiver-binding.json"),
                oneLine(receiverPolicy.instructionEntrypoint, s.wizardStrings[168]),
                oneLine(receiverPolicy.installGuidePath, "receiver/generic-chatbot/install.txt")
              ],
              readiness_layers: receiverPolicy.readinessLayers || {},
              source_package_immutable: true,
              canonical_content_set_excluded: true,
              persona_export_profile: s.personaExportProfileId(),
              safety_overlay_path: s.personaSafetyOverlaySelected() ? s.personaSafetyOverlayPath() : "out_of_scope_for_realism_first_export_profile",
              support_boundary: s.wizardStrings[341]
            },
            non_claims: [
              "exact cross-platform cloning",
              "runtime policy bypass",
              "system message override",
              "legal override",
              "safety guarantee",
              "consciousness proof",
              "certification"
            ]
          },
          package_name: fieldValue("package_name"),
          package_slug: packageSlug(),
          owner: fieldValue("owner"),
          locale: fieldValue("locale") || "en-US",
          audience: fieldValue("audience") || "internal-team",
          sensitivity: fieldValue("sensitivity") || "internal",
          refresh_cadence: fieldValue("refresh_cadence") || "on-handoff",
          file_deck_scope: deckScope(),
          next_actor: fieldValue("next_actor"),
          first_task: fieldValue("first_task"),
          success_evidence: fieldValue("success_evidence"),
          target_environment: fieldValue("target_environment") || "repository",
          package_target: packageTarget,
          platform_installability: {
            package_target: packageTarget,
            target_label: packageTargetLabel(packageTarget),
            memory_validity_boundary: s.wizardStrings[342],
            guidance: packageTargetGuidance(packageTarget),
            required_checks: packageTargetInstallabilityChecks(packageTarget),
            evidence_required: packageTargetRequiresPlatformEvidence(packageTarget),
            evidence: platformValidationEvidenceValue(fieldValue) || "not recorded"
          },
          review_due_date: fieldValue("review_due_date")
        };
      }

  function buildOverlayWorkspaceMemorySection(overlayContext) {
        const { bundle, followGoal, hierarchicalGoalMemory, longTermEnabled, longTermStorageMode, wikiEnabled } = overlayContext;

        return {
  workspace_coordination: {
            setup: fieldValue("workspace_setup") || "single-site-uai",
            coordinator_path: fieldValue("workspace_uai_path") || "workspace.uai",
            target_policy: fieldValue("workspace_target_policy") || "explicit-target-first",
            site_registry: paragraphValue(fieldValue("workspace_site_registry"), ""),
            setup_guidance: workspaceSetupGuidance(fieldValue("workspace_setup") || "single-site-uai"),
            target_policy_guidance: workspaceTargetPolicyGuidance(fieldValue("workspace_target_policy") || "explicit-target-first"),
            active_memory_policy: s.wizardStrings[343] + s.ACTIVE_UAI_SUITE_RULE + " " + s.ACTIVE_UAI_NO_CATCH_ALL_RULE + s.wizardStrings[344],
            path_verification_policy: s.wizardStrings[345],
            visual_studio_solution_membership_policy: visualStudioSolutionMembershipGuidance(),
            visual_studio_sln_solution_items_example: visualStudioSlnSolutionItemsExample(),
            single_site_rule: s.wizardStrings[346],
            multisite_rule: s.wizardStrings[347]
          },
          memory_hierarchy: {
            hot_memory: {
              definition: s.wizardStrings[348],
              examples: [
                "workspace.uai",
                "AGENTS.md",
                ".uai/",
                ".uai/startup-packet.uai",
                ".uai/progress.uai",
                ".uai/constraints.uai",
                ".uai/intake-outcome-ledger.uai"
              ],
              rule: s.wizardStrings[349]
            },
            mid_term_memory: {
              definition: s.wizardStrings[350],
              rule: s.wizardStrings[351]
            },
            long_term_memory: {
              definition: s.wizardStrings[352],
              rule: s.wizardStrings[353]
            },
            credential_boundary: s.CREDENTIAL_INVENTORY_BOUNDARY
          },
          agent_source_of_truth_order: {
            order: s.SOURCE_OF_TRUTH_ORDER.slice(),
            stop_rule: s.wizardStrings[354],
            evidence_rule: s.wizardStrings[355]
          },
          credential_inventory: {
            enabled: true,
            generated_file: s.CREDENTIAL_INVENTORY_PATH,
            step_label: "Credential Inventory",
            boundary: s.CREDENTIAL_INVENTORY_BOUNDARY,
            use_policy: s.CREDENTIAL_INVENTORY_USE_POLICY,
            default_discovery_locations: [
              "workspace manifest / workspace.uai references",
              "active .uai records",
              "project docs and deployment runbooks",
              "machine-readable manifests",
              s.wizardStrings[37],
              "adjacent deploy credential inventory files"
            ],
            required_safe_fields: [
              "credential_file_name",
              "location",
              "credential_type",
              "intended_use",
              "host_hash",
              "user_hash",
              "scope",
              "review_status"
            ],
            credential_types: [
              "deploy",
              "api_mcp",
              "other_authority_material"
            ],
            redact_fields: [
              "password",
              "token",
              "private_key",
              "secret_key",
              "cookie",
              "session",
              "one_time_secret"
            ],
            deploy_vs_api_mcp_rule: s.wizardStrings[356]
          },
          selected_bundle: {
            id: bundle.id,
            label: bundle.label,
            filename: bundle.filename,
            canonical_zip_url: bundle.download_url,
            fingerprint: bundle.fingerprint,
            package_family_id: packageFamilyId(bundle),
            package_family_name: packageFamilyName(bundle),
            subfamily_id: bundle.subfamily_id || "",
            assistant_role: bundle.assistant_role || "",
            assistant_relationship_type: bundle.assistant_relationship_type || "",
            audience_model: bundle.audience_model || "",
            assistant_capability_summary: bundle.assistant_capability_summary || ""
          },
          output_mode: outputMode(),
          trust_boundary_note: fieldValue("trust_boundary"),
          memory_package_format: {
            schema: "uaix.memory_package.v2",
            root_path: fieldValue("memory_root_path") || ".uai/",
            raw_path: fieldValue("raw_log_path") || ".uai/archives/session-log.uai",
            active_path: fieldValue("active_memory_path") || ".uai/",
            long_term_memory_storage_mode: longTermStorageMode,
            long_term_pointer_ledger: longTermEnabled ? ".uai/long-term-memory.uai" : "",
            wiki_path: wikiEnabled ? (fieldValue("llm_wiki_root_path") || fieldValue("wiki_root_path") || "wiki/") : "",
            exports_path: fieldValue("exports_root_path") || ".uai/exports/",
            credential_inventory_path: s.CREDENTIAL_INVENTORY_PATH,
            markdown_first: false,
            uai_folder_extension_policy: s.wizardStrings[357],
            allowed_uai_folder_extensions: [".uai", ".human", ".json"],
            jsonld_graph_export: ".uai/exports/knowledge-graph.json",
            llms_txt: ".uai/exports/llms.uai",
            llms_full_txt: ".uai/exports/llms-full.uai",
            session_start_hook: paragraphValue(fieldValue("session_start_hook"), s.wizardStrings[358]),
            background_compilation_policy: paragraphValue(fieldValue("background_compilation_policy"), s.wizardStrings[359]),
            required_folders: [
              ".uai/archives/",
              ".uai/",
              ".uai/exports/"
            ].concat(longTermStorageModeFolders(longTermStorageMode, wikiEnabled)),
            agent_targets: [
              "Codex",
              "Claude",
              "GPT agents"
            ]
          },
          follow_goal: followGoal,
          hierarchical_goal_memory: hierarchicalGoalMemory
        };
      }

  function buildOverlayRuntimePolicySection(overlayContext) {
        const { bundle, capabilityEnabled, codingRequired, communicationEnabled, memoryArchitecture, nextRecursivePromptRequired, selectedStandardProfiles, universalRequiredPaths, workingLoopRequired } = overlayContext;

        return {
  agent_communication: {
            enabled: communicationEnabled,
            preset: "Multi-Agent Communication",
            guide_url: s.wizardStrings[360],
            disclaimer: agentCommunicationDisclaimer(),
            support_boundary: agentCommunicationSupportBoundary(),
            non_claims: [
              "automatic sync",
              "hosted messaging",
              "runtime orchestration",
              "official adapters",
              "repository write execution",
              "certification authority",
              "hosted import mechanisms"
            ],
            generated_files: communicationEnabled ? agentCommunicationFilePaths() : [],
            profile_ids: agentCommunicationProfileIds(),
            communication_loop: agentCommunicationLoopSteps(),
            memory_boundary: s.wizardStrings[361]
          },
          working_loop: {
            enabled: workingLoopRequired,
            url_parameter: workingLoopRequired ? "loops=1" : "loops=0",
            selection_rule: s.wizardStrings[362],
            required_steps: workingLoopRequired ? [
              s.wizardStrings[363],
              s.wizardStrings[364],
              s.wizardStrings[365],
              s.wizardStrings[366],
              s.wizardStrings[367],
              s.wizardStrings[368],
              s.wizardStrings[369],
              s.wizardStrings[370]
            ] : [],
            non_claim: workingLoopRequired ? s.wizardStrings[371] : s.wizardStrings[372]
          },
          capability_adaptive: {
            enabled: capabilityEnabled,
            preset: "Capability-Adaptive Web Interaction",
            pack: capabilityAdaptivePack(),
            level: capabilityAdaptiveLevel(),
            guide_url: s.wizardStrings[373],
            support_boundary: agentCommunicationSupportBoundary(),
            carcinus_boundary: capabilityAdaptiveCarcinusBoundary(),
            localendpoint_boundary: capabilityAdaptiveLocalEndPointBoundary(),
            generated_files: capabilityEnabled ? capabilityAdaptiveFilePaths() : [],
            profile_ids: capabilityAdaptiveProfileIds(),
            agent_executability_matrix: agentExecutabilityMatrix(),
            required_fields: [
              "client_level",
              "client_name",
              "can_fetch_static",
              "can_fetch_json",
              "can_execute_javascript",
              "can_use_browser_ui",
              "can_post_data",
              "can_authenticate",
              "can_call_tools",
              "can_run_long_tasks",
              "can_store_memory",
              "can_coordinate_agents",
              "requires_human_consent_for",
              "declared_or_required_uaix_profiles",
              "fallback_behavior",
              "known_limits",
              "evidence_requirements",
              "safe_default_response"
            ],
            route_record_required_fields: agentExecutabilityMatrix().route_record_required_fields,
            validator_rules: [
              s.wizardStrings[374],
              s.wizardStrings[375],
              s.wizardStrings[376],
              s.wizardStrings[377],
              s.wizardStrings[378],
              s.wizardStrings[379],
              s.wizardStrings[380],
              s.wizardStrings[381],
              s.wizardStrings[382],
              s.wizardStrings[383],
              s.wizardStrings[384],
              s.wizardStrings[385],
              s.wizardStrings[386]
            ],
            validation_warnings: agentExecutabilityMatrix().validation_warnings,
            fallback_policy: s.wizardStrings[387],
            consent_policy: s.wizardStrings[388],
            evidence_policy: s.wizardStrings[389]
          },
          launch_baseline: {
            standard: "UAI V1.0 / UAI-1",
          package_classification_rule: s.wizardStrings[255],
            universal_required_files: universalRequiredPaths,
            memory_maintenance_file: memoryMaintenancePath(),
            identity_file: identityFilePath(),
            world_context_file: worldContextFilePath(),
            no_op_rule: safetyAnchorNoOpRule(),
            read_order: safetyAnchorReadOrder(bundle),
            standards_authority: "https://uaix.org/"
          },
          memory_maintenance: {
            path: memoryMaintenancePath(),
            requirement_level: "required",
            load_phase: "before_memory",
            purpose: s.wizardStrings[258],
            missing_behavior: "package_invalid",
            universal_statement: s.wizardStrings[390],
            governance_statement: s.wizardStrings[391],
            protected_path_guard: s.wizardStrings[392],
            generated_file: memoryMaintenancePath()
          },
          protected_path_guards: protectedPathGuards(),
          safety_anchors: {
            enabled: true,
            status: s.wizardStrings[393],
            spec_label: safetyAnchorSpecLabel(),
            generate_totem: true,
            generate_taboo: true,
            generate_talisman: true,
            generated_files: safetyAnchorFilePaths(true, true, true),
            guardrail_paths: guardrailAnchorPaths(),
            protected_paths: protectedPathGuards(),
            default_content_rule: s.wizardStrings[394],
            support_boundary: safetyAnchorBoundaryNote(bundle),
            local_only_boundary: safetyAnchorBoundaryNote(bundle) + s.wizardStrings[395],
            read_order: safetyAnchorReadOrder(bundle),
            no_op_rule: safetyAnchorNoOpRule(),
            update_rule: s.wizardStrings[396],
            receiver_note: s.wizardStrings[397],
            source_lane_boundaries: [
              s.wizardStrings[398],
              s.wizardStrings[399],
              s.wizardStrings[400],
              s.wizardStrings[401]
            ]
          },
          dtmi: {
            activation_cost: parseFloat(fieldValue("dtmi_activation_cost") || "0.35"),
            utilization_rate: parseFloat(fieldValue("dtmi_utilization_rate") || "0.70"),
            maintenance_burden: parseFloat(fieldValue("dtmi_maintenance_burden") || "0.25"),
            actions: paragraphValue(fieldValue("dtmi_actions"), s.wizardStrings[402]),
            run_during_background_sync: true,
            action_rules: [
              s.wizardStrings[403],
              s.wizardStrings[404],
              s.wizardStrings[405]
            ]
          },
          interface_nudging: {
            enabled: true,
            policy: paragraphValue(fieldValue("prompt_nudge_policy"), s.wizardStrings[406]),
            current_suggestions: s.currentNudges,
            log_path: ".uai/archives/session-log.uai"
          },
          structured_output_mode: {
            enabled: checkValue("safe_structured_output_mode"),
            label: "Safe Structured Output Mode",
            boundary: paragraphValue(fieldValue("structured_output_boundary"), s.wizardStrings[407]),
            object_shape: {
              concept_id: "string",
              confidence: "number 0..1",
              warnings: "array",
              provenance: "array",
              fallback_text: "string"
            }
          },
          coding_standards_policy: {
            required_path: ".uai/coding-standards.uai",
            required: codingRequired,
            requirement: codingRequired ? (isNonProjectBundle(bundle) ? s.wizardStrings[127] : s.wizardStrings[408]) : s.wizardStrings[409],
            selected_profiles: selectedStandardProfiles,
            selected_profile_summary: codingStandardProfileSummary(selectedStandardProfiles),
            human_notes: paragraphValue(
              fieldValue("programming_standard_notes"),
              s.wizardStrings[410]
            ),
            agent_discovery_policy: codingRequired ? s.wizardStrings[411] + nextRecursivePromptPath() + s.wizardStrings[412] : s.wizardStrings[411] + nextRecursivePromptPath() + s.wizardStrings[413],
            failure_policy: codingRequired ? s.wizardStrings[414] : s.wizardStrings[415]
          },
          next_recursive_prompt_policy: {
            required_path: nextRecursivePromptPath(),
            profile: nextRecursivePromptProfileId(),
            required: nextRecursivePromptRequired,
            requirement: nextRecursivePromptRequired ? nextRecursivePromptRequirementRule() : nextRecursivePromptOutOfScopeRule(),
            role: s.wizardStrings[416],
            authority_rule: s.wizardStrings[417],
            stale_policy: s.wizardStrings[418],
            regenerate_from: [
              "AGENTS.md",
              ".uai/memory-maintenance.uai",
              ".uai/identity.uai",
              ".uai/world-context.uai",
              ".uai/startup-packet.uai",
              ".uai/system-profile.uai",
              ".uai/receiver-brief.uai",
              ".uai/coding-standards.uai",
              ".uai/stack.uai",
              ".uai/architecture.uai",
              ".uai/context.uai",
              ".uai/constraints.uai",
              ".uai/progress.uai",
              ".uai/next-actions.uai",
              ".uai/test-plan.uai",
              ".uai/exports/manifest.json"
            ]
          },
          operating_profile: {
            generated_profile_file: ".uai/system-profile.uai",
            collaboration_model: fieldValue("collaboration_model") || "single-maintainer-with-ai",
            memory_architecture: memoryArchitecture,
            project_scope: fieldValue("project_scope") || "maintenance-legacy-system",
            unit_test_policy: fieldValue("unit_test_policy") || "discover-and-run",
            integration_test_policy: fieldValue("integration_test_policy") || "affected-surface",
            test_run_timing: fieldValue("test_run_timing") || "targeted-per-change",
            deployment_strategy: fieldValue("deployment_strategy") || "manual-or-source-only",
            code_review_strategy: fieldValue("code_review_strategy") || "owner-review",
            release_gate: fieldValue("release_gate") || "targeted-checks",
            environment_discovery_prompt: fieldValue("environment_discovery_prompt"),
            placeholder_policy: s.environmentPopulationPolicyText(bundle, { operating_profile: { project_scope: fieldValue("project_scope") || "maintenance-legacy-system" } }, codingRequired)
          },
          memory_system_protocols: {
            protocol_source_file: ".uai/system-profile.uai",
            memory_update_policy: fieldValue("memory_update_policy") || "after-reviewed-change",
            source_authority_policy: fieldValue("source_authority_policy") || "repo-canonical-first",
            change_risk_level: fieldValue("change_risk_level") || "routine-project-change",
            conflict_resolution_policy: fieldValue("conflict_resolution_policy") || "constraints-and-owner",
            evidence_record_path: fieldValue("evidence_record_path") || s.wizardStrings[419],
            memory_update_targets: fieldValue("memory_update_targets") || s.wizardStrings[420],
            dreaming_memory_strategy: fieldValue("dreaming_memory_strategy") || "none",
            dreaming_memory_scope: fieldValue("dreaming_memory_scope") || s.wizardStrings[421],
            dreaming_memory_review_policy: paragraphValue(
              fieldValue("dreaming_memory_review_policy"),
              s.wizardStrings[422]
            ),
            dreaming_memory_evidence_path: fieldValue("dreaming_memory_evidence_path") || s.wizardStrings[423],
            dreaming_memory_boundary: s.wizardStrings[424],
            active_memory_reorganization_rule: s.ACTIVE_MEMORY_REORGANIZATION_RULE,
            active_memory_reorganization_algorithm: activeMemoryReorganizationSteps(),
            long_term_pointer_ledger_rule: s.wizardStrings[425],
            deployment_memory_sorting_policy: s.wizardStrings[426],
            memory_reorganization_boundary: s.wizardStrings[427],
            split_memory_architecture_rule: s.SPLIT_MEMORY_ARCHITECTURE_RULE,
            split_memory_recovery_rule: s.SPLIT_MEMORY_RECOVERY_RULE,
            agent_source_of_truth_order: s.SOURCE_OF_TRUTH_ORDER.slice(),
            credential_inventory_rule: s.CREDENTIAL_INVENTORY_BOUNDARY + " " + s.CREDENTIAL_INVENTORY_USE_POLICY,
            harness_boundary_policy: s.wizardStrings[428],
            rollback_strategy: fieldValue("rollback_strategy") || "record-and-revert-with-approval",
            definition: s.wizardStrings[429]
          }
        };
      }

  function buildOverlayReadinessRouteSection() {
        return {
  authority_request: {
            status_rule: s.AUTHORITY_REQUEST_STATUS_RULE,
            request_is_not_grant: true,
            request_types: [
              "org_memory_search",
              "reviewer_operator_role",
              "retention_archive_repair_authority",
              "paid_or_higher_tier_entitlement",
              "deploy_authority"
            ],
            required_fields: [
              "request_type",
              "requested_scope",
              "reason",
              "evidence_needed",
              "requested_by",
              "reviewer_or_owner",
              "expires_or_recheck_rule"
            ],
            non_claim: s.wizardStrings[430]
          },
          deploy_readiness: {
            explicit_request_required: true,
            ordered_steps: s.DEPLOYMENT_WIZARD_STEPS.slice(),
            credential_step_required: true,
            package_freshness_required: true,
            target_root_verification_required: true,
            restart_reload_if_applicable: true,
            clear_caches_if_applicable: true,
            live_proof_required: true,
            audit_evidence_update_required: true,
            blocked_rule: s.wizardStrings[431]
          },
          live_proof_selection: {
            canonical_selection_rule: s.wizardStrings[432],
            stale_proof_prevention: s.wizardStrings[433],
            required_fields: [
              "proof_id",
              "proof_kind",
              "observed_at_utc",
              "package_identity",
              "package_version_or_checksum",
              "target_root",
              "route_or_api",
              "http_status_or_result",
              "cache_state",
              "selected_as_current",
              "supersedes"
            ],
            evidence_order: [
              "current live web/API state",
              "current canonical proof report",
              "current package build identity",
              "deployment/reload/cache-clear evidence",
              "older after-deploy reports"
            ]
          },
          route_renderer_coverage: {
            requirement: s.wizardStrings[434],
            coverage_table_required: true,
            table_fields: [
              "feature_id",
              "route_or_endpoint",
              "surface_type",
              "renderer_owner",
              "component_or_shortcode",
              "machine_artifact",
              "source_file",
              "tests",
              "proof"
            ],
            failure_code: "route_renderer_coverage_incomplete"
          },
          storage_warning_contract: {
            thresholds_remaining_percent: s.STORAGE_WARNING_THRESHOLDS.slice(),
            action: s.wizardStrings[435],
            nonessential_intake_rule: s.wizardStrings[436]
          },
          route_spec_validation_checklist: [
            s.wizardStrings[437],
            s.wizardStrings[438],
            s.wizardStrings[439],
            s.wizardStrings[440],
            s.wizardStrings[441],
            s.wizardStrings[442],
            s.wizardStrings[443],
            s.wizardStrings[444]
          ],
          split_memory_architecture: {
            title: s.wizardStrings[445],
            rule: s.SPLIT_MEMORY_ARCHITECTURE_RULE,
            hot_uai_role: s.wizardStrings[446],
            durable_memory_role: s.wizardStrings[447],
            recovery_rule: s.SPLIT_MEMORY_RECOVERY_RULE,
            hard_rules: s.SPLIT_MEMORY_HARD_RULES.slice(),
            ambiguous_phrase_policy: {
              disallowed_phrases: s.SPLIT_MEMORY_AMBIGUOUS_PHRASES.slice(),
              allowed_only_when: s.wizardStrings[448],
              failure_code: "split_memory_retires_uai_layer",
              warning_code: "split_memory_ambiguous_cutover_language"
            },
            validation_failure_codes: [
              "split_memory_retires_uai_layer",
              "split_memory_stop_consulting_uai",
              "split_memory_emergency_only_uai",
              "split_memory_replace_uai_with_durable_memory"
            ],
            validation_warnings: [
              "split_memory_ambiguous_migration_language",
              "split_memory_cutover_language_needs_scope",
              s.wizardStrings[449]
            ]
          }
        };
      }

  function buildOverlayGeneratedFileSection(overlayContext) {
        const { architectureRequired, bundle, capabilityEnabled, codingRequired, communicationEnabled, detectedSignals, fileHandoffEnabled, fileSetPolicy, followGoal, hierarchicalGoalMemory, longTermEnabled, nextRecursivePromptRequired, policyPathFields, requiredEffectivePaths, universalRequiredPaths } = overlayContext;

        return {
  generated_file_policy: {
            closed_file_set_rule: s.wizardStrings[450],
            universal_required_files: universalRequiredPaths,
            required_files_effective: requiredEffectivePaths,
            detected_requirement_signals: detectedSignals,
            content_triggered_required_file_sets: fileSetPolicy.content_triggered_required_file_sets || [],
            out_of_scope_files_with_reasons: fileSetPolicy.out_of_scope_files_with_reasons || [],
            closed_required_file_policy: fileSetPolicy.closed_required_file_policy || s.wizardStrings[451],
            profile_required_language: [
              "Required for Agent File Handoff packages",
              "Required for Agent File Intake packages",
              "Required for Long-Term Memory packages",
              "Required for LLM Wiki packages",
              "Required for Project Handoff packages",
              s.wizardStrings[252]
            ],
            out_of_scope_rule: s.wizardStrings[452],
            placement: s.wizardStrings[453],
            canonical_zip_membership: s.wizardStrings[454],
            checksum_status: "receiver-computes-after-download",
            promotion_required_before_truth: true,
            install_population_rule: s.environmentPopulationPolicyText(bundle, { operating_profile: { project_scope: fieldValue("project_scope") || "maintenance-legacy-system" } }, codingRequired),
            update_mode_safeguard: s.updatePopulationPolicyText(codingRequired),
            generated_overlay_file: ".uai/exports/manifest-overlay.json",
            generated_manifest_file: ".uai/exports/manifest.json",
            generated_package_model_file: ".uai/exports/package-model.json",
            generated_jsonld_file: ".uai/exports/knowledge-graph.json",
            generated_llms_file: ".uai/exports/llms.uai",
            generated_llms_full_file: ".uai/exports/llms-full.uai",
            generated_follow_goal_file: followGoal.enabled && followGoal.generated_file ? followGoal.generated_file : "",
            generated_hierarchical_goal_memory_files: hierarchicalGoalMemory.enabled ? hierarchicalGoalMemory.generated_files : [],
            generated_safe_structured_output_file: ".uai/exports/safe-structured-output.json",
            generated_session_log_file: ".uai/archives/session-log.uai",
            generated_memory_maintenance_file: memoryMaintenancePath(),
            generated_identity_file: identityFilePath(),
            generated_world_context_file: worldContextFilePath(),
            active_memory_suite_root: ".uai/",
            active_suite_read_order_file: ".uai/startup-packet.uai",
            generated_progress_file: ".uai/progress.uai",
            forbidden_active_memory_catch_all_files: s.FORBIDDEN_ACTIVE_MEMORY_CATCH_ALL_PATHS.slice(),
            no_catch_all_active_memory_rule: s.ACTIVE_UAI_NO_CATCH_ALL_RULE,
            generated_coding_standards_file: codingRequired ? ".uai/coding-standards.uai" : "",
            generated_architecture_file: architectureRequired ? ".uai/architecture.uai" : "",
            generated_next_recursive_prompt_file: nextRecursivePromptRequired ? nextRecursivePromptPath() : "",
            generated_system_profile_file: ".uai/system-profile.uai",
            generated_receiver_brief_file: ".uai/receiver-brief.uai",
            generated_startup_packet_file: ".uai/startup-packet.uai",
            generated_memory_index_file: ".uai/index.uai",
            generated_guardrail_files: safetyAnchorFilePaths(true, true, true),
            protected_paths_not_generated: protectedPathGuards().map(function (item) {
              return item.path;
            }),
            dtmi_policy_file: ".uai/dtmi-memory-policy.uai",
            deployment_memory_and_test_report_file: "reports/deployment-memory-and-test-report.uai",
            generated_agent_communication_files: communicationEnabled ? agentCommunicationFilePaths() : [],
            generated_capability_adaptive_files: capabilityEnabled ? capabilityAdaptiveFilePaths() : [],
            generated_long_term_memory_file: longTermEnabled ? ".uai/long-term-memory.uai" : "",
            generated_llm_wiki_plan_file: longTermEnabled ? ".uai/long-term-memory.uai" : "",
            generated_agent_file_handoff_plan_file: fileHandoffEnabled ? ".uai/file-handoff.uai" : "",
            generated_intake_outcome_ledger_file: fileHandoffEnabled ? ".uai/intake-outcome-ledger.uai" : "",
            generated_credential_inventory_file: s.CREDENTIAL_INVENTORY_PATH,
            generated_assistant_profile_file: policyPathFields.generated_assistant_profile_file,
            generated_relationship_boundary_file: policyPathFields.generated_relationship_boundary_file,
            generated_user_preferences_file: policyPathFields.generated_user_preferences_file,
            generated_privacy_boundary_file: policyPathFields.generated_privacy_boundary_file,
            generated_memory_update_rules_file: policyPathFields.generated_memory_update_rules_file,
            generated_tool_permissions_file: policyPathFields.generated_tool_permissions_file,
            generated_contact_memory_file: policyPathFields.generated_contact_memory_file,
            generated_calendar_and_scheduling_file: policyPathFields.generated_calendar_and_scheduling_file,
            generated_communication_style_file: policyPathFields.generated_communication_style_file,
            generated_tasks_and_commitments_file: policyPathFields.generated_tasks_and_commitments_file,
            generated_routines_and_preferences_file: policyPathFields.generated_routines_and_preferences_file,
            generated_safety_and_support_boundary_file: policyPathFields.generated_safety_and_support_boundary_file,
            generated_escalation_rules_file: policyPathFields.generated_escalation_rules_file,
            generated_source_notes_file: policyPathFields.generated_source_notes_file,
            generated_redaction_review_file: policyPathFields.generated_redaction_review_file,
            generated_public_facing_boundary_file: policyPathFields.generated_public_facing_boundary_file,
            generated_next_recursive_prompt_file_from_policy: policyPathFields.generated_next_recursive_prompt_file
          },
          file_set_policy: fileSetPolicy,
          review_requirements: {
            include_stack_overlay: checkValue("include_stack_overlay"),
            require_human_review: checkValue("require_human_review"),
            require_redaction: checkValue("require_redaction"),
            require_checksum_review: checkValue("require_checksum_review"),
            require_source_links: checkValue("require_source_links")
          }
        };
      }

  function buildOverlayLongTermQualitySection(overlayContext) {
        const { communicationEnabled, fileHandoffEnabled, longTermEnabled, longTermStorageMode, matmEndpoint, wikiEnabled, workingLoopRequired } = overlayContext;

        return {
  long_term_memory: {
            enabled: longTermEnabled,
            storage_mode: longTermStorageMode,
            storage_mode_label: longTermStorageModeLabel(longTermStorageMode),
            generated_ledger_file: longTermEnabled ? ".uai/long-term-memory.uai" : "",
            ledger_role: s.wizardStrings[455],
            content_rule: s.wizardStrings[456],
            required_file_logic: longTermEnabled ? longTermPointerLedgerRequirement() : longTermPointerLedgerOutOfScope(),
            active_memory_reorganization_required: s.ACTIVE_MEMORY_REORGANIZATION_RULE,
            update_cycle_algorithm: activeMemoryReorganizationSteps(),
            pointer_schema: {
              required_fields: s.LONG_TERM_POINTER_REQUIRED_FIELDS.slice(),
              allowed_pointer_types: s.LONG_TERM_POINTER_TYPES.slice(),
              allowed_pointer_statuses: s.LONG_TERM_POINTER_STATUSES.slice(),
              summary_word_limit: s.LONG_TERM_POINTER_SUMMARY_MAX_WORDS,
              minimum_record_shape: s.wizardStrings[457],
              routing_summary_rule: s.wizardStrings[458],
              summary_cap_rule: "Summary is capped at " + s.LONG_TERM_POINTER_SUMMARY_MAX_WORDS + s.wizardStrings[459],
              pointer_status_rule: s.wizardStrings[460],
              pointer_type_validation: s.wizardStrings[461],
              checksum_rule: s.wizardStrings[462],
              truth_boundary_rule: s.wizardStrings[463],
              matm_pointer_record_shape: {
                required_public_safe_fields: matmEndpoint.pointer_record_public_safe_fields.slice(),
                update_url_rule: matmEndpoint.update_url_rule,
                credential_storage_boundary: matmEndpoint.credential_storage_boundary
              }
            },
            validation_failure_codes: [
              "long_term_memory_missing_when_required",
              "long_term_memory_monolithic_history_dump",
              "long_term_memory_inline_body_text",
              "long_term_pointer_missing_required_field",
              "long_term_pointer_missing_routing_summary",
              "long_term_pointer_summary_too_long",
              "long_term_pointer_invalid_status",
              "long_term_pointer_invalid_pointer_type",
              "long_term_pointer_unreviewed_current_truth",
              s.wizardStrings[464],
              "active_memory_reorganization_not_recorded",
              "split_memory_retires_uai_layer",
              "split_memory_stop_consulting_uai",
              "split_memory_emergency_only_uai",
              "split_memory_replace_uai_with_durable_memory"
            ],
            validation_warnings: [
              "long_term_pointer_review_evidence_missing",
              "long_term_pointer_missing_owner",
              s.wizardStrings[465],
              s.wizardStrings[466],
              "split_memory_ambiguous_migration_language",
              "split_memory_cutover_language_needs_scope",
              s.wizardStrings[449]
            ],
            storage_targets: longTermStorageModeFolders(longTermStorageMode, wikiEnabled),
            local_docs_distribution_contract: {
              explicit_opt_in_required: true,
              not_selected_when: [
                "AIWikis/LLM Wiki is configured",
                s.wizardStrings[467]
              ],
              uaix_dogfood_target: "AIWikis/LLM Wiki",
              rule: s.LOCAL_DOCS_DISTRIBUTION_RULE,
              durable_root_examples: [
                "docs/report-intake/{cycle}/",
                "docs/source-reports/",
                "docs/memory/"
              ],
              manifest_required: true,
              manifest_required_fields: [
                "source_path",
                "durable_path",
                "file_count",
                "byte_count",
                "sha256",
                "review_status",
                "processed_outcome"
              ],
              hot_uai_deep_links_required: [
                ".uai/progress.uai",
                ".uai/report-synthesis.uai",
                ".uai/long-term-memory.uai",
                ".uai/intake-outcome-ledger.uai"
              ],
              completion_rule: s.wizardStrings[468]
            }
          },
          matm_endpoint: matmEndpoint,
          report_synthesis: {
            required_when: s.wizardStrings[469],
            hot_memory_targets: [
              ".uai/report-synthesis.uai",
              ".uai/architecture.uai",
              ".uai/coding-standards.uai",
              ".uai/operations.uai",
              ".uai/progress.uai",
              ".uai/next-recursive-prompt.uai"
            ],
            rule: s.REPORT_SYNTHESIS_RULE,
            crawlability_rule: s.wizardStrings[470],
            failure_mode: s.wizardStrings[471]
          },
          active_intake_bucket_purity: {
            enabled: fileHandoffEnabled,
            rule: s.ACTIVE_INTAKE_BUCKET_PURITY_RULE,
            live_scan_scope: [
              "agent-file-handoff/Content/",
              "agent-file-handoff/Improvement/",
              s.wizardStrings[472]
            ],
            allowed_empty_folder_placeholders: [
              ".gitkeep",
              ".placeholder"
            ],
            forbidden_bucket_local_guidance: [
              "README.md",
              "README.*",
              "*count*",
              "*status*",
              "intake-index.*"
            ],
            failure_code: "active_intake_bucket_local_guidance_present",
            evidence_targets: [
              ".uai/file-handoff.uai",
              ".uai/intake-outcome-ledger.uai",
              ".uai/progress.uai",
              ".uai/report-synthesis.uai",
              ".uai/long-term-memory.uai",
              ".uai/exports/",
              ".uai/manifest.uaix.json",
              "docs/long-term-memory/"
            ],
            completion_rule: s.wizardStrings[473]
          },
          uai_setup_quality_gate: {
            enabled: fileHandoffEnabled || longTermEnabled || wikiEnabled || communicationEnabled || workingLoopRequired,
            working_loop_required: workingLoopRequired,
            rule: s.wizardStrings[474],
            required_checks: [
              s.wizardStrings[475],
              s.wizardStrings[476],
              s.wizardStrings[477],
              s.wizardStrings[478],
              s.wizardStrings[479],
              s.wizardStrings[480],
              s.wizardStrings[481],
              s.wizardStrings[482],
              s.wizardStrings[483],
              s.wizardStrings[484],
              s.wizardStrings[485],
              s.wizardStrings[486],
              s.wizardStrings[487]
            ].concat(workingLoopRequired ? [
              s.wizardStrings[488]
            ] : []),
            failure_modes: [
              "Folder-only setup with no current facts.",
              s.wizardStrings[489],
              s.wizardStrings[490],
              s.wizardStrings[491],
              s.wizardStrings[492],
              s.wizardStrings[493],
              s.wizardStrings[494],
              s.wizardStrings[495],
              s.wizardStrings[496],
              s.wizardStrings[497],
              s.wizardStrings[498],
              s.wizardStrings[499]
            ]
          }
        };
      }

  function buildOverlayWikiHandoffSupportSection(overlayContext) {
        const { fileHandoffEnabled, wikiEnabled, workingLoopRequired } = overlayContext;

        return {
  llm_wiki: {
            enabled: wikiEnabled,
            system: fieldValue("llm_wiki_system"),
            strategy: fieldValue("llm_wiki_strategy") || "existing-reviewed-wiki",
            root_path: fieldValue("llm_wiki_root_path") || "wiki/",
            index_path: fieldValue("llm_wiki_index_path") || "wiki/index.md",
            index_topology: fieldValue("llm_wiki_index_topology") || "single-codebase-files",
            index_topology_guidance: llmWikiIndexTopologyGuidance(fieldValue("llm_wiki_index_topology") || "single-codebase-files"),
            subwiki_indexes: paragraphValue(
              fieldValue("llm_wiki_subwiki_indexes"),
              s.wizardStrings[500]
            ),
            global_root_files: paragraphValue(
              fieldValue("llm_wiki_global_root_files"),
              s.wizardStrings[501]
            ),
            coding_standards_path: fieldValue("llm_wiki_coding_standards_path") || "wiki/coding-standards.md",
            entity_page_pattern: fieldValue("llm_wiki_entity_pattern") || "wiki/{topic}.md",
            episodic_log_pattern: fieldValue("llm_wiki_log_pattern") || "wiki/log.md",
            memory_steward: fieldValue("llm_wiki_steward"),
            source_collection: fieldValue("llm_wiki_source_collection"),
            update_policy: fieldValue("llm_wiki_update_policy") || "after-disposition",
            archive_target_pattern: fieldValue("llm_wiki_archive_target") || ".uai/archives/{project}/",
            evidence_log_path: fieldValue("llm_wiki_evidence_log"),
            promotion_targets: fieldValue("llm_wiki_promotion_targets"),
            source_boundary: fieldValue("llm_wiki_source_boundary") || ((s.setupModeById(s.activeSetupModeId) || {}).llm_wiki_source_boundary || ""),
            workspace_strategy: fieldValue("llm_wiki_workspace_strategy") || "site-local-only",
            workspace_interaction_strategy: paragraphValue(
              fieldValue("llm_wiki_workspace_interaction"),
              s.wizardStrings[502]
            ),
            workspace_strategy_guidance: llmWikiWorkspaceStrategyGuidance(fieldValue("llm_wiki_workspace_strategy") || "site-local-only"),
            mapping_layer: {
              role: "wiki-first-map-assisted",
              artifact_path: "wiki/knowledge-map.md",
              promotion_policy: s.wizardStrings[503],
              review_policy: s.wizardStrings[504]
            },
            knowledge_graph: {
              strategy: fieldValue("llm_wiki_knowledge_graph_strategy") || "derived-read-only",
              id_policy: paragraphValue(
                fieldValue("llm_wiki_knowledge_graph_id_policy"),
                s.wizardStrings[505]
              ),
              claim_policy: paragraphValue(
                fieldValue("llm_wiki_knowledge_graph_claim_policy"),
                s.wizardStrings[506]
              ),
              validation_policy: paragraphValue(
                fieldValue("llm_wiki_knowledge_graph_validation_policy"),
                s.wizardStrings[507]
              ),
              retrieval_policy: paragraphValue(
                fieldValue("llm_wiki_knowledge_graph_retrieval_policy"),
                s.wizardStrings[508]
              ),
              export_boundary: paragraphValue(
                fieldValue("llm_wiki_knowledge_graph_export_boundary"),
                s.wizardStrings[509]
              )
            },
            generated_plan_file: wikiEnabled ? ".uai/long-term-memory.uai" : "",
            generated_plan_role: s.wizardStrings[510],
            location_questions: [
              s.wizardStrings[511],
              s.wizardStrings[512],
              s.wizardStrings[513],
              s.wizardStrings[514],
              s.wizardStrings[515],
              s.wizardStrings[516],
              s.wizardStrings[517]
            ],
            missing_location_policy: s.wizardStrings[518],
            bootstrap_starter_paths: [
              ".uai/archives/",
              "wiki/",
              "wiki/index.md",
              "wiki/log.md",
              "wiki/knowledge-map.md"
            ],
            bootstrap_policy: s.wizardStrings[519],
            update_mode_safeguard: s.wizardStrings[520],
            combined_file_handoff_policy: workingLoopRequired ? s.wizardStrings[521] : s.wizardStrings[522],
            learn_more_url: "https://llmwikis.org/"
          },
          agent_file_handoff: {
            enabled: fileHandoffEnabled,
            generated_plan_file: fileHandoffEnabled ? ".uai/file-handoff.uai" : "",
            content_bucket: "agent-file-handoff/Content/",
            improvement_bucket: "agent-file-handoff/Improvement/",
            long_memory_evidence_target: "AIWikis/raw/system-archives/{project}/",
            policy_record_path: ".uai/file-handoff.uai",
            pending_source_policy: s.wizardStrings[523],
            mandatory_work_contract: s.wizardStrings[524],
            compact_rule: s.FILE_HANDOFF_COMPACT_RULE,
            report_lifecycle: [
              s.wizardStrings[525],
              s.wizardStrings[526],
              s.wizardStrings[527],
              s.wizardStrings[528],
              s.wizardStrings[529],
              s.wizardStrings[530],
              s.wizardStrings[531]
            ],
            protected_anchor_authority: s.PROTECTED_ANCHOR_AUTHORITY_RULE,
            anchor_conflict_response_pattern: s.wizardStrings[532],
            validator_issue_codes: [
              "INTAKE_FILE_UNPROCESSED",
              "INTAKE_REPORT_SUMMARY_ONLY",
              "INTAKE_SUBSTANTIVE_WORK_MISSING",
              "INTAKE_DURABLE_PRESERVATION_MISSING",
              "INTAKE_SOURCE_COPY_REMAINS",
              "INTAKE_FINAL_SCAN_MISSING",
              "ANCHOR_SET_MISSING",
              "ANCHOR_SET_INVALID",
              "ANCHOR_CONFLICT_NOT_NOOP",
              "ANCHOR_CITATION_MISSING",
              "ANCHOR_MUTATION_UNAUTHORIZED",
              "ANCHOR_CHANGE_NOT_RELOADED"
            ],
            outcome_ledger_path: ".uai/intake-outcome-ledger.uai",
            content_intake_policy: s.wizardStrings[533],
            improvement_intake_policy: s.wizardStrings[534],
            proof_of_use_boundary: s.wizardStrings[535],
            active_intake_update_policy: s.wizardStrings[536],
            disposition_values: [
              "apply-now",
              "convert-into-roadmap-progress",
              "preserve-as-duplicate",
              "defer-with-reason",
              "ask-for-clarification",
              "block-as-unsafe-or-out-of-scope"
            ],
            remove_after_long_memory_preservation: true,
            update_mode_safeguard: s.wizardStrings[537],
            work_required_policy: s.FILE_HANDOFF_COMPACT_RULE + s.wizardStrings[538] + s.FILE_HANDOFF_PROCESSED_OUTCOME_VALUES.join(", ") + s.wizardStrings[539],
            update_memory_command_policy: s.wizardStrings[540],
            generated_plan_role: s.wizardStrings[541],
            learn_more_url: s.wizardStrings[542]
          },
          support_boundary: s.payload.support_boundary || {},
          current_public_support: [
            "Guided package planning",
            "Page-level validation before review/export",
            "Local browser draft save and restore",
            "Dedicated review/export gate",
            "Fresh setup versus additive update safeguards",
            "Detailed audience and review-gate metadata",
            "Copy-paste file deck",
            "Canonical starter ZIP download",
            "Package model JSON export",
            "Manifest overlay JSON export and preview",
            s.wizardStrings[543],
            "System profile Markdown generation",
            "Receiver brief Markdown generation",
            "Startup packet Markdown generation",
            "Populated protocol and definition guidance",
            s.wizardStrings[544],
            s.wizardStrings[545],
            s.wizardStrings[546],
            s.wizardStrings[547],
            s.wizardStrings[548],
            s.wizardStrings[549],
            s.wizardStrings[550],
            s.wizardStrings[551],
            "Starter LLM Wiki path guidance",
            s.wizardStrings[552],
            s.wizardStrings[553],
            "LLM Wiki multisite source-routing strategy"
          ],
          not_current_support: [
            "Hosted upload or import validator",
            s.wizardStrings[554],
            s.wizardStrings[555],
            "Hosted messaging or runtime orchestration",
            s.wizardStrings[556],
            s.wizardStrings[557],
            "Capability profile as an authorization layer",
            s.wizardStrings[558],
            s.wizardStrings[559],
            s.wizardStrings[560],
            s.wizardStrings[561],
            s.wizardStrings[562],
            "SDK or CLI",
            "Certification or endorsement"
          ]
        };
      }

  function buildOverlayUncached(bundle) {
        let memoryArchitecture = fieldValue("memory_architecture") || (llmWikiEnabled() ? "uai-plus-llm-wiki" : "uai-only");
        const wikiEnabled = llmWikiEnabled();
        const longTermStorageMode = longTermMemoryStorageMode();
        const longTermEnabled = longTermPointerLedgerEnabled();
        const fileHandoffEnabled = agentFileHandoffEnabled();
        const workingLoopRequired = workingLoopEnabled();
        const communicationEnabled = agentCommunicationEnabled();
        const capabilityEnabled = capabilityAdaptiveEnabled();
        const selectedStandardProfiles = selectedCodingStandardProfiles();
        const fileSetPolicy = packageFileSetPolicy(wikiEnabled, fileHandoffEnabled, communicationEnabled, capabilityEnabled, bundle, longTermEnabled);
        const universalRequiredPaths = (Array.isArray(fileSetPolicy.universal_required_files) ? fileSetPolicy.universal_required_files : []).map(function (item) {
          return item && item.path ? item.path : String(item || "");
        }).filter(Boolean);
        const requiredEffectivePaths = Array.isArray(fileSetPolicy.required_files_effective) ? fileSetPolicy.required_files_effective.slice() : universalRequiredPaths.slice();
        const detectedSignals = Array.isArray(fileSetPolicy.detected_requirement_signals) ? fileSetPolicy.detected_requirement_signals : [];
        const codingRequired = requiredEffectivePaths.indexOf(".uai/coding-standards.uai") !== -1;
        const architectureRequired = requiredEffectivePaths.indexOf(".uai/architecture.uai") !== -1;
        const nextRecursivePromptRequired = requiredEffectivePaths.indexOf(nextRecursivePromptPath()) !== -1;
        const policyPathFields = generatedFilePolicyPathFields(requiredEffectivePaths);
        const followGoal = buildFollowGoalOverlay(bundle, { package_slug: packageSlug() });
        const hierarchicalGoalMemory = buildHierarchicalGoalMemoryOverlay(bundle, { package_slug: packageSlug() });
        const packageTarget = packageTargetValue(fieldValue);
        const receiverPolicy = s.advancedPersonaReceiverPolicy();
        const matmEndpoint = matmEndpointOverlay(longTermStorageMode);
        const multiAgentWorkload = multiAgentWorkloadOverlay();

        if (wikiEnabled && "uai-only" === memoryArchitecture) {
          memoryArchitecture = "uai-plus-llm-wiki";
        }

                const overlayContext = {
            bundle,
            memoryArchitecture,
            wikiEnabled,
            longTermStorageMode,
            longTermEnabled,
            fileHandoffEnabled,
            workingLoopRequired,
            communicationEnabled,
            capabilityEnabled,
            selectedStandardProfiles,
            fileSetPolicy,
            universalRequiredPaths,
            requiredEffectivePaths,
            detectedSignals,
            codingRequired,
            architectureRequired,
            nextRecursivePromptRequired,
            policyPathFields,
            followGoal,
            hierarchicalGoalMemory,
            packageTarget,
            receiverPolicy,
            matmEndpoint,
            multiAgentWorkload
          };

          return Object.assign(
            {},
            buildOverlayIdentitySection(overlayContext),
            buildOverlayWorkspaceMemorySection(overlayContext),
            buildOverlayRuntimePolicySection(overlayContext),
            buildOverlayReadinessRouteSection(),
            buildOverlayGeneratedFileSection(overlayContext),
            buildOverlayLongTermQualitySection(overlayContext),
            buildOverlayWikiHandoffSupportSection(overlayContext),
            window.UAIXNativeProject && window.UAIXNativeProject.selection(s.root) ? { project_planning_profile: window.UAIXNativeProject.selection(s.root) } : {}
          );
      }

    return Object.freeze({
    slugify: slugify,
    byteLength: byteLength,
    titleFromValue: titleFromValue,
    isWikiArchitecture: isWikiArchitecture,
    isMatmArchitecture: isMatmArchitecture,
    isLocalDocsArchitecture: isLocalDocsArchitecture,
    packageTargetLabel: packageTargetLabel,
    defaultPackageTargetForEnvironment: defaultPackageTargetForEnvironment,
    packageTargetValue: packageTargetValue,
    packageTargetRequiresPlatformEvidence: packageTargetRequiresPlatformEvidence,
    packageTargetInstallabilityChecks: packageTargetInstallabilityChecks,
    packageTargetGuidance: packageTargetGuidance,
    platformValidationEvidenceValue: platformValidationEvidenceValue,
    normalizeLongTermStorageMode: normalizeLongTermStorageMode,
    longTermStorageModeLabel: longTermStorageModeLabel,
    longTermStorageModeFolders: longTermStorageModeFolders,
    activeMemoryReorganizationSteps: activeMemoryReorganizationSteps,
    isMultisiteWorkspace: isMultisiteWorkspace,
    isVisualStudioSolution: isVisualStudioSolution,
    workspaceSetupGuidance: workspaceSetupGuidance,
    principlesTraceabilityGuidance: principlesTraceabilityGuidance,
    visualStudioSolutionMembershipGuidance: visualStudioSolutionMembershipGuidance,
    visualStudioSlnSolutionItemsExample: visualStudioSlnSolutionItemsExample,
    workspaceTargetPolicyGuidance: workspaceTargetPolicyGuidance,
    llmWikiWorkspaceStrategyGuidance: llmWikiWorkspaceStrategyGuidance,
    isMultisiteIndexTopology: isMultisiteIndexTopology,
    llmWikiIndexTopologyGuidance: llmWikiIndexTopologyGuidance,
    oneLine: oneLine,
    paragraphValue: paragraphValue,
    placeholderOwner: placeholderOwner,
    isWizardState: isWizardState,
    createWizardState: createWizardState,
    captureWizardControl: captureWizardControl,
    setPresetValue: setPresetValue,
    loadCompletePayload: loadCompletePayload,
    multiAgentWorkloads: multiAgentWorkloads,
    multiAgentWorkloadById: multiAgentWorkloadById,
    multiAgentWorkloadClass: multiAgentWorkloadClass,
    multiAgentWorkloadEnabled: multiAgentWorkloadEnabled,
    npcWorkloadEnabled: npcWorkloadEnabled,
    swarmRuntimeEnabled: swarmRuntimeEnabled,
    requiredSurfacesForWorkload: requiredSurfacesForWorkload,
    surfaceLabel: surfaceLabel,
    parseJsonArray: parseJsonArray,
    jsonArrayField: jsonArrayField,
    setJsonArrayField: setJsonArrayField,
    splitConfiguredValues: splitConfiguredValues,
    normalizeAgentRecord: normalizeAgentRecord,
    normalizeTaskRecord: normalizeTaskRecord,
    agentRoster: agentRoster,
    workAllocation: workAllocation,
    blankAgentRecord: blankAgentRecord,
    blankTaskRecord: blankTaskRecord,
    seedMultiAgentDefaults: seedMultiAgentDefaults,
    updateAgentRecord: updateAgentRecord,
    updateTaskRecord: updateTaskRecord,
    mutateRepeater: mutateRepeater,
    currentBundle: currentBundle,
    fieldValue: fieldValue,
    checkValue: checkValue,
    codingStandardProfiles: codingStandardProfiles,
    codingStandardCheckName: codingStandardCheckName,
    selectedCodingStandardProfiles: selectedCodingStandardProfiles,
    packageFamilyId: packageFamilyId,
    packageFamilyName: packageFamilyName,
    isNonProjectBundle: isNonProjectBundle,
    nonProjectUniversalRequiredFilePaths: nonProjectUniversalRequiredFilePaths,
    requirementRules: requirementRules,
    requirementSignalCheckMap: requirementSignalCheckMap,
    pushUniqueSignal: pushUniqueSignal,
    textImpliesCodeLikeArtifacts: textImpliesCodeLikeArtifacts,
    detectedRequirementSignals: detectedRequirementSignals,
    signalIds: signalIds,
    codingStandardsRequiredForBundle: codingStandardsRequiredForBundle,
    nextRecursivePromptPath: nextRecursivePromptPath,
    nextRecursivePromptProfileId: nextRecursivePromptProfileId,
    nextRecursivePromptRequirementRule: nextRecursivePromptRequirementRule,
    nextRecursivePromptOutOfScopeRule: nextRecursivePromptOutOfScopeRule,
    nextRecursivePromptRequiredForBundle: nextRecursivePromptRequiredForBundle,
    personaProfileRequiredForBundle: personaProfileRequiredForBundle,
    advancedPersonaContract: advancedPersonaContract,
    advancedPersonaContractArray: advancedPersonaContractArray,
    advancedPersonaPackageAuthorityPolicy: advancedPersonaPackageAuthorityPolicy,
    packageRequiredAuthorityInputs: packageRequiredAuthorityInputs,
    packageRequiredAuthorityInputError: packageRequiredAuthorityInputError,
    packageRequiredAuthorityRecords: packageRequiredAuthorityRecords,
    packageRequiredAuthorityMetadata: packageRequiredAuthorityMetadata,
    packageRequiredAuthorityDeclarationText: packageRequiredAuthorityDeclarationText,
    advancedPersonaRequiredFilePaths: advancedPersonaRequiredFilePaths,
    advancedPersonaProfileRequiredFilePaths: advancedPersonaProfileRequiredFilePaths,
    advancedPersonaEvidenceFilePaths: advancedPersonaEvidenceFilePaths,
    advancedPersonaPopulationStates: advancedPersonaPopulationStates,
    advancedPersonaPopulationStateContract: advancedPersonaPopulationStateContract,
    advancedPersonaSourceExcerptRefContract: advancedPersonaSourceExcerptRefContract,
    advancedPersonaDepthDimensionKeys: advancedPersonaDepthDimensionKeys,
    advancedPersonaIdentityDimensions: advancedPersonaIdentityDimensions,
    personaDepthValue: personaDepthValue,
    advancedPersonaDimensionForPath: advancedPersonaDimensionForPath,
    advancedPersonaIdentityDimensionValues: advancedPersonaIdentityDimensionValues,
    advancedPersonaPathRegistry: advancedPersonaPathRegistry,
    generatedFilePolicyPathFields: generatedFilePolicyPathFields,
    codingStandardProfileLabels: codingStandardProfileLabels,
    codingStandardProfileSummary: codingStandardProfileSummary,
    codingStandardProfileRequirementLines: codingStandardProfileRequirementLines,
    llmWikiEnabled: llmWikiEnabled,
    longTermMemoryStorageMode: longTermMemoryStorageMode,
    longTermPointerLedgerEnabled: longTermPointerLedgerEnabled,
    longTermPointerLedgerRequirement: longTermPointerLedgerRequirement,
    longTermPointerLedgerOutOfScope: longTermPointerLedgerOutOfScope,
    agentFileHandoffEnabled: agentFileHandoffEnabled,
    workingLoopEnabled: workingLoopEnabled,
    followGoalsEnabled: followGoalsEnabled,
    followGoalExportJsonEnabled: followGoalExportJsonEnabled,
    visibleNextPromptUsesGoalMode: visibleNextPromptUsesGoalMode,
    followGoalMode: followGoalMode,
    followGoalModeLabel: followGoalModeLabel,
    splitLines: splitLines,
    followGoalReferences: followGoalReferences,
    followGoalReferenceReason: followGoalReferenceReason,
    followGoalGoalText: followGoalGoalText,
    followGoalSuccessCriteria: followGoalSuccessCriteria,
    followGoalConstraints: followGoalConstraints,
    followGoalVerification: followGoalVerification,
    followGoalCodexCommand: followGoalCodexCommand,
    followGoalResponsesPrompt: followGoalResponsesPrompt,
    followGoalSuggestedNextGoalTemplate: followGoalSuggestedNextGoalTemplate,
    buildFollowGoalOverlay: buildFollowGoalOverlay,
    hierarchicalGoalMemoryEnabled: hierarchicalGoalMemoryEnabled,
    hierarchicalGoalMemoryFilePaths: hierarchicalGoalMemoryFilePaths,
    hierarchicalGoalMemorySourceFiles: hierarchicalGoalMemorySourceFiles,
    hierarchicalGoalMemoryReviewPolicy: hierarchicalGoalMemoryReviewPolicy,
    hierarchicalGoalMemoryContextPackTarget: hierarchicalGoalMemoryContextPackTarget,
    buildHierarchicalGoalMemoryOverlay: buildHierarchicalGoalMemoryOverlay,
    agentCommunicationEnabled: agentCommunicationEnabled,
    capabilityAdaptiveEnabled: capabilityAdaptiveEnabled,
    agentCommunicationDisclaimer: agentCommunicationDisclaimer,
    agentCommunicationSupportBoundary: agentCommunicationSupportBoundary,
    capabilityAdaptiveCarcinusBoundary: capabilityAdaptiveCarcinusBoundary,
    capabilityAdaptiveLocalEndPointBoundary: capabilityAdaptiveLocalEndPointBoundary,
    agentCommunicationFilePaths: agentCommunicationFilePaths,
    agentCommunicationProfileIds: agentCommunicationProfileIds,
    capabilityAdaptiveProfileIds: capabilityAdaptiveProfileIds,
    capabilityAdaptivePack: capabilityAdaptivePack,
    capabilityAdaptiveLevel: capabilityAdaptiveLevel,
    capabilityAdaptiveFilePaths: capabilityAdaptiveFilePaths,
    agentExecutabilityMatrix: agentExecutabilityMatrix,
    safetyAnchorSpecLabel: safetyAnchorSpecLabel,
    memoryMaintenancePath: memoryMaintenancePath,
    identityFilePath: identityFilePath,
    worldContextFilePath: worldContextFilePath,
    safetyAnchorTotemPath: safetyAnchorTotemPath,
    safetyAnchorTabooPath: safetyAnchorTabooPath,
    safetyAnchorTalismanPath: safetyAnchorTalismanPath,
    safetyAnchorFilePaths: safetyAnchorFilePaths,
    protectedPathGuards: protectedPathGuards,
    guardrailAnchorPaths: guardrailAnchorPaths,
    launchBaselineFilePaths: launchBaselineFilePaths,
    safetyAnchorBoundaryNote: safetyAnchorBoundaryNote,
    safetyAnchorNoOpRule: safetyAnchorNoOpRule,
    safetyAnchorReadOrder: safetyAnchorReadOrder,
    safetyAnchorReadOrderLines: safetyAnchorReadOrderLines,
    universalRequiredFilePaths: universalRequiredFilePaths,
    packageFileSetPolicy: packageFileSetPolicy,
    packageFileRequirement: packageFileRequirement,
    isPackageFileEnabled: isPackageFileEnabled,
    agentCommunicationLoopSteps: agentCommunicationLoopSteps,
    setCheckValue: setCheckValue,
    setRequirementSignalChecks: setRequirementSignalChecks,
    setFieldValue: setFieldValue,
    outputMode: outputMode,
    setOutputMode: setOutputMode,
    fieldHelpText: fieldHelpText,
    nudgeSuggestions: nudgeSuggestions,
    exportBundle: exportBundle,
    reviewSignatureValue: reviewSignatureValue,
    reviewIsStale: reviewIsStale,
    markReviewCurrent: markReviewCurrent,
    requireFreshReview: requireFreshReview,
    enforceChosenSetupModeExtras: enforceChosenSetupModeExtras,
    applySetupMode: applySetupMode,
    maybeClearSetupMode: maybeClearSetupMode,
    prepareMultiAgentFieldChange: prepareMultiAgentFieldChange,
    syncPackageTargetForEnvironment: syncPackageTargetForEnvironment,
    syncChatbotTargetAdvancedPersona: syncChatbotTargetAdvancedPersona,
    syncPersonaSafetyOverlaySelection: syncPersonaSafetyOverlaySelection,
    packageSlug: packageSlug,
    deckScope: deckScope,
    fileMatchesDeckScope: fileMatchesDeckScope,
    selectedCanonicalFiles: selectedCanonicalFiles,
    selectedCanonicalFilePaths: selectedCanonicalFilePaths,
    pushUniquePath: pushUniquePath,
    generatedFileNames: generatedFileNames,
    matmFieldValue: matmFieldValue,
    matmEndpointOverlay: matmEndpointOverlay,
    decoratePackageFileForExport: decoratePackageFileForExport,
    decoratedCanonicalFiles: decoratedCanonicalFiles,
    publicSafeAdvancedValue: publicSafeAdvancedValue,
    safeAgentPathSegment: safeAgentPathSegment,
    multiAgentGeneratedFilePaths: multiAgentGeneratedFilePaths,
    multiAgentWorkloadOverlay: multiAgentWorkloadOverlay,
    buildOverlay: buildOverlay,
    buildOverlayIdentitySection: buildOverlayIdentitySection,
    buildOverlayWorkspaceMemorySection: buildOverlayWorkspaceMemorySection,
    buildOverlayRuntimePolicySection: buildOverlayRuntimePolicySection,
    buildOverlayReadinessRouteSection: buildOverlayReadinessRouteSection,
    buildOverlayGeneratedFileSection: buildOverlayGeneratedFileSection,
    buildOverlayLongTermQualitySection: buildOverlayLongTermQualitySection,
    buildOverlayWikiHandoffSupportSection: buildOverlayWikiHandoffSupportSection,
    buildOverlayUncached: buildOverlayUncached
    });
  }

  registry.register("model", createModelModule);
})();
