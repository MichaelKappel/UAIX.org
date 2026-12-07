/**
 * Generated UAIX AI Memory Wizard export-documents module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createExportDocumentsModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function collaborationGuidance(value) {
        if ("single-maintainer" === value) {
          return s.wizardStrings[563];
        }

        if ("single-maintainer-with-ai" === value) {
          return s.wizardStrings[564];
        }

        if ("multi-user-team" === value) {
          return s.wizardStrings[565];
        }

        if ("multi-team-or-vendor" === value) {
          return s.wizardStrings[566];
        }

        return s.wizardStrings[567];
      }

  function projectScopeGuidance(value) {
        if ("proof-of-concept" === value) {
          return s.wizardStrings[568];
        }

        if ("maintenance-legacy-system" === value) {
          return s.wizardStrings[569];
        }

        if ("greenfield-enterprise-software" === value) {
          return s.wizardStrings[570];
        }

        return s.wizardStrings[571];
      }

  function testPolicyGuidance(kind, value) {
        const prefix = "unit" === kind ? "Unit tests" : "Integration tests";

        if ("required-before-merge" === value) {
          return prefix + s.wizardStrings[572] + ("unit" === kind ? "UNIT_TEST_COMMAND" : "INTEGRATION_TEST_COMMAND") + "} here after inspecting the project.";
        }

        if ("when-code-changes" === value || "affected-surface" === value) {
          return prefix + s.wizardStrings[573];
        }

        if ("release-only" === value) {
          return prefix + s.wizardStrings[574];
        }

        if ("not-applicable" === value) {
          return prefix + s.wizardStrings[575];
        }

        return prefix + s.wizardStrings[576];
      }

  function deploymentGuidance(value) {
        if ("no-deploy" === value) {
          return s.wizardStrings[577];
        }

        if ("manual-or-source-only" === value) {
          return s.wizardStrings[578];
        }

        if ("ci-cd" === value) {
          return s.wizardStrings[579];
        }

        if ("wordpress-package" === value) {
          return s.wizardStrings[580];
        }

        if ("staged-release" === value) {
          return s.wizardStrings[581];
        }

        return s.wizardStrings[582];
      }

  function reviewGuidance(value) {
        if ("no-formal-review" === value) {
          return s.wizardStrings[583];
        }

        if ("owner-review" === value) {
          return s.wizardStrings[584];
        }

        if ("peer-review" === value) {
          return s.wizardStrings[585];
        }

        if ("security-privacy-review" === value) {
          return s.wizardStrings[586];
        }

        if ("external-acceptance" === value) {
          return s.wizardStrings[587];
        }

        return s.wizardStrings[588];
      }

  function memoryUpdateGuidance(value) {
        if ("after-reviewed-change" === value) {
          return s.wizardStrings[589];
        }

        if ("after-handoff" === value) {
          return s.wizardStrings[590];
        }

        if ("after-release" === value) {
          return s.wizardStrings[591];
        }

        if ("after-incident-or-audit-close" === value) {
          return s.wizardStrings[592];
        }

        if ("continuous-with-review" === value) {
          return s.wizardStrings[593];
        }

        if ("manual-only" === value) {
          return s.wizardStrings[594];
        }

        return s.wizardStrings[595];
      }

  function sourceAuthorityGuidance(value) {
        if ("repo-canonical-first" === value) {
          return s.wizardStrings[596];
        }

        if ("public-evidence-first" === value) {
          return s.wizardStrings[597];
        }

        if ("docs-and-release-trail" === value) {
          return s.wizardStrings[598];
        }

        if ("llm-wiki-background" === value) {
          return s.wizardStrings[599];
        }

        return s.wizardStrings[600];
      }

  function conflictGuidance(value) {
        if ("constraints-and-owner" === value) {
          return s.wizardStrings[601];
        }

        if ("newest-human-instruction" === value) {
          return s.wizardStrings[602];
        }

        if ("adr-or-changelog" === value) {
          return s.wizardStrings[603];
        }

        if ("external-acceptance" === value) {
          return s.wizardStrings[604];
        }

        return s.wizardStrings[605];
      }

  function riskGuidance(value) {
        if ("routine-project-change" === value) {
          return s.wizardStrings[606];
        }

        if ("public-claim-change" === value) {
          return s.wizardStrings[607];
        }

        if ("production-impacting" === value) {
          return s.wizardStrings[608];
        }

        if ("security-privacy-sensitive" === value) {
          return s.wizardStrings[609];
        }

        return s.wizardStrings[610];
      }

  function rollbackGuidance(value) {
        if ("record-and-revert-with-approval" === value) {
          return s.wizardStrings[611];
        }

        if ("feature-flag-or-staged" === value) {
          return s.wizardStrings[612];
        }

        if ("package-rollback" === value) {
          return s.wizardStrings[613];
        }

        if ("no-deploy-rollback" === value) {
          return s.wizardStrings[614];
        }

        return s.wizardStrings[615];
      }

  function projectScopePopulationGuidance(value) {
        if ("proof-of-concept" === value) {
          return s.wizardStrings[616];
        }

        if ("greenfield-enterprise-software" === value) {
          return s.wizardStrings[617];
        }

        if ("maintenance-legacy-system" === value) {
          return s.wizardStrings[618];
        }

        return s.wizardStrings[619];
      }

  function environmentPopulationPolicyText(bundle, overlay, codingRequired) {
        const profile = overlay.operating_profile || {};
        const scopeGuidance = projectScopePopulationGuidance(profile.project_scope || "maintenance-legacy-system");
        if (overlay.project_planning_profile && overlay.project_planning_profile.effective_code_scope !== "required-for-code-scope") {
          return "Inspect actual project artifacts, source authority, workflow, rights, quality criteria and deliverables. Record domain-specific verification. Preserve canonical required files and mark code-specific guidance inapplicable only when evidence confirms no code; apply coding rules to actual code found.";
        }

        if (codingRequired) {
          return s.wizardStrings[620] + scopeGuidance;
        }

        return s.wizardStrings[621] + scopeGuidance;
      }

  function updatePopulationPolicyText(codingRequired) {
        if (codingRequired) {
          return s.wizardStrings[622];
        }

        return s.wizardStrings[623];
      }

  function nextPromptPlan(bundle, overlay, required) {
        const profile = overlay.operating_profile || {};
        const protocols = overlay.memory_system_protocols || {};
        const fileHandoff = overlay.agent_file_handoff || {};
        const wiki = overlay.llm_wiki || {};
        const longTerm = overlay.long_term_memory || {};
        const longTermStorageMode = s.normalizeLongTermStorageMode(longTerm.storage_mode || overlay.long_term_memory_storage_mode || "none");
        const durableMemoryEnabled = "none" !== longTermStorageMode || !!longTerm.enabled || !!wiki.enabled;
        const followGoal = overlay.follow_goal || {};
        const followGoalSelected = !!followGoal.enabled;
        const goalContinuationSelected = s.visibleNextPromptUsesGoalMode(overlay);
        const packageName = s.oneLine(overlay.package_name, "this UAIX memory package");
        const projectScope = profile.project_scope || "maintenance-legacy-system";
        let filesToReview = [
          "AGENTS.md",
          s.memoryMaintenancePath(),
          s.identityFilePath(),
          s.worldContextFilePath(),
          ".uai/totem.uai",
          ".uai/taboo.uai",
          ".uai/talisman.uai",
          ".uai/progress.uai",
          ".uai/constraints.uai",
          ".uai/system-profile.uai",
          ".uai/receiver-brief.uai",
          ".uai/startup-packet.uai",
          s.CREDENTIAL_INVENTORY_PATH,
          ".uai/exports/manifest.json"
        ];
        const workItems = [{
          id: "verify-file-set",
          title: "Verify the generated file set",
          detail: required ? s.wizardStrings[624] : s.wizardStrings[625],
          expected_output: s.wizardStrings[626]
        }, {
          id: "prove-source-truth-and-credentials",
          title: s.wizardStrings[627],
          detail: s.wizardStrings[628],
          expected_output: s.wizardStrings[629]
        }, {
          id: "prove-deploy-and-live-proof",
          title: s.wizardStrings[630],
          detail: s.wizardStrings[631],
          expected_output: s.wizardStrings[632]
        }, {
          id: "populate-visible-values",
          title: "Populate `.uai` values from visible evidence",
          detail: environmentPopulationPolicyText(bundle, overlay, required),
          expected_output: s.wizardStrings[633]
        }, {
          id: "choose-fresh-or-update-mode",
          title: "Decide fresh setup versus additive update",
          detail: updatePopulationPolicyText(required),
          expected_output: s.wizardStrings[634]
        }, {
          id: "name-actionable-next-slice",
          title: s.wizardStrings[635],
          detail: s.wizardStrings[636],
          expected_output: s.wizardStrings[637]
        }];
        const featureChanges = [
          s.wizardStrings[638],
          s.wizardStrings[639],
          s.wizardStrings[640]
        ];
        const codeChanges = [];
        const testPlan = [
          s.wizardStrings[641],
          s.wizardStrings[642] + s.nextRecursivePromptPath() + "`.",
          s.wizardStrings[643],
          s.wizardStrings[644]
        ];
        const doneCriteria = [
          s.wizardStrings[645],
          s.wizardStrings[646],
          s.wizardStrings[647],
          s.wizardStrings[648],
          s.wizardStrings[649],
          s.wizardStrings[650],
          s.wizardStrings[651],
          s.wizardStrings[652]
        ];
        const finalResponseMustInclude = [
          s.wizardStrings[653],
          s.wizardStrings[654],
          s.wizardStrings[655],
          s.wizardStrings[656],
          s.wizardStrings[657]
        ];

        if (followGoalSelected) {
          filesToReview.push(".uai/exports/follow-goal.json");
          workItems.push({
            id: "keep-goal-prompt-opt-in",
            title: "Keep goal-prompt mode explicit",
            detail: s.wizardStrings[658],
            expected_output: s.wizardStrings[659]
          });
          featureChanges.push(
            s.wizardStrings[660],
            s.wizardStrings[661]
          );
          codeChanges.push(
            s.wizardStrings[662],
            "Regenerate `" + s.nextRecursivePromptPath() + s.wizardStrings[663],
            s.wizardStrings[664]
          );
          testPlan.push(
            s.wizardStrings[665]
          );
          doneCriteria.push(
            s.wizardStrings[666]
          );
          finalResponseMustInclude.push(
            s.wizardStrings[667]
          );
        }

        if (required) {
          filesToReview = filesToReview.concat([
            ".uai/coding-standards.uai",
            ".uai/architecture.uai",
            ".uai/stack.uai",
            s.CREDENTIAL_INVENTORY_PATH,
            ".uai/test-plan.uai",
            ".uai/progress.uai",
            ".uai/next-actions.uai",
            s.nextRecursivePromptPath()
          ]);
          workItems.push({
            id: "map-codebase",
            title: "Map codebase, architecture, and checks",
            detail: s.wizardStrings[668],
            expected_output: s.wizardStrings[669]
          });
          codeChanges.push(
            s.wizardStrings[670],
            s.wizardStrings[671]
          );
          testPlan.push(
            s.wizardStrings[672],
            s.wizardStrings[673],
            s.wizardStrings[674]
          );
        } else {
          filesToReview = filesToReview.concat([
            ".uai/assistant-profile.uai",
            ".uai/relationship-boundary.uai",
            ".uai/user-preferences.uai",
            ".uai/privacy-boundary.uai",
            ".uai/memory-update-rules.uai"
          ]);
          workItems.push({
            id: "map-assistant-environment",
            title: "Map assistant environment and boundaries",
            detail: s.wizardStrings[675],
            expected_output: s.wizardStrings[676]
          });
          codeChanges.push(s.wizardStrings[677]);
        }

        if (fileHandoff.enabled) {
          filesToReview.push(".uai/file-handoff.uai", ".uai/intake-outcome-ledger.uai");
          workItems.push({
            id: "process-active-intake",
            title: "Process active File Handoff intake",
            detail: s.wizardStrings[678],
            expected_output: s.wizardStrings[679]
          });
        }

        if (durableMemoryEnabled) {
          filesToReview.push(".uai/long-term-memory.uai");
          workItems.push({
            id: "preserve-long-memory-evidence",
            title: "Preserve durable-memory evidence",
            detail: s.wizardStrings[680],
            expected_output: s.wizardStrings[681]
          });
        }

        const uniqueFilesToReview = filesToReview.filter(function (path, index, all) {
          return all.indexOf(path) === index;
        });

        const promptStart = goalContinuationSelected ? "/goal Continue the UAIX Project Handoff for " + packageName + " and preserve the goal-mode handoff contract." : "Continue the UAIX Project Handoff for " + packageName + ".";
        const promptLines = [
          promptStart,
          "",
          "Context: target environment is " + s.titleFromValue(overlay.target_environment || "repository") + ", project scope is " + s.titleFromValue(projectScope) + ", memory architecture is " + s.titleFromValue(profile.memory_architecture || "uai-only") + ", and source authority is " + s.titleFromValue(protocols.source_authority_policy || "repo-canonical-first") + ".",
          "Objective: " + s.oneLine(overlay.first_task, s.wizardStrings[682]),
          s.wizardStrings[683],
          goalContinuationSelected ? s.wizardStrings[684] : s.wizardStrings[685],
          s.wizardStrings[686],
          s.wizardStrings[687],
          "",
          "Work items:"
        ];

        workItems.forEach(function (item, index) {
          const output = item.expected_output ? " Expected output: " + item.expected_output : "";
          promptLines.push(String(index + 1) + ". " + item.title + " - " + item.detail + output);
        });

        promptLines.push("", "Feature/improvement focus:");
        featureChanges.forEach(function (item) {
          promptLines.push("- " + item);
        });

        promptLines.push("", "Code/source changes:");
        codeChanges.forEach(function (item) {
          promptLines.push("- " + item);
        });

        promptLines.push("", s.wizardStrings[688]);
        promptLines.push("Files to review:");
        uniqueFilesToReview.forEach(function (path) {
          promptLines.push("- " + path);
        });

        promptLines.push("", s.wizardStrings[689]);
        promptLines.push("Automated tests/checks:");
        testPlan.forEach(function (item) {
          promptLines.push("- " + item);
        });

        promptLines.push("", "Done criteria:");
        doneCriteria.forEach(function (item) {
          promptLines.push("- " + item);
        });

        promptLines.push("", "Final response must include:");
        finalResponseMustInclude.forEach(function (item) {
          promptLines.push("- " + item);
        });

        return {
          files_to_review: uniqueFilesToReview,
          work_items: workItems,
          feature_changes: featureChanges,
          code_changes: codeChanges,
          test_plan: testPlan,
          done_criteria: doneCriteria,
          final_response_must_include: finalResponseMustInclude,
          next_detailed_suggested_prompt: promptLines.join("\n")
        };
      }

  function operatingProfileText(bundle, overlay) {
        const profile = overlay.operating_profile || {};
        const protocols = overlay.memory_system_protocols || {};
        const workspace = overlay.workspace_coordination || {};
        const wiki = overlay.llm_wiki || {};
        const longTerm = overlay.long_term_memory || {};
        const standards = overlay.coding_standards_policy || {};
        const packageName = s.oneLine(overlay.package_name, "(unnamed)");
        const memoryArchitecture = profile.memory_architecture || (wiki.enabled ? "uai-plus-llm-wiki" : "uai-only");
        const projectScope = profile.project_scope || "maintenance-legacy-system";
        const dreamingStrategy = protocols.dreaming_memory_strategy || "none";
        const codingStandardsPath = s.oneLine(wiki.coding_standards_path, wiki.enabled ? "wiki/coding-standards.md" : "not configured");
        const selectedStandards = Array.isArray(standards.selected_profiles) ? standards.selected_profiles : [];
        const codingStandardsRequired = !!standards.required;
        const discoveryPrompt = s.paragraphValue(
          profile.environment_discovery_prompt,
          environmentPopulationPolicyText(bundle, overlay, codingStandardsRequired)
        );
        const wikiBoundary = wiki.enabled ?
          s.wizardStrings[690] :
          s.wizardStrings[691];
        const lines = [
          "# UAI Memory System Profile",
          "",
          s.wizardStrings[692],
          "",
          s.wizardStrings[693],
          "",
          "## Selected Operating Decisions",
          "",
          "- Package: " + packageName,
          "- Package slug: " + overlay.package_slug,
          "- Bundle: " + (bundle.label || bundle.id) + " (" + bundle.id + ")",
          "- Collaboration model: " + s.titleFromValue(profile.collaboration_model),
          "- Workspace setup: " + s.titleFromValue(workspace.setup || "single-site-uai"),
          "- Workspace coordinator path: " + s.oneLine(workspace.coordinator_path, "workspace.uai"),
          "- Workspace target policy: " + s.titleFromValue(workspace.target_policy || "explicit-target-first"),
          "- Workspace path verification: " + s.oneLine(workspace.path_verification_policy, s.wizardStrings[694]),
          "- Memory architecture: " + s.titleFromValue(memoryArchitecture),
          "- Long-term memory storage mode: " + s.longTermStorageModeLabel(longTerm.storage_mode),
          "- Long-term pointer ledger: " + (longTerm.enabled ? s.wizardStrings[695] : s.longTermPointerLedgerOutOfScope()),
          "- Project scope: " + s.titleFromValue(projectScope),
          "- Required coding standards path: " + s.oneLine(standards.required_path, ".uai/coding-standards.uai"),
          "- Selected or inferred stack profiles: " + s.codingStandardProfileSummary(selectedStandards),
          "- AI Dreaming Memory strategy: " + s.titleFromValue(dreamingStrategy),
          "- Unit test policy: " + s.titleFromValue(profile.unit_test_policy),
          "- Integration test policy: " + s.titleFromValue(profile.integration_test_policy),
          "- Test run timing: " + s.titleFromValue(profile.test_run_timing),
          "- Deployment strategy: " + s.titleFromValue(profile.deployment_strategy),
          "- Code review strategy: " + s.titleFromValue(profile.code_review_strategy),
          "- Release gate: " + s.titleFromValue(profile.release_gate),
          "- Memory update policy: " + s.titleFromValue(protocols.memory_update_policy),
          "- Source authority policy: " + s.titleFromValue(protocols.source_authority_policy),
          "- Change risk level: " + s.titleFromValue(protocols.change_risk_level),
          "- Conflict resolution policy: " + s.titleFromValue(protocols.conflict_resolution_policy),
          "- Evidence record path: " + s.oneLine(protocols.evidence_record_path, s.wizardStrings[419]),
          "- Rollback strategy: " + s.titleFromValue(protocols.rollback_strategy),
          "- Target environment: " + s.titleFromValue(overlay.target_environment),
          "",
          "## Memory Architecture Protocol",
          "",
          wikiBoundary,
          "",
          "- " + s.SPLIT_MEMORY_ARCHITECTURE_RULE,
          "- " + s.SPLIT_MEMORY_RECOVERY_RULE,
          s.wizardStrings[696],
          "- " + s.ACTIVE_UAI_SUITE_RULE,
          "- " + s.ACTIVE_UAI_NO_CATCH_ALL_RULE,
          s.wizardStrings[697],
          s.wizardStrings[698],
          s.wizardStrings[699],
          "- " + s.ACTIVE_MEMORY_REORGANIZATION_RULE,
          s.wizardStrings[700] + s.LONG_TERM_POINTER_REQUIRED_FIELDS.join(", ") + "; allowed pointer_type values are " + s.LONG_TERM_POINTER_TYPES.join(", ") + s.wizardStrings[701],
          s.wizardStrings[702],
          s.wizardStrings[703],
          s.wizardStrings[704],
          s.wizardStrings[705],
          s.wizardStrings[706],
          s.wizardStrings[707],
          s.wizardStrings[708],
          s.wizardStrings[709],
          "",
          "## Principles Traceability Protocol",
          "",
          s.principlesTraceabilityGuidance(),
          "",
          s.wizardStrings[710],
          s.wizardStrings[711],
          "",
          "## AI Dreaming Memory Consolidation Protocol",
          "",
          "- Strategy: " + s.titleFromValue(dreamingStrategy),
          "- Input scope: " + s.oneLine(protocols.dreaming_memory_scope, s.wizardStrings[712]),
          "- Review policy: " + s.paragraphValue(protocols.dreaming_memory_review_policy, s.wizardStrings[713]),
          "- Evidence path: " + s.oneLine(protocols.dreaming_memory_evidence_path, s.wizardStrings[423]),
          "- Boundary: " + s.oneLine(protocols.dreaming_memory_boundary, s.wizardStrings[714]),
          s.wizardStrings[715],
          s.wizardStrings[716],
          "",
          "## Agentic Harness Boundary Protocol",
          "",
          s.oneLine(protocols.harness_boundary_policy, s.wizardStrings[717]),
          "",
          s.wizardStrings[718],
          s.wizardStrings[719],
          s.wizardStrings[720],
          s.wizardStrings[721],
          s.wizardStrings[722],
          "",
          "## Project Scope Protocol",
          "",
          projectScopeGuidance(projectScope),
          "",
          s.isNonProjectBundle(bundle) ? s.wizardStrings[723] : s.wizardStrings[724],
          "- Environment population policy: " + discoveryPrompt,
          "- Update population policy: " + updatePopulationPolicyText(codingStandardsRequired),
          codingStandardsRequired ? s.wizardStrings[725] : s.wizardStrings[726] + s.nextRecursivePromptPath() + "` before code work.",
          codingStandardsRequired ? s.wizardStrings[727] : s.wizardStrings[728],
          "- Stack discovery policy: " + s.oneLine(standards.agent_discovery_policy, s.wizardStrings[729]),
          "- Setup failure policy: " + s.oneLine(standards.failure_policy, s.wizardStrings[730]),
          codingStandardsRequired ? (wiki.enabled ? "- LLM Wiki coding standards path: `" + codingStandardsPath + s.wizardStrings[731] : s.wizardStrings[732]) : s.wizardStrings[733],
          "- Human stack notes: " + s.oneLine(standards.human_notes, "not configured - infer from codebase evidence"),
          s.wizardStrings[734],
          "",
          "## Coding Standards Requirement State",
          "",
          codingStandardsRequired ? s.wizardStrings[735] : s.wizardStrings[736],
          "",
          codingStandardsRequired ? s.codingStandardProfileRequirementLines(selectedStandards).join("\n") : s.wizardStrings[737],
          "",
          "## Fresh Setup Or Update Mode",
          "",
          s.wizardStrings[738],
          s.wizardStrings[739],
          s.wizardStrings[740],
          s.wizardStrings[741],
          "",
          "## Memory System Protocol Map",
          "",
          "| Protocol | Rule | Receiver Action |",
          "|---|---|---|",
          "| Source authority | " + sourceAuthorityGuidance(protocols.source_authority_policy) + s.wizardStrings[742],
          "| Memory update | " + memoryUpdateGuidance(protocols.memory_update_policy) + s.wizardStrings[743],
          "| Memory reorganization | " + s.oneLine(protocols.memory_reorganization_boundary, s.wizardStrings[744]) + s.wizardStrings[745],
          "| AI Dreaming Memory | " + s.titleFromValue(dreamingStrategy) + ": " + s.oneLine(protocols.dreaming_memory_boundary, s.wizardStrings[746]) + s.wizardStrings[747],
          "| Agentic harness boundary | " + s.oneLine(protocols.harness_boundary_policy, s.wizardStrings[748]) + s.wizardStrings[749],
          "| Project scope | " + projectScopeGuidance(projectScope) + s.wizardStrings[750],
          s.wizardStrings[751] + s.oneLine(protocols.evidence_record_path, "{EVIDENCE_LOCATION}") + s.wizardStrings[752],
          "| Conflict resolution | " + conflictGuidance(protocols.conflict_resolution_policy) + s.wizardStrings[753],
          "| Risk and escalation | " + riskGuidance(protocols.change_risk_level) + s.wizardStrings[754],
          "| Rollback or recovery | " + rollbackGuidance(protocols.rollback_strategy) + s.wizardStrings[755],
          "",
          "## Collaboration Protocol",
          "",
          collaborationGuidance(profile.collaboration_model),
          "",
          s.wizardStrings[756],
          s.wizardStrings[757],
          s.wizardStrings[758],
          "",
          "## Workspace Coordination Protocol",
          "",
          s.workspaceSetupGuidance(workspace.setup || "single-site-uai"),
          "",
          "- Target policy: " + s.workspaceTargetPolicyGuidance(workspace.target_policy || "explicit-target-first"),
          "- Coordinator path: `" + s.oneLine(workspace.coordinator_path, "workspace.uai") + "`.",
          s.wizardStrings[759] + s.oneLine(workspace.coordinator_path, "workspace.uai") + s.wizardStrings[760],
          "- Path verification: " + s.oneLine(workspace.path_verification_policy, s.wizardStrings[694]),
          "- Active memory policy: " + s.oneLine(workspace.active_memory_policy, s.wizardStrings[761]),
          "- Site or solution registry: " + s.oneLine(workspace.site_registry, s.wizardStrings[762]),
          s.wizardStrings[763],
          s.wizardStrings[764],
          s.wizardStrings[765],
          s.wizardStrings[766],
          "- Visual Studio solution membership: " + s.oneLine(workspace.visual_studio_solution_membership_policy, s.visualStudioSolutionMembershipGuidance()),
          "",
          s.wizardStrings[767],
          "",
          "```sln",
          s.visualStudioSlnSolutionItemsExample(),
          "```",
          "",
          s.wizardStrings[768],
          "",
          "## Testing Protocol",
          "",
          "- Unit test rule: " + testPolicyGuidance("unit", profile.unit_test_policy),
          "- Integration test rule: " + testPolicyGuidance("integration", profile.integration_test_policy),
          "- Test run timing: " + s.titleFromValue(profile.test_run_timing) + s.wizardStrings[769],
          s.wizardStrings[770],
          s.wizardStrings[771],
          s.wizardStrings[772],
          "",
          "## Deployment Protocol",
          "",
          deploymentGuidance(profile.deployment_strategy),
          "",
          s.wizardStrings[773],
          s.wizardStrings[774],
          s.wizardStrings[775],
          s.wizardStrings[776],
          s.wizardStrings[777],
          s.wizardStrings[778],
          s.wizardStrings[779],
          s.wizardStrings[780],
          s.wizardStrings[781],
          "",
          "## Code Review Strategy",
          "",
          reviewGuidance(profile.code_review_strategy),
          "",
          s.wizardStrings[782],
          s.wizardStrings[783],
          s.wizardStrings[784],
          "",
          "## Source Authority And Conflict Protocol",
          "",
          sourceAuthorityGuidance(protocols.source_authority_policy),
          "",
          conflictGuidance(protocols.conflict_resolution_policy),
          "",
          s.wizardStrings[785],
          s.wizardStrings[786],
          s.wizardStrings[787],
          "",
          "## Evidence Ledger Protocol",
          "",
          "- Evidence record path: " + s.oneLine(protocols.evidence_record_path, "{EVIDENCE_LOCATION}"),
          "- Memory update targets: " + s.oneLine(protocols.memory_update_targets, s.wizardStrings[788]),
          "- " + memoryUpdateGuidance(protocols.memory_update_policy),
          s.wizardStrings[789],
          "",
          "## Risk And Rollback Protocol",
          "",
          riskGuidance(protocols.change_risk_level),
          "",
          rollbackGuidance(protocols.rollback_strategy),
          "",
          s.wizardStrings[790],
          "",
          s.wizardStrings[791],
          "",
          discoveryPrompt,
          "",
          s.wizardStrings[792],
          s.wizardStrings[793],
          s.wizardStrings[794],
          s.wizardStrings[795],
          s.wizardStrings[796],
          s.wizardStrings[797],
          s.wizardStrings[798],
          s.wizardStrings[799],
          s.wizardStrings[800],
          s.wizardStrings[801],
          s.wizardStrings[802],
          "",
          s.wizardStrings[803],
          "|---|---|---|",
          s.wizardStrings[804],
          s.wizardStrings[805],
          s.wizardStrings[806],
          s.wizardStrings[807],
          s.wizardStrings[808],
          s.wizardStrings[809],
          s.wizardStrings[810],
          s.wizardStrings[811],
          s.wizardStrings[812],
          s.wizardStrings[813],
          s.wizardStrings[814],
          s.wizardStrings[815],
          s.wizardStrings[816],
          s.wizardStrings[817],
          s.wizardStrings[818],
          s.wizardStrings[819],
          s.wizardStrings[820],
          s.wizardStrings[821],
          "",
          "## UAI Memory Definitions",
          "",
          s.wizardStrings[822],
          s.wizardStrings[823],
          s.wizardStrings[824],
          s.wizardStrings[825],
          s.wizardStrings[826],
          s.wizardStrings[827],
          s.wizardStrings[828],
          s.wizardStrings[829],
          s.wizardStrings[830],
          s.wizardStrings[831],
          "",
          "## Definition Of Done For This Memory Layer",
          "",
          s.wizardStrings[832],
          s.wizardStrings[833],
          s.wizardStrings[834],
          s.wizardStrings[835],
          s.wizardStrings[836],
          "",
          "## Boundaries",
          "",
          s.wizardStrings[837],
          s.wizardStrings[838],
          s.wizardStrings[839]
        ];

        return (window.UAIXProjectProfile ? window.UAIXProjectProfile.guidance(overlay.project_planning_profile || null) + "\n" : "") + lines.join("\n") + "\n";
      }

  function agentFileHandoffPlanText(bundle, overlay) {
        const fileHandoff = overlay.agent_file_handoff || {};
        const packageName = s.oneLine(overlay.package_name, "(unnamed)");
        const lines = [
          "# Agent File Handoff Plan",
          "",
          s.wizardStrings[692],
          "",
          s.FILE_HANDOFF_COMPACT_RULE,
          "",
          s.wizardStrings[840],
          "",
          s.PROTECTED_ANCHOR_AUTHORITY_RULE,
          "",
          s.wizardStrings[841],
          "",
          "## Selected Package",
          "",
          "- Package: " + packageName,
          "- Package slug: " + overlay.package_slug,
          "- Bundle: " + (bundle.label || bundle.id) + " (" + bundle.id + ")",
          "- Setup mode: " + s.titleFromValue(overlay.setup_mode || "manual"),
          "- Learn more: " + (fileHandoff.learn_more_url || s.wizardStrings[542]),
          "",
          "## Local Folder Shape",
          "",
          "- Content bucket: `" + (fileHandoff.content_bucket || "agent-file-handoff/Content/") + "`",
          "- Improvement bucket: `" + (fileHandoff.improvement_bucket || "agent-file-handoff/Improvement/") + "`",
          "- Durable-memory evidence target: `" + (fileHandoff.long_memory_evidence_target || "AIWikis/raw/system-archives/{project}/") + "`",
          "- Policy record: `" + (fileHandoff.policy_record_path || ".uai/file-handoff.uai") + "`",
          s.wizardStrings[842] + (fileHandoff.content_bucket || "agent-file-handoff/Content/") + "` and `" + (fileHandoff.improvement_bucket || "agent-file-handoff/Improvement/") + "`",
          "- Proof-of-use ledger: `" + (fileHandoff.outcome_ledger_path || ".uai/intake-outcome-ledger.uai") + "`",
          "",
          s.wizardStrings[843],
          s.wizardStrings[844],
          s.wizardStrings[845],
          s.wizardStrings[846],
          s.ACTIVE_INTAKE_BUCKET_PURITY_RULE,
          s.wizardStrings[847],
          s.wizardStrings[848],
          s.wizardStrings[849],
          "",
          "## .uai Setup Quality Gate",
          "",
          s.wizardStrings[850],
          "",
          s.wizardStrings[851],
          s.wizardStrings[852],
          s.wizardStrings[853],
          s.wizardStrings[854],
          s.wizardStrings[855],
          s.wizardStrings[856],
          s.wizardStrings[857],
          s.wizardStrings[858],
          "",
          overlay.working_loop && overlay.working_loop.enabled ? s.wizardStrings[859] : s.wizardStrings[860],
          "",
          s.wizardStrings[861],
          "",
          "## Content Intake",
          "",
          s.wizardStrings[862],
          "",
          s.wizardStrings[863],
          "",
          s.wizardStrings[864],
          "",
          s.wizardStrings[865] + (fileHandoff.outcome_ledger_path || ".uai/intake-outcome-ledger.uai") + s.wizardStrings[866],
          "",
          s.wizardStrings[867],
          "",
          "## Improvement Intake",
          "",
          s.wizardStrings[868],
          "",
          s.wizardStrings[869],
          "",
          s.wizardStrings[870],
          "",
          s.wizardStrings[871],
          "",
          s.wizardStrings[872],
          "",
          s.wizardStrings[867],
          "",
          s.wizardStrings[873],
          "",
          s.wizardStrings[874],
          s.wizardStrings[875],
          s.wizardStrings[876],
          s.wizardStrings[877],
          s.wizardStrings[878],
          s.wizardStrings[879],
          s.wizardStrings[880],
          s.wizardStrings[881],
          s.wizardStrings[882],
          s.wizardStrings[883],
          "",
          "## Active Intake During Setup Or Update",
          "",
          s.wizardStrings[884],
          s.wizardStrings[885],
          s.wizardStrings[886],
          s.wizardStrings[887],
          s.wizardStrings[888],
          s.wizardStrings[889],
          s.wizardStrings[890],
          s.wizardStrings[891],
          s.wizardStrings[892],
          s.wizardStrings[893],
          s.wizardStrings[894],
          "- Processed outcome must be exactly one of: `" + s.FILE_HANDOFF_PROCESSED_OUTCOME_VALUES.join("`, `") + "`.",
          "- Also record the outcome in `" + (fileHandoff.outcome_ledger_path || ".uai/intake-outcome-ledger.uai") + s.wizardStrings[895],
          s.wizardStrings[896],
          "- " + s.REPORT_SYNTHESIS_RULE,
          s.wizardStrings[897],
          s.wizardStrings[898],
          s.wizardStrings[899],
          s.wizardStrings[900],
          s.wizardStrings[901],
          s.wizardStrings[902],
          "",
          s.wizardStrings[903],
          "",
          s.wizardStrings[904],
          "",
          s.wizardStrings[905],
          s.wizardStrings[906],
          s.wizardStrings[907],
          s.wizardStrings[908],
          s.wizardStrings[909],
          s.wizardStrings[910],
          s.wizardStrings[911],
          "",
          "## Proof-Of-Use Ledger",
          "",
          "Use `" + (fileHandoff.outcome_ledger_path || ".uai/intake-outcome-ledger.uai") + s.wizardStrings[912],
          "",
          s.wizardStrings[913],
          s.wizardStrings[914],
          s.wizardStrings[915],
          "",
          s.wizardStrings[916],
          "",
          "## AGENTS.md Intake Rule",
          "",
          s.wizardStrings[917],
          "",
          s.wizardStrings[918],
          s.wizardStrings[919],
          s.wizardStrings[920],
          s.wizardStrings[921],
          s.wizardStrings[922],
          s.wizardStrings[923],
          s.wizardStrings[924],
          s.wizardStrings[925],
          s.wizardStrings[926],
          s.wizardStrings[927],
          s.wizardStrings[928],
          s.wizardStrings[929],
          s.wizardStrings[930],
          s.wizardStrings[931],
          s.wizardStrings[932],
          s.wizardStrings[933],
          s.wizardStrings[934],
          "",
          "## Disposition Values",
          "",
          "- `apply-now`",
          "- `convert-into-roadmap-progress`",
          "- `preserve-as-duplicate`",
          "- `defer-with-reason`",
          "- `ask-for-clarification`",
          "- `block-as-unsafe-or-out-of-scope`",
          "",
          "## Processed Intake Outcome Values",
          "",
          "- `incorporated`",
          "- `rejected-with-reason`",
          "- `preserved-to-durable-memory`",
          s.wizardStrings[935],
          "",
          "## Trust Boundary",
          "",
          "- Dropped files are local review inputs only.",
          s.wizardStrings[936],
          s.wizardStrings[937],
          s.wizardStrings[938],
          s.wizardStrings[939],
          "",
          "## What Not To Add",
          "",
          s.wizardStrings[940],
          s.wizardStrings[941],
          s.wizardStrings[942],
          "",
          "## Receiver First Check",
          "",
          s.wizardStrings[943] + s.FILE_HANDOFF_PROCESSED_OUTCOME_VALUES.join(", ") + s.wizardStrings[944]
        ];

        return lines.join("\n") + "\n";
      }

  function llmWikiPlanText(bundle, overlay) {
        const wiki = overlay.llm_wiki || {};
        const longTerm = overlay.long_term_memory || {};
        const matm = overlay.matm_endpoint || {};
        const protocols = overlay.memory_system_protocols || {};
        const workspace = overlay.workspace_coordination || {};
        const packageName = s.oneLine(overlay.package_name, "(unnamed)");
        const storageMode = s.normalizeLongTermStorageMode(longTerm.storage_mode);
        const storageTargets = Array.isArray(longTerm.storage_targets) && longTerm.storage_targets.length ? longTerm.storage_targets : s.longTermStorageModeFolders(storageMode, !!wiki.enabled);
        const allowedTypes = s.LONG_TERM_POINTER_TYPES.slice();
        const allowedStatuses = s.LONG_TERM_POINTER_STATUSES.slice();
        const requiredFields = s.LONG_TERM_POINTER_REQUIRED_FIELDS.slice();
        const samplePointerType = "matm" === storageMode ? "matm_endpoint" : ("llm_wiki" === storageMode ? "llmwiki_node" : ("aiwikis" === storageMode ? "aiwikis_record" : ("uai_archives" === storageMode ? "uai_archive" : ("local_docs" === storageMode ? "local_md" : "json_manifest"))));
        const sampleTarget = "matm" === storageMode ? s.oneLine(matm.update_url, "{MATM_UPDATE_URL}") : ("local_docs" === storageMode ? "docs/report-intake/{cycle}/MANIFEST.md" : s.oneLine(wiki.index_path, storageTargets[0] || "docs/memory/index.md"));
        let lines = [
          "---",
          "spec: uai.long-term-memory-pointer-ledger",
          "schema_version: 1.0.0",
          "status: generated",
          s.wizardStrings[945],
          "package_slug: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          "storage_mode: " + storageMode,
          "---",
          "",
          "# Long-Term Memory Pointer Ledger",
          "",
          s.wizardStrings[692],
          "",
          "Package: " + packageName,
          "Bundle: " + (bundle.label || bundle.id),
          "Storage mode: " + s.longTermStorageModeLabel(storageMode),
          "Ledger file: `.uai/long-term-memory.uai`",
          "",
          "## Contract",
          "",
          s.wizardStrings[946],
          "- " + s.ACTIVE_MEMORY_REORGANIZATION_RULE,
          "- " + s.ACTIVE_MEMORY_CURRENT_STATE_RULE,
          "- " + s.SPLIT_MEMORY_ARCHITECTURE_RULE,
          "- " + s.SPLIT_MEMORY_RECOVERY_RULE,
          s.wizardStrings[947],
          s.wizardStrings[948],
          s.wizardStrings[949],
          s.wizardStrings[950],
          s.wizardStrings[951],
          "- Cap each `summary` at " + s.LONG_TERM_POINTER_SUMMARY_MAX_WORDS + s.wizardStrings[952],
          s.wizardStrings[953] + allowedStatuses.join(", ") + s.wizardStrings[954],
          s.wizardStrings[955],
          s.wizardStrings[956],
          s.wizardStrings[957],
          "- " + s.LOCAL_DOCS_DISTRIBUTION_RULE,
          s.wizardStrings[958],
          s.wizardStrings[959],
          "",
          "## Durable Memory Retrieval Quality Gate",
          "",
          s.wizardStrings[960],
          s.wizardStrings[961],
          s.wizardStrings[962],
          s.wizardStrings[963],
          s.wizardStrings[964],
          s.wizardStrings[965],
          "",
          "## Storage Targets",
          ""
        ];

        if (storageTargets.length) {
          storageTargets.forEach(function (target) {
            lines.push("- " + target);
          });
        } else {
          lines.push(s.wizardStrings[966]);
        }

        lines = lines.concat([
          "",
          "## Required Ledger Fields",
          ""
        ]);

        requiredFields.forEach(function (field) {
          lines.push("- " + field);
        });

        if ("local_docs" === storageMode || "hybrid" === storageMode) {
          lines = lines.concat([
            "",
            "## Local Docs Distribution Contract",
            "",
            s.wizardStrings[967],
            s.wizardStrings[968],
            s.wizardStrings[969],
            s.wizardStrings[970],
            s.wizardStrings[971],
            s.wizardStrings[972]
          ]);
        }

        if ("matm" === storageMode) {
          lines = lines.concat([
            "",
            "## MATM Endpoint Contract",
            "",
            s.wizardStrings[973],
            s.wizardStrings[974],
            "- MATM update URL: " + s.oneLine(matm.update_url, s.wizardStrings[975]),
            "- MATM search URL: " + s.oneLine(matm.search_url, s.wizardStrings[976]),
            "- Current-message read URL: " + s.oneLine(matm.current_message_url, s.wizardStrings[977]),
            "- Notification acknowledgement URL: " + s.oneLine(matm.acknowledgement_url, s.wizardStrings[978]),
            "- Redacted receipt URL: " + s.oneLine(matm.receipt_url, s.wizardStrings[979]),
            "- Public documentation site URL: " + s.oneLine(matm.documentation_site_url, "not configured"),
            "- Authority/source notes: " + s.oneLine(matm.authority_or_source, s.MATM_DEFAULTS.authority_notes),
            "- Truth boundary: " + s.oneLine(matm.truth_boundary, s.MATM_DEFAULTS.truth_boundary),
            "- Credential storage boundary: " + s.oneLine(matm.credential_storage_boundary, s.MATM_DEFAULTS.credential_storage_boundary),
            "- Non-endorsement boundary: " + s.oneLine(matm.non_endorsement_boundary, s.MATM_DEFAULTS.non_endorsement_boundary),
            "- Update URL rule: " + s.oneLine(matm.update_url_rule, s.MATM_DEFAULTS.non_endorsement_boundary),
            "",
            "Agent instruction block:",
            s.wizardStrings[980],
            s.wizardStrings[981],
            s.wizardStrings[982],
            s.wizardStrings[983],
            s.wizardStrings[984],
            s.wizardStrings[985]
          ]);
        }

        lines = lines.concat([
          "",
          "## Allowed Pointer Types",
          ""
        ]);

        allowedTypes.forEach(function (type) {
          lines.push("- " + type);
        });

        lines = lines.concat([
          "",
          "## Pointer Records",
          "",
          s.wizardStrings[986],
          "",
          "```yaml",
          "records:",
          "  - stable_id: project_context",
          "    memory_domain: project_context",
          "    pointer_type: " + samplePointerType,
          "    path: " + sampleTarget,
          "    target_location: " + sampleTarget,
          "    label: Required For Project Context",
          s.wizardStrings[987],
          "    pointer_status: current",
          "    authority: " + s.oneLine(protocols.source_authority_policy, "repo-canonical-first"),
          "    source_authority: " + s.oneLine(protocols.source_authority_policy, "repo-canonical-first"),
          "    review_status: reviewed",
          "    quarantine_status: reviewed",
          s.wizardStrings[988],
          s.wizardStrings[989],
          "    review_evidence: " + s.oneLine(protocols.evidence_record_path, s.wizardStrings[990]),
          "    owner_or_reviewer: " + s.oneLine(overlay.owner, "Project owner or memory steward"),
          s.wizardStrings[991],
          "    update_url: " + ("matm" === storageMode ? s.oneLine(matm.update_url, "{MATM_UPDATE_URL}") : s.wizardStrings[992]),
          "    search_url: " + ("matm" === storageMode ? s.oneLine(matm.search_url, "{MATM_SEARCH_URL}") : s.wizardStrings[993]),
          "    current_message_url: " + ("matm" === storageMode ? s.oneLine(matm.current_message_url, "{MATM_CURRENT_MESSAGE_URL}") : s.wizardStrings[994]),
          "    acknowledgement_url: " + ("matm" === storageMode ? s.oneLine(matm.acknowledgement_url, "{MATM_ACKNOWLEDGEMENT_URL}") : s.wizardStrings[995]),
          "    receipt_url: " + ("matm" === storageMode ? s.oneLine(matm.receipt_url, "{OPTIONAL_REDACTED_RECEIPT_URL}") : s.wizardStrings[996]),
          "    documentation_site_url: " + ("matm" === storageMode ? s.oneLine(matm.documentation_site_url, "{PUBLIC_DOCUMENTATION_SITE_URL}") : s.wizardStrings[997]),
          "    credential_storage_boundary: " + ("matm" === storageMode ? s.oneLine(matm.credential_storage_boundary, s.MATM_DEFAULTS.credential_storage_boundary) : s.wizardStrings[998]),
          "```",
          "",
          "## Update Cycle Algorithm",
          ""
        ]);

        s.activeMemoryReorganizationSteps().forEach(function (step, index) {
          lines.push(String(index + 1) + ". " + s.titleFromValue(step));
        });

        lines = lines.concat([
          "",
          "## Validation Failures",
          "",
          s.wizardStrings[999],
          s.wizardStrings[1000],
          s.wizardStrings[1001],
          "- Fatal: a `summary` exceeds " + s.LONG_TERM_POINTER_SUMMARY_MAX_WORDS + s.wizardStrings[1002],
          s.wizardStrings[1003],
          "- Fatal: `pointer_status` is not one of: " + allowedStatuses.join(", ") + ".",
          "- Fatal: `pointer_type` is not one of: " + allowedTypes.join(", ") + ".",
          s.wizardStrings[1004],
          s.wizardStrings[1005],
          s.wizardStrings[1006],
          s.wizardStrings[1007],
          s.wizardStrings[1008],
          s.wizardStrings[1009],
          "",
          "## LLM Wiki And AIWikis Boundary",
          "",
          "- LLM Wiki enabled: " + (wiki.enabled ? "yes" : "no"),
          "- LLM Wiki root: " + s.oneLine(wiki.root_path, "not configured"),
          "- LLM Wiki index: " + s.oneLine(wiki.index_path, "not configured"),
          "- Evidence log: " + s.oneLine(wiki.evidence_log_path, s.oneLine(protocols.evidence_record_path, "not configured")),
          "- Workspace setup: " + s.titleFromValue(workspace.setup || "single-site-uai"),
          "- Workspace target policy: " + s.titleFromValue(workspace.target_policy || "explicit-target-first"),
          "",
          s.wizardStrings[1010],
          "",
          "## Non Claims",
          "",
          "- No hosted importer.",
          "- No repository writer.",
          "- No automatic LLM Wiki or AIWikis sync.",
          "- No SDK or CLI.",
          s.wizardStrings[1011],
          "",
          "## Completion Gate",
          "",
          s.wizardStrings[1012]
        ]);

        return lines.join("\n") + "\n";
      }

  function startupPacketText(bundle, overlay, systemProfile, receiverBrief, overlayContent, agentFileHandoffPlan, llmPlan) {
        const scope = overlay.file_deck_scope || "all";
        const profile = overlay.operating_profile || {};
        const protocols = overlay.memory_system_protocols || {};
        const workspace = overlay.workspace_coordination || {};
        const fileHandoff = overlay.agent_file_handoff || {};
        const wiki = overlay.llm_wiki || {};
        const safety = overlay.safety_anchors || {};
        const followGoal = overlay.follow_goal || {};
        const multiAgent = overlay.multi_agent_workload || {};
        const canonicalPaths = s.selectedCanonicalFilePaths(bundle, scope);
        const generatedPaths = s.generatedFileNames(overlay);
        const requiredPaths = Array.isArray(overlay.required_files_effective) ? overlay.required_files_effective : s.universalRequiredFilePaths(bundle);
        const codingStandardsPath = ".uai/coding-standards.uai";
        const codingStandardsRequired = requiredPaths.indexOf(codingStandardsPath) !== -1;
        const architectureRequired = requiredPaths.indexOf(".uai/architecture.uai") !== -1;
        const nextRecursivePromptRequired = requiredPaths.indexOf(s.nextRecursivePromptPath()) !== -1;
        let lines = [
          "# UAI Memory Startup Packet",
          "",
          s.wizardStrings[692],
          "",
          s.wizardStrings[1013],
          "",
          "## Start Here",
          "",
          s.ACTIVE_MEMORY_REORGANIZATION_RULE,
          s.ACTIVE_UAI_SUITE_RULE,
          s.ACTIVE_UAI_NO_CATCH_ALL_RULE,
          s.ACTIVE_MEMORY_CURRENT_STATE_RULE,
          s.SPLIT_MEMORY_ARCHITECTURE_RULE,
          s.SPLIT_MEMORY_RECOVERY_RULE,
          "",
          s.wizardStrings[1014] + s.oneLine(workspace.coordinator_path, "workspace.uai") + s.wizardStrings[1015],
          s.wizardStrings[1016],
          s.wizardStrings[1017] + (multiAgent.enabled ? s.wizardStrings[1018] : ""),
          codingStandardsRequired ? s.wizardStrings[1019] + s.nextRecursivePromptPath() + s.wizardStrings[1020] : s.wizardStrings[1021],
          s.wizardStrings[1022],
          s.wizardStrings[1023] + environmentPopulationPolicyText(bundle, overlay, codingStandardsRequired) + s.wizardStrings[1024],
          s.wizardStrings[1025],
          codingStandardsRequired ? s.wizardStrings[1026] : s.wizardStrings[1027],
          overlay.working_loop && overlay.working_loop.enabled ? s.wizardStrings[1028] : s.wizardStrings[1029],
          s.wizardStrings[1030],
          s.wizardStrings[1031],
          s.wizardStrings[1032],
          followGoal.enabled ? s.wizardStrings[1033] : s.wizardStrings[1034],
          s.wizardStrings[1035],
          "",
          "## Package At A Glance",
          "",
          "- Package: " + s.oneLine(overlay.package_name, "(unnamed)"),
          "- Package slug: " + overlay.package_slug,
          "- Wizard update URL: " + s.oneLine(overlay.wizard_update_url, s.setupModeUpdateUrl()),
          "- Bundle: " + (bundle.label || bundle.id) + " (" + bundle.id + ")",
          "- Setup mode: " + s.titleFromValue(overlay.setup_mode || "manual"),
          "- Audience: " + s.titleFromValue(overlay.audience),
          "- Sensitivity: " + s.titleFromValue(overlay.sensitivity),
          "- Target environment: " + s.titleFromValue(overlay.target_environment),
          "- Package target: " + s.packageTargetLabel(overlay.package_target),
          "- Platform installability: " + (overlay.platform_installability && overlay.platform_installability.evidence_required ? s.oneLine(overlay.platform_installability.evidence, "evidence not recorded") : s.wizardStrings[1036]),
          "- Collaboration model: " + s.titleFromValue(profile.collaboration_model),
          "- Workspace setup: " + s.titleFromValue(workspace.setup || "single-site-uai"),
          "- Workspace coordinator: " + s.oneLine(workspace.coordinator_path, "workspace.uai"),
          "- Workspace target policy: " + s.titleFromValue(workspace.target_policy || "explicit-target-first"),
          "- Memory architecture: " + s.titleFromValue(profile.memory_architecture),
          "- Project scope: " + s.titleFromValue(profile.project_scope),
          "- Spec label: " + s.safetyAnchorSpecLabel(),
          "- Universal required files: " + s.universalRequiredFilePaths(bundle).join(", "),
          "- Active `.uai/` rule: " + s.ACTIVE_UAI_SUITE_RULE,
          "- Forbidden catch-all files: " + s.FORBIDDEN_ACTIVE_MEMORY_CATCH_ALL_PATHS.join(", "),
          "- Active instruction files: " + s.safetyAnchorFilePaths(true, true, true).join(", ") + s.wizardStrings[1037],
          "- Agent File Handoff: " + (fileHandoff.enabled ? "Required for Agent File Handoff packages" : "Out of scope for this package"),
          "- Repository coding standards: " + (codingStandardsRequired ? ".uai/coding-standards.uai" : s.wizardStrings[1038]),
          "- Architecture map: " + (architectureRequired ? ".uai/architecture.uai" : s.wizardStrings[1038]),
          "- Next recursive prompt: " + (nextRecursivePromptRequired ? s.nextRecursivePromptPath() + " - " + s.nextRecursivePromptRequirementRule() : s.nextRecursivePromptOutOfScopeRule()),
          "- LLM Wiki coding standards: " + (wiki.enabled ? s.oneLine(wiki.coding_standards_path, "wiki/coding-standards.md") : "Not configured"),
          "- Unit test policy: " + s.titleFromValue(profile.unit_test_policy),
          "- Integration test policy: " + s.titleFromValue(profile.integration_test_policy),
          "- Deployment strategy: " + s.titleFromValue(profile.deployment_strategy),
          "- Credential inventory: " + s.CREDENTIAL_INVENTORY_PATH + " - " + s.CREDENTIAL_INVENTORY_BOUNDARY,
          "- Credential use policy: " + s.CREDENTIAL_INVENTORY_USE_POLICY,
          "- Agent source-of-truth order: " + s.SOURCE_OF_TRUTH_ORDER.join(" -> "),
          "- Deploy readiness flow: " + s.DEPLOYMENT_WIZARD_STEPS.join(" "),
          s.wizardStrings[1039],
          s.wizardStrings[1040],
          "- Storage warning thresholds: " + s.STORAGE_WARNING_THRESHOLDS.join("%, ") + s.wizardStrings[1041],
          "- Code review strategy: " + s.titleFromValue(profile.code_review_strategy),
          "- Source authority: " + s.titleFromValue(protocols.source_authority_policy),
          "- Memory update policy: " + s.titleFromValue(protocols.memory_update_policy),
          "- Alternative: Follow Goals: " + (followGoal.enabled ? s.followGoalModeLabel(followGoal.mode) + " / " + s.titleFromValue(followGoal.status || "active") : "Not selected"),
          "- Change risk: " + s.titleFromValue(protocols.change_risk_level),
          "- Conflict resolution: " + s.titleFromValue(protocols.conflict_resolution_policy),
          "- Evidence ledger: " + s.oneLine(protocols.evidence_record_path, "{EVIDENCE_LOCATION}"),
          "- Rollback strategy: " + s.titleFromValue(protocols.rollback_strategy),
          "- Next actor: " + s.oneLine(overlay.next_actor, "Next human, team, or AI"),
          "- First task: " + s.oneLine(overlay.first_task, s.wizardStrings[1042]),
          "- Success evidence: " + s.oneLine(overlay.success_evidence, s.wizardStrings[1043]),
          "",
          "## Package Target And Installability",
          "",
          s.packageTargetGuidance(overlay.package_target),
          "",
          "Required checks for this target:",
          ""
        ];

        s.packageTargetInstallabilityChecks(overlay.package_target).forEach(function (check) {
          lines.push("- " + check);
        });

        lines.push(
          "",
          "Recorded platform evidence: " + (overlay.platform_installability && overlay.platform_installability.evidence ? overlay.platform_installability.evidence : "not recorded"),
          "",
          "## Generated Local Files",
          ""
        );

        generatedPaths.forEach(function (path) {
          lines.push("- `" + path + "`");
        });

        lines.push(
          "",
          "## Launch-Baseline Required Files",
          "",
          "- Spec label: " + s.safetyAnchorSpecLabel(),
          "- Universal required files: " + s.universalRequiredFilePaths(bundle).join(", "),
          "- Default content rule: " + s.oneLine(safety.default_content_rule, s.wizardStrings[1044]),
          "- Boundary: " + s.oneLine(safety.support_boundary, s.safetyAnchorBoundaryNote(bundle)),
          "- No-op rule: " + s.oneLine(safety.no_op_rule, s.safetyAnchorNoOpRule()),
          "",
          "Read order:"
        );

        s.safetyAnchorReadOrderLines("", bundle).forEach(function (line) {
          lines.push(line);
        });

        lines.push(
          "",
          s.wizardStrings[1045],
          "",
          "## Selected Canonical Files",
          ""
        );

        if (canonicalPaths.length > 0) {
          canonicalPaths.forEach(function (path) {
            lines.push("- `" + path + "`");
          });
        } else {
          lines.push(s.wizardStrings[1046]);
        }

        lines.push(
          "",
          "## Receiver Brief",
          "",
          "```markdown",
          receiverBrief.trim(),
          "```",
          "",
          "## System Profile",
          "",
          "```markdown",
          systemProfile.trim(),
          "```",
          "",
          "## Manifest Overlay",
          "",
          s.wizardStrings[1047]
        );

        if (agentFileHandoffPlan) {
          lines.push(
            "",
            "## Agent File Handoff Plan",
            "",
            "```markdown",
            agentFileHandoffPlan.trim(),
            "```"
          );
        }

        if (llmPlan) {
          lines.push(
            "",
            s.wizardStrings[1048],
            "",
            "```markdown",
            llmPlan.trim(),
            "```"
          );
        }

        if (followGoal.enabled) {
          lines.push(
            "",
            "## Follow Goals Runtime Overlay",
            "",
            s.wizardStrings[1049],
            "",
            "### Summary",
            ""
          );
          lines = lines.concat(followGoalSummaryLines(followGoal));

          if (followGoal.codex_goal_command) {
            lines.push(
              "",
              "### Codex Goal Mode",
              "",
              "```text",
              followGoalCodexBlock(followGoal),
              "```"
            );
          }

          if (followGoal.responses_prompt_block) {
            lines.push(
              "",
              "### OpenAI Structured Prompt Block",
              "",
              "```text",
              followGoal.responses_prompt_block,
              "```"
            );
          }
        }

        lines.push(
          "",
          "## Boundary",
          "",
          s.wizardStrings[1050],
          s.wizardStrings[1051],
          s.wizardStrings[1052],
          s.wizardStrings[1053],
          s.wizardStrings[1054]
        );

        return (window.UAIXProjectProfile ? window.UAIXProjectProfile.guidance(overlay.project_planning_profile || null) + "\n" : "") + lines.join("\n") + "\n";
      }

  function receiverBriefText(bundle, overlay) {
        const scope = overlay.file_deck_scope || "all";
        const canonicalPaths = s.selectedCanonicalFilePaths(bundle, scope);
        const generatedPaths = s.generatedFileNames(overlay);
        const nextActor = s.oneLine(overlay.next_actor, "Next human, team, or AI");
        const firstTask = s.oneLine(
          overlay.first_task,
          s.wizardStrings[1055]
        );
        const successEvidence = s.oneLine(
          overlay.success_evidence,
          s.wizardStrings[1056]
        );
        const boundary = s.paragraphValue(
          overlay.trust_boundary_note,
          s.wizardStrings[1057]
        );
        const profile = overlay.operating_profile || {};
        const protocols = overlay.memory_system_protocols || {};
        const fileHandoff = overlay.agent_file_handoff || {};
        const wiki = overlay.llm_wiki || {};
        const longTerm = overlay.long_term_memory || {};
        const support = overlay.support_boundary || {};
        const workspace = overlay.workspace_coordination || {};
        const safety = overlay.safety_anchors || {};
        const followGoal = overlay.follow_goal || {};
        const multiAgent = overlay.multi_agent_workload || {};
        const notCurrent = Array.isArray(overlay.not_current_support) ? overlay.not_current_support : [];
        const requiredPaths = Array.isArray(overlay.required_files_effective) ? overlay.required_files_effective : s.universalRequiredFilePaths(bundle);
        const codingStandardsRequired = requiredPaths.indexOf(".uai/coding-standards.uai") !== -1;
        const architectureRequired = requiredPaths.indexOf(".uai/architecture.uai") !== -1;
        const nextRecursivePromptRequired = requiredPaths.indexOf(s.nextRecursivePromptPath()) !== -1;
        let lines = [
          "# UAI Memory Receiver Brief",
          "",
          s.wizardStrings[692],
          "",
          s.wizardStrings[1058],
          "",
          s.ACTIVE_MEMORY_REORGANIZATION_RULE,
          s.ACTIVE_MEMORY_CURRENT_STATE_RULE,
          s.SPLIT_MEMORY_ARCHITECTURE_RULE,
          s.SPLIT_MEMORY_RECOVERY_RULE,
          "",
          "## Package Snapshot",
          "",
          "- Package: " + s.oneLine(overlay.package_name, "(unnamed)"),
          "- Package slug: " + overlay.package_slug,
          "- Selected bundle: " + (bundle.label || bundle.id) + " (" + bundle.id + ")",
          "- Setup mode: " + s.titleFromValue(overlay.setup_mode || "manual"),
          "- Advanced workload: " + (multiAgent.enabled ? s.titleFromValue(multiAgent.workload_class) : s.wizardStrings[1059]),
          "- Canonical ZIP: " + (bundle.filename || "(not available)"),
          "- Canonical ZIP URL: " + (bundle.download_url || "(not available)"),
          "- Fingerprint: " + (bundle.fingerprint || "(not available)"),
          "- Audience: " + s.titleFromValue(overlay.audience),
          "- Sensitivity: " + s.titleFromValue(overlay.sensitivity),
          "- Deck scope: " + s.titleFromValue(scope),
          "- Target environment: " + s.titleFromValue(overlay.target_environment),
          "- Package target: " + s.packageTargetLabel(overlay.package_target),
          "- Platform installability: " + (overlay.platform_installability && overlay.platform_installability.evidence_required ? s.oneLine(overlay.platform_installability.evidence, "evidence not recorded") : s.wizardStrings[1036]),
          "- Collaboration model: " + s.titleFromValue(profile.collaboration_model),
          "- Memory architecture: " + s.titleFromValue(profile.memory_architecture),
          "- Long-term memory storage mode: " + s.longTermStorageModeLabel(longTerm.storage_mode),
          "- Long-term pointer ledger: " + (longTerm.enabled ? ".uai/long-term-memory.uai - " + s.longTermPointerLedgerRequirement() : s.longTermPointerLedgerOutOfScope()),
          "- Project scope: " + s.titleFromValue(profile.project_scope),
          "- Spec label: " + s.safetyAnchorSpecLabel(),
          "- Universal required files: " + s.universalRequiredFilePaths(bundle).join(", "),
          "- Active instruction files: " + s.safetyAnchorFilePaths(true, true, true).join(", ") + s.wizardStrings[1037],
          "- Coding standards: " + (codingStandardsRequired ? ".uai/coding-standards.uai" : s.wizardStrings[1038]),
          "- Architecture map: " + (architectureRequired ? ".uai/architecture.uai" : s.wizardStrings[1038]),
          "- Next recursive prompt: " + (nextRecursivePromptRequired ? s.nextRecursivePromptPath() : s.nextRecursivePromptOutOfScopeRule()),
          "- LLM Wiki coding standards: " + (codingStandardsRequired && wiki.enabled ? s.oneLine(wiki.coding_standards_path, "wiki/coding-standards.md") : "(not configured for this package)"),
          "- Test run timing: " + s.titleFromValue(profile.test_run_timing),
          "- Source authority: " + s.titleFromValue(protocols.source_authority_policy),
          "- AI Dreaming Memory strategy: " + s.titleFromValue(protocols.dreaming_memory_strategy || "none"),
          "- Memory update policy: " + s.titleFromValue(protocols.memory_update_policy),
          "- Alternative: Follow Goals: " + (followGoal.enabled ? s.followGoalModeLabel(followGoal.mode) + " / " + s.titleFromValue(followGoal.status || "active") : "Not selected"),
          "- Conflict resolution: " + s.titleFromValue(protocols.conflict_resolution_policy),
          "- Evidence ledger: " + s.oneLine(protocols.evidence_record_path, "{EVIDENCE_LOCATION}"),
          "- Next actor: " + nextActor,
          "- Review cadence: " + s.titleFromValue(overlay.refresh_cadence || "on-handoff") + s.wizardStrings[1060],
          "",
          "## Required Launch-Baseline Read Order",
          "",
          s.oneLine(safety.support_boundary, s.safetyAnchorBoundaryNote(bundle)),
          ""
        ].concat(s.safetyAnchorReadOrderLines("", bundle)).concat([
          "",
          "## First Read Order",
          "",
          s.wizardStrings[1061] + s.HOT_MEMORY_DATE_REPAIR_COMMAND + s.wizardStrings[1062] + s.SOURCE_OF_TRUTH_ORDER.join(" -> ") + ". Read `" + s.CREDENTIAL_INVENTORY_PATH + s.wizardStrings[1063] + s.oneLine(workspace.coordinator_path, "workspace.uai") + s.wizardStrings[1064],
          s.wizardStrings[1065],
          s.wizardStrings[1066] + (multiAgent.enabled ? s.wizardStrings[1067] : ""),
          codingStandardsRequired ? s.wizardStrings[1068] + s.nextRecursivePromptPath() + s.wizardStrings[1069] : s.wizardStrings[1070],
          s.wizardStrings[1071],
          s.wizardStrings[1072],
          s.wizardStrings[1073],
          codingStandardsRequired ? s.wizardStrings[1074] : s.wizardStrings[1075],
          overlay.working_loop && overlay.working_loop.enabled ? s.wizardStrings[1076] : s.wizardStrings[1077],
          s.wizardStrings[1030],
          s.wizardStrings[1078],
          s.wizardStrings[1079],
          followGoal.enabled ? s.wizardStrings[1080] : s.wizardStrings[1081],
          s.wizardStrings[1082],
          "15. " + s.principlesTraceabilityGuidance(),
          "",
          "## First Task",
          "",
          firstTask,
          "",
          "## Required First Response",
          "",
          s.wizardStrings[1083],
          "",
          "## Fresh Setup Or Update Safeguard",
          "",
          s.wizardStrings[1084],
          "- Update mode: " + updatePopulationPolicyText(codingStandardsRequired) + s.wizardStrings[1085],
          s.wizardStrings[1086],
          "",
          "## Package Target And Installability",
          "",
          s.packageTargetGuidance(overlay.package_target),
          "",
          "Required checks for this target:",
          ""
        ]);

        s.packageTargetInstallabilityChecks(overlay.package_target).forEach(function (check) {
          lines.push("- " + check);
        });

        lines = lines.concat([
          "",
          "Recorded platform evidence: " + (overlay.platform_installability && overlay.platform_installability.evidence ? overlay.platform_installability.evidence : "not recorded"),
          "",
          "## Workspace Coordination",
          "",
          "- " + s.workspaceSetupGuidance(workspace.setup || "single-site-uai"),
          "- " + s.workspaceTargetPolicyGuidance(workspace.target_policy || "explicit-target-first"),
          "- Path verification: " + s.oneLine(workspace.path_verification_policy, s.wizardStrings[694]),
          "- Visual Studio solution membership: " + s.oneLine(workspace.visual_studio_solution_membership_policy, s.visualStudioSolutionMembershipGuidance()),
          "- Active memory policy: " + s.oneLine(workspace.active_memory_policy, s.wizardStrings[761]),
          "- Site or solution registry: " + s.oneLine(workspace.site_registry, s.wizardStrings[1087]),
          "",
          "## Success Evidence",
          "",
          successEvidence,
          "",
          "## Follow Goals Runtime Overlay",
          "",
          followGoal.enabled ? s.wizardStrings[1088] : s.wizardStrings[1089],
          ""
        ]);

        if (followGoal.enabled) {
          lines = lines.concat(followGoalSummaryLines(followGoal));

          if (followGoal.codex_goal_command) {
            lines.push(
              "",
              "### Codex Goal Mode",
              "",
              "```text",
              followGoalCodexBlock(followGoal),
              "```"
            );
          }

          if (followGoal.responses_prompt_block) {
            lines.push(
              "",
              "### OpenAI Structured Prompt Block",
              "",
              "```text",
              followGoal.responses_prompt_block,
              "```"
            );
          }
        }

        lines = lines.concat([
          "",
          "## Targeted Checks",
          "",
          s.wizardStrings[1090],
          s.wizardStrings[1091],
          s.wizardStrings[1092],
          s.wizardStrings[1093],
          s.wizardStrings[1094],
          "",
          "## Trust Boundary",
          "",
          boundary,
          "",
          "## Current Support Boundary",
          "",
          "- Current: " + s.oneLine(support.current, s.wizardStrings[1095]),
          "- Outside current support: " + s.oneLine(support.future, s.wizardStrings[1096]),
          "",
          "## Do Not Assume",
          ""
        ]);

        if (notCurrent.length > 0) {
          notCurrent.forEach(function (item) {
            lines.push("- " + item + ".");
          });
        } else {
          lines.push("- Hosted upload/import validation.");
          lines.push(s.wizardStrings[1097]);
          lines.push(s.wizardStrings[1098]);
        }

        lines.push("", "## Generated Files Beside The Starter Deck", "");

        generatedPaths.forEach(function (path) {
          lines.push("- " + path);
        });

        lines.push("", "## Selected Canonical File Deck", "");

        if (canonicalPaths.length > 0) {
          canonicalPaths.forEach(function (path) {
            lines.push("- " + path);
          });
        } else {
          lines.push(s.wizardStrings[1099]);
        }

        if (overlay.llm_wiki && overlay.llm_wiki.enabled) {
          const graphNote = overlay.llm_wiki.knowledge_graph || {};
          lines.push(
            "",
            s.wizardStrings[1100],
            "",
            s.wizardStrings[1101] + s.titleFromValue(graphNote.strategy || "derived-read-only") + ". " + s.llmWikiWorkspaceStrategyGuidance(wiki.workspace_strategy || "site-local-only")
          );
        }

        if (fileHandoff.enabled) {
          lines.push(
            "",
            "## Agent File Handoff Note",
            "",
            s.FILE_HANDOFF_COMPACT_RULE + s.wizardStrings[1102]
          );
        }

        return (window.UAIXProjectProfile ? window.UAIXProjectProfile.guidance(overlay.project_planning_profile || null) + "\n" : "") + lines.join("\n") + "\n";
      }

  function intakeOutcomeLedgerText(bundle, overlay) {
        const fileHandoff = overlay.agent_file_handoff || {};
        const packageName = s.oneLine(overlay.package_name, "(unnamed)");
        const lines = [
          "# Intake Outcome Ledger",
          "",
          s.wizardStrings[692],
          "",
          "Package: " + packageName,
          "Proof-of-use ledger path: `" + (fileHandoff.outcome_ledger_path || ".uai/intake-outcome-ledger.uai") + "`",
          "",
          s.FILE_HANDOFF_COMPACT_RULE + s.wizardStrings[1103],
          "",
          s.wizardStrings[1104],
          "|---|---|---|---|---|---|---|---|---|---|---|",
          s.wizardStrings[1105],
          "",
          s.wizardStrings[1106]
        ];

        return lines.join("\n") + "\n";
      }

  function intakeOutcomeLedgerPreview(overlay) {
        return intakeOutcomeLedgerText({}, overlay || {});
      }

  function progressText(bundle, overlay) {
        const protocols = overlay.memory_system_protocols || {};
        const workspace = overlay.workspace_coordination || {};
        const profile = overlay.operating_profile || {};
        const lines = [
          "---",
          "spec: uai.progress",
          "schema_version: 1.0.0",
          "document_version: 1.0.0",
          "status: generated",
          "---",
          "",
          "# Progress",
          "",
          s.wizardStrings[1107],
          "",
          "## Active Memory Contract",
          "",
          s.ACTIVE_UAI_SUITE_RULE,
          s.ACTIVE_UAI_NO_CATCH_ALL_RULE,
          s.ACTIVE_MEMORY_CURRENT_STATE_RULE,
          "",
          "## Current Progress State",
          "",
          "- Package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "- Package slug: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          "- Wizard update URL: " + s.oneLine(overlay.wizard_update_url, s.setupModeUpdateUrl()),
          "- Memory architecture: " + s.titleFromValue(profile.memory_architecture || "uai-only"),
          "- Workspace coordinator: " + s.oneLine(workspace.coordinator_path, "workspace.uai"),
          "- Evidence route: " + s.oneLine(protocols.evidence_record_path, s.wizardStrings[1108]),
          s.wizardStrings[1109],
          s.wizardStrings[1110],
          s.wizardStrings[1111],
          "",
          "## Evidence Pointers",
          "",
          "- `.uai/startup-packet.uai`",
          "- `.uai/receiver-brief.uai`",
          "- `.uai/exports/manifest.json`",
          "- `.uai/exports/manifest-overlay.json`",
          "- `reports/hot-uai-date-repair-report.json`",
          "",
          "## Write Boundary",
          "",
          s.wizardStrings[1112],
          s.wizardStrings[1113],
          s.wizardStrings[1114] + s.CREDENTIAL_INVENTORY_PATH + "` without raw secrets.",
          s.wizardStrings[1115]
        ];

        return lines.join("\n") + "\n";
      }

  function memoryIndexText(bundle, overlay) {
        const policy = overlay.generated_file_policy || {};
        const memory = overlay.memory_package_format || {};
        let generatedFiles = [
          s.oneLine(policy.generated_session_log_file, ".uai/archives/session-log.uai"),
          s.oneLine(policy.generated_identity_file, s.identityFilePath()),
          s.oneLine(policy.generated_world_context_file, s.worldContextFilePath()),
          s.oneLine(policy.generated_progress_file, ".uai/progress.uai")
        ];
        const policyRequiredPaths = Array.isArray(policy.required_files_effective) ? policy.required_files_effective : [];

        if (policy.generated_coding_standards_file && policyRequiredPaths.indexOf(policy.generated_coding_standards_file) !== -1) {
          generatedFiles.push(policy.generated_coding_standards_file);
        }

        generatedFiles = generatedFiles.concat([
          s.oneLine(policy.generated_system_profile_file, ".uai/system-profile.uai"),
          s.oneLine(policy.generated_receiver_brief_file, ".uai/receiver-brief.uai"),
          s.oneLine(policy.generated_startup_packet_file, ".uai/startup-packet.uai"),
          s.oneLine(policy.dtmi_policy_file, ".uai/dtmi-memory-policy.uai"),
          s.oneLine(policy.generated_manifest_file, ".uai/exports/manifest.json"),
          s.oneLine(policy.generated_jsonld_file, ".uai/exports/knowledge-graph.json"),
          s.oneLine(policy.generated_llms_file, ".uai/exports/llms.uai"),
          s.oneLine(policy.generated_llms_full_file, ".uai/exports/llms-full.uai")
        ]).filter(Boolean);

        if (overlay.follow_goal && overlay.follow_goal.enabled && overlay.follow_goal.generated_file) {
          generatedFiles.push(overlay.follow_goal.generated_file);
        }

        if (overlay.multi_agent_workload && overlay.multi_agent_workload.enabled) {
          generatedFiles = generatedFiles.concat(overlay.multi_agent_workload.generated_files || []);
        }

        const lines = [
          "# Active Memory Index",
          "",
          s.wizardStrings[1116],
          "",
          "## Package",
          "",
          "- Package: " + s.oneLine(overlay.package_name, "(unnamed)"),
          "- Schema: " + s.oneLine(memory.schema, "uaix.memory_package.v2"),
          "- Root: `" + s.oneLine(memory.root_path, ".uai/") + "`",
          "- Raw log: `" + s.oneLine(memory.raw_path, ".uai/archives/session-log.uai") + "`",
          "- Active memory: `" + s.oneLine(memory.active_path, ".uai/") + "`",
          "- Exports: `" + s.oneLine(memory.exports_path, ".uai/exports/") + "`",
          "",
          "## Required Read Order",
          "",
          "1. `.uai/startup-packet.uai`",
          s.wizardStrings[1117],
          "3. `.uai/system-profile.uai`",
          "4. `.uai/receiver-brief.uai`",
          overlay.multi_agent_workload && overlay.multi_agent_workload.enabled ? s.wizardStrings[1118] : s.wizardStrings[1119],
          "6. `.uai/exports/manifest.json`",
          "7. `.uai/exports/llms.uai`",
          "",
          s.ACTIVE_UAI_SUITE_RULE,
          s.ACTIVE_UAI_NO_CATCH_ALL_RULE,
          "",
          "## Closed File Set Rule",
          "",
          "- Universal required files: " + s.universalRequiredFilePaths(bundle).map(function (path) { return "`" + path + "`"; }).join(", ") + ".",
          s.wizardStrings[1120],
          s.wizardStrings[1121],
          s.wizardStrings[1122],
          "",
          "## Generated Files",
          ""
        ].concat(generatedFiles.map(function (path) {
          return "- `" + path + "`";
        })).concat([
          "",
          "## SessionStart Hook",
          "",
          s.paragraphValue(memory.session_start_hook, s.wizardStrings[1123]),
          "",
          "## Background Compilation",
          "",
          s.paragraphValue(memory.background_compilation_policy, s.wizardStrings[1124])
        ]);

        return lines.join("\n") + "\n";
      }

  function codingStandardsText(bundle, overlay) {
        const profile = overlay.operating_profile || {};
        const wiki = overlay.llm_wiki || {};
        const standards = overlay.coding_standards_policy || {};
        const selectedProfiles = Array.isArray(standards.selected_profiles) ? standards.selected_profiles : [];
        const lines = [
          "---",
          'uai: "1.0"',
          "type: coding-standards",
          "status: generated",
          "---",
          "",
          "# Coding Standards",
          "",
          s.wizardStrings[1116],
          "",
          s.wizardStrings[1125],
          "",
          s.wizardStrings[1126],
          "",
          "## Codebase Reflection Rule",
          "",
          s.wizardStrings[1127],
          s.wizardStrings[1128],
          "- Initial install policy: " + environmentPopulationPolicyText(bundle, overlay, true),
          "- Update policy: " + updatePopulationPolicyText(true),
          s.wizardStrings[1129],
          s.wizardStrings[1130],
          s.wizardStrings[1131],
          s.wizardStrings[1132],
          "",
          "## Selected Or Inferred Stack Profiles",
          "",
          "- Current profile summary: " + s.codingStandardProfileSummary(selectedProfiles),
          "- Agent discovery policy: " + s.oneLine(standards.agent_discovery_policy, s.wizardStrings[1133]),
          "- Setup failure policy: " + s.oneLine(standards.failure_policy, s.wizardStrings[1134]),
          "- Human stack notes: " + s.oneLine(standards.human_notes, "not configured - infer from codebase evidence"),
          "",
          "## Required Profile Requirements",
          "",
          s.codingStandardProfileRequirementLines(selectedProfiles).join("\n"),
          "",
          "## Required Defaults",
          "",
          s.wizardStrings[1135],
          s.wizardStrings[1136],
          s.wizardStrings[1137],
          s.wizardStrings[1138],
          s.wizardStrings[1139],
          s.wizardStrings[1140],
          s.wizardStrings[1141],
          "",
          "## Project-Specific Notes To Fill",
          "",
          s.wizardStrings[1142],
          "- Framework(s): {DISCOVER_FROM_CODEBASE}",
          s.wizardStrings[1143],
          s.wizardStrings[1144],
          "- Test runner(s): {DISCOVER_FROM_CODEBASE}",
          s.wizardStrings[1145],
          s.wizardStrings[1146],
          s.wizardStrings[1147],
          s.wizardStrings[1148],
          "- Unit test command: {DISCOVER_FROM_CODEBASE}",
          s.wizardStrings[1149],
          s.wizardStrings[1150],
          s.wizardStrings[1151],
          "",
          "## Automated Testing Requirement",
          "",
          s.wizardStrings[1152],
          "",
          "- Test policy: " + s.titleFromValue(profile.unit_test_policy || "discover-and-run") + " unit checks and " + s.titleFromValue(profile.integration_test_policy || "affected-surface") + " integration checks.",
          s.wizardStrings[1153],
          s.wizardStrings[1154],
          s.wizardStrings[1155],
          s.wizardStrings[1156],
          "",
          "## Agent Enforcement Checklist",
          "",
          s.wizardStrings[1157],
          s.wizardStrings[1158],
          s.wizardStrings[1159],
          s.wizardStrings[1160],
          s.wizardStrings[1161],
          s.wizardStrings[1162],
          s.wizardStrings[1163],
          "",
          "## Long-Memory Link",
          "",
          wiki.enabled ? s.wizardStrings[1164] + s.oneLine(wiki.coding_standards_path, s.wizardStrings[1165]) + "`." : s.wizardStrings[1166],
          s.wizardStrings[1167]
        ];

        return lines.join("\n") + "\n";
      }

  function architectureText(bundle, overlay) {
        const profile = overlay.operating_profile || {};
        const workspace = overlay.workspace_coordination || {};
        const protocols = overlay.memory_system_protocols || {};
        const standards = overlay.coding_standards_policy || {};
        const selectedProfiles = Array.isArray(standards.selected_profiles) ? standards.selected_profiles : [];
        const lines = [
          "---",
          'uai: "1.0"',
          "type: architecture",
          "status: generated",
          "---",
          "",
          "# Architecture",
          "",
          s.wizardStrings[1116],
          "",
          s.wizardStrings[1168],
          "",
          s.wizardStrings[1169],
          "",
          "Initial install policy: " + environmentPopulationPolicyText(bundle, overlay, true),
          "",
          "Update policy: " + updatePopulationPolicyText(true),
          "",
          "## Package Context",
          "",
          "- Package: " + s.oneLine(overlay.package_name, "(unnamed)"),
          "- Bundle: " + (bundle.label || bundle.id) + " (" + bundle.id + ")",
          "- Workspace setup: " + s.titleFromValue(workspace.setup || "single-site-uai"),
          "- Workspace coordinator: " + s.oneLine(workspace.coordinator_path, "workspace.uai"),
          "- Memory architecture: " + s.titleFromValue(profile.memory_architecture || "uai-only"),
          "- Project scope: " + s.titleFromValue(profile.project_scope || "maintenance-legacy-system"),
          "- Source authority: " + s.titleFromValue(protocols.source_authority_policy || "repo-canonical-first"),
          "- Evidence record: " + s.oneLine(protocols.evidence_record_path, ".uai/progress.uai"),
          "- Coding profile summary: " + s.codingStandardProfileSummary(selectedProfiles),
          "",
          "## Architecture Map To Fill",
          "",
          "- System purpose: {DISCOVER_FROM_CODEBASE}",
          s.wizardStrings[1170],
          s.wizardStrings[1171],
          s.wizardStrings[1172],
          s.wizardStrings[1173],
          s.wizardStrings[1174],
          s.wizardStrings[1175],
          s.wizardStrings[1176],
          s.wizardStrings[1177],
          s.wizardStrings[1178],
          "",
          "## Ownership Boundaries",
          "",
          s.wizardStrings[1147],
          s.wizardStrings[1179],
          s.wizardStrings[1180],
          s.wizardStrings[1181],
          s.wizardStrings[1182],
          s.wizardStrings[1183],
          "",
          "## Good Parts To Preserve",
          "",
          s.wizardStrings[1184],
          s.wizardStrings[1185],
          s.wizardStrings[1186],
          "",
          "## Change Risk And Rollback",
          "",
          "- Change risk level: " + s.titleFromValue(protocols.change_risk_level || "routine-project-change"),
          "- Rollback strategy: " + s.titleFromValue(protocols.rollback_strategy || "record-and-revert-with-approval"),
          s.wizardStrings[1187],
          s.wizardStrings[1188],
          s.wizardStrings[1189],
          s.wizardStrings[1190],
          "",
          "## Agent Enforcement Checklist",
          "",
          s.wizardStrings[1191],
          s.wizardStrings[1192],
          s.wizardStrings[1193],
          s.wizardStrings[1194],
          s.wizardStrings[1195],
          s.wizardStrings[1196],
          "",
          "## Boundary",
          "",
          s.wizardStrings[1197],
          s.wizardStrings[1198]
        ];

        return lines.join("\n") + "\n";
      }

  function nextRecursivePromptObject(bundle, overlay) {
        const requiredPaths = Array.isArray(overlay.required_files_effective) ? overlay.required_files_effective : s.universalRequiredFilePaths(bundle);
        const required = requiredPaths.indexOf(s.nextRecursivePromptPath()) !== -1;
        const selectedBundle = bundle || {};
        const policy = overlay.next_recursive_prompt_policy || {};
        const plan = nextPromptPlan(bundle, overlay, required);

        return {
          uai_version: "1.0",
          profile: s.nextRecursivePromptProfileId(),
          schema_version: 1,
          scope: {
            scope_id: s.oneLine(overlay.package_slug, "uaix-memory-package"),
            scope_path: s.oneLine(overlay.scope_path || overlay.project_root, "."),
            local_uai_root: ".uai/",
            code_scope: required,
            scope_basis: required ? ["code", "automation", "executable-workflow", "code-like-artifact"] : [],
            requirement_rule: s.nextRecursivePromptRequirementRule(),
            out_of_scope_rule: s.nextRecursivePromptOutOfScopeRule(),
            source_boundary: s.wizardStrings[1199]
          },
          lifecycle: {
            status: required ? "active" : "out-of-scope",
            review_state: required ? s.wizardStrings[1200] : "not active for this package",
            hot_memory_date_policy: s.wizardStrings[1201],
            attempt: 1,
            supersedes_checksum: ""
          },
          activation_policy: {
            activation_rule: s.wizardStrings[1202],
            relevance_review_rule: s.wizardStrings[1203],
            intake_precedence_rule: s.wizardStrings[1204],
            current_instruction_rule: s.wizardStrings[1205],
            regeneration_rule: s.wizardStrings[1206],
            next_prompt_visibility_rule: s.wizardStrings[1207],
            goal_prompt_visibility_rule: s.wizardStrings[1208],
            non_activation_examples: [
              "A new unrelated feature request.",
              s.wizardStrings[1209],
              s.wizardStrings[1210]
            ]
          },
          objective: {
            task_id: s.oneLine(overlay.task_id || overlay.package_slug, "next-safe-work-chunk"),
            summary: s.oneLine(overlay.first_task, s.wizardStrings[1211]),
            priority: s.oneLine(overlay.priority, "normal"),
            done_criteria: plan.done_criteria.concat([
              s.oneLine(overlay.success_evidence, s.wizardStrings[1212]),
              s.wizardStrings[1213],
              s.wizardStrings[1214]
            ])
          },
          authoritative_refs: {
            agents_md: "AGENTS.md",
            readme_human: ".uai/readme.human",
            memory_maintenance: ".uai/memory-maintenance.uai",
            identity: ".uai/identity.uai",
            world_context: ".uai/world-context.uai",
            startup_memory_suite: ".uai/",
            active_suite_read_order: ".uai/startup-packet.uai",
            startup_packet: ".uai/startup-packet.uai",
            system_profile: ".uai/system-profile.uai",
            receiver_brief: ".uai/receiver-brief.uai",
            coding_standards: ".uai/coding-standards.uai",
            stack: ".uai/stack.uai",
            architecture: ".uai/architecture.uai",
            context: ".uai/context.uai",
            constraints: ".uai/constraints.uai",
            progress: ".uai/progress.uai",
            decisions: ".uai/decisions.uai",
            next_actions: ".uai/next-actions.uai",
            test_plan: ".uai/test-plan.uai",
            manifest: ".uai/exports/manifest.json"
          },
          resume_context: {
            current_truth_summary: [
              s.wizardStrings[1215],
              s.wizardStrings[1216],
              s.wizardStrings[1217],
              s.wizardStrings[1218]
            ],
            recent_changes: [],
            active_blockers: [],
            why_now: required ? s.wizardStrings[1219] : s.wizardStrings[1220]
          },
          human_visible_plan: {
            display_rule: s.wizardStrings[1221],
            editable_by_human: true,
            next_detailed_suggested_prompt: plan.next_detailed_suggested_prompt,
            work_items: plan.work_items,
            feature_changes: plan.feature_changes,
            code_changes: plan.code_changes,
            test_plan: plan.test_plan,
            files_to_review: plan.files_to_review,
            done_criteria: plan.done_criteria,
            final_response_must_include: plan.final_response_must_include
          },
          next_loop: {
            mode: "implement-then-verify",
            first_response_contract: {
              must_report: [
                "loaded context",
                "hard constraints",
                "expected touchpoints",
                "targeted checks"
              ],
              max_bullets: 6
            },
            final_response_contract: {
              must_include: plan.final_response_must_include,
              next_detailed_suggested_prompt_requirements: [
                "context",
                "objective",
                "scope",
                "hard boundaries",
                "work items",
                "Feature/improvement focus",
                s.wizardStrings[1222],
                "code/source changes",
                "expected touchpoints",
                "files to review",
                "targeted checks",
                "Automated tests/checks",
                "done criteria",
                "final response contract",
                s.wizardStrings[1223]
              ],
              user_choice: s.wizardStrings[1224]
            },
            prompt: plan.next_detailed_suggested_prompt,
            work_items: plan.work_items,
            feature_changes: plan.feature_changes,
            code_changes: plan.code_changes,
            test_plan: plan.test_plan,
            files_to_review: plan.files_to_review,
            done_criteria: plan.done_criteria,
            final_response_must_include: plan.final_response_must_include,
            ordered_steps: [
              s.wizardStrings[1225],
              s.wizardStrings[1226],
              s.wizardStrings[1227],
              s.wizardStrings[1228],
              s.wizardStrings[1229],
              s.wizardStrings[1230],
              s.wizardStrings[1231],
              s.wizardStrings[1232],
              s.wizardStrings[1233],
              s.wizardStrings[1234],
              s.wizardStrings[1235],
              s.wizardStrings[1236],
              s.wizardStrings[1237],
              s.wizardStrings[1238],
              s.wizardStrings[1239],
              s.wizardStrings[1240]
            ],
            if_blocked: {
              action: "emit-blocked-state",
              required_updates: [
                ".uai/progress.uai",
                ".uai/next-actions.uai",
                s.nextRecursivePromptPath()
              ],
              human_escalation_reason_template: s.wizardStrings[1241]
            }
          },
          checks: {
            required: plan.test_plan.concat([
              "PHP lint for touched PHP files",
              "JS syntax check for touched browser assets",
              "JSON/XML parse for touched machine records",
              s.wizardStrings[1242],
              "git diff --check"
            ]),
            out_of_scope_for_this_scope: required ? [] : [s.nextRecursivePromptOutOfScopeRule()],
            last_known_results: []
          },
          writeback_policy: {
            authority_rule: s.oneLine(policy.authority_rule, s.wizardStrings[417]),
            must_update_before_success: [
              ".uai/startup-packet.uai",
              ".uai/progress.uai",
              s.wizardStrings[1243],
              ".uai/test-plan.uai",
              s.wizardStrings[1244],
              s.nextRecursivePromptPath()
            ],
            update_decisions_if_changed: ".uai/decisions.uai",
            never_copy_into_hot_files: [
              "raw traces",
              "secrets",
              "private customer data",
              "large tool logs",
              "unreviewed cold-memory claims"
            ],
            conflict_rule: s.wizardStrings[1245]
          },
          security: {
            approval_required_for: [
              "production deploy",
              "destructive repository operations",
              "schema boundary changes",
              "public support-claim widening"
            ],
            no_op_triggers: [
              "missing_authoritative_ref",
              "stale_constraints",
              "integrity_mismatch",
              "scope_conflict",
              "conflict_with_human_instruction",
              "conflict_with_repository_policy"
            ],
            escalation_triggers: [
              "support boundary would widen",
              "runtime behavior would be implied",
              s.wizardStrings[1246],
              s.wizardStrings[1247]
            ],
            local_policy_wins: true,
            blocked_recovery_policy: s.oneLine(policy.stale_policy, s.wizardStrings[418])
          },
          cold_memory: {
            refs: [],
            promotion_rule: s.wizardStrings[1248]
          },
          provenance: {
            trigger: "wizard-generation",
            generated_by: "UAIX AI Memory Package Wizard",
            runtime_id: "",
            issued_state: "current generated package",
            wizard_version: s.payload.version || "uai-ai-memory-wizard@3",
            source_bundle_id: s.oneLine(selectedBundle.id, "{BUNDLE_ID}"),
            source_bundle_fingerprint: s.oneLine(selectedBundle.fingerprint, "")
          },
          integrity: {
            canonicalization: "canonical-json",
            yaml_mirror_allowed: false,
            checksum: "sha256:{RECEIVER_COMPUTES_AFTER_WRITE}",
            source_digests: [],
            signatures: []
          }
        };
      }

  function nextRecursivePromptText(bundle, overlay) {
        return JSON.stringify(nextRecursivePromptObject(bundle, overlay), null, 2) + "\n";
      }

  function sessionLogText(_bundle, _overlay) {
        const lines = [
          "# Session Log",
          "",
          s.wizardStrings[1116],
          "",
          "| Time | Event | Step | Detail |",
          "|---|---|---|---|",
          "| " + s.wizardNowIso() + s.wizardStrings[1249]
        ];

        s.nudgeLog.forEach(function (entry) {
          lines.push("| " + entry.at + " | prompt_nudge | " + s.stepSlug(entry.step || 1) + " | " + (entry.issues || []).join("; ") + " |");
        });

        lines.push(
          "",
          "## Raw Notes",
          "",
          s.wizardStrings[1250],
          s.wizardStrings[1251],
          s.wizardStrings[1252]
        );

        return lines.join("\n") + "\n";
      }

  function dtmiPolicyText(bundle, overlay) {
        const dtmi = overlay.dtmi || {};
        const lines = [
          "# DTMI Memory Policy",
          "",
          s.wizardStrings[1116],
          "",
          "## Node Metadata",
          "",
          "- activation_cost: " + String(dtmi.activation_cost),
          "- utilization_rate: " + String(dtmi.utilization_rate),
          "- maintenance_burden: " + String(dtmi.maintenance_burden),
          "",
          "## Background Sync Actions",
          "",
          s.wizardStrings[1253],
          s.wizardStrings[1254],
          s.wizardStrings[1255],
          "",
          "## Current Rule",
          "",
          s.paragraphValue(dtmi.actions, s.wizardStrings[402]),
          "",
          "## Review Boundary",
          "",
          s.wizardStrings[1256]
        ];

        return lines.join("\n") + "\n";
      }

  function jsonLdGraphObject(bundle, overlay) {
        const idBase = "urn:uaix:memory:" + s.packageSlug();

        return {
          "@context": {
            "@vocab": "https://uaix.org/ns/memory#",
            "schema": "https://schema.org/",
            "prov": "http://www.w3.org/ns/prov#"
          },
          "@id": idBase,
          "@type": "MemoryPackage",
          "schema:identifier": s.packageSlug(),
          "schema:name": overlay.package_name || s.packageSlug(),
          "schema:dateCreated": s.wizardNowIso(),
          "memoryRoot": overlay.memory_package_format && overlay.memory_package_format.root_path ? overlay.memory_package_format.root_path : ".uai/",
          "hasPart": s.generatedFileNames(overlay).map(function (path) {
            return {
              "@id": idBase + ":" + path.replace(/[^a-z0-9]+/gi, "-"),
              "@type": path.indexOf(".uai/archives/") === 0 ? "RawMemory" : (path.indexOf(".uai/exports/") === 0 ? "ExportArtifact" : (path.indexOf("wiki/") === 0 ? "WikiMemory" : "ActiveMemory")),
              "schema:name": path,
              "prov:wasGeneratedBy": "UAIX AI Memory Package Wizard"
            };
          }),
          "safetyAnchors": overlay.safety_anchors,
          "longTermMemory": overlay.long_term_memory,
          "dtmi": overlay.dtmi,
          "structuredOutputMode": overlay.structured_output_mode,
          "provenance": {
            "wizardVersion": s.payload.version || "uai-ai-memory-wizard@3",
            "bundleId": bundle.id,
            "bundleFingerprint": bundle.fingerprint || ""
          }
        };
      }

  function jsonLdGraphText(bundle, overlay) {
        return JSON.stringify(jsonLdGraphObject(bundle, overlay), null, 2) + "\n";
      }

  function manifestText(bundle, overlay) {
        let supportBoundary = overlay.agent_communication && overlay.agent_communication.enabled
          ? s.agentCommunicationDisclaimer()
          : s.wizardStrings[1257];
        const fileSet = overlay.file_set_policy || {};
        const profileSets = Array.isArray(fileSet.profile_required_files) ? fileSet.profile_required_files : [];

        if (overlay.capability_adaptive && overlay.capability_adaptive.enabled) {
          supportBoundary += s.wizardStrings[1258];
        }

        if (overlay.follow_goal && overlay.follow_goal.enabled) {
          supportBoundary += s.wizardStrings[1259];
        }

        if (overlay.advanced_persona_profile && overlay.advanced_persona_profile.enabled) {
          supportBoundary += s.wizardStrings[1260];
        }

        return JSON.stringify({
          schema: "uaix.memory_package.manifest.v2",
          package_slug: overlay.package_slug,
          package_name: overlay.package_name,
          package_family_id: overlay.package_family_id,
          package_family_name: overlay.package_family_name,
          subfamily_id: overlay.subfamily_id || "",
          assistant_role: overlay.assistant_role || "",
          assistant_relationship_type: overlay.assistant_relationship_type || "",
          audience_model: overlay.audience_model || "",
          created_at: s.packageCreatedAt,
          wizard_version: s.payload.version || "uai-ai-memory-wizard@3",
          bundle_id: bundle.id,
          canonical_zip_url: bundle.download_url || "",
          memory: overlay.memory_package_format,
          memory_hierarchy: overlay.memory_hierarchy || {},
          agent_source_of_truth_order: overlay.agent_source_of_truth_order || {},
          credential_inventory: overlay.credential_inventory || {},
          authority_request: overlay.authority_request || {},
          deploy_readiness: overlay.deploy_readiness || {},
          live_proof_selection: overlay.live_proof_selection || {},
          route_renderer_coverage: overlay.route_renderer_coverage || {},
          storage_warning_contract: overlay.storage_warning_contract || {},
          route_spec_validation_checklist: overlay.route_spec_validation_checklist || [],
          generated_files: s.generatedFileNames(overlay),
          file_set_rule: s.oneLine(fileSet.rule, s.wizardStrings[255]),
          standards_authority: "https://uaix.org/",
          declared_package_profiles: profileSets.map(function (profile) {
            return profile.profile;
          }),
          universal_required_files: (fileSet.universal_required_files || []).map(function (item) {
            return item && item.path ? item.path : String(item || "");
          }).filter(Boolean),
          memory_maintenance: overlay.memory_maintenance || fileSet.memory_maintenance || {
            path: s.memoryMaintenancePath(),
            requirement_level: "required",
            load_phase: "before_memory",
            purpose: s.wizardStrings[258],
            missing_behavior: "package_invalid"
          },
          protected_paths: overlay.protected_path_guards || fileSet.protected_paths || s.protectedPathGuards(),
          long_term_memory: overlay.long_term_memory || {},
          profile_required_file_sets: profileSets,
          content_triggered_required_file_sets: fileSet.content_triggered_required_file_sets || [],
          detected_requirement_signals: fileSet.detected_requirement_signals || [],
          required_files_effective: fileSet.required_files_effective || s.generatedFileNames(overlay),
          out_of_scope_files_with_reasons: fileSet.out_of_scope_files_with_reasons || [],
          closed_required_file_policy: s.oneLine(fileSet.closed_required_file_policy, s.wizardStrings[451]),
          out_of_scope_rule: s.oneLine(fileSet.out_of_scope_rule, s.wizardStrings[1261]),
          safety_anchors: overlay.safety_anchors || {},
          advanced_persona_profile: overlay.advanced_persona_profile || {},
          packageRequiredAuthorities: overlay.advanced_persona_profile && Array.isArray(overlay.advanced_persona_profile.package_required_authorities)
            ? overlay.advanced_persona_profile.package_required_authorities
            : [],
          follow_goal: overlay.follow_goal || {},
          hierarchical_goal_memory: overlay.hierarchical_goal_memory || {},
          capability_adaptive: overlay.capability_adaptive || {},
          agent_executability_matrix: overlay.capability_adaptive && overlay.capability_adaptive.enabled ? (overlay.capability_adaptive.agent_executability_matrix || s.agentExecutabilityMatrix()) : {},
          agent_targets: ["Codex", "Claude", "GPT agents"],
          support_boundary: supportBoundary
        }, null, 2) + "\n";
      }

  function llmsText(bundle, overlay) {
        let readFirst = [
          "- .uai/exports/manifest.json",
          "- .uai/startup-packet.uai",
          "- .uai/system-profile.uai",
          "- .uai/receiver-brief.uai"
        ];

        readFirst = (Array.isArray(overlay.required_files_effective) ? overlay.required_files_effective : s.universalRequiredFilePaths(bundle)).map(function (path) {
          return "- " + path;
        }).concat(readFirst);

        if (overlay.agent_communication && overlay.agent_communication.enabled) {
          readFirst = readFirst.concat(s.agentCommunicationFilePaths().map(function (path) {
            return "- " + path;
          }));
        }

        if (overlay.capability_adaptive && overlay.capability_adaptive.enabled) {
          readFirst = readFirst.concat(s.capabilityAdaptiveFilePaths().map(function (path) {
            return "- " + path;
          }));
        }

        if (overlay.follow_goal && overlay.follow_goal.enabled && overlay.follow_goal.generated_file) {
          readFirst.push("- " + overlay.follow_goal.generated_file);
        }

        if (overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled) {
          (overlay.hierarchical_goal_memory.generated_files || []).forEach(function (path) {
            readFirst.push("- " + path);
          });
        }

        return [
          "# " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "",
          s.wizardStrings[1262],
          "",
          "Read first:"
        ].concat(readFirst).concat([
          "",
          "Exports:",
          "- .uai/exports/knowledge-graph.json",
          "- .uai/exports/llms-full.uai",
          overlay.follow_goal && overlay.follow_goal.enabled && overlay.follow_goal.generated_file ? "- " + overlay.follow_goal.generated_file : "",
          overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? "- .uai/exports/hierarchical-goal-memory.json" : "",
          "",
          s.wizardStrings[1263],
          "",
          s.ACTIVE_MEMORY_REORGANIZATION_RULE,
          overlay.long_term_memory && overlay.long_term_memory.enabled ? s.wizardStrings[1264] + s.longTermStorageModeLabel(overlay.long_term_memory.storage_mode) + s.wizardStrings[1265] : s.wizardStrings[1266],
          "",
          overlay.capability_adaptive && overlay.capability_adaptive.enabled ? "Capability-adaptive pack: " + s.oneLine(overlay.capability_adaptive.pack, s.capabilityAdaptivePack()) + " at " + s.oneLine(overlay.capability_adaptive.level, s.capabilityAdaptiveLevel()) + "." : "Capability-adaptive pack: not selected.",
          overlay.capability_adaptive && overlay.capability_adaptive.enabled ? s.wizardStrings[1267] : "Agent Executability Matrix: not selected.",
          "",
          "Boundary: " + s.safetyAnchorBoundaryNote(bundle) + " " + s.principlesTraceabilityGuidance() + " " + (overlay.agent_communication && overlay.agent_communication.enabled ? s.agentCommunicationDisclaimer() : s.wizardStrings[1268])
        ]).join("\n") + "\n";
      }

  function llmsFullText(bundle, overlay) {
        return [
          llmsText(bundle, overlay).trim(),
          "",
          "## Memory Index",
          "",
          memoryIndexText(bundle, overlay).trim(),
          "",
          "## Identity",
          "",
          s.identityText(bundle, overlay).trim(),
          "",
          "## World Context",
          "",
          s.worldContextText(bundle, overlay).trim(),
          "",
          "## System Profile",
          "",
          operatingProfileText(bundle, overlay).trim(),
          "",
          "## Receiver Brief",
          "",
          receiverBriefText(bundle, overlay).trim(),
          overlay.long_term_memory && overlay.long_term_memory.enabled ? [
            "",
            "## Long-Term Pointer Ledger",
            "",
            llmWikiPlanText(bundle, overlay).trim()
          ].join("\n") : "",
          Array.isArray(overlay.required_files_effective) && overlay.required_files_effective.indexOf(s.nextRecursivePromptPath()) !== -1 ? [
            "",
            "## Next Recursive Prompt",
            "",
            nextRecursivePromptText(bundle, overlay).trim()
          ].join("\n") : "",
          overlay.capability_adaptive && overlay.capability_adaptive.enabled ? [
            "",
            "## Agent Executability Matrix",
            "",
            agentExecutabilityMatrixText(bundle, overlay).trim(),
            "",
            "## Capability-Adaptive Web Interaction",
            "",
            capabilityProfileText(bundle, overlay).trim(),
            "",
            fallbackNotesText(bundle, overlay).trim(),
            "",
          agentConsentBoundariesText(bundle, overlay).trim()
          ].join("\n") : ""
          ,
          overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? [
            "",
            "## Hierarchical Goal Memory",
            "",
            hierarchicalGoalMemoryText(bundle, overlay).trim(),
            "",
            hierarchicalGoalMemoryJsonText(bundle, overlay).trim()
          ].join("\n") : ""
        ].join("\n") + "\n";
      }

  function glyphStructuredOutputText(bundle, _overlay) {
        return JSON.stringify({
          concept_id: "uaix.memory_package." + s.packageSlug(),
          confidence: s.checkValue("safe_structured_output_mode") ? 0.92 : 0.74,
          warnings: s.currentNudges.map(function (item) {
            return item.issue + ": " + item.suggestion;
          }),
          provenance: [
            "UAIX AI Memory Package Wizard " + (s.payload.version || "uai-ai-memory-wizard@3"),
            "Selected bundle " + bundle.id,
            s.wizardStrings[1269]
          ],
          fallback_text: s.wizardStrings[1270]
        }, null, 2) + "\n";
      }

  function followGoalJsonText(bundle, overlay) {
        const goal = overlay.follow_goal || s.buildFollowGoalOverlay(bundle, overlay);

        return JSON.stringify(goal, null, 2) + "\n";
      }

  function hierarchicalGoalMemoryJsonText(bundle, overlay) {
        const record = overlay.hierarchical_goal_memory || s.buildHierarchicalGoalMemoryOverlay(bundle, overlay);

        return JSON.stringify(record, null, 2) + "\n";
      }

  function hierarchicalGoalMemoryText(bundle, overlay) {
        const record = overlay.hierarchical_goal_memory || s.buildHierarchicalGoalMemoryOverlay(bundle, overlay);
        let lines = [
          "# Hierarchical Goal Memory",
          "",
          "package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "package_slug: " + s.oneLine(overlay.package_slug, s.packageSlug()),
          "profile: " + s.oneLine(record.profile, "uaix.hierarchical-goal-memory.export.v1"),
          s.wizardStrings[1271],
          "guide: " + s.oneLine(record.guide_url, s.wizardStrings[214]),
          "",
          "Purpose:",
          s.wizardStrings[1272],
          s.wizardStrings[1273],
          s.wizardStrings[1274],
          "",
          "Source files to review:"
        ];

        (record.source_files_to_review || []).forEach(function (path) {
          lines.push("- " + path);
        });

        lines = lines.concat([
          "",
          "Existing packet families to reuse:"
        ]);

        (record.existing_packet_families || []).forEach(function (profile) {
          lines.push("- " + profile);
        });

        lines = lines.concat([
          "",
          "Folded Record fields:"
        ]);

        (record.folded_record_required_fields || []).forEach(function (field) {
          lines.push("- " + field);
        });

        lines = lines.concat([
          "",
          "Review policy:",
          s.oneLine(record.review_policy),
          "",
          "Context Pack target: " + s.oneLine(record.context_pack_target, ".uai/exports/context-pack.json"),
          "Context Pack policy: " + s.oneLine(record.context_pack_policy),
          "Bounded Evidence Retrieval policy: " + s.oneLine(record.bounded_evidence_retrieval_policy),
          "Write-back policy: " + s.oneLine(record.writeback_policy),
          "",
          "Non-claims:"
        ]);

        (record.non_claims || []).forEach(function (claim) {
          lines.push("- " + claim);
        });

        return lines.join("\n") + "\n";
      }

  function followGoalSummaryLines(goal) {
        if (!goal || !goal.enabled) {
          return [];
        }

        const lines = [
          "- Mode: " + s.followGoalModeLabel(goal.mode),
          "- Runtime scope: " + s.titleFromValue(goal.runtime_scope || "thread_only"),
          "- Status: " + s.titleFromValue(goal.status || "active"),
          "- Plan first: " + (goal.plan_first ? "yes" : "no"),
          "- Goal: " + s.oneLine(goal.goal_text, "(missing)")
        ];

        lines.push("- Success criteria:");
        goal.success_criteria.forEach(function (item) {
          lines.push("  - " + item);
        });

        lines.push("- Constraints:");
        goal.constraints.forEach(function (item) {
          lines.push("  - " + item);
        });

        lines.push("- Verification:");
        goal.verification.forEach(function (item) {
          lines.push("  - " + item);
        });

        lines.push("- References:");
        goal.references.forEach(function (item) {
          lines.push("  - " + item.path + " - " + item.reason);
        });

        if (goal.generated_file) {
          lines.push("- Structured export: " + goal.generated_file);
        }

        if (goal.configuration_required_rule) {
          lines.push("- Configuration-specific required file rule: " + goal.configuration_required_rule);
        }

        if (goal.completion_handoff_rule) {
          lines.push("- Completion handoff: " + goal.completion_handoff_rule);
        }

        lines.push("- Boundary: " + goal.support_boundary);
        lines.push("- Writeback: " + goal.writeback_policy);

        return lines;
      }

  function followGoalCodexBlock(goal) {
        if (!goal || !goal.enabled || !goal.codex_goal_command) {
          return "";
        }

        const lines = [
          "OpenAI Codex Goal mode handoff:",
          "",
          "Read first:"
        ];

        goal.references.forEach(function (item) {
          lines.push("- " + item.path + " (" + item.reason + ")");
        });

        lines.push("");

        if (goal.plan_first) {
          lines.push(s.wizardStrings[1275]);
        }

        lines.push(goal.codex_goal_command);
        lines.push("");
        lines.push("Success criteria:");
        goal.success_criteria.forEach(function (item) {
          lines.push("- " + item);
        });
        lines.push("");
        lines.push(s.wizardStrings[1276]);
        lines.push("");
        lines.push(s.wizardStrings[1277]);

        return lines.join("\n");
      }

  function agentUseBlock(kind, bundle, overlay) {
        const label = kind === "claude" ? "Claude" : (kind === "gpt" ? "GPT agent" : "Codex");
        const lines = [
          "Use this UAIX memory package with " + label + ":",
          "",
          "1. Read `.uai/exports/manifest.json`.",
          s.wizardStrings[1278],
          s.wizardStrings[1279],
          s.wizardStrings[1280],
          s.wizardStrings[1281],
          ""
        ];

        lines.push(s.wizardStrings[1282] + s.universalRequiredFilePaths(bundle).map(function (path) {
          return "`" + path + "`";
        }).join(", ") + " before broad execution. " + s.safetyAnchorNoOpRule());
        lines.push("");

        if (overlay.agent_communication && overlay.agent_communication.enabled) {
          lines.push("Multi-agent communication preset: read " + s.agentCommunicationFilePaths().map(function (path) {
            return "`" + path + "`";
          }).join(", ") + s.wizardStrings[1283]);
          lines.push("");
        }

        if (overlay.capability_adaptive && overlay.capability_adaptive.enabled) {
          lines.push("Capability-adaptive preset: read " + s.capabilityAdaptiveFilePaths().map(function (path) {
            return "`" + path + "`";
          }).join(", ") + s.wizardStrings[1284]);
          lines.push("");
        }

        lines.push("First task: " + s.oneLine(overlay.first_task, s.wizardStrings[1285]));

        if (overlay.follow_goal && overlay.follow_goal.enabled) {
          lines.push("");
          lines.push(s.wizardStrings[1286]);

          if ("codex" === kind && overlay.follow_goal.codex_goal_command) {
            lines.push("");
            lines.push(followGoalCodexBlock(overlay.follow_goal));
          }

          if (("gpt" === kind || "codex" === kind) && overlay.follow_goal.responses_prompt_block) {
            lines.push("");
            lines.push("OpenAI structured prompt block:");
            lines.push("");
            lines.push(overlay.follow_goal.responses_prompt_block);
          }
        }

        return lines.join("\n") + "\n";
      }

  function selectedFeatureSummary(bundle, overlay) {
        const profile = overlay.operating_profile || {};
        const standards = overlay.coding_standards_policy || {};
        const multiAgent = overlay.multi_agent_workload || {};
        const lines = [
          "- Package family: " + s.oneLine(overlay.package_family_name || s.packageFamilyName(bundle), "Project / Developer Memory"),
          "- Preset: " + s.oneLine(bundle && bundle.label, "Selected wizard preset"),
          "- Setup mode: " + s.titleFromValue(overlay.setup_mode || "manual"),
          "- Advanced workload: " + (multiAgent.enabled ? s.titleFromValue(multiAgent.workload_class) + " / " + (multiAgent.declared_surfaces || []).join(", ") : s.wizardStrings[1059]),
          "- Target environment: " + s.titleFromValue(overlay.target_environment || "repository"),
          "- Project scope: " + s.titleFromValue(profile.project_scope || "unspecified"),
          "- Memory architecture: " + s.titleFromValue(profile.memory_architecture || "uai-only"),
          "- Agent File Handoff: " + (overlay.agent_file_handoff && overlay.agent_file_handoff.enabled ? "enabled" : "not selected"),
          "- LLM Wiki: " + (overlay.llm_wiki && overlay.llm_wiki.enabled ? "enabled" : "not selected"),
          "- Multi-Agent Communication: " + (overlay.agent_communication && overlay.agent_communication.enabled ? "enabled" : "not selected"),
          "- Capability-Adaptive Web Interaction: " + (overlay.capability_adaptive && overlay.capability_adaptive.enabled ? "enabled" : "not selected"),
          "- Follow Goals compatibility: " + (overlay.follow_goal && overlay.follow_goal.enabled ? s.followGoalModeLabel(overlay.follow_goal.mode) : "not selected"),
          "- Coding standards: " + (standards.required ? s.codingStandardProfileSummary(standards.selected_profiles || []) : s.wizardStrings[1287])
        ];

        return lines;
      }

  function agentPickupText(bundle, overlay) {
        const nextPrompt = nextRecursivePromptObject(bundle, overlay);
        const plan = nextPrompt && nextPrompt.human_visible_plan ? nextPrompt.human_visible_plan : {};
        const generatedPaths = s.generatedFileNames(overlay);
        let lines = [
          "# Agent Pickup",
          "",
          "profile: uaix.agent-pickup.v1",
          s.wizardStrings[1288],
          "package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "package_slug: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          "wizard_version: " + s.oneLine(s.payload.version, "uai-ai-memory-wizard@3"),
          "wizard_update_url: " + s.oneLine(overlay.wizard_update_url, s.setupModeUpdateUrl()),
          "",
          "## Pickup URL",
          "",
          s.agentPickupUrl(),
          "",
          "## Wizard Update URL",
          "",
          s.oneLine(overlay.wizard_update_url, s.setupModeUpdateUrl()),
          "",
          s.wizardStrings[1289],
          "",
          "## Boundary",
          "",
          s.wizardStrings[1290],
          s.wizardStrings[1291],
          s.wizardStrings[1292],
          s.wizardStrings[1293],
          "",
          "## Selected Wizard Options",
          ""
        ];

        lines = lines.concat(selectedFeatureSummary(bundle, overlay));
        lines = lines.concat([
          "",
          "## First Task",
          "",
          s.oneLine(overlay.first_task, s.wizardStrings[1294]),
          "",
          "## Required Read Order",
          ""
        ], s.safetyAnchorReadOrderLines("", bundle), [
          "",
          "## Generated Files",
          ""
        ], generatedPaths.map(function (path) {
          return "- " + path;
        }), [
          "",
          overlay.follow_goal && overlay.follow_goal.enabled ? "## Suggested Next /goal Prompt" : "## Suggested Next Prompt",
          "",
          plan.next_detailed_suggested_prompt || nextPrompt.next_loop.prompt || s.wizardStrings[1295],
          "",
          "## Manifest Overlay JSON",
          "",
          s.wizardStrings[1296]
        ]);

        return lines.join("\n") + "\n";
      }

  function agentIdentityText(bundle, overlay) {
        return [
          "# Agent Identity",
          "",
          "profile: uai.agent.message.v1",
          s.wizardStrings[1297],
          "package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "package_slug: " + s.oneLine(overlay.package_slug, "uaix-memory-package"),
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Canonical Envelope Identity",
          s.wizardStrings[1298],
          "- source.id: agt_[stable-source-id]",
          "- source.label: [human-readable source actor]",
          s.wizardStrings[1299],
          "- source.project: " + s.oneLine(overlay.package_name, "project"),
          s.wizardStrings[1300],
          "- target.id: agt_[stable-target-id]",
          "- target.label: [human-readable target actor]",
          s.wizardStrings[1301],
          s.wizardStrings[1302],
          "",
          "## Reliability Identity",
          s.wizardStrings[1303],
          s.wizardStrings[1304],
          s.wizardStrings[1305],
          "",
          "## Rules",
          s.wizardStrings[1306],
          s.wizardStrings[1307],
          s.wizardStrings[1308],
          s.wizardStrings[1309]
        ].join("\n") + "\n";
      }

  function communicationRulesText(_bundle, _overlay) {
        return [
          "# Communication Rules",
          "",
          s.agentCommunicationDisclaimer(),
          "",
          "## Communication Loop",
          "1. Identify",
          "2. Declare Profile",
          "3. Correlate",
          "4. Set Delivery Policy",
          "5. State Intent",
          "6. Acknowledge",
          "7. Execute Elsewhere",
          "8. Report Evidence",
          "9. Propose Memory Changes",
          "10. Hand Off, Finalize, or Correct",
          "",
          "## Profile Set",
          s.agentCommunicationProfileIds().map(function (profileId) {
            return "- " + profileId;
          }).join("\n"),
          "",
          "## Required Boundaries",
          "- All date/time fields use UTC.",
          s.wizardStrings[1310],
          s.wizardStrings[1311],
          s.wizardStrings[1312],
          s.wizardStrings[1313],
          s.wizardStrings[1314],
          s.wizardStrings[1315],
          "",
          "## Canonical Envelope",
          "- uai_version",
          "- profile",
          "- message_id",
          "- source",
          "- target",
          "- conversation",
          "- delivery",
          "- trust",
          "- body",
          "- provenance",
          "- integrity",
          "- extensions",
          "",
          "## UAIX Does Not Provide",
          "- Automatic sync",
          "- Hosted messaging",
          "- Runtime orchestration",
          "- Official adapters",
          "- Repository write execution",
          "- Certification authority",
          "- Hosted import mechanisms"
        ].join("\n") + "\n";
      }

  function meetingPacketText(bundle, overlay) {
        return [
          "# Meeting Packet",
          "",
          s.wizardStrings[1316],
          "",
          "```json",
          "{",
          "  \"uai_version\": \"1.0\",",
          "  \"profile\": \"uai.agent.message.v1\",",
          s.wizardStrings[1317],
          "  \"source\": {",
          "    \"type\": \"agent\",",
          "    \"id\": \"agt_[stable-source-id]\",",
          "    \"label\": \"[source actor]\",",
          "    \"role\": \"[source role]\",",
          "    \"project\": \"" + s.oneLine(overlay.package_name, "project") + "\"",
          "  },",
          "  \"target\": {",
          "    \"type\": \"agent\",",
          "    \"id\": \"agt_[stable-target-id]\",",
          "    \"label\": \"[target actor]\",",
          "    \"role\": \"[target role]\",",
          "    \"project\": \"[target project]\"",
          "  },",
          "  \"conversation\": {",
          s.wizardStrings[1318],
          "    \"turn_id\": \"turn_001\",",
          "    \"parent_message_id\": \"none\",",
          s.wizardStrings[1319],
          "    \"sequence\": 1",
          "  },",
          "  \"delivery\": {",
          "    \"mode\": \"async\",",
          "    \"priority\": \"interactive\",",
          s.wizardStrings[1320],
          "    \"reply_requested\": true,",
          "    \"ack_required\": true,",
          s.wizardStrings[1321],
          "    \"retry_count\": 0,",
          "    \"sequence\": 1,",
          "    \"lifecycle\": \"transmitted\",",
          "    \"timeout_ms\": 300000,",
          s.wizardStrings[1322],
          s.wizardStrings[1323],
          "  },",
          s.wizardStrings[1324],
          "  \"body\": {",
          "    \"message_type\": \"directive\",",
          s.wizardStrings[1325],
          s.wizardStrings[1326],
          "    \"requires_acknowledgement\": true,",
          "    \"intent_semantics\": \"delegation\",",
          "    \"action_type\": \"read_only\",",
          "    \"execution_constraints\": {",
          "      \"timeout_ms\": 300000,",
          s.wizardStrings[1327],
          s.wizardStrings[1328],
          "    },",
          "    \"support_boundary\": \"" + s.agentCommunicationSupportBoundary() + "\"",
          "  },",
          s.wizardStrings[1329],
          s.wizardStrings[1330],
          "  \"extensions\": []",
          "}",
          "```",
          "",
          "## Handoff Note",
          s.wizardStrings[1331],
          s.wizardStrings[1332]
        ].join("\n") + "\n";
      }

  function relayPacketText(_bundle, _overlay) {
        return [
          "# Relay Packet",
          "",
          "profile: uai.agent.message.v1",
          "handoff_profile: uai.agent.handoff.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Canonical Relay Fields",
          "- source.id and target.id are required.",
          s.wizardStrings[1333],
          s.wizardStrings[1334],
          s.wizardStrings[1335],
          s.wizardStrings[1336],
          s.wizardStrings[1337],
          "",
          "## Relay Checklist",
          "- Confirm source and target identity blocks.",
          s.wizardStrings[1338],
          s.wizardStrings[1339],
          s.wizardStrings[1340],
          s.wizardStrings[1341],
          s.wizardStrings[1342],
          "",
          "## Execution Boundary",
          s.wizardStrings[1343]
        ].join("\n") + "\n";
      }

  function memoryProposalRulesText(_bundle, _overlay) {
        return [
          "# Memory Proposal Rules",
          "",
          "profile: uai.agent.memory-proposal.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Lifecycle",
          s.wizardStrings[1344],
          s.wizardStrings[1345],
          s.wizardStrings[1346],
          s.wizardStrings[1347],
          s.wizardStrings[1348],
          "",
          "## Never Promote",
          "- Temporary endpoint statuses",
          "- Session tokens",
          "- Write tokens",
          "- Beta platform instructions",
          "- Local error traces",
          "- One-time deployment states",
          "- Private keys",
          "- API credentials",
          s.wizardStrings[1349],
          "",
          "## Cold Memory",
          s.wizardStrings[1350]
        ].join("\n") + "\n";
      }

  function finalReportTemplateText(bundle, overlay) {
        return [
          "# Final Report Template",
          "",
          "profile: uai.agent.final-report.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Required Body Fields",
          "- task_id: task_[stable-task-id]",
          s.wizardStrings[1351],
          "- files_changed: []",
          "- new_files: []",
          "- tests_run: []",
          "- skipped_checks: []",
          "- blockers: []",
          "- risks: []",
          "- validation_evidence: []",
          "- memory_updates_proposed: []",
          "- memory_updates_skipped: []",
          "- exact_next_action: [who does what next]",
          "",
          "## Summary",
          "[What changed and why.]",
          "",
          "## Scope",
          s.wizardStrings[1352],
          "",
          "## Files Changed",
          "- [existing file path]",
          "",
          "## New Files",
          "- [new file path]",
          "",
          "## Tests Run",
          "- [command]",
          "",
          "## Skipped Checks",
          "- [check and reason, or none]",
          "",
          "## Validation Evidence",
          s.wizardStrings[1353],
          "",
          "## Memory Updates Proposed",
          s.wizardStrings[1354],
          "",
          "## Memory Updates Intentionally Skipped",
          s.wizardStrings[1355],
          "",
          "## Blockers",
          "- [blocker or none]",
          "",
          "## Risks",
          "- [residual risk or none]",
          "",
          "## Exact Next Action",
          s.oneLine(overlay.next_actor, "[next actor]") + s.wizardStrings[1356]
        ].join("\n") + "\n";
      }

  function capabilityStatementText(_bundle, _overlay) {
        return [
          "# Capability Statement",
          "",
          "profile: uai.capability.statement.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Claimed Profiles",
          s.agentCommunicationProfileIds().map(function (profileId) {
            return "- " + profileId;
          }).join("\n"),
          "",
          "## Required Claim Rule",
          s.wizardStrings[1357],
          "",
          "## Unsupported Capability Response",
          s.wizardStrings[1358]
        ].join("\n") + "\n";
      }

  function idempotencyPolicyText(_bundle, _overlay) {
        return [
          "# Idempotency Policy",
          "",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          s.wizardStrings[1359],
          s.wizardStrings[1360],
          s.wizardStrings[1361],
          s.wizardStrings[1362],
          s.wizardStrings[1363]
        ].join("\n") + "\n";
      }

  function correlationPolicyText(_bundle, _overlay) {
        return [
          "# Correlation Policy",
          "",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          s.wizardStrings[1364],
          s.wizardStrings[1365],
          s.wizardStrings[1366],
          s.wizardStrings[1367]
        ].join("\n") + "\n";
      }

  function handoffPolicyText(_bundle, _overlay) {
        return [
          "# Handoff Policy",
          "",
          "profile: uai.agent.handoff.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          s.wizardStrings[1368],
          s.wizardStrings[1369],
          s.wizardStrings[1370],
          s.wizardStrings[1371]
        ].join("\n") + "\n";
      }

  function blockerPolicyText(_bundle, _overlay) {
        return [
          "# Blocker Policy",
          "",
          "profile: uai.agent.blocker.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          s.wizardStrings[1372],
          s.wizardStrings[1373],
          s.wizardStrings[1374],
          s.wizardStrings[1375]
        ].join("\n") + "\n";
      }

  function conformanceSummaryText(_bundle, _overlay) {
        return [
          "# Conformance Summary",
          "",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Positive Cases",
          s.wizardStrings[1376],
          "",
          "## Negative Cases",
          s.wizardStrings[1377],
          "",
          "## Claim Rule",
          s.wizardStrings[1378]
        ].join("\n") + "\n";
      }

  function capabilityAdaptiveProfileLines(overlay) {
        const capability = overlay.capability_adaptive || {};
        const profiles = Array.isArray(capability.profile_ids) ? capability.profile_ids : s.capabilityAdaptiveProfileIds();

        return profiles.map(function (profileId) {
          return "- " + profileId;
        });
      }

  function uaixCapabilitiesText(bundle, overlay) {
        const capability = overlay.capability_adaptive || {};
        const executability = capability.agent_executability_matrix || s.agentExecutabilityMatrix();

        return JSON.stringify({
          model: "uaix.capability_adaptive.package.v1",
          generated_at: s.wizardNowIso(),
          package_slug: overlay.package_slug,
          package_name: overlay.package_name,
          setup_mode: overlay.setup_mode,
          capability_pack: capability.pack || s.capabilityAdaptivePack(),
          capability_level: capability.level || s.capabilityAdaptiveLevel(),
          support_boundary: s.agentCommunicationSupportBoundary(),
          carcinus_boundary: s.capabilityAdaptiveCarcinusBoundary(),
          localendpoint_boundary: s.capabilityAdaptiveLocalEndPointBoundary(),
          profile_ids: Array.isArray(capability.profile_ids) ? capability.profile_ids : s.capabilityAdaptiveProfileIds(),
          generated_files: s.capabilityAdaptiveFilePaths(),
          agent_executability_matrix: executability,
          route_record_required_fields: Array.isArray(capability.route_record_required_fields) ? capability.route_record_required_fields : executability.route_record_required_fields,
          fallback_policy: capability.fallback_policy || "",
          consent_policy: capability.consent_policy || "",
          evidence_policy: capability.evidence_policy || "",
          validator_rules: Array.isArray(capability.validator_rules) ? capability.validator_rules : [],
          validation_warnings: Array.isArray(capability.validation_warnings) ? capability.validation_warnings : executability.validation_warnings
        }, null, 2) + "\n";
      }

  function uaixDiscoveryText(bundle, overlay) {
        const capability = overlay.capability_adaptive || {};
        const executability = capability.agent_executability_matrix || s.agentExecutabilityMatrix();

        return JSON.stringify({
          model: "uaix.capability_adaptive.discovery.v1",
          package_slug: overlay.package_slug,
          package_name: overlay.package_name,
          public_guide: capability.guide_url || s.wizardStrings[373],
          agent_executability_matrix_url: executability.public_spec || s.wizardStrings[222],
          read_first: [
            ".uai/uaix-capabilities.json",
            ".uai/capability-profile.uai",
            ".uai/agent-executability-matrix.json",
            ".uai/fallback-notes.uai",
            ".uai/trust-evidence-policy.uai",
            ".uai/agent-consent-boundaries.uai",
            ".uai/exports/manifest.json",
            ".uai/exports/llms.uai"
          ],
          profile_ids: Array.isArray(capability.profile_ids) ? capability.profile_ids : s.capabilityAdaptiveProfileIds(),
          agent_executability_matrix: executability,
          route_record_required_fields: Array.isArray(capability.route_record_required_fields) ? capability.route_record_required_fields : executability.route_record_required_fields,
          route_record_template: {
            highest_supported_path: "",
            lowest_safe_fallback: "",
            method: "",
            content_type: "",
            side_effect_status: s.wizardStrings[1379],
            fetch_execution_class: s.wizardStrings[1380],
            required_fields: [],
            result_url_field: "",
            restore_readback_url_field: "",
            write_credential_response_path: "",
            browser_form_equivalent: "",
            get_safety: "safe-read | side-effecting | not-supported",
            post_blocked_fallback: "",
            live_get_blocked_fallback: "",
            mcp_unavailable_fallback: "",
            auth_unavailable_fallback: "",
            tool_unavailable_fallback: "",
            human_review_url: "",
            no_op_behavior: ""
          },
          safe_default_response: s.wizardStrings[1381],
          unsupported_claims: [
            "hosted upload/import validation",
            "hosted messaging",
            "runtime orchestration",
            "automatic repository writes",
            "automatic LLM Wiki sync",
            "official adapters",
            "SDK or CLI",
            "certification or endorsement"
          ],
          validation_warnings: Array.isArray(capability.validation_warnings) ? capability.validation_warnings : executability.validation_warnings,
          support_boundary: s.agentCommunicationSupportBoundary()
        }, null, 2) + "\n";
      }

  function agentExecutabilityMatrixText(bundle, overlay) {
        const capability = overlay.capability_adaptive || {};
        const executability = capability.agent_executability_matrix || s.agentExecutabilityMatrix();

        return JSON.stringify({
          model: "uaix.agent_executability_matrix.package.v1",
          generated_at: s.wizardNowIso(),
          package_slug: overlay.package_slug,
          package_name: overlay.package_name,
          setup_mode: overlay.setup_mode,
          support_boundary: s.agentCommunicationSupportBoundary(),
          route_records_required_for: s.wizardStrings[1382],
          matrix: executability,
          route_record_required_fields: Array.isArray(capability.route_record_required_fields) ? capability.route_record_required_fields : executability.route_record_required_fields,
          validation_warnings: Array.isArray(capability.validation_warnings) ? capability.validation_warnings : executability.validation_warnings,
          route_record_template: {
            route_id: "",
            human_label: "",
            highest_supported_path: "",
            lowest_safe_fallback: "",
            method: "",
            content_type: "",
            side_effect_status: "",
            fetch_execution_class: "",
            required_fields: [],
            result_url_field: "",
            restore_readback_url_field: "",
            write_credential_response_path: "",
            browser_form_equivalent: "",
            get_safety: "",
            post_blocked_fallback: "",
            live_get_blocked_fallback: "",
            mcp_unavailable_fallback: "",
            auth_unavailable_fallback: "",
            tool_unavailable_fallback: "",
            human_review_url: "",
            no_op_behavior: ""
          }
        }, null, 2) + "\n";
      }

  function capabilityProfileText(bundle, overlay) {
        const capability = overlay.capability_adaptive || {};
        const executability = capability.agent_executability_matrix || s.agentExecutabilityMatrix();

        return [
          "# Capability Profile",
          "",
          "profile: uai.capability.profile.v1",
          "package: " + s.oneLine(overlay.package_name, "UAIX Memory Package"),
          "capability_pack: " + s.oneLine(capability.pack, s.capabilityAdaptivePack()),
          "client_level: " + s.oneLine(capability.level, s.capabilityAdaptiveLevel()),
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Claimed Profile IDs",
          capabilityAdaptiveProfileLines(overlay).join("\n"),
          "",
          "## Required Fields",
          "- client_level",
          "- client_name",
          "- can_fetch_static",
          "- can_fetch_json",
          "- can_execute_javascript",
          "- can_use_browser_ui",
          "- can_post_data",
          "- can_authenticate",
          "- can_call_tools",
          "- can_run_long_tasks",
          "- can_store_memory",
          "- can_coordinate_agents",
          "- requires_human_consent_for",
          "- declared_or_required_uaix_profiles",
          "- fallback_behavior",
          "- known_limits",
          "- evidence_requirements",
          "- safe_default_response",
          "",
          "## Agent Executability Matrix",
          "- Public machine record: " + s.oneLine(executability.public_spec, s.wizardStrings[222]),
          s.wizardStrings[1383],
          s.wizardStrings[1384],
          s.wizardStrings[1385],
          s.wizardStrings[1386],
          "",
          "## Default Boundary",
          s.wizardStrings[1387],
          s.wizardStrings[1388],
          s.wizardStrings[1389]
        ].join("\n") + "\n";
      }

  function fallbackNotesText(_bundle, _overlay) {
        const matrix = s.agentExecutabilityMatrix();

        return [
          "# Fallback Notes",
          "",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Capability Ladder",
          s.wizardStrings[1390],
          s.wizardStrings[1391],
          s.wizardStrings[1392],
          s.wizardStrings[1393],
          s.wizardStrings[1394],
          s.wizardStrings[1395],
          s.wizardStrings[1396],
          "",
          "## Agent Executability Matrix",
          s.wizardStrings[1397],
          s.wizardStrings[1398],
          s.wizardStrings[1399],
          s.wizardStrings[1400],
          s.wizardStrings[1401],
          s.wizardStrings[1402],
          s.wizardStrings[1403],
          s.wizardStrings[1404],
          "",
          "## Route Record Required Fields",
          matrix.route_record_required_fields.map(function (field) {
            return "- " + field;
          }).join("\n"),
          "",
          "## Safe Default Response",
          s.wizardStrings[1405]
        ].join("\n") + "\n";
      }

  function trustEvidencePolicyText(_bundle, _overlay) {
        return [
          "# Trust Evidence Policy",
          "",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "carcinus_boundary: " + s.capabilityAdaptiveCarcinusBoundary(),
          "localendpoint_boundary: " + s.capabilityAdaptiveLocalEndPointBoundary(),
          "",
          "## Evidence Rules",
          s.wizardStrings[1406],
          s.wizardStrings[1407],
          s.wizardStrings[1408],
          s.wizardStrings[1409]
        ].join("\n") + "\n";
      }

  function agentConsentBoundariesText(_bundle, _overlay) {
        return [
          "# Agent Consent Boundaries",
          "",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Consent Required For",
          "- Authentication",
          "- Public posting",
          s.wizardStrings[1410],
          "- Tool calls that change external state",
          "- Long-running workflow execution",
          "- Memory writes or promotion",
          "- Multi-agent coordination",
          "- High-assurance audit claims",
          "",
          "## Consent Record",
          s.wizardStrings[1411]
        ].join("\n") + "\n";
      }

  function capabilityHandoffTemplateText(_bundle, _overlay) {
        return [
          "# Capability Handoff Template",
          "",
          "profile: uai.agent.handoff.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Required Fields",
          "- task_id: task_[stable-task-id]",
          "- target_agent_id: agt_[stable-target-id]",
          "- context_summary: [reviewed current context]",
          s.wizardStrings[1412],
          "- exact_next_action: [who does what next]",
          s.wizardStrings[1413],
          s.wizardStrings[1414],
          s.wizardStrings[1415],
          "",
          "## Boundary",
          s.wizardStrings[1416]
        ].join("\n") + "\n";
      }

  function capabilityMemoryProposalTemplateText(_bundle, _overlay) {
        return [
          "# Capability Memory Proposal Template",
          "",
          "profile: uai.agent.memory-proposal.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Required Fields",
          "- proposal_id: mem_[stable-proposal-id]",
          s.wizardStrings[1417],
          "- proposed_status: pending_review",
          s.wizardStrings[1418],
          "- evidence_refs: []",
          "- redaction_required: true | false",
          "- consent_ref: [approval or not applicable]",
          "- capability_profile: [profile ID affected]",
          "",
          "## Rule",
          s.wizardStrings[1419]
        ].join("\n") + "\n";
      }

  function capabilityFinalReportTemplateText(_bundle, _overlay) {
        return [
          "# Capability Final Report Template",
          "",
          "profile: uai.agent.final-report.v1",
          "support_boundary: " + s.agentCommunicationSupportBoundary(),
          "",
          "## Required Sections",
          "- Summary",
          "- Capability level and profile IDs",
          "- Files changed",
          "- New files",
          "- Tests run",
          "- Skipped checks",
          "- Validator evidence",
          "- Fallback evidence",
          "- Consent evidence",
          "- Boundary review",
          "- Blockers",
          "- Risks",
          "- Exact next action",
          "",
          "## High-Assurance Evidence",
          s.wizardStrings[1420]
        ].join("\n") + "\n";
      }

    return Object.freeze({
    collaborationGuidance: collaborationGuidance,
    projectScopeGuidance: projectScopeGuidance,
    testPolicyGuidance: testPolicyGuidance,
    deploymentGuidance: deploymentGuidance,
    reviewGuidance: reviewGuidance,
    memoryUpdateGuidance: memoryUpdateGuidance,
    sourceAuthorityGuidance: sourceAuthorityGuidance,
    conflictGuidance: conflictGuidance,
    riskGuidance: riskGuidance,
    rollbackGuidance: rollbackGuidance,
    projectScopePopulationGuidance: projectScopePopulationGuidance,
    environmentPopulationPolicyText: environmentPopulationPolicyText,
    updatePopulationPolicyText: updatePopulationPolicyText,
    nextPromptPlan: nextPromptPlan,
    operatingProfileText: operatingProfileText,
    agentFileHandoffPlanText: agentFileHandoffPlanText,
    llmWikiPlanText: llmWikiPlanText,
    startupPacketText: startupPacketText,
    receiverBriefText: receiverBriefText,
    intakeOutcomeLedgerText: intakeOutcomeLedgerText,
    intakeOutcomeLedgerPreview: intakeOutcomeLedgerPreview,
    progressText: progressText,
    memoryIndexText: memoryIndexText,
    codingStandardsText: codingStandardsText,
    architectureText: architectureText,
    nextRecursivePromptObject: nextRecursivePromptObject,
    nextRecursivePromptText: nextRecursivePromptText,
    sessionLogText: sessionLogText,
    dtmiPolicyText: dtmiPolicyText,
    jsonLdGraphObject: jsonLdGraphObject,
    jsonLdGraphText: jsonLdGraphText,
    manifestText: manifestText,
    llmsText: llmsText,
    llmsFullText: llmsFullText,
    glyphStructuredOutputText: glyphStructuredOutputText,
    followGoalJsonText: followGoalJsonText,
    hierarchicalGoalMemoryJsonText: hierarchicalGoalMemoryJsonText,
    hierarchicalGoalMemoryText: hierarchicalGoalMemoryText,
    followGoalSummaryLines: followGoalSummaryLines,
    followGoalCodexBlock: followGoalCodexBlock,
    agentUseBlock: agentUseBlock,
    selectedFeatureSummary: selectedFeatureSummary,
    agentPickupText: agentPickupText,
    agentIdentityText: agentIdentityText,
    communicationRulesText: communicationRulesText,
    meetingPacketText: meetingPacketText,
    relayPacketText: relayPacketText,
    memoryProposalRulesText: memoryProposalRulesText,
    finalReportTemplateText: finalReportTemplateText,
    capabilityStatementText: capabilityStatementText,
    idempotencyPolicyText: idempotencyPolicyText,
    correlationPolicyText: correlationPolicyText,
    handoffPolicyText: handoffPolicyText,
    blockerPolicyText: blockerPolicyText,
    conformanceSummaryText: conformanceSummaryText,
    capabilityAdaptiveProfileLines: capabilityAdaptiveProfileLines,
    uaixCapabilitiesText: uaixCapabilitiesText,
    uaixDiscoveryText: uaixDiscoveryText,
    agentExecutabilityMatrixText: agentExecutabilityMatrixText,
    capabilityProfileText: capabilityProfileText,
    fallbackNotesText: fallbackNotesText,
    trustEvidencePolicyText: trustEvidencePolicyText,
    agentConsentBoundariesText: agentConsentBoundariesText,
    capabilityHandoffTemplateText: capabilityHandoffTemplateText,
    capabilityMemoryProposalTemplateText: capabilityMemoryProposalTemplateText,
    capabilityFinalReportTemplateText: capabilityFinalReportTemplateText
    });
  }

  registry.register("export-documents", createExportDocumentsModule);
})();
