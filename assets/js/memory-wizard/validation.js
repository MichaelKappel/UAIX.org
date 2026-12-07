/**
 * Generated UAIX AI Memory Wizard validation module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createValidationModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function advancedValidationNode(fieldName, selector) {
        return (selector ? s.root.querySelector(selector) : null) ||
          (fieldName ? s.root.querySelector('[data-wizard-field="' + fieldName + '"]') : null) ||
          s.root.querySelector(s.wizardStrings[88]);
      }

  function addAdvancedError(errors, code, message, fieldName, selector) {
        const node = advancedValidationNode(fieldName, selector);

        if (!node) {
          return;
        }

        errors.push({
          node: node,
          code: code,
          message: "[" + code + "] " + s.uiText(message)
        });
      }

  function normalizedScope(value) {
        return String(value || "")
          .trim()
          .replace(/\\/g, "/")
          .replace(/\/(?:\*\*)?\*?$/, "")
          .replace(/\/$/, "")
          .toLowerCase();
      }

  function scopesOverlap(left, right) {
        const a = normalizedScope(left);
        const b = normalizedScope(right);

        if (!a || !b) {
          return false;
        }

        return a === b || a.indexOf(b + "/") === 0 || b.indexOf(a + "/") === 0;
      }

  function rosterWriteScopeOverlaps(records) {
        const conflicts = [];

        records.forEach(function (left, leftIndex) {
          records.slice(leftIndex + 1).forEach(function (right, offset) {
            s.splitConfiguredValues(left.write_scopes).forEach(function (leftScope) {
              s.splitConfiguredValues(right.write_scopes).forEach(function (rightScope) {
                if (scopesOverlap(leftScope, rightScope)) {
                  conflicts.push({
                    left_index: leftIndex,
                    right_index: leftIndex + offset + 1,
                    left_scope: leftScope,
                    right_scope: rightScope
                  });
                }
              });
            });
          });
        });

        return conflicts;
      }

  function taskDependencyCycle(records) {
        const graph = {};
        const state = {};
        let cycle = false;

        records.forEach(function (record) {
          if (record.task_id) {
            graph[record.task_id] = s.splitConfiguredValues(record.depends_on);
          }
        });

        function visit(id) {
          if (cycle || 2 === state[id]) {
            return;
          }
          if (1 === state[id]) {
            cycle = true;
            return;
          }

          state[id] = 1;
          (graph[id] || []).forEach(function (dependency) {
            if (Object.prototype.hasOwnProperty.call(graph, dependency)) {
              visit(dependency);
            }
          });
          state[id] = 2;
        }

        Object.keys(graph).forEach(visit);
        return cycle;
      }

  function containsSecretMaterial(value) {
        const text = String(value || "");

        return /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/i.test(text) ||
          /\b(?:sk-(?:proj-)?|ghp_|github_pat_|xox[baprs]-)[A-Za-z0-9_-]{12,}/.test(text) ||
          /\bBearer\s+[A-Za-z0-9._~+/-]{12,}/i.test(text) ||
          /(?:^|[?&\s;,])(?:password|passwd|access[_-]?token|refresh[_-]?token|api[_-]?key|secret(?:[_-]?key)?)\s*[:=]\s*["']?(?!\{|<|\[?redacted|vault:|env:|ref:)[^\s"'&,;]{8,}/i.test(text);
      }

  function advancedSecretMaterialDetected() {
        const values = [];

        s.root.querySelectorAll("[data-wizard-field]").forEach(function (node) {
          const name = node.getAttribute("data-wizard-field") || "";
          if (/^(?:multi_agent_|swarm_|npc_|matm_)/.test(name)) {
            values.push(node.value || "");
          }
        });

        values.push(JSON.stringify(s.agentRoster()), JSON.stringify(s.workAllocation()));
        return values.some(containsSecretMaterial);
      }

  function multiAgentValidationErrors(step) {
        const errors = [];
        const phase = String(step || "all");
        const workload = s.multiAgentWorkloadById(s.multiAgentWorkloadClass());
        let duplicate;
        let coordinator;

        if (!s.multiAgentWorkloadClass()) {
          if (s.legacyAdvancedDraft) {
            addAdvancedError(errors, "WIZ_SWARM_WORKLOAD_REQUIRED", s.wizardStrings[89], "multi_agent_workload_class");
          }
          return errors;
        }

        if (!workload) {
          addAdvancedError(errors, "WIZ_SWARM_WORKLOAD_UNKNOWN", s.wizardStrings[90], "multi_agent_workload_class");
          return errors;
        }

        const records = s.agentRoster();
        const tasks = s.workAllocation();
        const needsCodebase = ["multi_agent_same_codebase", "hybrid_multi_agent_system"].indexOf(workload.id) !== -1;
        const needsRuntime = ["distributed_agent_swarm", "database_backed_npc_population", "hybrid_multi_agent_system"].indexOf(workload.id) !== -1;
        const needsNpc = ["database_backed_npc_population", "hybrid_multi_agent_system"].indexOf(workload.id) !== -1;

        if (records.length < 2) {
          addAdvancedError(errors, "WIZ_SWARM_ROSTER_REQUIRED", s.wizardStrings[91], "multi_agent_workload_class");
        }

        records.forEach(function (record, index) {
          ["logical_id", "registered_name", "role"].forEach(function (field) {
            if (!s.oneLine(record[field])) {
              addAdvancedError(errors, "WIZ_SWARM_ROSTER_REQUIRED", s.wizardStrings[92], "multi_agent_workload_class", '[data-wizard-agent-row="' + index + '"] [data-wizard-agent-field="' + field + '"]');
            }
          });

          if ((needsCodebase || "distributed_agent_swarm" === workload.id) && !s.splitConfiguredValues(record.write_scopes).length) {
            addAdvancedError(errors, "WIZ_SWARM_WRITE_SCOPE_REQUIRED", s.wizardStrings[93], "multi_agent_workload_class", '[data-wizard-agent-row="' + index + '"] [data-wizard-agent-field="write_scopes"]');
          }
        });

        const logicalIds = records.map(function (record) {
          return s.oneLine(record.logical_id).toLowerCase();
        }).filter(Boolean);
        duplicate = logicalIds.filter(function (value, index) {
          return logicalIds.indexOf(value) !== index;
        })[0];
        if (duplicate) {
          addAdvancedError(errors, "WIZ_SWARM_DUPLICATE_LOGICAL_ID", "Logical agent IDs must be unique and stable.", "multi_agent_workload_class", '[data-wizard-agent-field="logical_id"]');
        }

        const registeredNames = records.map(function (record) {
          return s.oneLine(record.registered_name).toLowerCase();
        }).filter(Boolean);
        duplicate = registeredNames.filter(function (value, index) {
          return registeredNames.indexOf(value) !== index;
        })[0];
        if (duplicate) {
          addAdvancedError(errors, "WIZ_SWARM_DUPLICATE_REGISTERED_NAME", s.wizardStrings[94], "multi_agent_workload_class", '[data-wizard-agent-field="registered_name"]');
        }

        if (!s.oneLine(s.fieldValue("multi_agent_root_manifest_path"))) {
          addAdvancedError(errors, "WIZ_SWARM_AUTHORITY_REQUIRED", s.wizardStrings[95], "multi_agent_root_manifest_path");
        }

        if ("4" === phase || "all" === phase) {
          ["multi_agent_integration_authority", "multi_agent_task_claim_authority"].forEach(function (field) {
            if (!s.oneLine(s.fieldValue(field))) {
              addAdvancedError(errors, "WIZ_SWARM_AUTHORITY_REQUIRED", s.wizardStrings[96], field);
            }
          });

          if ((needsCodebase || needsNpc) && !s.oneLine(s.fieldValue("multi_agent_shared_state_authority"))) {
            addAdvancedError(errors, "WIZ_SWARM_AUTHORITY_REQUIRED", s.wizardStrings[97], "multi_agent_shared_state_authority");
          }

          if ((needsCodebase || "hybrid_multi_agent_system" === workload.id) && !s.oneLine(s.fieldValue("multi_agent_database_migration_authority"))) {
            addAdvancedError(errors, "WIZ_SWARM_AUTHORITY_REQUIRED", s.wizardStrings[98], "multi_agent_database_migration_authority");
          }

          if (tasks.length < 1) {
            addAdvancedError(errors, "WIZ_SWARM_TASK_REQUIRED", "Add at least one bounded task allocation.", "multi_agent_task_claim_authority");
          }

          tasks.forEach(function (task, index) {
            if (!task.task_id || !task.owner_logical_id || !task.write_scope) {
              addAdvancedError(errors, "WIZ_SWARM_TASK_REQUIRED", s.wizardStrings[99], "multi_agent_task_claim_authority", '[data-wizard-task-row="' + index + '"] [data-wizard-task-field="task_id"]');
            } else if (logicalIds.indexOf(task.owner_logical_id.toLowerCase()) === -1) {
              addAdvancedError(errors, "WIZ_SWARM_TASK_OWNER_UNKNOWN", s.wizardStrings[100], "multi_agent_task_claim_authority", '[data-wizard-task-row="' + index + s.wizardStrings[101]);
            }
          });

          if (taskDependencyCycle(tasks)) {
            addAdvancedError(errors, "WIZ_SWARM_TASK_CYCLE", "Task dependencies must not contain a cycle.", "multi_agent_task_claim_authority", '[data-wizard-task-field="depends_on"]');
          }

          if ("disjoint-required" === s.fieldValue("multi_agent_conflict_policy") && rosterWriteScopeOverlaps(records).length) {
            addAdvancedError(errors, "WIZ_SWARM_WRITE_SCOPE_OVERLAP", s.wizardStrings[102], "multi_agent_conflict_policy", '[data-wizard-agent-field="write_scopes"]');
          }

          if (needsRuntime) {
            coordinator = s.oneLine(s.fieldValue("swarm_coordinator_logical_id"));
            if (!coordinator || logicalIds.indexOf(coordinator.toLowerCase()) === -1) {
              addAdvancedError(errors, "WIZ_SWARM_COORDINATOR_REQUIRED", s.wizardStrings[103], "swarm_coordinator_logical_id");
            }
            ["swarm_coordinator_epoch", "swarm_message_transport_ref", "swarm_acknowledgement_policy", "swarm_cursor_policy", "swarm_idempotency_policy"].forEach(function (field) {
              if (!s.oneLine(s.fieldValue(field))) {
                addAdvancedError(errors, "WIZ_SWARM_RUNTIME_CONTRACT_REQUIRED", s.wizardStrings[104], field);
              }
            });
            if (parseInt(s.fieldValue("swarm_lease_duration_seconds"), 10) < 1) {
              addAdvancedError(errors, "WIZ_SWARM_LEASE_REQUIRED", s.wizardStrings[105], "swarm_lease_duration_seconds");
            }
          }
        }

        if (("3" === phase || "all" === phase) && needsNpc) {
          ["npc_population_id", "npc_persona_template_id", "npc_memory_namespace", "npc_world_session_scope"].forEach(function (field) {
            if (!s.oneLine(s.fieldValue(field))) {
              addAdvancedError(errors, "WIZ_NPC_IDENTITY_REQUIRED", s.wizardStrings[106], field);
            }
          });
          if (!s.oneLine(s.fieldValue("npc_revision_lineage_policy"))) {
            addAdvancedError(errors, "WIZ_NPC_REVISION_LINEAGE_REQUIRED", s.wizardStrings[107], "npc_revision_lineage_policy");
          }
        }

        if (advancedSecretMaterialDetected()) {
          addAdvancedError(errors, "WIZ_SECRET_MATERIAL_DETECTED", s.wizardStrings[108], "multi_agent_workload_class");
        }

        return errors;
      }

  function validateStep(step, focusErrors) {
        const panel = s.currentStepPanel(step);
        let errors = [];

        s.clearErrors();

        if (!panel) {
          return true;
        }

        panel.querySelectorAll(s.wizardStrings[109]).forEach(function (node) {
          if (node.closest("[data-wizard-ux-inactive]")) return;
          const message = s.fieldError(node);

          if (message) {
            errors.push({
              node: node,
              message: message
            });
          }
        });

        if ("2" === String(step)) {
          const packageTargetNode = panel.querySelector('[data-wizard-field="package_target"]');
          const platformEvidenceNode = panel.querySelector(s.wizardStrings[110]);
          const personaSafetyOverlayNode = panel.querySelector(s.wizardStrings[111]);
          const packageAuthoritiesNode = panel.querySelector(s.wizardStrings[112]);
          const packageTarget = s.packageTargetValue(s.fieldValue);

          if (packageTargetNode && "wordpress" === s.fieldValue("target_environment") && "memory-only-starter" === packageTarget) {
            errors.push({
              node: packageTargetNode,
              message: s.uiText(s.wizardStrings[113])
            });
          }

          if (platformEvidenceNode && s.packageTargetRequiresPlatformEvidence(packageTarget) && !s.platformValidationEvidenceValue(s.fieldValue)) {
            errors.push({
              node: platformEvidenceNode,
              message: s.uiFormat(s.wizardStrings[114], { target: s.packageTargetLabel(packageTarget) })
            });
          }

          if (personaSafetyOverlayNode && s.personaSafetyOverlaySelected() && !s.personaSafetyOverlayInputText()) {
            errors.push({
              node: personaSafetyOverlayNode,
              message: s.uiText(s.wizardStrings[115])
            });
          }

          if (packageAuthoritiesNode && s.packageRequiredAuthorityInputError()) {
            errors.push({
              node: packageAuthoritiesNode,
              message: s.uiText(s.packageRequiredAuthorityInputError())
            });
          } else if (
            packageAuthoritiesNode
            && Array.isArray(s.packageRequiredAuthorityInputs())
            && s.packageRequiredAuthorityInputs().length
            && "chatbot-personality-pack" !== packageTarget
          ) {
            errors.push({
              node: packageAuthoritiesNode,
              message: s.uiText(s.wizardStrings[116])
            });
          }
        }

        if ("3" === String(step) || "4" === String(step)) {
          errors = errors.concat(multiAgentValidationErrors(step));
        }

        if ("8" === String(step) && s.followGoalsEnabled()) {
          const goalNode = panel.querySelector('[data-wizard-field="follow_goal_text"]');
          const criteriaNode = panel.querySelector(s.wizardStrings[117]);
          const verificationNode = panel.querySelector(s.wizardStrings[118]);
          const pauseNode = panel.querySelector(s.wizardStrings[119]);
          const resumeNode = panel.querySelector(s.wizardStrings[120]);
          const goalText = s.followGoalGoalText();

          if (goalNode && "" === s.oneLine(goalText)) {
            errors.push({
              node: goalNode,
              message: s.uiText(s.wizardStrings[121])
            });
          }

          if (goalNode && goalText.length > 4000) {
            errors.push({
              node: goalNode,
              message: s.uiText(s.wizardStrings[122])
            });
          }

          if (criteriaNode && !s.followGoalSuccessCriteria("").length) {
            errors.push({
              node: criteriaNode,
              message: s.uiText(s.wizardStrings[123])
            });
          }

          if (verificationNode && !s.splitLines(s.fieldValue("follow_goal_verification")).length) {
            errors.push({
              node: verificationNode,
              message: s.uiText(s.wizardStrings[124])
            });
          }

          if ("paused" === s.fieldValue("follow_goal_status")) {
            if (pauseNode && !s.oneLine(s.fieldValue("follow_goal_pause_reason"))) {
              errors.push({
                node: pauseNode,
                message: s.uiText(s.wizardStrings[125])
              });
            }

            if (resumeNode && !s.oneLine(s.fieldValue("follow_goal_resume_condition"))) {
              errors.push({
                node: resumeNode,
                message: s.uiText(s.wizardStrings[126])
              });
            }
          }
        }

        if (errors.length > 0) {
          s.showErrors(errors);
          s.status(s.uiFormat("Review {count} item(s) before continuing", { count: errors.length }));
          if (!focusErrors && errors[0] && errors[0].node) {
            errors[0].node.focus();
          }
          return false;
        }

        return true;
      }

  function validateBeforeReview() {
        let step;

        for (step = 1; step < s.totalSteps; step += 1) {
          if (!validateStep(step, false)) {
            s.goToStep(step, true);
            validateStep(step, true);
            return false;
          }
        }

        s.clearErrors();
        return true;
      }

  function enforceReviewGates() {
        const audience = s.fieldValue("audience");
        const sensitivity = s.fieldValue("sensitivity");
        const risk = s.fieldValue("change_risk_level");
        const sensitiveShare = "external-vendor" === audience ||
          "confidential" === sensitivity ||
          "restricted" === sensitivity;
        const highRisk = "production-impacting" === risk ||
          "security-privacy-sensitive" === risk;

        if (sensitiveShare || highRisk) {
          s.setCheckValue("require_human_review", true);
        }

        if (sensitiveShare || "security-privacy-sensitive" === risk) {
          s.setCheckValue("require_redaction", true);
        }
      }

  function advancedPersonaFailureResult(code, path, message) {
        return {
          valid: false,
          status: "fail",
          diagnostics: [{
            code: code,
            severity: "error",
            path: path || "",
            message: message
          }]
        };
      }

  function advancedPersonaConformanceError(stage, result) {
        const validator = s.advancedPersonaValidatorApi();
        const detail = validator && "function" === typeof validator.diagnosticText
          ? validator.diagnosticText(result, 2)
          : ((result.diagnostics || []).map(function (diagnostic) {
            return diagnostic.code + (diagnostic.path ? " " + diagnostic.path : "") + ": " + diagnostic.message;
          }).slice(0, 2).join(" "));
        const error = new Error("Advanced Persona ZIP " + stage + " blocked. " + detail);

        error.name = "UAIXAdvancedPersonaConformanceError";
        error.uaixAdvancedPersonaConformance = true;
        error.validationResult = result;

        return error;
      }

  function advancedPersonaValidationSnapshot(generatedPackageFiles, canonicalPackageFiles, _overlay) {
        const validator = s.advancedPersonaValidatorApi();
        const contract = s.advancedPersonaContract();
        const packageFiles = s.preferGeneratedPackageFiles(generatedPackageFiles, canonicalPackageFiles);
        const packageEntries = s.packageFileEntries(packageFiles);
        const duplicatePaths = s.duplicatePackagePaths(packageFiles);
        let result;

        if (!validator || "function" !== typeof validator.validateEntries) {
          result = advancedPersonaFailureResult(
            "UAI-AP-FILESET-MISSING",
            "",
            s.wizardStrings[1768]
          );
        } else if (
          !contract.contractId
          || !Array.isArray(contract.sourcePersonaFiles)
          || !Array.isArray(contract.evidenceFiles)
        ) {
          result = advancedPersonaFailureResult(
            "UAI-AP-FILESET-MISSING",
            "",
            s.wizardStrings[1769]
          );
        } else if (duplicatePaths.length) {
          result = advancedPersonaFailureResult(
            "UAI-AP-FILESET-MISSING",
            duplicatePaths[0],
            "Every exported ZIP path must be unique."
          );
        } else {
          try {
            result = validator.validateEntries(packageEntries, contract, {
              expectedRoute: s.advancedPersonaCanonicalUpdateUrl()
            });
          } catch (error) {
            result = advancedPersonaFailureResult(
              "UAI-AP-FILESET-MISSING",
              "",
              s.wizardStrings[1770]
            );
          }
        }

        return {
          validator: validator,
          contract: contract,
          packageFiles: packageFiles,
          packageEntries: packageEntries,
          result: result
        };
      }

  function advancedPersonaReadinessActions(readinessResult) {
        return (
          readinessResult
          && Array.isArray(readinessResult.blockers)
          ? readinessResult.blockers
          : []
        ).map(function (blocker) {
          const parts = [];
          const blockerId = String(blocker && blocker.id ? blocker.id : "readiness_requirement");
          const blockerCount = Number(blocker && blocker.count ? blocker.count : 0);
          const blockerPaths = blocker && Array.isArray(blocker.paths) ? blocker.paths : [];
          const blockerFields = blocker && Array.isArray(blocker.fields) ? blocker.fields : [];
          const blockerAction = String(blocker && blocker.action ? blocker.action : "").trim();

          parts.push(blockerId + " (count " + String(blockerCount) + ")");
          if (blockerPaths.length) {
            parts.push("paths: " + blockerPaths.join(", "));
          }
          if (blockerFields.length) {
            parts.push("fields: " + blockerFields.join(", "));
          }
          if (blockerAction) {
            parts.push("action: " + blockerAction);
          }

          return parts.join("; ") + ".";
        }).filter(Boolean);
      }

  function advancedPersonaReadinessDetail(validationResult) {
        const readinessResult = validationResult && validationResult.readiness ? validationResult.readiness : null;
        const actions = advancedPersonaReadinessActions(readinessResult);

        if (!validationResult || !validationResult.valid || !readinessResult || "activation_blocked" === readinessResult.state) {
          return s.wizardStrings[1771]
            + (actions.length ? " Remaining actions: " + actions.join(" ") : "");
        }
        if ("activation_ready" === readinessResult.state) {
          return s.wizardStrings[1772];
        }
        if ("structurally_valid_scaffold" !== readinessResult.state) {
          return s.wizardStrings[1773];
        }

        return s.wizardStrings[1774]
          + (actions.length ? " Remaining actions: " + actions.join(" ") : "");
      }

  function advancedPersonaReadinessLabel(validationResult) {
        const readinessResult = validationResult && validationResult.readiness ? validationResult.readiness : null;

        if (!validationResult || !validationResult.valid || !readinessResult || "activation_blocked" === readinessResult.state) {
          return "Activation blocked";
        }
        if ("activation_ready" === readinessResult.state) {
          return "Activation ready";
        }
        if ("structurally_valid_scaffold" === readinessResult.state) {
          return "Structurally valid review scaffold";
        }

        return "Activation blocked";
      }

  function advancedPersonaReadinessItemState(validationResult) {
        const readinessResult = validationResult && validationResult.readiness ? validationResult.readiness : null;

        if (!validationResult || !validationResult.valid || !readinessResult || "activation_blocked" === readinessResult.state) {
          return "fail";
        }
        return "activation_ready" === readinessResult.state ? "pass" : "warn";
      }

  function advancedPersonaReadinessReportText(validationResult, overlay) {
        return JSON.stringify({
          report: "uaix.advanced-persona.readiness-report.v1",
          setup_url: overlay.wizard_update_url || s.setupModeUpdateUrl(),
          canonical_persona_update_route: s.advancedPersonaCanonicalUpdateUrl(),
          canonical_structural_preflight_valid: !!(validationResult && validationResult.valid),
          readiness_authority: "computed_shared_validator_result",
          readiness: validationResult && validationResult.readiness ? validationResult.readiness : null,
          support_boundary: s.wizardStrings[1775]
        }, null, 2) + "\n";
      }

  function currentAdvancedPersonaValidation(bundle, overlay, generatedPackageFiles, canonicalPackageFiles) {
        if (
          !overlay.advanced_persona_profile
          || !overlay.advanced_persona_profile.enabled
        ) {
          return null;
        }

        return advancedPersonaValidationSnapshot(
          generatedPackageFiles.filter(function (file) {
            return s.isPackageFileEnabled(file) && "string" === typeof file.content && file.path;
          }),
          canonicalPackageFiles.filter(function (file) {
            return s.isPackageFileEnabled(file) && "string" === typeof file.content && file.path;
          }),
          overlay
        ).result;
      }

  function buildReadinessItems(bundle) {
        const overlay = s.buildOverlay(bundle);
        const wiki = overlay.llm_wiki || {};
        const longTerm = overlay.long_term_memory || {};
        const fileHandoff = overlay.agent_file_handoff || {};
        const capability = overlay.capability_adaptive || {};
        const profile = overlay.operating_profile || {};
        const protocols = overlay.memory_system_protocols || {};
        const workspace = overlay.workspace_coordination || {};
        const standards = overlay.coding_standards_policy || {};
        const multiAgent = overlay.multi_agent_workload || {};
        const generated = s.generatedFiles(bundle);
        const canonical = s.decoratedCanonicalFiles(bundle, overlay);
        const advancedPersonaValidation = currentAdvancedPersonaValidation(bundle, overlay, generated, canonical);
        const generatedPaths = generated.map(function (file) {
          return file.path;
        });
        const packageFilesForHotDateScan = generated.concat(canonical).filter(function (file) {
          return s.isPackageFileEnabled(file) && "string" === typeof file.content && file.path;
        });
        const hotDateViolations = s.scanHotMemoryDateFiles(packageFilesForHotDateScan);
        const nextRecursiveRequired = generatedPaths.indexOf(s.nextRecursivePromptPath()) !== -1;
        const visibleCount = generated.concat(canonical).filter(function (file) {
          return s.fileMatchesDeckScope(file, overlay.file_deck_scope);
        }).length;
        const sensitiveShare = "external-vendor" === overlay.audience ||
          "restricted" === overlay.sensitivity ||
          "confidential" === overlay.sensitivity;
        const platformEvidence = s.platformValidationEvidenceValue(s.fieldValue);
        const platformRequiresEvidence = s.packageTargetRequiresPlatformEvidence(overlay.package_target);
        const items = [{
          state: s.oneLine(overlay.package_name) ? "pass" : "warn",
          label: "Package name",
          detail: s.oneLine(overlay.package_name) ? "Named package: " + s.oneLine(overlay.package_name) : s.wizardStrings[1821]
        }, {
          state: s.placeholderOwner(overlay.owner) ? "warn" : "pass",
          label: "Owner",
          detail: s.placeholderOwner(overlay.owner) ? s.wizardStrings[1822] : "Owner recorded: " + s.oneLine(overlay.owner)
        }, {
          state: visibleCount > 0 ? "pass" : "warn",
          label: "File deck",
          detail: String(visibleCount) + " files visible for the current deck scope."
        }, {
          state: hotDateViolations.length ? "fail" : "pass",
          label: "Hot .uai files are date-free",
          detail: hotDateViolations.length ? s.firstHotMemoryDateViolationText(hotDateViolations) + s.wizardStrings[1823] + s.HOT_MEMORY_DATE_REPAIR_COMMAND + "." : s.wizardStrings[1824]
        }, {
          state: platformRequiresEvidence && !platformEvidence ? "warn" : "pass",
          label: "Package target",
          detail: s.packageTargetLabel(overlay.package_target) + ". " + s.packageTargetGuidance(overlay.package_target)
        }, {
          state: platformRequiresEvidence ? (platformEvidence ? "pass" : "warn") : "info",
          label: "Platform installability",
          detail: platformRequiresEvidence ? (platformEvidence ? "Evidence recorded: " + platformEvidence : s.wizardStrings[1825] + s.packageTargetInstallabilityChecks(overlay.package_target).join(" ")) : s.wizardStrings[1826]
        }, {
          state: s.oneLine(overlay.first_task) ? "pass" : "warn",
          label: "First task",
          detail: s.oneLine(overlay.first_task) ? "Receiver start action recorded." : s.wizardStrings[1827]
        }, {
          state: !sensitiveShare || overlay.review_requirements.require_human_review ? "pass" : "warn",
          label: "Human review",
          detail: sensitiveShare ? s.wizardStrings[1828] : "Normal internal review boundary."
        }, {
          state: !sensitiveShare || overlay.review_requirements.require_redaction ? "pass" : "warn",
          label: "Redaction",
          detail: sensitiveShare ? s.wizardStrings[1829] : s.wizardStrings[1830]
        }, {
          state: overlay.review_requirements.require_checksum_review ? "pass" : "warn",
          label: "Identity evidence",
          detail: overlay.review_requirements.require_checksum_review ? "Checksum and file-count review required." : s.wizardStrings[1831]
        }, {
          state: s.oneLine(profile.collaboration_model) ? "pass" : "warn",
          label: "Collaboration model",
          detail: s.oneLine(profile.collaboration_model) ? "Operating model: " + s.titleFromValue(profile.collaboration_model) : s.wizardStrings[1832]
        }, {
          state: multiAgent.validation && "blocked" === multiAgent.validation.state ? "fail" : (multiAgent.enabled ? "pass" : "info"),
          label: "Advanced multi-agent workload",
          detail: multiAgent.validation && "blocked" === multiAgent.validation.state ? "[WIZ_SWARM_EXPORT_BLOCKED] Resolve: " + (multiAgent.validation.codes || []).join(", ") + "." : (multiAgent.enabled ? s.titleFromValue(multiAgent.workload_class) + " activates " + (multiAgent.declared_surfaces || []).join(", ") + s.wizardStrings[1833] : s.wizardStrings[1834] )
        }, {
          state: s.isMultisiteWorkspace(workspace.setup) && !s.oneLine(workspace.coordinator_path) ? "warn" : "pass",
          label: "Workspace setup",
          detail: s.workspaceSetupGuidance(workspace.setup || "single-site-uai") + " " + s.workspaceTargetPolicyGuidance(workspace.target_policy || "explicit-target-first")
        }, {
          state: s.oneLine(profile.memory_architecture) ? "pass" : "warn",
          label: "Memory architecture",
          detail: s.oneLine(profile.memory_architecture) ? "Architecture: " + s.titleFromValue(profile.memory_architecture) : s.wizardStrings[1835]
        }, {
          state: s.oneLine(profile.project_scope) ? "pass" : "warn",
          label: "Project scope",
          detail: s.oneLine(profile.project_scope) ? s.projectScopeGuidance(profile.project_scope) : s.wizardStrings[1836]
        }, {
          state: standards.required ? (standards.selected_profiles && standards.selected_profiles.length ? "pass" : "warn") : "info",
          label: "Coding standards",
          detail: standards.required ? (standards.selected_profiles && standards.selected_profiles.length ? "Required .uai/coding-standards.uai profiles: " + s.codingStandardProfileSummary(standards.selected_profiles) + "." : s.wizardStrings[1837]) : s.wizardStrings[1838]
        }, {
          state: nextRecursiveRequired ? "pass" : "info",
          label: "Next recursive prompt",
          detail: nextRecursiveRequired ? s.nextRecursivePromptPath() + s.wizardStrings[1839] : s.nextRecursivePromptOutOfScopeRule()
        }, {
          state: overlay.follow_goal && overlay.follow_goal.enabled ? (s.oneLine(overlay.follow_goal.goal_text) && overlay.follow_goal.success_criteria.length && overlay.follow_goal.verification.length ? "pass" : "warn") : "info",
          label: "Alternative: Follow Goals",
          detail: overlay.follow_goal && overlay.follow_goal.enabled ? "Runtime overlay enabled for " + s.followGoalModeLabel(overlay.follow_goal.mode) + ". Goal state is " + s.titleFromValue(overlay.follow_goal.status || "active") + s.wizardStrings[1840] : s.wizardStrings[1841]
        }, {
          state: overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? "pass" : "info",
          label: "Hierarchical Goal Memory",
          detail: overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? s.wizardStrings[1842] : s.wizardStrings[1843]
        }, {
          state: "not-applicable" === profile.unit_test_policy && "not-applicable" === profile.integration_test_policy ? "warn" : "pass",
          label: "Test strategy",
          detail: "Unit: " + s.titleFromValue(profile.unit_test_policy) + "; integration: " + s.titleFromValue(profile.integration_test_policy) + "."
        }, {
          state: s.oneLine(profile.deployment_strategy) ? "pass" : "warn",
          label: "Deployment strategy",
          detail: s.oneLine(profile.deployment_strategy) ? s.titleFromValue(profile.deployment_strategy) : s.wizardStrings[1844]
        }, {
          state: generatedPaths.indexOf(s.CREDENTIAL_INVENTORY_PATH) !== -1 ? "pass" : "warn",
          label: "Credential Inventory",
          detail: s.CREDENTIAL_INVENTORY_PATH + s.wizardStrings[1845]
        }, {
          state: overlay.deploy_readiness && overlay.deploy_readiness.explicit_request_required ? "pass" : "warn",
          label: "Deploy readiness",
          detail: s.wizardStrings[1846]
        }, {
          state: overlay.live_proof_selection && overlay.live_proof_selection.required_fields ? "pass" : "warn",
          label: "Live proof selection",
          detail: s.wizardStrings[1847]
        }, {
          state: overlay.route_renderer_coverage && overlay.route_renderer_coverage.coverage_table_required ? "pass" : "warn",
          label: "Route-to-renderer coverage",
          detail: s.wizardStrings[1848]
        }, {
          state: overlay.storage_warning_contract && Array.isArray(overlay.storage_warning_contract.thresholds_remaining_percent) ? "pass" : "warn",
          label: "Storage warnings",
          detail: s.wizardStrings[1849]
        }, {
          state: "no-formal-review" === profile.code_review_strategy && ("multi-user-team" === profile.collaboration_model || "multi-team-or-vendor" === profile.collaboration_model) ? "warn" : "pass",
          label: "Code review",
          detail: s.reviewGuidance(profile.code_review_strategy)
        }, {
          state: s.oneLine(protocols.source_authority_policy) ? "pass" : "warn",
          label: "Source authority",
          detail: s.sourceAuthorityGuidance(protocols.source_authority_policy)
        }, {
          state: s.oneLine(protocols.evidence_record_path) ? "pass" : "warn",
          label: "Evidence ledger",
          detail: s.oneLine(protocols.evidence_record_path) ? "Evidence path: " + s.oneLine(protocols.evidence_record_path) : s.wizardStrings[1850]
        }, {
          state: protocols.dreaming_memory_strategy && "none" !== protocols.dreaming_memory_strategy ? (s.oneLine(protocols.dreaming_memory_evidence_path) ? "pass" : "warn") : "info",
          label: "AI Dreaming Memory",
          detail: protocols.dreaming_memory_strategy && "none" !== protocols.dreaming_memory_strategy ? "Reviewed consolidation configured: " + s.titleFromValue(protocols.dreaming_memory_strategy) + ". Evidence path: " + s.oneLine(protocols.dreaming_memory_evidence_path, "not configured") : s.wizardStrings[1851]
        }, {
          state: "public-claim-change" === protocols.change_risk_level || "production-impacting" === protocols.change_risk_level || "security-privacy-sensitive" === protocols.change_risk_level ? "warn" : "pass",
          label: "Risk level",
          detail: s.riskGuidance(protocols.change_risk_level)
        }, {
          state: s.oneLine(protocols.rollback_strategy) ? "pass" : "warn",
          label: "Rollback",
          detail: s.rollbackGuidance(protocols.rollback_strategy)
        }];

        if (overlay.advanced_persona_profile && overlay.advanced_persona_profile.enabled) {
          items.push({
            state: advancedPersonaReadinessItemState(advancedPersonaValidation),
            label: "Advanced Persona readiness",
            detail: advancedPersonaReadinessDetail(advancedPersonaValidation)
          });
        }

        if (fileHandoff.enabled) {
          items.push({
            state: "pass",
            label: "Agent File Handoff",
            detail: s.wizardStrings[1852]
          });
        } else {
          items.push({
            state: "info",
            label: "Agent File Handoff",
            detail: s.wizardStrings[1853]
          });
        }

        items.push({
          state: generatedPaths.indexOf(s.memoryMaintenancePath()) !== -1 ? "pass" : "warn",
          label: s.memoryMaintenancePath(),
          detail: s.wizardStrings[1854]
        }, {
          state: generatedPaths.indexOf(s.identityFilePath()) !== -1 ? "pass" : "warn",
          label: s.identityFilePath(),
          detail: s.wizardStrings[1855]
        }, {
          state: generatedPaths.indexOf(s.worldContextFilePath()) !== -1 ? "pass" : "warn",
          label: s.worldContextFilePath(),
          detail: s.wizardStrings[1856]
        }, {
          state: generatedPaths.indexOf(s.safetyAnchorTotemPath()) !== -1 && generatedPaths.indexOf(s.safetyAnchorTabooPath()) !== -1 && generatedPaths.indexOf(s.safetyAnchorTalismanPath()) !== -1 ? "pass" : "warn",
          label: "Totem, Taboo, and Talisman",
          detail: s.wizardStrings[1857]
        });

        if (capability.enabled) {
          items.push({
            state: "pass",
            label: "Capability ladder",
            detail: s.wizardStrings[1858] + s.titleFromValue(capability.pack || s.capabilityAdaptivePack()) + " at " + s.oneLine(capability.level, s.capabilityAdaptiveLevel()) + "."
          }, {
            state: "pass",
            label: "Capability boundary",
            detail: s.agentCommunicationSupportBoundary()
          });
        } else {
          items.push({
            state: "info",
            label: "Capability ladder",
            detail: s.wizardStrings[1859]
          });
        }

        if (wiki.enabled) {
          items.push({
            state: s.oneLine(wiki.system) ? "pass" : "warn",
            label: "LLM Wiki system",
            detail: s.oneLine(wiki.system) || s.wizardStrings[1860]
          }, {
            state: s.placeholderOwner(wiki.memory_steward) ? "warn" : "pass",
            label: "Memory steward",
            detail: s.placeholderOwner(wiki.memory_steward) ? s.wizardStrings[1861] : s.oneLine(wiki.memory_steward)
          }, {
            state: s.oneLine(wiki.root_path) ? "pass" : "warn",
            label: "Wiki root",
            detail: s.oneLine(wiki.root_path) || s.wizardStrings[1862]
          }, {
            state: s.oneLine(wiki.index_path) ? "pass" : "warn",
            label: "Wiki index",
            detail: s.oneLine(wiki.index_path) || s.wizardStrings[1863]
          }, {
            state: s.oneLine(wiki.coding_standards_path) ? "pass" : "warn",
            label: "Coding standards",
            detail: s.oneLine(wiki.coding_standards_path) || s.wizardStrings[1864]
          }, {
            state: s.oneLine(wiki.evidence_log_path) ? "pass" : "warn",
            label: "Transfer evidence",
            detail: s.oneLine(wiki.evidence_log_path) || s.wizardStrings[1865]
          }, {
            state: s.oneLine(wiki.workspace_strategy) ? "pass" : "warn",
            label: "LLM Wiki workspace",
            detail: s.llmWikiWorkspaceStrategyGuidance(wiki.workspace_strategy || "site-local-only")
          }, {
            state: overlay.review_requirements.require_source_links ? "pass" : "warn",
            label: "Source links",
            detail: overlay.review_requirements.require_source_links ? s.wizardStrings[1866] : s.wizardStrings[1867]
          }, {
            state: wiki.knowledge_graph && s.oneLine(wiki.knowledge_graph.strategy) ? "pass" : "info",
            label: "Knowledge graph",
            detail: wiki.knowledge_graph ? "Graph strategy: " + s.titleFromValue(wiki.knowledge_graph.strategy || "derived-read-only") + s.wizardStrings[1868] : s.wizardStrings[1869]
          }, {
            state: "pass",
            label: "Map layer",
            detail: s.wizardStrings[1870]
          });
        } else {
          items.push({
            state: "info",
            label: "LLM Wiki configuration",
            detail: s.wizardStrings[1871]
          });
        }

        if (longTerm.enabled) {
          items.push({
            state: "pass",
            label: "Long-term pointer ledger",
            detail: s.wizardStrings[1872] + s.longTermStorageModeLabel(longTerm.storage_mode) + s.wizardStrings[1873]
          });
        } else {
          items.push({
            state: "info",
            label: "Long-term pointer ledger",
            detail: s.longTermPointerLedgerOutOfScope()
          });
        }

        return items;
      }

    return Object.freeze({
    advancedValidationNode: advancedValidationNode,
    addAdvancedError: addAdvancedError,
    normalizedScope: normalizedScope,
    scopesOverlap: scopesOverlap,
    rosterWriteScopeOverlaps: rosterWriteScopeOverlaps,
    taskDependencyCycle: taskDependencyCycle,
    containsSecretMaterial: containsSecretMaterial,
    advancedSecretMaterialDetected: advancedSecretMaterialDetected,
    multiAgentValidationErrors: multiAgentValidationErrors,
    validateStep: validateStep,
    validateBeforeReview: validateBeforeReview,
    enforceReviewGates: enforceReviewGates,
    advancedPersonaFailureResult: advancedPersonaFailureResult,
    advancedPersonaConformanceError: advancedPersonaConformanceError,
    advancedPersonaValidationSnapshot: advancedPersonaValidationSnapshot,
    advancedPersonaReadinessActions: advancedPersonaReadinessActions,
    advancedPersonaReadinessDetail: advancedPersonaReadinessDetail,
    advancedPersonaReadinessLabel: advancedPersonaReadinessLabel,
    advancedPersonaReadinessItemState: advancedPersonaReadinessItemState,
    advancedPersonaReadinessReportText: advancedPersonaReadinessReportText,
    currentAdvancedPersonaValidation: currentAdvancedPersonaValidation,
    buildReadinessItems: buildReadinessItems
    });
  }

  registry.register("validation", createValidationModule);
})();
