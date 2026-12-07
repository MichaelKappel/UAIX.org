/**
 * Generated UAIX AI Memory Wizard url-serialization module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createUrlSerializationModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function base64UrlEncode(text) {
      return window.btoa(unescape(encodeURIComponent(String(text || ""))))
        .replace(/\+/g, "-")
        .replace(/\//g, "_")
        .replace(/=+$/g, "");
    }

  function base64UrlDecode(text) {
      let value = String(text || "").replace(/-/g, "+").replace(/_/g, "/");

      while (value.length % 4) {
        value += "=";
      }

      return decodeURIComponent(escape(window.atob(value)));
    }

  function stepFromValue(value) {
        let step = parseInt(value, 10);

        if (isNaN(step)) {
          step = 1;
        }

        return Math.max(1, Math.min(s.totalSteps, step));
      }

  function stepSlug(step) {
        return [
          "preset",
          "basics",
          "collaboration-architecture",
          "deployment-operations",
          "credential-inventory",
          "protocols-governance",
          "memory-llm-wiki",
          "receiver-handoff",
          "review-export"
        ][step - 1] || "preset";
      }

  function stepTitle(step) {
        return [
          s.uiText("Preset"),
          s.uiText("Basics"),
          s.uiText("Collaboration & Architecture"),
          s.uiText("Deployment & Operations"),
          s.uiText("Credential Inventory"),
          s.uiText("Protocols & Governance"),
          s.uiText("Active Memory"),
          s.uiText("Receiver / Handoff"),
          s.uiText("Review & Export")
        ][step - 1] || "Preset";
      }

  function stepFromHash() {
        const hash = String(window.location.hash || "").replace(/^#/, "");
        const match = hash.match(/^wizard-(.+)$/);
        const slug = match ? match[1] : "";
        const slugs = [
          "preset",
          "basics",
          "collaboration-architecture",
          "deployment-operations",
          "credential-inventory",
          "protocols-governance",
          "memory-llm-wiki",
          "receiver-handoff",
          "review-export"
        ];
        const index = slugs.indexOf(slug);

        return index === -1 ? 1 : index + 1;
      }

  function setupModeFromHash() {
        const hash = String(window.location.hash || "").replace(/^#/, "");
        const setupModes = Array.isArray(s.payload.setup_modes) ? s.payload.setup_modes : [];
        const match = hash.match(/^setup-(.+)$/);
        const id = match ? match[1] : "";

        if (!id) {
          return null;
        }

        return setupModes.filter(function (mode) {
          return mode && (mode.id === id || mode.url_fragment === hash);
        })[0] || null;
      }

  function defaultSetupMode() {
        const setupModes = Array.isArray(s.payload.setup_modes) ? s.payload.setup_modes : [];

        return setupModes.filter(function (mode) {
          return mode && "base" === mode.id;
        })[0] || setupModes[0] || null;
      }

  function setupModeById(id) {
        const setupModes = Array.isArray(s.payload.setup_modes) ? s.payload.setup_modes : [];

        return setupModes.filter(function (mode) {
          return mode && mode.id === id;
        })[0] || null;
      }

  function setupUrlOptionContract() {
        return s.payload.setup_url_options && "object" === typeof s.payload.setup_url_options ? s.payload.setup_url_options : {};
      }

  function setupUrlMemoryOptions() {
        const options = setupUrlOptionContract().long_term_memory_options;

        return Array.isArray(options) ? options.filter(function (option) {
          return option && option.id;
        }) : [];
      }

  function setupUrlFeatureOptions() {
        const options = setupUrlOptionContract().feature_options;

        return Array.isArray(options) ? options.filter(function (option) {
          return option && option.id && option.query_parameter;
        }) : [];
      }

  function setupUrlFeatureOptionById(id) {
        return setupUrlFeatureOptions().filter(function (option) {
          return option.id === id;
        })[0] || null;
      }

  function setupUrlFeatureDefaultSelected(id) {
        const option = setupUrlFeatureOptionById(id);

        return !!(option && option.default_selected);
      }

  function setupUrlMemoryOptionByQueryValue(value) {
        const normalized = String(value || "").toLowerCase();

        return setupUrlMemoryOptions().filter(function (option) {
          return String(option.query_value || "").toLowerCase() === normalized;
        })[0] || setupUrlMemoryOptions().filter(function (option) {
          return "none" === option.id;
        })[0] || null;
      }

  function setupUrlMemoryOptionForMode(mode) {
        if (!mode || !mode.id) {
          return null;
        }

        return setupUrlMemoryOptions().filter(function (option) {
          const legacyIds = Array.isArray(option.legacy_setup_mode_ids) ? option.legacy_setup_mode_ids : [];

          return option.setup_mode_id === mode.id || legacyIds.indexOf(mode.id) !== -1;
        })[0] || null;
      }

  function isComposableSetupMode(mode) {
        return !!setupUrlMemoryOptionForMode(mode);
      }

  function setupUrlMemoryInput(value) {
        const normalized = String(value || "");

        return Array.prototype.slice.call(s.root.querySelectorAll("[data-wizard-url-memory]")).filter(function (node) {
          return String(node.value || "") === normalized;
        })[0] || null;
      }

  function selectedSetupUrlMemoryValue() {
        const selected = s.root.querySelector("[data-wizard-url-memory]:checked");

        return selected ? String(selected.value || "") : inferredSetupUrlMemoryValue();
      }

  function setSetupUrlMemoryValue(value) {
        const selected = setupUrlMemoryInput(value) || setupUrlMemoryInput("");

        s.root.querySelectorAll("[data-wizard-url-memory]").forEach(function (node) {
          node.checked = node === selected;
        });
      }

  function setupUrlFeatureInput(id) {
        return s.root.querySelector('[data-wizard-url-feature="' + id + '"]');
      }

  function setupUrlFeatureSelected(id) {
        const node = setupUrlFeatureInput(id);
        const option = setupUrlFeatureOptionById(id);

        if (node) {
          return !!node.checked;
        }

        return !!(option && option.check_name && s.checkValue(option.check_name));
      }

  function setSetupUrlFeatureSelected(id, enabled) {
        const node = setupUrlFeatureInput(id);

        if (node) {
          node.checked = !!enabled;
        }
      }

  function trueQueryValue(value) {
        return ["1", "true", "yes", "on"].indexOf(String(value || "").toLowerCase()) !== -1;
      }

  function setupUrlSelectionFromLocation() {
        const parameters = new URLSearchParams(String(window.location.search || ""));
        const contract = setupUrlOptionContract();
        const memoryParameter = contract.memory_parameter || "memory";
        const requestedMemory = parameters.get(memoryParameter) || "";
        const memoryOption = setupUrlMemoryOptionByQueryValue(requestedMemory);
        const features = {};
        let explicit = parameters.has(memoryParameter);

        setupUrlFeatureOptions().forEach(function (option) {
          features[option.id] = parameters.has(option.query_parameter) ?
            trueQueryValue(parameters.get(option.query_parameter)) :
            !!option.default_selected;
          explicit = explicit || parameters.has(option.query_parameter);
        });

        return {
          explicit: explicit,
          memory_query_value: memoryOption ? String(memoryOption.query_value || "") : "",
          features: features
        };
      }

  function setupUrlSelectionFromControls() {
        const features = {};

        setupUrlFeatureOptions().forEach(function (option) {
          features[option.id] = setupUrlFeatureSelected(option.id);
        });

        return {
          explicit: !!(selectedSetupUrlMemoryValue() || Object.keys(features).some(function (id) { return features[id]; })),
          memory_query_value: selectedSetupUrlMemoryValue(),
          features: features
        };
      }

  function compactPickupState() {
        const draft = s.collectDraft();

        return {
          profile: "uaix.wizard.agent-pickup-state.v1",
          wizard_version: s.payload.version || "uai-ai-memory-wizard@3",
          draft_schema_version: s.payload.draft_schema_version || "uaix.memory-package-wizard.draft.v3",
          preset: draft.preset,
          fields: draft.fields,
          checks: draft.checks,
          output_mode: draft.output_mode,
          active_setup_mode_id: draft.active_setup_mode_id,
          active_setup_mode_chosen: draft.active_setup_mode_chosen,
          active_goal_id: draft.active_goal_id,
          live_preview_id: draft.live_preview_id
        };
      }

  function draftFromPickupState(state) {
        if (!state || "object" !== typeof state) {
          return null;
        }

        return {
          version: state.wizard_version || s.payload.version || "uai-ai-memory-wizard@3",
          draft_schema_version: state.draft_schema_version || "",
          saved_at: state.generated_at_utc || s.wizardNowIso(),
          preset: state.preset || "",
          fields: state.fields || {},
          checks: state.checks || {},
          output_mode: state.output_mode || "copy",
          active_setup_mode_id: state.active_setup_mode_id || "",
          active_setup_mode_chosen: !!state.active_setup_mode_chosen,
          active_goal_id: state.active_goal_id || "",
          live_preview_id: state.live_preview_id || "startup-packet",
          nudge_log: []
        };
      }

  function pickupStateFromHash() {
        const hash = String(window.location.hash || "").replace(/^#/, "");
        const match = hash.match(/^agent-pickup=(.+)$/);

        if (!match) {
          return null;
        }

        if (match[1].length > 65536) {
          return null;
        }

        try {
          const state = JSON.parse(base64UrlDecode(match[1]));
          if (
            !state ||
            "object" !== typeof state ||
            Array.isArray(state) ||
            "uaix.wizard.agent-pickup-state.v1" !== state.profile ||
            !state.fields ||
            "object" !== typeof state.fields ||
            Array.isArray(state.fields) ||
            !state.checks ||
            "object" !== typeof state.checks ||
            Array.isArray(state.checks)
          ) {
            return null;
          }
          return state;
        } catch (error) {
          return null;
        }
      }

  function currentPageUrlWithoutHash() {
        let url;

        try {
          url = new URL(String(window.location.href || ""));
          url.search = "";
          if (window.UAIXNativeProject) window.UAIXNativeProject.writeUrl(url, s.root);
          url.hash = "";
          return url.toString();
        } catch (error) {
          return String(window.location.href || "").replace(/[?#].*$/, "");
        }
      }

  function inferredSetupUrlMemoryValue() {
        const mode = setupModeById(s.activeSetupModeId);
        const option = setupUrlMemoryOptionForMode(mode);
        let matmBase;
        let wikiSystem;
        let wikiRoot;

        if (option) {
          return String(option.query_value || "");
        }

        const storageMode = s.normalizeLongTermStorageMode(s.fieldValue("long_term_memory_storage_mode"));
        if ("local_docs" === storageMode) {
          return "docs-folder";
        }
        if ("matm" === storageMode) {
          matmBase = String(s.fieldValue("matm_endpoint_base_url") || "").toLowerCase();
          return matmBase.indexOf("memoryendpoints.com") !== -1 ? "matm-memoryendpoints" : "matm";
        }
        if (["llm_wiki", "aiwikis", "hybrid"].indexOf(storageMode) !== -1 || s.llmWikiEnabled()) {
          wikiSystem = String(s.fieldValue("llm_wiki_system") || "").toLowerCase();
          wikiRoot = String(s.fieldValue("llm_wiki_root_path") || "").toLowerCase();
          return wikiSystem.indexOf("llmwikis.org") !== -1 || wikiRoot.indexOf("llmwikis.org") !== -1 ? "llmwiki-llmwikis" : "project-wiki";
        }

        return "";
      }

  function syncSetupUrlControlsFromWizard() {
        setSetupUrlMemoryValue(inferredSetupUrlMemoryValue());
        setSetupUrlFeatureSelected("file-handoff", s.agentFileHandoffEnabled());
        setSetupUrlFeatureSelected("multi-agent", s.checkValue("include_agent_communication") || s.agentCommunicationEnabled());
        setSetupUrlFeatureSelected("advanced-persona", s.personaProfileRequiredForBundle(s.currentBundle()));
        setSetupUrlFeatureSelected("persona-safety-overlay", s.personaSafetyOverlaySelected());
        setSetupUrlFeatureSelected("loops", s.checkValue("include_working_loop"));
      }

  function setupUrlFromControls() {
        let url;
        const contract = setupUrlOptionContract();
        const memoryParameter = contract.memory_parameter || "memory";
        const memoryValue = selectedSetupUrlMemoryValue();

        try {
          url = new URL(currentPageUrlWithoutHash());
        } catch (error) {
          return currentPageUrlWithoutHash();
        }

        if (memoryValue) {
          url.searchParams.set(memoryParameter, memoryValue);
        }

        setupUrlFeatureOptions().forEach(function (option) {
          if (setupUrlFeatureSelected(option.id)) {
            url.searchParams.set(option.query_parameter, contract.boolean_true_value || "1");
          } else if (option.default_selected) {
            url.searchParams.set(option.query_parameter, contract.boolean_false_value || "0");
          }
        });

        return url.toString();
      }

  function advancedPersonaUpdateUrl() {
        let url;
        const route = setupUrlFromControls();
        const routeContract = s.advancedPersonaContract().updateRoute || {};
        const requiredQuery = routeContract.requiredQuery || {
          "advanced-persona": "1"
        };

        try {
          url = new URL(route);
        } catch (error) {
          return route;
        }

        Object.keys(requiredQuery).forEach(function (key) {
          url.searchParams.set(key, String(requiredQuery[key]));
        });

        return url.toString();
      }

  function advancedPersonaCanonicalUpdateUrl() {
        const route = advancedPersonaUpdateUrl();
        const routeContract = s.advancedPersonaContract().updateRoute || {};
        const excluded = Array.isArray(routeContract.receiverExportQueryParametersExcluded) ? routeContract.receiverExportQueryParametersExcluded : ["persona-safety-overlay"];
        let url;

        try {
          url = new URL(route);
        } catch (error) {
          return route;
        }

        excluded.forEach(function (parameter) {
          url.searchParams.delete(String(parameter));
        });

        return url.toString();
      }

  function setupModeForUrlSelection(memoryOption, features) {
        const legacyIds = memoryOption && Array.isArray(memoryOption.legacy_setup_mode_ids) ? memoryOption.legacy_setup_mode_ids : [];
        let fileMode;

        if (features["file-handoff"]) {
          fileMode = legacyIds.filter(function (id) {
            return String(id).indexOf("file-handoff") === 0;
          }).map(setupModeById).filter(Boolean)[0];
          if (fileMode) {
            return fileMode;
          }
        }

        if (features["multi-agent"] && memoryOption && "none" === memoryOption.id && !features["file-handoff"]) {
          return setupModeById("multi-agent-communication") || setupModeById(memoryOption.setup_mode_id);
        }

        return setupModeById(memoryOption && memoryOption.setup_mode_id) || defaultSetupMode();
      }

  function applySetupUrlSelection(selection, updateLocation, saveDraft) {
        const memoryOption = setupUrlMemoryOptionByQueryValue(selection && selection.memory_query_value);
        const features = selection && selection.features ? selection.features : {};
        const mode = setupModeForUrlSelection(memoryOption, features);
        const fieldOverrides = memoryOption && memoryOption.field_overrides && "object" === typeof memoryOption.field_overrides ? memoryOption.field_overrides : {};
        const browserHash = /^#wizard-/.test(String(window.location.hash || "")) ? String(window.location.hash) : "";

        s.applySetupMode(mode, false, false);
        Object.keys(fieldOverrides).forEach(function (name) {
          s.setFieldValue(name, fieldOverrides[name]);
        });
        setupUrlFeatureOptions().forEach(function (option) {
          if (option.check_name) {
            s.setCheckValue(option.check_name, !!features[option.id]);
          }
        });
        if (features["persona-safety-overlay"]) {
          s.setCheckValue("include_advanced_persona_profile", true);
          s.setFieldValue("target_environment", "external-package");
          s.setFieldValue("package_target", "chatbot-personality-pack");
        }
        setSetupUrlMemoryValue(memoryOption ? memoryOption.query_value : "");
        setupUrlFeatureOptions().forEach(function (option) {
          setSetupUrlFeatureSelected(option.id, !!features[option.id]);
        });
        s.activeSetupModeId = mode && mode.id ? mode.id : "";
        s.setupModeWasChosen = !!(selectedSetupUrlMemoryValue() || Object.keys(features).some(function (id) { return features[id]; }));
        s.render();

        if (updateLocation && window.history && window.history.replaceState) {
          window.history.replaceState(null, "", setupUrlFromControls() + browserHash);
        }
        if (saveDraft) {
          s.scheduleDraftSave();
        }
      }

  function agentPickupPath() {
        return ".uai/agent-pickup.uai";
      }

  function setupModeUpdateUrl() {
        const mode = setupModeById(s.activeSetupModeId) || defaultSetupMode();
        const fragment = mode && mode.url_fragment ? String(mode.url_fragment) : "";

        if (s.personaProfileRequiredForBundle(s.currentBundle())) {
          return advancedPersonaUpdateUrl();
        }

        if (mode && s.activeSetupModeId && !isComposableSetupMode(mode)) {
          return currentPageUrlWithoutHash() + (fragment ? "#" + fragment : "");
        }

        return setupUrlFromControls();
      }

  function wizardStepUrl(step) {
        const mode = setupModeById(s.activeSetupModeId);
        const base = !mode || isComposableSetupMode(mode) ? setupUrlFromControls() : currentPageUrlWithoutHash();

        return base + "#wizard-" + stepSlug(step);
      }

  function agentPickupUrl() {
        return currentPageUrlWithoutHash() + "#agent-pickup=" + base64UrlEncode(JSON.stringify(compactPickupState()));
      }

    return Object.freeze({
    base64UrlEncode: base64UrlEncode,
    base64UrlDecode: base64UrlDecode,
    stepFromValue: stepFromValue,
    stepSlug: stepSlug,
    stepTitle: stepTitle,
    stepFromHash: stepFromHash,
    setupModeFromHash: setupModeFromHash,
    defaultSetupMode: defaultSetupMode,
    setupModeById: setupModeById,
    setupUrlOptionContract: setupUrlOptionContract,
    setupUrlMemoryOptions: setupUrlMemoryOptions,
    setupUrlFeatureOptions: setupUrlFeatureOptions,
    setupUrlFeatureOptionById: setupUrlFeatureOptionById,
    setupUrlFeatureDefaultSelected: setupUrlFeatureDefaultSelected,
    setupUrlMemoryOptionByQueryValue: setupUrlMemoryOptionByQueryValue,
    setupUrlMemoryOptionForMode: setupUrlMemoryOptionForMode,
    isComposableSetupMode: isComposableSetupMode,
    setupUrlMemoryInput: setupUrlMemoryInput,
    selectedSetupUrlMemoryValue: selectedSetupUrlMemoryValue,
    setSetupUrlMemoryValue: setSetupUrlMemoryValue,
    setupUrlFeatureInput: setupUrlFeatureInput,
    setupUrlFeatureSelected: setupUrlFeatureSelected,
    setSetupUrlFeatureSelected: setSetupUrlFeatureSelected,
    trueQueryValue: trueQueryValue,
    setupUrlSelectionFromLocation: setupUrlSelectionFromLocation,
    setupUrlSelectionFromControls: setupUrlSelectionFromControls,
    compactPickupState: compactPickupState,
    draftFromPickupState: draftFromPickupState,
    pickupStateFromHash: pickupStateFromHash,
    currentPageUrlWithoutHash: currentPageUrlWithoutHash,
    inferredSetupUrlMemoryValue: inferredSetupUrlMemoryValue,
    syncSetupUrlControlsFromWizard: syncSetupUrlControlsFromWizard,
    setupUrlFromControls: setupUrlFromControls,
    advancedPersonaUpdateUrl: advancedPersonaUpdateUrl,
    advancedPersonaCanonicalUpdateUrl: advancedPersonaCanonicalUpdateUrl,
    setupModeForUrlSelection: setupModeForUrlSelection,
    applySetupUrlSelection: applySetupUrlSelection,
    agentPickupPath: agentPickupPath,
    setupModeUpdateUrl: setupModeUpdateUrl,
    wizardStepUrl: wizardStepUrl,
    agentPickupUrl: agentPickupUrl
    });
  }

  registry.register("url-serialization", createUrlSerializationModule);
})();
