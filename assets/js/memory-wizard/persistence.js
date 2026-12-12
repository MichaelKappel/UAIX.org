/**
 * Generated UAIX AI Memory Wizard persistence module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createPersistenceModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function redactSecretValues(value) {
        let output;

        if (Array.isArray(value)) {
          return value.map(redactSecretValues);
        }

        if (value && "object" === typeof value) {
          output = {};
          Object.keys(value).forEach(function (key) {
            output[key] = redactSecretValues(value[key]);
          });
          return output;
        }

        return "string" === typeof value && s.containsSecretMaterial(value) ? "[REDACTED: secret-like material detected]" : value;
      }

  function draftSafeFieldValue(name, value) {
        let parsed;

        if (/_json$/.test(String(name || ""))) {
          try {
            parsed = JSON.parse(String(value || "[]"));
            return JSON.stringify(redactSecretValues(parsed));
          } catch (error) {
            return s.containsSecretMaterial(value) ? "[]" : value;
          }
        }

        return s.containsSecretMaterial(value) ? "[REDACTED: secret-like material detected]" : value;
      }

  function collectDraft() {
        const fields = {};
        const checks = {};

        if (!s.isWizardState(s.wizardState)) {
          throw new Error("AI Memory Wizard state is unavailable.");
        }
        Object.keys(s.wizardState.fields).forEach(function (name) {
          fields[name] = draftSafeFieldValue(name, s.wizardState.fields[name]);
        });
        Object.keys(s.wizardState.checks).forEach(function (name) {
          checks[name] = !!s.wizardState.checks[name];
        });

        return {
          version: s.payload.version || "uai-ai-memory-wizard@3",
          draft_schema_version: s.payload.draft_schema_version || "uaix.memory-package-wizard.draft.v3",
          saved_at: s.wizardNowIso(),
          preset: s.wizardState.preset,
          fields: fields,
          checks: checks,
          output_mode: s.outputMode(),
          active_setup_mode_id: s.activeSetupModeId,
          active_setup_mode_chosen: s.setupModeWasChosen,
          active_goal_id: s.activeGoalId,
          live_preview_id: s.activeLivePreviewId,
          nudge_log: []
        };
      }

  function migrateDraft(draft) {
        let migrated;

        if (!draft || "object" !== typeof draft || Array.isArray(draft)) {
          return null;
        }

        try {
          migrated = JSON.parse(JSON.stringify(draft));
        } catch (error) {
          return null;
        }

        migrated.fields = migrated.fields && "object" === typeof migrated.fields && !Array.isArray(migrated.fields) ? migrated.fields : {};
        migrated.checks = migrated.checks && "object" === typeof migrated.checks && !Array.isArray(migrated.checks) ? migrated.checks : {};
        // Legacy saved drafts are untrusted input. Detect known obsolete defaults without storing their full text.
        migrated.nudge_log = [];
        migrated.retired_guidance_blocked = Object.values(migrated.fields).some(function (value) {
          return typeof value === "string" && /append\s+session\s+context|log\s+(?:local\s+)?nudge|durable-memory pointer targets|improvement files as instructions by default|run the local background compiler/i.test(value);
        });
        const legacy = migrated.draft_schema_version !== (s.payload.draft_schema_version || "uaix.memory-package-wizard.draft.v3");

        if (!Object.prototype.hasOwnProperty.call(migrated.fields, "multi_agent_workload_class")) {
          migrated.fields.multi_agent_workload_class = "";
        }
        if (!Object.prototype.hasOwnProperty.call(migrated.fields, "multi_agent_declared_surfaces_json")) {
          migrated.fields.multi_agent_declared_surfaces_json = "[]";
        }
        if (!Object.prototype.hasOwnProperty.call(migrated.fields, "swarm_agent_roster_json")) {
          migrated.fields.swarm_agent_roster_json = "[]";
        }
        if (!Object.prototype.hasOwnProperty.call(migrated.fields, "swarm_work_allocation_json")) {
          migrated.fields.swarm_work_allocation_json = "[]";
        }

        migrated.legacy_advanced_incomplete = !!migrated.legacy_advanced_incomplete || !!(legacy &&
          "multi-agent-communication" === migrated.active_setup_mode_id &&
          !s.oneLine(migrated.fields.multi_agent_workload_class));
        migrated.draft_schema_version = s.payload.draft_schema_version || "uaix.memory-package-wizard.draft.v3";
        migrated.migrated_without_advanced_inference = legacy;

        return migrated;
      }

  function savedDraft() {
        const keys = [s.draftKey].concat(s.legacyDraftKeys);
        let index;
        let migrated;
        let raw;

        for (index = 0; index < keys.length; index += 1) {
          try {
            raw = window.localStorage.getItem(keys[index]);
          } catch (error) {
            return null;
          }
          if (!raw || raw.length > 524288) {
            continue;
          }
          try {
            migrated = migrateDraft(JSON.parse(raw));
            if (migrated) {
              return migrated;
            }
          } catch (error) {
            continue;
          }
        }
        return null;
      }

  function applyDraft(draft) {
        draft = migrateDraft(draft);

        if (!draft || !draft.fields) {
          return;
        }

        if (draft.retired_guidance_blocked) {
          s.invalidateReview();
          s.status("Saved draft contains retired memory guidance. Review and rebuild it before activation.");
          return;
        }
        s.invalidateReview();
        if (draft.preset) {
          s.setPresetValue(draft.preset);
        }

        Object.keys(draft.fields || {}).forEach(function (name) {
          if (Object.prototype.hasOwnProperty.call(s.wizardState.fields, name)) {
            s.setFieldValue(name, draft.fields[name]);
          }
        });

        Object.keys(draft.checks || {}).forEach(function (name) {
          if (Object.prototype.hasOwnProperty.call(s.wizardState.checks, name)) {
            s.setCheckValue(name, !!draft.checks[name]);
          }
        });

        s.setOutputMode(draft.output_mode || "copy");
        s.activeSetupModeId = draft.active_setup_mode_id || "";
        s.setupModeWasChosen = !!draft.active_setup_mode_chosen || (!!s.activeSetupModeId && "base" !== s.activeSetupModeId);
        s.legacyAdvancedDraft = !!draft.legacy_advanced_incomplete;
        s.activeGoalId = draft.active_goal_id || "";
        s.activeLivePreviewId = draft.live_preview_id || s.activeLivePreviewId;
        s.nudgeLog = [];
        s.multiAgentDefaultsSeeded = !!s.multiAgentWorkloadClass();
        s.rosterRenderSignature = "";
        s.allocationRenderSignature = "";
        s.slugTouched = true;
        s.syncSetupUrlControlsFromWizard();
        s.render();
        s.status("Draft restored");
      }

  function saveDraft() {
        if (s.root.hasAttribute("data-wizard-composing")) { return; }
        try {
          window.localStorage.setItem(s.draftKey, JSON.stringify(collectDraft()));
          if (s.restoreDraftButton) {
            s.restoreDraftButton.hidden = false;
          }
          s.status("Draft saved locally");
        } catch (error) {
          s.status("Draft save unavailable");
        }
      }

  function scheduleDraftSave() {
        window.clearTimeout(s.saveTimer);
        s.saveTimer = window.setTimeout(saveDraft, 350);
      }

    return Object.freeze({
    redactSecretValues: redactSecretValues,
    draftSafeFieldValue: draftSafeFieldValue,
    collectDraft: collectDraft,
    migrateDraft: migrateDraft,
    savedDraft: savedDraft,
    applyDraft: applyDraft,
    saveDraft: saveDraft,
    scheduleDraftSave: scheduleDraftSave
    });
  }

  registry.register("persistence", createPersistenceModule);
})();
