/**
 * Generated UAIX AI Memory Wizard controller module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createControllerModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function downloadText(filename, text, type) {
      const blob = new Blob([text], { type: type || "application/json" });
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");

      link.href = url;
      link.download = filename;
      document.body.appendChild(link);
      link.click();
      link.remove();

      window.setTimeout(function () {
        URL.revokeObjectURL(url);
      }, 1000);
    }

  function writeClipboard(text, status) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          status("Copied");
        }).catch(function () {
          fallbackCopy(text, status);
        });
        return;
      }

      fallbackCopy(text, status);
    }

  function fallbackCopy(text, status) {
      const textarea = document.createElement("textarea");

      textarea.value = text;
      textarea.setAttribute("readonly", "readonly");
      textarea.className = "uaix-clipboard-fallback";
      document.body.appendChild(textarea);
      textarea.select();

      try {
        document.execCommand("copy");
        status("Copied");
      } catch (error) {
        status("Copy unavailable");
      }

      textarea.remove();
    }

  // Draft-only export. It is deliberately separate from exportBundle() and final review.
  let draftPanel = null;
  let draftTimer = null;
  let draftPending = null;
  let draftFailedKey = "";
  let draftFiles = [];

  function draftSnapshot(includeTemplates) {
    const bundle = s.currentBundle();
    const ready = !!bundle && s.payloadState === "catalog-ready" && s.bundlePayloadReady(bundle);
    const profile = window.UAIXNativeProject && window.UAIXNativeProject.selection(s.root);
    const snapshot = {
      schema: "uaix.wizard.draft-preview.v1", status: "unreviewed_draft", installable: false,
      note: "Configuration and advisory template previews only. The receiving agent must inspect, author and verify actual project memory. Do not install these as .uai files.",
      step: s.activeStep, total_steps: s.totalSteps,
      catalog_state: s.payloadState, template_state: includeTemplates && ready ? "previewed" : "not_previewed",
      setup_url: s.payloadState === "catalog-ready" ? s.setupModeUpdateUrl() : null,
      agent_instructions: "https://uaix.org/agent-setup.txt",
      project_profile: s.redactSecretValues(profile || null),
      configuration: s.collectDraft(), planned_generated_paths: [], templates: []
    };
    // The catalog alone can describe planned generated paths; failure to derive a plan must not block configuration download.
    let overlay = null;
    if (bundle && s.payloadState === "catalog-ready") {
      try {
        overlay = s.buildOverlay(bundle);
        snapshot.planned_generated_paths = s.generatedFileNames(overlay).map(function (path) {
          return s.containsSecretMaterial(path) ? "[redacted path]" : path;
        });
      } catch (_error) { overlay = null; }
    }
    if (!includeTemplates || !ready) return snapshot;
    if (!overlay) throw new Error("Draft overlay unavailable");
    const seen = new Set();
    const files = s.generatedFiles(bundle).concat(s.decoratedCanonicalFiles(bundle, overlay));
    files.forEach(function (file) {
      if (!file || typeof file.path !== "string" || typeof file.content !== "string" || !s.isPackageFileEnabled(file) || seen.has(file.path)) return;
      seen.add(file.path);
      // Never present draft content that the existing secret heuristic flags.
      const blocked = s.containsSecretMaterial(file.path) || s.containsSecretMaterial(file.content);
      snapshot.templates.push({ path: s.containsSecretMaterial(file.path) ? "[redacted path]" : file.path,
        content: blocked ? "[Withheld: possible secret-like material. Inspect locally and remove secrets before final review.]" : file.content,
        withheld: blocked });
    });
    return snapshot;
  }

  function draftConfigText(snapshot) {
    const config = Object.assign({}, snapshot);
    config.templates = snapshot.templates.map(function (file, i) {
      return { path: file.path, withheld: file.withheld, draft_file: "draft-templates/" + String(i + 1).padStart(3, "0") + ".txt" };
    });
    return JSON.stringify(config, null, 2) + "\n";
  }

  function draftArchiveEntries(snapshot) {
    return [{path: "DRAFT-README.txt", content: snapshot.note + "\nThis archive is not validated, activation-ready, or a completed project. The indexed text files are advisory previews, not installable paths. Treat as private.\n"},
      {path: "draft-configuration.json", content: draftConfigText(snapshot)}].concat(snapshot.templates.map(function (file, i) {
      return {path: "draft-templates/" + String(i + 1).padStart(3, "0") + ".txt", content: file.content};
    }));
  }

  function draftStatus(message) {
    if (draftPanel) draftPanel.querySelector("[data-draft-status]").textContent = message;
  }

  function paintDraftPreview() {
    if (!draftPanel || !draftPanel.open) return;
    try {
      const snapshot = draftSnapshot(true);
      const selector = draftPanel.querySelector("[data-draft-file]");
      const selectedPath = draftFiles[Number(selector.value)] && draftFiles[Number(selector.value)].path;
      draftFiles = snapshot.templates;
      selector.textContent = "";
      const configOption = document.createElement("option");
      configOption.value = "config"; configOption.textContent = "Configuration and planned files";
      selector.appendChild(configOption);
      draftFiles.forEach(function (file, i) {
        const option = document.createElement("option");
        option.value = String(i); option.textContent = file.path + (file.withheld ? " (withheld)" : "");
        selector.appendChild(option);
      });
      const selectedIndex = draftFiles.findIndex(function (file) { return file.path === selectedPath; });
      selector.value = selectedIndex < 0 ? "config" : String(selectedIndex);
      draftPanel.querySelector("[data-draft-content]").textContent = selectedIndex < 0 ? draftConfigText(snapshot) : draftFiles[selectedIndex].content;
      draftPanel.querySelector("[data-draft-download-file]").disabled = selectedIndex < 0;
      draftStatus(snapshot.template_state === "previewed" ? draftFiles.length + " draft file preview(s). Final review still required." : "Configuration available. File previews not loaded yet.");
    } catch (_error) {
      draftFiles = [];
      draftPanel.querySelector("[data-draft-file]").textContent = "";
      draftPanel.querySelector("[data-draft-content]").textContent = "";
      draftPanel.querySelector("[data-draft-download-file]").disabled = true;
      draftStatus("Draft template preview unavailable. Download the configuration or retry.");
    }
  }

  async function loadDraftTemplates() {
    const bundle = s.currentBundle();
    if (!bundle || s.payloadState !== "catalog-ready") throw new Error("Catalog unavailable");
    const key = s.bundlePayloadKey(bundle);
    await s.loadBundlePayload(bundle);
    if (s.bundlePayloadKey(s.currentBundle()) !== key || !s.bundlePayloadReady(s.currentBundle())) throw new Error("Selection changed");
  }

  function refreshDraftPreview() {
    if (!draftPanel || !draftPanel.open) return;
    window.clearTimeout(draftTimer);
    draftTimer = window.setTimeout(function () {
      if (!draftPanel.open || s.root.hasAttribute("data-wizard-composing")) return;
      paintDraftPreview();
      const bundle = s.currentBundle();
      const key = s.bundlePayloadKey(bundle);
      if (s.payloadState !== "catalog-ready" || !key || s.bundlePayloadReady(bundle) || draftPending === key || draftFailedKey === key) return;
      draftPending = key;
      draftStatus("Loading current file templates…");
      loadDraftTemplates().then(function () { if (draftPanel.open) refreshDraftPreview(); }).catch(function () {
        draftFailedKey = key;
        if (draftPanel.open && s.bundlePayloadKey(s.currentBundle()) === key) draftStatus("File previews unavailable. Configuration download remains available; retry to load templates.");
      }).finally(function () { if (draftPending === key) draftPending = null; });
    }, 160);
  }

  function bindDraftPreview() {
    draftPanel = s.root.querySelector("[data-wizard-draft-preview]");
    if (!draftPanel) return;
    const controls = draftPanel.querySelectorAll("button, select");
    controls.forEach(function (node) { node.disabled = false; });
    draftPanel.querySelector("[data-draft-download-file]").disabled = true;
    draftPanel.addEventListener("toggle", refreshDraftPreview);
    draftPanel.querySelector("[data-draft-file]").addEventListener("change", paintDraftPreview);
    draftPanel.querySelector("[data-draft-retry]").addEventListener("click", function () { draftFailedKey = ""; refreshDraftPreview(); });
    draftPanel.querySelector("[data-draft-download-config]").addEventListener("click", function () {
      try {
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        downloadText("uaix-draft-configuration.json", draftConfigText(draftSnapshot(false)), "application/json");
        draftStatus("Current configuration downloaded as an unreviewed draft.");
      } catch (_error) { draftStatus("Configuration download unavailable. Finish editing and retry."); }
    });
    draftPanel.querySelector("[data-draft-download-file]").addEventListener("click", function () {
      try {
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        const index = Number(draftPanel.querySelector("[data-draft-file]").value);
        const oldFile = draftFiles[index];
        const matches = draftSnapshot(true).templates.filter(function (file) { return oldFile && file.path === oldFile.path; });
        const current = matches.length === 1 ? matches[0] : null;
        if (!current) throw new Error("Template changed");
        downloadText("uaix-draft-template.txt", current.content, "text/plain");
        draftStatus("Selected draft preview downloaded.");
      } catch (_error) { draftStatus("Template changed or unavailable. Refresh and retry."); }
    });
    const zipButton = draftPanel.querySelector("[data-draft-download-zip]");
    zipButton.addEventListener("click", async function () {
      zipButton.disabled = true;
      try {
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        draftStatus("Preparing draft ZIP…");
        await loadDraftTemplates();
        const packageModule = await s.modules.packageHandling.loadPackageModule();
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        const snapshot = draftSnapshot(true);
        if (snapshot.template_state !== "previewed") throw new Error("Templates unavailable");
        const blob = packageModule.createZipBlob(draftArchiveEntries(snapshot));
        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");
        link.href = url; link.download = "uaix-unreviewed-draft.zip";
        document.body.appendChild(link); link.click(); link.remove();
        window.setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
        draftStatus("Draft ZIP downloaded. Not a verified project package.");
      } catch (_error) { draftStatus("Draft ZIP unavailable. Download the configuration or retry after templates load."); }
      finally { zipButton.disabled = false; }
    });
    refreshDraftPreview();
  }

  function populateWizardCatalogOptions() {
        const presetGroups = {};

        s.bundles.forEach(function (bundle) {
          const option = document.createElement("option");
          const groupLabel = s.packageFamilyName(bundle);
          let group = presetGroups[groupLabel];

          if (!group) {
            group = document.createElement("optgroup");
            group.label = uiPhrase(groupLabel);
            presetGroups[groupLabel] = group;
            s.preset.appendChild(group);
          }

          option.value = bundle.id;
          option.textContent = uiPhrase(bundle.label);
          option.selected = bundle.id === s.payload.default_bundle;
          group.appendChild(option);
        });

        s.renderSetupModes();
        s.renderGoals();
      }

  function applyWizardInitialLocation(initialSetupMode, initialPickupState, initialSetupUrlSelection) {
        if (initialPickupState) {
          s.applySetupMode(s.defaultSetupMode(), false, false);
          s.applyDraft(s.draftFromPickupState(initialPickupState));
          s.activeStep = s.totalSteps - 1;
          s.initialReviewRequested = true;
          s.updateStepShell();
          s.status("Loading selected file templates");
        } else if (initialSetupMode) {
          s.applySetupMode(initialSetupMode, false, true);
        } else {
          s.applySetupUrlSelection(initialSetupUrlSelection, !initialSetupUrlSelection.explicit, false);
        }

        if (!initialPickupState) {
          const requestedInitialStep = s.stepFromHash();
          if (requestedInitialStep === s.totalSteps) {
            s.activeStep = s.totalSteps - 1;
            s.initialReviewRequested = true;
          } else {
            s.activeStep = requestedInitialStep;
          }
        }
      }

  const bindNativeComposition = function () {
        let composingField = null;
        s.root.addEventListener("compositionstart", function (event) {
          if (!event.target.matches("input, textarea")) { return; }
          composingField = event.target;
          s.root.setAttribute("data-wizard-composing", "");
          window.clearTimeout(s.saveTimer);
        }, true);
        ["input", "change"].forEach(function (eventName) {
          s.root.addEventListener(eventName, function (event) {
            if (event.isComposing || event.target === composingField) {
              event.stopImmediatePropagation();
            }
          }, true);
        });
        s.root.addEventListener("compositionend", function (event) {
          if (event.target !== composingField) { return; }
          composingField = null;
          s.root.removeAttribute("data-wizard-composing");
          event.target.dispatchEvent(new Event("input", { bubbles: true }));
        }, true);
        s.root.addEventListener("submit", function (event) {
          if (composingField) { event.preventDefault(); }
        }, true);
        s.root.querySelectorAll('input[type="text"], input:not([type]), textarea').forEach(function (node) {
          node.setAttribute("dir", "auto");
        });
      };

  function bindWizardStateControls(wizardControls) {
        bindNativeComposition();
        bindDraftPreview();
        const { slugField, nameField, setupUrlComposer, copySetupUrlButton, addAgentButton, addTaskButton } = wizardControls;

        s.preset.addEventListener("change", function () {
          s.setPresetValue(s.preset.value);
          invalidateReview();
          s.activeGoalId = "";
          s.activeSetupModeId = "";
          s.setupModeWasChosen = false;
          s.syncSetupUrlControlsFromWizard();
          s.render();
          s.scheduleDraftSave();
        });

        if (setupUrlComposer) {
          setupUrlComposer.addEventListener("change", function (event) {
            if (!event.target.matches(s.wizardStrings[1878])) {
              return;
            }
            s.applySetupUrlSelection(s.setupUrlSelectionFromControls(), true, true);
          });
        }

        if (copySetupUrlButton) {
          copySetupUrlButton.addEventListener("click", function () {
            writeClipboard(s.setupModeUpdateUrl(), function (message) {
              if (s.setupUrlStatus) {
                s.setupUrlStatus.textContent = uiText(message);
              }
              s.status(message);
            });
          });
        }

        if (addAgentButton) {
          addAgentButton.addEventListener("click", function () {
            s.mutateRepeater("agent", "add", -1);
          });
        }

        if (s.agentRosterNode) {
          s.agentRosterNode.addEventListener("click", function (event) {
            const button = event.target.closest("[data-wizard-agent-action]");
            if (button) {
              s.mutateRepeater("agent", button.getAttribute("data-wizard-agent-action"), parseInt(button.getAttribute("data-wizard-index"), 10));
            }
          });
        }

        if (addTaskButton) {
          addTaskButton.addEventListener("click", function () {
            s.mutateRepeater("task", "add", -1);
          });
        }

        if (s.workAllocationNode) {
          s.workAllocationNode.addEventListener("click", function (event) {
            const button = event.target.closest("[data-wizard-task-action]");
            if (button) {
              s.mutateRepeater("task", button.getAttribute("data-wizard-task-action"), parseInt(button.getAttribute("data-wizard-index"), 10));
            }
          });
        }

        s.root.querySelectorAll("[data-wizard-field], [data-wizard-check]").forEach(function (node) {
          let inputWasRendered = false;
          const updateFromField = function () {
            s.captureWizardControl(node);
            invalidateReview();
            s.maybeClearSetupMode(node);
            s.prepareMultiAgentFieldChange(node);
            s.syncPackageTargetForEnvironment(node);
            s.syncChatbotTargetAdvancedPersona(node);
            s.syncPersonaSafetyOverlaySelection(node);
            s.syncSetupUrlControlsFromWizard();
            s.render();
            s.scheduleDraftSave();
          };
          node.addEventListener("input", function () {
            inputWasRendered = true;
            updateFromField();
          });
          node.addEventListener("change", function () {
            if (inputWasRendered) {
              inputWasRendered = false;
              return;
            }
            updateFromField();
          });
        });

        window.addEventListener("hashchange", function () {
          const pickupState = s.pickupStateFromHash();
          const mode = s.setupModeFromHash();

          if (pickupState) {
            s.applyDraft(s.draftFromPickupState(pickupState));
            s.activeStep = s.totalSteps - 1;
            s.updateStepShell();
            s.requestReviewStep(true, s.activeStep);
          } else if (mode) {
            s.applySetupMode(mode, true, true);
            s.activeStep = 1;
            s.updateStepShell();
          }
        });

        window.addEventListener("popstate", function () {
          const selection = s.setupUrlSelectionFromLocation();

          if (selection.explicit || !window.location.search) {
            s.applySetupUrlSelection(selection, false, false);
          }
        });

        s.root.querySelectorAll('input[name="uaix-memory-wizard-mode"]').forEach(function (node) {
          node.addEventListener("change", function () {
            s.wizardState.output_mode = String(node.value || "copy");
            s.render();
            s.scheduleDraftSave();
          });
        });

        s.progressButtons.forEach(function (button) {
          button.addEventListener("click", function () {
            s.goToStep(button.getAttribute("data-wizard-goto"));
          });
        });

        if (s.nextButton) {
          s.nextButton.addEventListener("pointerenter", s.warmReviewBundle);
          s.nextButton.addEventListener("focus", s.warmReviewBundle);
          s.nextButton.addEventListener("click", function () {
            s.goToStep(s.activeStep + 1);
          });
        }

        if (s.backButton) {
          s.backButton.addEventListener("click", function () {
            s.goToStep(s.activeStep - 1, true);
          });
        }

        if (s.restoreDraftButton) {
          s.restoreDraftButton.hidden = !s.modules.persistence.savedDraft();
          s.restoreDraftButton.addEventListener("click", function () {
            s.modules.persistence.applyDraft(s.modules.persistence.savedDraft());
            s.scheduleDraftSave();
          });
        }

        window.addEventListener("pagehide", function () {
          if (s.activeStep < s.totalSteps) {
            trackEvent("drop_off", {
              drop_step: s.activeStep,
              drop_step_slug: s.stepSlug(s.activeStep)
            });
          }
        });

        if (slugField) {
          slugField.addEventListener("input", function () {
            s.slugTouched = true;
          });
        }

        if (nameField && slugField) {
          nameField.addEventListener("input", function () {
            if (!s.slugTouched || s.fieldValue("package_slug") === "") {
              s.setFieldValue("package_slug", s.slugify(s.fieldValue("package_name")));
              s.render();
            }
          });
        }
      }

  function bindWizardArtifactControls(wizardControls, HOT_MEMORY_DATE_BLOCKING_ERROR) {
        const { copyReceiverBriefButton, copyStartupPacketButton, copySystemProfileButton, jsonldButton, copyJsonldButton, llmsButton, copyLlmsButton, llmsFullButton, copyCodexButton, copyClaudeButton, copyGptButton, copyPickupUrlButton, copyAgentPickupButton, downloadAgentPickupButton, copyLivePreviewButton } = wizardControls;

        const modelButton = s.root.querySelector("[data-wizard-download-model]");
        const manifestButton = s.root.querySelector("[data-wizard-download-manifest]");
        const copyModelButton = s.root.querySelector("[data-wizard-copy-model]");
        const copyManifestButton = s.root.querySelector("[data-wizard-copy-manifest]");

        if (copyModelButton) {
          copyModelButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.modelText(bundle), s.status);
          });
        }

        if (copyManifestButton) {
          copyManifestButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.overlayText(bundle), s.status);
          });
        }

        if (copyJsonldButton) {
          copyJsonldButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.jsonLdGraphText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (copyLlmsButton) {
          copyLlmsButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.llmsText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (copyCodexButton) {
          copyCodexButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.agentUseBlock("codex", bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (copyClaudeButton) {
          copyClaudeButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.agentUseBlock("claude", bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (copyGptButton) {
          copyGptButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.agentUseBlock("gpt", bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (copyPickupUrlButton) {
          copyPickupUrlButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            writeClipboard(s.agentPickupUrl(), s.status);
            trackEvent("export_downloaded", {
              artifact: "agent_pickup_url"
            });
            s.renderPickupStatus(s.wizardStrings[1879]);
          });
        }

        if (copyAgentPickupButton) {
          copyAgentPickupButton.addEventListener("click", function () {
            const bundle = s.exportBundle();

            if (!bundle) {
              return;
            }

            const overlay = s.buildOverlay(bundle);
            writeClipboard(s.agentPickupText(bundle, overlay), s.status);
            trackEvent("export_downloaded", {
              artifact: "agent_pickup_prompt"
            });
            s.renderPickupStatus("Agent pickup prompt copied");
          });
        }

        if (downloadAgentPickupButton) {
          downloadAgentPickupButton.addEventListener("click", function () {
            const bundle = s.exportBundle();

            if (!bundle) {
              return;
            }

            const overlay = s.buildOverlay(bundle);
            downloadText("agent-pickup.uai", s.agentPickupText(bundle, overlay), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "agent_pickup_uai"
            });
            s.status("agent-pickup.uai downloaded");
          });
        }

        if (copyLivePreviewButton) {
          copyLivePreviewButton.addEventListener("click", function () {
            if (!s.validateBeforeReview()) {
              return;
            }
            if (!s.requireFreshReview()) {
              return;
            }
            writeClipboard(s.activeLivePreviewText, s.status);
          });
        }

        if (s.zipLink) {
          s.zipLink.addEventListener("click", function (event) {
            if (!s.validateBeforeReview()) {
              event.preventDefault();
              return;
            }
            if (!s.requireFreshReview()) {
              event.preventDefault();
              return;
            }
            trackEvent("export_downloaded", {
              artifact: "canonical_zip"
            });
          });
        }

        if (copyReceiverBriefButton) {
          copyReceiverBriefButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            writeClipboard(s.receiverBriefText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (copyStartupPacketButton) {
          copyStartupPacketButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            const overlay = s.buildOverlay(bundle);
            const overlayContent = s.overlayText(bundle);
            const systemProfile = s.operatingProfileText(bundle, overlay);
            const receiverBrief = s.receiverBriefText(bundle, overlay);
            const agentFileHandoffPlan = overlay.agent_file_handoff && overlay.agent_file_handoff.enabled ? s.agentFileHandoffPlanText(bundle, overlay) : "";
            const llmPlan = overlay.long_term_memory && overlay.long_term_memory.enabled ? s.llmWikiPlanText(bundle, overlay) : "";

            writeClipboard(s.startupPacketText(bundle, overlay, systemProfile, receiverBrief, overlayContent, agentFileHandoffPlan, llmPlan), s.status);
          });
        }

        if (copySystemProfileButton) {
          copySystemProfileButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            writeClipboard(s.operatingProfileText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (modelButton) {
          modelButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            downloadText(s.packageSlug() + "-uai-ai-memory-package-model.json", s.modelText(bundle), "application/json");
            trackEvent("export_downloaded", {
              artifact: "package_model"
            });
            s.status("Package model downloaded");
          });
        }

        if (manifestButton) {
          manifestButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            downloadText(s.packageSlug() + "-uai-ai-memory-overlay.json", s.overlayText(bundle), "application/json");
            trackEvent("export_downloaded", {
              artifact: "manifest_overlay"
            });
            s.status("Manifest overlay downloaded");
          });
        }

        if (jsonldButton) {
          jsonldButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            downloadText("knowledge-graph.json", s.jsonLdGraphText(bundle, s.buildOverlay(bundle)), "application/json");
            trackEvent("export_downloaded", {
              artifact: "jsonld_graph"
            });
            s.status("JSON-LD graph downloaded");
          });
        }

        if (llmsButton) {
          llmsButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            downloadText("llms.uai", s.llmsText(bundle, s.buildOverlay(bundle)), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "llms_txt"
            });
            s.status("llms.uai downloaded");
          });
        }

        if (llmsFullButton) {
          llmsFullButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            downloadText("llms-full.uai", s.llmsFullText(bundle, s.buildOverlay(bundle)), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "llms_full_txt"
            });
            s.status("llms-full.uai downloaded");
          });
        }

        if (s.packageZipButton) {
          const warmPackageModule = function () {
            s.modules.packageHandling.loadPackageModule().catch(function (_error) {
              return undefined;
            });
          };
          s.packageZipButton.addEventListener("pointerenter", warmPackageModule, { once: true });
          s.packageZipButton.addEventListener("focus", warmPackageModule, { once: true });
          s.packageZipButton.addEventListener("click", async function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            try {
              s.root.removeAttribute("data-wizard-package-error");
              const advancedPersonaReadiness = await s.modules.packageHandling.downloadPackageZip(bundle);
              trackEvent("export_downloaded", {
                artifact: "generated_memory_package_zip"
              });
              trackEvent("wizard_completed", {
                artifact: "generated_memory_package_zip"
              });
              if (advancedPersonaReadiness && "structurally_valid_scaffold" === advancedPersonaReadiness.state) {
                const remainingActions = s.advancedPersonaReadinessActions(advancedPersonaReadiness);
                s.status(
                  s.wizardStrings[1880]
                  + (remainingActions.length ? " Remaining actions: " + remainingActions.join(" ") : "")
                );
              } else if (advancedPersonaReadiness && "activation_ready" === advancedPersonaReadiness.state) {
                s.status(s.wizardStrings[1881]);
              } else {
                s.status("Generated ZIP package downloaded");
              }
            } catch (error) {
              s.root.setAttribute(
                "data-wizard-package-error",
                error && error.message ? error.message : "AI Memory Wizard ZIP generation failed."
              );
              if (error && error.message && error.message.indexOf(HOT_MEMORY_DATE_BLOCKING_ERROR) !== -1) {
                s.status(error.message);
                return;
              }

              if (error && error.uaixAdvancedPersonaConformance) {
                s.status(error.message);
                return;
              }

              writeClipboard(s.modelText(bundle), s.status);
              s.status(s.wizardStrings[1882]);
            }
          });
        }
      }

  function bindWizardMemoryDownloads(wizardControls) {
        const { receiverBriefButton, startupPacketButton, systemProfileButton } = wizardControls;

        if (receiverBriefButton) {
          receiverBriefButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            downloadText("receiver-brief.uai", s.receiverBriefText(bundle, s.buildOverlay(bundle)), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "receiver_brief"
            });
            s.status("Receiver brief downloaded");
          });
        }

        if (startupPacketButton) {
          startupPacketButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }
            const overlay = s.buildOverlay(bundle);
            const overlayContent = s.overlayText(bundle);
            const systemProfile = s.operatingProfileText(bundle, overlay);
            const receiverBrief = s.receiverBriefText(bundle, overlay);
            const agentFileHandoffPlan = overlay.agent_file_handoff && overlay.agent_file_handoff.enabled ? s.agentFileHandoffPlanText(bundle, overlay) : "";
            const llmPlan = overlay.long_term_memory && overlay.long_term_memory.enabled ? s.llmWikiPlanText(bundle, overlay) : "";

            downloadText("startup-packet.uai", s.startupPacketText(bundle, overlay, systemProfile, receiverBrief, overlayContent, agentFileHandoffPlan, llmPlan), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "startup_packet"
            });
            s.status("Startup packet downloaded");
          });
        }

        if (systemProfileButton) {
          systemProfileButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            downloadText("system-profile.uai", s.operatingProfileText(bundle, s.buildOverlay(bundle)), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "system_profile"
            });
            s.status("System profile downloaded");
          });
        }

        if (s.copyIdentityButton) {
          s.copyIdentityButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            writeClipboard(s.identityText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (s.copyWorldContextButton) {
          s.copyWorldContextButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            writeClipboard(s.worldContextText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (s.copyMemoryMaintenanceButton) {
          s.copyMemoryMaintenanceButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            writeClipboard(s.memoryMaintenanceText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (s.identityButton) {
          s.identityButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            downloadText(s.identityFilePath(), s.identityText(bundle, s.buildOverlay(bundle)), "text/markdown");
            trackEvent("export_downloaded", {
              artifact: "identity_uai"
            });
            s.status("identity.uai downloaded");
          });
        }

        if (s.worldContextButton) {
          s.worldContextButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            downloadText(s.worldContextFilePath(), s.worldContextText(bundle, s.buildOverlay(bundle)), "text/markdown");
            trackEvent("export_downloaded", {
              artifact: "world_context_uai"
            });
            s.status("world-context.uai downloaded");
          });
        }

        if (s.memoryMaintenanceButton) {
          s.memoryMaintenanceButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            downloadText(s.memoryMaintenancePath(), s.memoryMaintenanceText(bundle, s.buildOverlay(bundle)), "text/markdown");
            trackEvent("export_downloaded", {
              artifact: "memory_maintenance_uai"
            });
            s.status("memory-maintenance.uai downloaded");
          });
        }
      }

  function bindWizardPlanDownloads() {
        if (s.copyLlmPlanButton) {
          s.copyLlmPlanButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            if (!s.longTermPointerLedgerEnabled()) {
              s.status("Choose a long-term memory storage mode first");
              return;
            }

            writeClipboard(s.llmWikiPlanText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (s.copyAgentFileHandoffPlanButton) {
          s.copyAgentFileHandoffPlanButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            if (!s.agentFileHandoffEnabled()) {
              s.status("Turn on the Agent File Handoff plan first");
              return;
            }

            writeClipboard(s.agentFileHandoffPlanText(bundle, s.buildOverlay(bundle)), s.status);
          });
        }

        if (s.agentFileHandoffPlanButton) {
          s.agentFileHandoffPlanButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            if (!s.agentFileHandoffEnabled()) {
              s.status("Turn on the Agent File Handoff plan first");
              return;
            }

            downloadText("agent-file-handoff-plan.uai", s.agentFileHandoffPlanText(bundle, s.buildOverlay(bundle)), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "agent_file_handoff_plan"
            });
            s.status("Agent File Handoff plan downloaded");
          });
        }

        if (s.llmPlanButton) {
          s.llmPlanButton.addEventListener("click", function () {
            const bundle = s.exportBundle();
            if (!bundle) {
              return;
            }

            if (!s.longTermPointerLedgerEnabled()) {
              s.status("Choose a long-term memory storage mode first");
              return;
            }

            downloadText("long-term-memory.uai", s.llmWikiPlanText(bundle, s.buildOverlay(bundle)), "text/plain");
            trackEvent("export_downloaded", {
              artifact: "long_term_pointer_ledger"
            });
            s.status("Long-term pointer ledger downloaded");
          });
        }
      }

  function uiStringMap() {
        return s.payload && s.payload.ui_strings && typeof s.payload.ui_strings === "object" ? s.payload.ui_strings : {};
      }

  function uiText(value) {
        const text = String(value || "");
        const map = uiStringMap();

        return typeof map[text] === "string" && map[text] ? map[text] : text;
      }

  function uiPhrase(value) {
        let text = uiText(value);
        const map = uiStringMap();

        Object.keys(map)
          .filter(function (key) {
            return key && key.length > 3 && text.indexOf(key) !== -1;
          })
          .sort(function (a, b) {
            return b.length - a.length;
          })
          .forEach(function (key) {
            if (typeof map[key] === "string" && map[key]) {
              text = text.split(key).join(map[key]);
            }
          });

        return text;
      }

  function uiFormat(template, values) {
        return uiText(template).replace(/\{([a-z0-9_]+)\}/gi, function (match, key) {
          return Object.prototype.hasOwnProperty.call(values || {}, key) ? String(values[key]) : match;
        });
      }

  function displayTitle(value) {
        return uiPhrase(s.titleFromValue(value));
      }

  function storedAnalytics() {
        try {
          return JSON.parse(window.localStorage.getItem(s.analyticsKey) || "[]");
        } catch (error) {
          return [];
        }
      }

  function trackEvent(name, detail) {
        let events = storedAnalytics();
        const event = {
          event: name,
          step: s.activeStep,
          step_slug: s.stepSlug(s.activeStep),
          at: s.wizardNowIso()
        };

        Object.keys(detail || {}).forEach(function (key) {
          if (["value", "text", "content", "name", "owner", "email"].indexOf(key) === -1) {
            event[key] = detail[key];
          }
        });

        events.push(event);
        if (events.length > 80) {
          events = events.slice(events.length - 80);
        }

        try {
          window.localStorage.setItem(s.analyticsKey, JSON.stringify(events));
        } catch (error) {
          return;
        }

        s.renderAnalyticsSummary(events);
      }

  function invalidateReview() {
        s.reviewGeneration += 1;
        s.reviewRenderGeneration = -1;
        s.root.setAttribute("data-wizard-review-generation", String(s.reviewGeneration));
      }

  function bundlePayloadKey(bundle) {
        return bundle && bundle.id && bundle.fingerprint
          ? String(bundle.id) + ":" + String(bundle.fingerprint)
          : "";
      }

  function bundlePayloadReady(bundle) {
        const key = bundlePayloadKey(bundle);
        return !!(
          key &&
          s.bundlePayloadRevisions[key] === s.sourceRevision &&
          Array.isArray(bundle.files) &&
          bundle.files.length === Number(bundle.canonical_file_count || 0)
        );
      }

  function checkedClientPayload(documentPayload) {
        const nextPayload = documentPayload && documentPayload.payload;
        const nextBundles = nextPayload && nextPayload.bundles;
        const summaryById = Object.create(null);
        const seen = Object.create(null);

        s.bundles.forEach(function (bundle) {
          if (bundle && bundle.id) {
            summaryById[bundle.id] = bundle;
          }
        });
        if (
          !documentPayload ||
          documentPayload.schema !== "uaix.native-memory-wizard-client-payload.v1" ||
          !/^[a-f0-9]{64}$/.test(String(documentPayload.source_payload_sha256 || "")) ||
          (s.sourceRevision && documentPayload.source_payload_sha256 !== s.sourceRevision) ||
          !nextPayload ||
          documentPayload.wizard_version !== nextPayload.version ||
          Object.prototype.hasOwnProperty.call(nextPayload, "ai_digest") ||
          (nextPayload.setup_url_options &&
            Object.prototype.hasOwnProperty.call(nextPayload.setup_url_options, "prompt_builder")) ||
          !Array.isArray(nextBundles) ||
          nextBundles.length !== s.bundles.length
        ) {
          return null;
        }
        for (let index = 0; index < nextBundles.length; index += 1) {
          const candidate = nextBundles[index];
          const summaryBundle = candidate && summaryById[candidate.id];
          if (
            !candidate ||
            !summaryBundle ||
            seen[candidate.id] ||
            Object.prototype.hasOwnProperty.call(candidate, "files") ||
            !Number.isInteger(candidate.canonical_file_count) ||
            candidate.canonical_file_count < 1 ||
            candidate.fingerprint !== summaryBundle.fingerprint ||
            candidate.canonical_file_count !== summaryBundle.canonical_file_count
          ) {
            return null;
          }
          seen[candidate.id] = true;
        }
        return nextPayload;
      }

  function setPayload(nextPayload) {
        if (!nextPayload || !Array.isArray(nextPayload.bundles) || nextPayload.bundles.length === 0) {
          return false;
        }
        const selected = s.wizardState.preset;
        s.payload = nextPayload;
        s.bundles = nextPayload.bundles;
        if (selected) {
          s.setPresetValue(selected);
        }
        s.payloadState = "catalog-ready";
        s.root.setAttribute("data-wizard-payload-state", "catalog-ready");
        s.root.setAttribute("data-wizard-catalog-state", "ready");
        return true;
      }

  function checkedBundlePayload(documentPayload, bundle) {
        const files = documentPayload && documentPayload.files;
        const paths = Object.create(null);
        if (
          !documentPayload ||
          documentPayload.schema !== "uaix.native-memory-wizard-bundle-payload.v1" ||
          documentPayload.wizard_version !== s.payload.version ||
          documentPayload.source_payload_sha256 !== s.sourceRevision ||
          documentPayload.bundle_id !== bundle.id ||
          documentPayload.fingerprint !== bundle.fingerprint ||
          documentPayload.canonical_file_count !== bundle.canonical_file_count ||
          !Array.isArray(files) ||
          files.length !== bundle.canonical_file_count
        ) {
          return null;
        }
        for (let index = 0; index < files.length; index += 1) {
          const file = files[index];
          if (
            !file ||
            !file.path ||
            paths[file.path] ||
            typeof file.content !== "string" ||
            !Number.isInteger(file.bytes) ||
            file.bytes !== s.byteLength(file.content) ||
            !/^[a-f0-9]{64}$/.test(String(file.sha256 || ""))
          ) {
            return null;
          }
          paths[file.path] = true;
        }
        return files;
      }

  function loadBundlePayload(bundle) {
        const key = bundlePayloadKey(bundle);
        if (bundlePayloadReady(bundle)) {
          s.setBundlePayloadState("ready", bundle.id);
          return Promise.resolve(bundle);
        }
        if (key && s.bundlePayloadPromises[key]) {
          return s.bundlePayloadPromises[key];
        }
        if (!key || !s.bundlePayloadUrl || !window.UAIXHttp || typeof window.UAIXHttp.requestJson !== "function") {
          return Promise.reject(new Error("Wizard bundle payload loading is unavailable"));
        }
        const requestUrl = s.bundlePayloadUrl.replace("__BUNDLE__", encodeURIComponent(bundle.id));
        if (s.bundleAbortController && s.bundleAbortKey !== key) {
          s.bundleAbortController.abort();
        }
        s.bundleAbortController = new window.AbortController();
        s.bundleAbortKey = key;
        s.setBundlePayloadState("loading", bundle.id);
        s.bundlePayloadPromises[key] = window.UAIXHttp.requestJson(requestUrl, {
          credentials: "same-origin",
          headers: { Accept: "application/json" },
          signal: s.bundleAbortController.signal,
          timeoutMs: 12000
        }).then(function (documentPayload) {
          const loadedFiles = checkedBundlePayload(documentPayload, bundle);
          if (!loadedFiles) {
            throw new Error("Wizard bundle payload integrity check failed");
          }
          const catalogBundle = s.bundles.filter(function (candidate) {
            return candidate.id === bundle.id && candidate.fingerprint === bundle.fingerprint;
          })[0];
          if (!catalogBundle) {
            throw new Error(s.wizardStrings[84]);
          }
          catalogBundle.files = loadedFiles;
          s.bundlePayloadRevisions[key] = s.sourceRevision;
          if (s.currentBundle() && s.currentBundle().id === bundle.id) {
            s.setBundlePayloadState("ready", bundle.id);
          }
          return catalogBundle;
        }).catch(function (error) {
          delete s.bundlePayloadPromises[key];
          if (s.currentBundle() && s.currentBundle().id === bundle.id) {
            s.setBundlePayloadState("error", bundle.id);
          }
          throw error;
        }).finally(function () {
          if (s.bundleAbortKey === key) {
            s.bundleAbortController = null;
            s.bundleAbortKey = "";
          }
        });
        return s.bundlePayloadPromises[key];
      }

    return Object.freeze({
    draftSnapshot: draftSnapshot,
    draftConfigText: draftConfigText,
    draftArchiveEntries: draftArchiveEntries,
    refreshDraftPreview: refreshDraftPreview,
    bindDraftPreview: bindDraftPreview,
    downloadText: downloadText,
    writeClipboard: writeClipboard,
    fallbackCopy: fallbackCopy,
    populateWizardCatalogOptions: populateWizardCatalogOptions,
    applyWizardInitialLocation: applyWizardInitialLocation,
    bindWizardStateControls: bindWizardStateControls,
    bindWizardArtifactControls: bindWizardArtifactControls,
    bindWizardMemoryDownloads: bindWizardMemoryDownloads,
    bindWizardPlanDownloads: bindWizardPlanDownloads,
    uiStringMap: uiStringMap,
    uiText: uiText,
    uiPhrase: uiPhrase,
    uiFormat: uiFormat,
    displayTitle: displayTitle,
    storedAnalytics: storedAnalytics,
    trackEvent: trackEvent,
    invalidateReview: invalidateReview,
    bundlePayloadKey: bundlePayloadKey,
    bundlePayloadReady: bundlePayloadReady,
    checkedClientPayload: checkedClientPayload,
    setPayload: setPayload,
    checkedBundlePayload: checkedBundlePayload,
    loadBundlePayload: loadBundlePayload
    });
  }

  registry.register("controller", createControllerModule);
})();
