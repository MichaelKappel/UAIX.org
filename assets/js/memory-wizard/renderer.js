/**
 * Generated UAIX AI Memory Wizard rendering module.
 * Public factory contract: register(id, factory); factory(scope) -> frozen functions.
 */
(function () {
  "use strict";

  const registry = window.__uaixMemoryWizardModuleRegistry;

  if (!registry || typeof registry.register !== "function") {
    throw new Error("AI Memory Wizard module registry is unavailable.");
  }

  function createRenderingModule(s) {
    if (!s || typeof s !== "object") {
      throw new Error("AI Memory Wizard module scope is unavailable.");
    }

  function status(message) {
        if (s.statusNode) {
          s.statusNode.textContent = s.uiPhrase(message);
        }
      }

  function renderAnalyticsSummary(events) {
        const latest = events || s.storedAnalytics();
        const completed = latest.filter(function (event) {
          return event.event === "step_completed";
        }).length;
        const exported = latest.filter(function (event) {
          return event.event === "export_downloaded";
        }).length;

        if (s.analyticsSummary) {
          s.analyticsSummary.textContent = s.uiFormat(s.wizardStrings[83], {
            total: latest.length,
            completed: completed,
            exported: exported
          });
        }
      }

  function setReviewExportsDisabled(disabled) {
        s.root.setAttribute("data-wizard-review-exports", disabled ? "disabled" : "ready");
        s.root.querySelectorAll('[data-wizard-step="9"] button').forEach(function (button) {
          button.disabled = !!disabled;
        });
      }

  function setBundlePayloadState(state, bundleId) {
        s.root.setAttribute("data-wizard-bundle-state", state);
        if (bundleId) {
          s.root.setAttribute("data-wizard-bundle-id", bundleId);
        } else {
          s.root.removeAttribute("data-wizard-bundle-id");
        }
      }

  function starterFallbackStatus(message, bundle) {
        if (!s.statusNode) {
          return;
        }
        s.statusNode.textContent = "";
        const text = document.createElement("span");
        text.textContent = s.uiText(message) + " ";
        s.statusNode.appendChild(text);
        if (bundle && bundle.download_url) {
          const link = document.createElement("a");
          link.href = bundle.download_url;
          link.download = bundle.filename || "";
          link.textContent = s.uiText("Download the canonical starter ZIP");
          s.statusNode.appendChild(link);
        }
      }

  function createRepeaterField(labelText, value, fieldName, multiline) {
        const label = document.createElement("label");
        const title = document.createElement("span");
        const input = document.createElement(multiline ? "textarea" : "input");

        title.textContent = s.uiText(labelText);
        input.value = String(value || "");
        input.setAttribute("dir", "auto");
        input.setAttribute("data-wizard-repeater-field", fieldName);
        if (multiline) {
          input.rows = 2;
        } else {
          input.type = "text";
        }
        label.append(title, input);

        return { label: label, input: input };
      }

  function createRepeaterAction(labelText, action, index, kind) {
        const button = document.createElement("button");

        button.type = "button";
        button.className = s.wizardStrings[85];
        button.textContent = s.uiText(labelText);
        button.setAttribute("data-wizard-" + kind + "-action", action);
        button.setAttribute("data-wizard-index", String(index));

        return button;
      }

  function bindRepeaterInput(input, callback) {
        input.addEventListener("input", function () {
          callback(input.value);
        });
        input.addEventListener("change", function () {
          callback(input.value);
        });
      }

  // Use the same public role catalog as Add Agent Type. This is a single
  // advisory roster field, not an association grant or task activation.
  let rosterTypeContext = null;
  function rosterTypeData() {
        const node = s.root.querySelector("[data-wizard-agent-types]");
        let catalog = {};
        try { catalog = JSON.parse(node ? node.textContent : "{}"); } catch (_) {}
        const roles = Object.assign(Object.create(null), (catalog["role-guidance-seeds"] || {}).roles || {});
        const mapping = Object.assign(Object.create(null), (catalog["role-options"] || {}).projectRoleIds || {});
        const profile = window.UAIXNativeProject && window.UAIXNativeProject.selection(s.root);
        const ids = profile && Array.isArray(profile.project_types) ? profile.project_types : [];
        const recommended = ids.length ? Array.from(new Set(ids.flatMap(id => mapping[id] || []))) : Object.keys(roles);
        return { roles, recommended, mapping, ids, key: ids.join(",") };
      }

  function typeTemplate(role) {
        if (!role) return "";
        return [role.responsibilities, role.intended_work && "Intended work: " + role.intended_work,
          role.read_order && "Read order: " + role.read_order,
          role.verification_and_limits && "Verification and limits: " + role.verification_and_limits,
          "Adapt to actual project evidence. This guidance grants no authority and does not activate an agent type."].filter(Boolean).join("\n");
      }

  function createAgentTypeField(record, index, data, responsibilityInput) {
        const label = document.createElement("label");
        const title = document.createElement("span");
        const select = document.createElement("select");
        const custom = createRepeaterField("Other agent type", record.role, "role", false);
        const button = document.createElement("button");
        const wrapper = document.createElement("div");
        title.textContent = s.uiText("Agent type");
        select.setAttribute("data-wizard-agent-type-select", "");
        select.setAttribute("data-wizard-agent-index", String(index));
        const option = (value, text) => { const opt = document.createElement("option"); opt.value = value; opt.textContent = s.uiText(text); select.appendChild(opt); };
        option("", "Select agent type");
        if(window.UAIXCatalogPicker){window.UAIXCatalogPicker.replaceRoleOptions(select,{roles:data.roles,projectRoleIds:data.mapping},data.ids);}
        else data.recommended.forEach(id => { if (data.roles[id]) option(id, data.roles[id].label); });
        if (data.roles[record.role] && !data.recommended.includes(record.role)) option(record.role, data.roles[record.role].label + " (existing selection)");
        option("__uaix_other__", "Other");
        const existingCustom = !!record.role && !data.roles[record.role];
        select.value = existingCustom ? "__uaix_other__" : record.role || "";
        custom.input.value = existingCustom ? record.role : "";
        custom.input.setAttribute("data-wizard-custom-agent-type", "");
        custom.input.setAttribute("data-wizard-agent-index", String(index));
        button.type = "button";
        button.className = s.wizardStrings[85];
        button.textContent = s.uiText("Replace responsibilities with type template");
        function showApplicable() {
          const other = select.value === "__uaix_other__";
          custom.label.hidden = !other;
          custom.input.disabled = !other;
          (other ? custom.input : select).setAttribute("data-wizard-agent-field", "role");
          (other ? select : custom.input).removeAttribute("data-wizard-agent-field");
          button.hidden = !data.roles[select.value] || responsibilityInput.value === typeTemplate(data.roles[select.value]);
          button.disabled = button.hidden;
        }
        select.addEventListener("change", () => {
          const old = s.agentRoster()[index];
          const template = typeTemplate(data.roles[select.value]);
          const oldTemplate = typeTemplate(data.roles[old.role]);
          const replace = (!responsibilityInput.value.trim() && !!template) || (!!oldTemplate && responsibilityInput.value === oldTemplate);
          if (replace) responsibilityInput.value = template;
          const other = select.value === "__uaix_other__";
          // A custom name is local data, never a catalog lookup or URL parameter.
          if (other) custom.input.value = "";
          s.updateAgentRecord(index, "role", other ? custom.input.value : select.value, replace ? { responsibilities: template } : undefined);
          showApplicable();
          if (other) custom.input.focus();
        });
        bindRepeaterInput(custom.input, value => s.updateAgentRecord(index, "role", value));
        responsibilityInput.addEventListener("input", showApplicable);
        button.addEventListener("click", () => {
          const template = typeTemplate(data.roles[select.value]);
          if (!template) return;
          responsibilityInput.value = template;
          s.updateAgentRecord(index, "responsibilities", template);
          showApplicable();
        });
        label.append(title, select);
        wrapper.append(label, custom.label, button);
        showApplicable();
        if(window.UAIXCatalogPicker)window.UAIXCatalogPicker.mount(select,{key:"wizard-role-"+index,role:true,groups:()=>window.UAIXCatalogPicker.roleGroups({roles:data.roles,projectRoleIds:data.mapping},data.ids,select,s.root)});
        return wrapper;
      }

  function renderAgentRoster() {
        const signature = s.fieldValue("swarm_agent_roster_json") || "[]";

        const typeData = rosterTypeData();
        if (!s.agentRosterNode || (s.rosterRenderSignature === signature && rosterTypeContext === typeData.key)) {
          return;
        }

        s.rosterRenderSignature = signature;
        rosterTypeContext = typeData.key;
        const records = s.agentRoster();
        s.agentRosterNode.textContent = "";

        records.forEach(function (record, index) {
          const row = document.createElement("section");
          const header = document.createElement("div");
          const title = document.createElement("strong");
          const actions = document.createElement("div");
          const fields = document.createElement("div");
          const definitions = [
            ["Logical ID", "logical_id", false],
            ["Registered name", "registered_name", false],
            ["Display label", "display_label", false],
            ["Agent type", "role", false],
            ["Responsibilities", "responsibilities", true],
            ["Credential principal reference", "credential_principal_ref", false],
            ["Project binding", "project_binding", false],
            ["Read scopes", "read_scopes", false],
            ["Write scopes", "write_scopes", false],
            ["Branch or worktree", "branch_or_worktree", false],
            ["Authority flags", "authority_flags", false]
          ];

          row.className = "uaix-memory-wizard__repeater-row";
          row.setAttribute("data-wizard-agent-row", String(index));
          header.className = "uaix-memory-wizard__repeater-row-header";
          title.textContent = s.uiFormat("Agent {number}", { number: index + 1 });
          actions.append(
            createRepeaterAction("Move up", "up", index, "agent"),
            createRepeaterAction("Move down", "down", index, "agent"),
            createRepeaterAction("Remove", "remove", index, "agent")
          );
          header.append(title, actions);
          fields.className = s.wizardStrings[86];

          const responsibilityControl = createRepeaterField("Responsibilities", record.responsibilities, "responsibilities", true);
          definitions.forEach(function (definition) {
            if (definition[1] === "role") {
              fields.appendChild(createAgentTypeField(record, index, typeData, responsibilityControl.input));
              return;
            }
            const control = definition[1] === "responsibilities" ? responsibilityControl : createRepeaterField(definition[0], record[definition[1]], definition[1], definition[2]);
            control.input.setAttribute("data-wizard-agent-field", definition[1]);
            control.input.setAttribute("data-wizard-agent-index", String(index));
            bindRepeaterInput(control.input, function (value) {
              s.updateAgentRecord(index, definition[1], value);
            });
            fields.appendChild(control.label);
          });

          row.append(header, fields);
          s.agentRosterNode.appendChild(row);
        });
      }

  function renderWorkAllocation() {
        const signature = s.fieldValue("swarm_work_allocation_json") || "[]";

        if (!s.workAllocationNode || s.allocationRenderSignature === signature) {
          return;
        }

        s.allocationRenderSignature = signature;
        const records = s.workAllocation();
        s.workAllocationNode.textContent = "";

        records.forEach(function (record, index) {
          const row = document.createElement("section");
          const header = document.createElement("div");
          const title = document.createElement("strong");
          const actions = document.createElement("div");
          const fields = document.createElement("div");
          const definitions = [
            ["Task ID", "task_id", false],
            ["Owner logical ID", "owner_logical_id", false],
            ["Write scope", "write_scope", false],
            ["Depends on task IDs", "depends_on", false],
            ["Branch or worktree", "branch_or_worktree", false],
            ["Acceptance evidence", "acceptance_evidence", true],
            ["Status", "status", false]
          ];

          row.className = "uaix-memory-wizard__repeater-row";
          row.setAttribute("data-wizard-task-row", String(index));
          header.className = "uaix-memory-wizard__repeater-row-header";
          title.textContent = s.uiFormat("Task {number}", { number: index + 1 });
          actions.append(
            createRepeaterAction("Move up", "up", index, "task"),
            createRepeaterAction("Move down", "down", index, "task"),
            createRepeaterAction("Remove", "remove", index, "task")
          );
          header.append(title, actions);
          fields.className = s.wizardStrings[86];

          definitions.forEach(function (definition) {
            const control = createRepeaterField(definition[0], record[definition[1]], definition[1], definition[2]);
            control.input.setAttribute("data-wizard-task-field", definition[1]);
            control.input.setAttribute("data-wizard-task-index", String(index));
            bindRepeaterInput(control.input, function (value) {
              s.updateTaskRecord(index, definition[1], value);
            });
            fields.appendChild(control.label);
          });

          row.append(header, fields);
          s.workAllocationNode.appendChild(row);
        });
      }

  function renderMultiAgentConfiguration() {
        const enabled = s.multiAgentWorkloadEnabled();
        const surfaces = s.requiredSurfacesForWorkload();

        s.seedMultiAgentDefaults();
        s.setJsonArrayField("multi_agent_declared_surfaces_json", surfaces);

        s.multiAgentPanels.forEach(function (panel) {
          panel.hidden = !enabled;
          panel.setAttribute("aria-hidden", enabled ? "false" : "true");
        });

        if (s.npcFieldsNode) {
          s.npcFieldsNode.hidden = !s.npcWorkloadEnabled();
        }

        if (s.swarmFieldsNode) {
          s.swarmFieldsNode.hidden = !s.swarmRuntimeEnabled();
        }

        if (s.multiAgentSurfaceList) {
          s.multiAgentSurfaceList.textContent = "";
          surfaces.forEach(function (surface) {
            const item = document.createElement("li");
            item.textContent = s.surfaceLabel(surface);
            s.multiAgentSurfaceList.appendChild(item);
          });
        }

        renderAgentRoster();
        renderWorkAllocation();
      }

  function currentStepPanel(step) {
        return s.root.querySelector('[data-wizard-step="' + String(step || s.activeStep) + '"]');
      }

  function fieldLabel(node) {
        let label = node.closest("label");
        let text = "";

        if (label) {
          text = label.querySelector("span") ? label.querySelector("span").textContent : label.textContent;
        } else if (node.id) {
          label = s.root.querySelector('label[for="' + node.id + '"]');
          text = label ? label.textContent : "";
        }

        return s.oneLine(text, "This field");
      }

  function fieldError(node) {
        const value = s.oneLine(node.value);
        const label = fieldLabel(node);
        const min = parseInt(node.getAttribute("data-wizard-min") || "0", 10);
        const max = parseInt(node.getAttribute("data-wizard-max") || "0", 10);

        if (node.hasAttribute("data-wizard-required") && value === "") {
          return s.uiFormat("{label} is required.", { label: label });
        }

        if (value && min > 0 && value.length < min) {
          return s.uiFormat("{label} must be at least {min} characters.", { label: label, min: min });
        }

        if (value && max > 0 && value.length > max) {
          return s.uiFormat("{label} must be {max} characters or fewer.", { label: label, max: max });
        }

        if (value && node.getAttribute("data-wizard-pattern") === "slug" && !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value)) {
          return s.uiFormat(s.wizardStrings[87], { label: label });
        }

        if (value && node.validity && !node.validity.valid) {
          return s.uiFormat("{label} is not valid.", { label: label });
        }

        return "";
      }

  function clearErrors() {
        s.root.querySelectorAll("[aria-invalid]").forEach(function (node) {
          node.removeAttribute("aria-invalid");
        });

        if (s.errorSummary) {
          s.errorSummary.hidden = true;
        }

        if (s.errorList) {
          s.errorList.textContent = "";
        }
      }

  function showErrors(errors) {
        if (!s.errorSummary || !s.errorList) {
          return;
        }

        s.errorList.textContent = "";
        errors.forEach(function (item) {
          const row = document.createElement("li");
          const link = document.createElement("a");

          if (!item.node.id) {
            item.node.id = s.wizardNextFieldId();
          }

          item.node.setAttribute("aria-invalid", "true");
          link.href = "#" + item.node.id;
          link.textContent = item.message;
          link.addEventListener("click", function (event) {
            event.preventDefault();
            item.node.focus();
          });
          row.appendChild(link);
          s.errorList.appendChild(row);
        });

        s.errorSummary.hidden = errors.length === 0;

        if (errors.length > 0) {
          s.errorSummary.focus();
        }
      }

  function updateStepShell() {
        s.stepPanels.forEach(function (panel) {
          panel.hidden = panel.getAttribute("data-wizard-step") !== String(s.activeStep);
        });

        if (s.form) {
          s.form.hidden = s.activeStep === s.totalSteps;
        }

        s.progressButtons.forEach(function (button) {
          const step = s.stepFromValue(button.getAttribute("data-wizard-goto"));
          const current = step === s.activeStep;

          button.classList.toggle("is-active", current);
          button.classList.toggle("is-complete", step < s.activeStep);
          if (current) {
            button.setAttribute("aria-current", "step");
          } else {
            button.removeAttribute("aria-current");
          }
        });

        if (s.backButton) {
          s.backButton.hidden = s.activeStep === 1;
        }

        if (s.nextButton) {
          s.nextButton.textContent = s.activeStep === s.totalSteps - 1 ? s.uiText("Review and export") : s.uiFormat("Continue to {step}", { step: s.stepTitle(s.activeStep + 1) });
        }

        if (s.backButton && s.activeStep > 1) {
          s.backButton.textContent = s.uiFormat("Back to {step}", { step: s.stepTitle(s.activeStep - 1) });
        }

        if (s.progressMeter) {
          s.progressMeter.setAttribute("aria-valuemax", String(s.totalSteps));
          s.progressMeter.setAttribute("aria-valuenow", String(s.activeStep));
        }

        if (s.progressFill) {
          s.progressFill.setAttribute("data-progress-step", String(s.activeStep));
        }

        s.root.setAttribute("data-wizard-active-step", String(s.activeStep));
      }

  function finishReviewStep(previousStep) {
        const bundle = s.currentBundle();
        s.pendingReviewStep = false;
        s.initialReviewRequested = false;
        if (s.nextButton) {
          s.nextButton.disabled = false;
        }
        s.activeStep = s.totalSteps;
        s.reviewSignature = "";
        s.reviewSignatureGeneration = -1;
        clearErrors();
        updateStepShell();
        render();
        s.markReviewCurrent(bundle);
        if (s.totalSteps > previousStep) {
          s.trackEvent("step_completed", {
            completed_step: previousStep,
            completed_step_slug: s.stepSlug(previousStep)
          });
        }
        s.trackEvent("wizard_completed", { reached_review: true });
        if (window.history && window.history.replaceState) {
          window.history.replaceState(null, "", s.wizardStepUrl(s.activeStep));
        }
        status("Review outputs before export");
      }

  function requestReviewStep(skipValidation, previousStep) {
        if ("catalog-ready" !== s.payloadState) {
          s.initialReviewRequested = true;
          s.activeStep = Math.min(s.activeStep, s.totalSteps - 1);
          updateStepShell();
          status("Loading Wizard configuration");
          s.loadCompletePayload();
          return;
        }
        if (!skipValidation && !s.validateBeforeReview()) {
          return;
        }
        const bundle = s.currentBundle();
        if (!bundle) {
          status("No bundles available");
          return;
        }
        const expectedKey = s.bundlePayloadKey(bundle);
        const requestId = ++s.bundleRequestId;
        s.pendingReviewStep = true;
        s.initialReviewRequested = true;
        s.activeStep = s.totalSteps - 1;
        updateStepShell();
        if (s.nextButton) {
          s.nextButton.disabled = true;
        }
        setReviewExportsDisabled(true);
        s.root.setAttribute("data-wizard-review-state", "hydrating");
        status("Loading selected file templates");
        s.loadBundlePayload(bundle).then(function () {
          if (!s.pendingReviewStep || requestId !== s.bundleRequestId) {
            return;
          }
          const selected = s.currentBundle();
          if (!selected || s.bundlePayloadKey(selected) !== expectedKey) {
            requestReviewStep(true, previousStep);
            return;
          }
          if (!s.bundlePayloadReady(selected)) {
            throw new Error("Wizard bundle payload was not committed");
          }
          s.root.setAttribute("data-wizard-review-state", "ready");
          finishReviewStep(previousStep);
        }).catch(function () {
          if (requestId !== s.bundleRequestId) {
            return;
          }
          s.pendingReviewStep = false;
          s.initialReviewRequested = false;
          if (s.nextButton) {
            s.nextButton.disabled = false;
          }
          setReviewExportsDisabled(true);
          s.root.setAttribute("data-wizard-review-state", "error");
          starterFallbackStatus("Selected file templates unavailable.", s.currentBundle());
        });
      }

  function warmReviewBundle() {
        const bundle = s.currentBundle();
        if ("catalog-ready" !== s.payloadState || s.activeStep !== s.totalSteps - 1 || !bundle) {
          return;
        }
        s.loadBundlePayload(bundle).catch(function () {
          return undefined;
        });
      }

  function goToStep(step, skipValidation) {
        const target = s.stepFromValue(step);
        const previousStep = s.activeStep;

        if (!skipValidation && target > s.activeStep && s.activeStep < s.totalSteps && !s.validateStep(s.activeStep, true)) {
          return;
        }
        if (target === s.totalSteps) {
          if (!s.validateBeforeReview()) {
            return;
          }
          requestReviewStep(true, previousStep);
          return;
        }

        if (s.pendingReviewStep || s.initialReviewRequested) {
          s.pendingReviewStep = false;
          s.initialReviewRequested = false;
          s.bundleRequestId += 1;
          if (s.nextButton) {
            s.nextButton.disabled = false;
          }
        }
        s.activeStep = target;
        if (target > previousStep) {
          s.trackEvent("step_completed", {
            completed_step: previousStep,
            completed_step_slug: s.stepSlug(previousStep)
          });
        }
        clearErrors();
        updateStepShell();
        render();
        if (window.history && window.history.replaceState) {
          window.history.replaceState(null, "", s.wizardStepUrl(s.activeStep));
        }
        status(s.uiFormat("Step {current} of {total}", { current: s.activeStep, total: s.totalSteps }));
      }

  function renderSetupUrlComposer() {
        const url = s.setupModeUpdateUrl();

        if (s.setupUrlField) {
          s.setupUrlField.value = url;
        }
        if (s.setupUrlStatus && !s.setupUrlStatus.textContent) {
          s.setupUrlStatus.textContent = "";
        }
      }

  function renderPickupStatus(message) {
        if (s.pickupStatus) {
          s.pickupStatus.textContent = s.uiPhrase(message || "");
        }
      }

  function attachFieldHelp() {
        s.root.querySelectorAll("[data-wizard-field]").forEach(function (node) {
          const name = node.getAttribute("data-wizard-field");
          const text = s.fieldHelpText(name);
          const label = node.closest("label");

          if (!text || !label || label.querySelector("[data-wizard-field-help]")) {
            return;
          }

          if (!node.id) {
            node.id = "uaix-memory-wizard-field-" + name.replace(/[^a-z0-9_-]/gi, "-");
          }

          const id = node.id + "-help";
          const help = document.createElement("small");
          help.className = "uaix-memory-wizard__field-help";
          help.id = id;
          help.setAttribute("data-wizard-field-help", name);
          help.textContent = text;
          node.setAttribute("aria-describedby", s.oneLine((node.getAttribute("aria-describedby") || "") + " " + id));
          label.appendChild(help);
        });
      }

  function renderNudges() {

        s.currentNudges = s.nudgeSuggestions();
        const signature = JSON.stringify(s.currentNudges);

        if (signature !== s.lastNudgeSignature) {
          s.lastNudgeSignature = signature;
          if (s.currentNudges.length > 0) {
            s.nudgeLog.push({
              at: s.wizardNowIso(),
              step: s.activeStep,
              count: s.currentNudges.length,
              issues: s.currentNudges.map(function (item) {
                return item.issue;
              })
            });
            s.nudgeLog = s.nudgeLog.slice(-30);
          }
        }

        if (!s.nudgesNode) {
          return;
        }

        s.nudgesNode.textContent = "";
        const title = document.createElement("strong");
        const body = document.createElement("p");
        title.textContent = s.uiText("Prompt nudges");
        body.textContent = s.currentNudges.length > 0 ? s.uiText(s.wizardStrings[300]) : s.uiText(s.wizardStrings[301]);
        s.nudgesNode.append(title, body);

        if (s.currentNudges.length > 0) {
          const list = document.createElement("ul");
          s.currentNudges.forEach(function (item) {
            const row = document.createElement("li");
            const strong = document.createElement("strong");
            const small = document.createElement("small");
            strong.textContent = s.uiPhrase(item.issue + ": " + item.suggestion);
            small.textContent = s.uiPhrase(item.alternative);
            row.append(strong, small);
            list.appendChild(row);
          });
          s.nudgesNode.appendChild(list);
        }
      }

  function renderReviewState(bundle) {

        if (!s.reviewState) {
          return;
        }

        if (s.activeStep !== s.totalSteps) {
          s.reviewState.hidden = true;
          return;
        }

        if (!s.reviewSignature) {
          s.reviewState.hidden = true;
          return;
        }

        const stale = s.reviewIsStale(bundle || s.currentBundle());
        const strong = document.createElement("strong");
        const small = document.createElement("small");

        s.reviewState.hidden = false;
        s.reviewState.classList.toggle("is-stale", stale);
        s.reviewState.textContent = "";
        strong.textContent = stale ? s.uiText("Review changed") : s.uiText("Review current");
        small.textContent = stale ?
          s.uiText(s.wizardStrings[302]) :
          s.uiText(s.wizardStrings[303]);
        s.reviewState.append(strong, small);
      }

  function renderSetupModes() {
        if ("catalog-ready" !== s.payloadState) {
          return;
        }
        const setupModes = Array.isArray(s.payload.setup_modes) ? s.payload.setup_modes.filter(function (mode) {
          return mode && !s.isComposableSetupMode(mode);
        }) : [];

        if (!s.setupModesNode || s.setupModesNode.children.length > 0 || setupModes.length === 0) {
          return;
        }

        setupModes.forEach(function (mode) {
          const button = document.createElement("button");
          const label = document.createElement("span");
          const title = document.createElement("strong");
          const detail = document.createElement("small");

          button.type = "button";
          button.className = "uaix-memory-wizard__setup-mode";
          button.setAttribute("data-wizard-setup-mode", mode.id || "");
          label.textContent = s.uiPhrase(mode.label || "Setup");
          title.textContent = s.uiPhrase(mode.title || "");
          detail.textContent = s.uiPhrase(mode.description || "");
          button.append(label, title, detail);

          button.addEventListener("click", function () {
            s.applySetupMode(mode, true, true);
          });

          s.setupModesNode.appendChild(button);
        });
      }

  function updateSetupModeState() {
        if (!s.setupModesNode) {
          return;
        }

        s.setupModesNode.querySelectorAll("[data-wizard-setup-mode]").forEach(function (button) {
          const isActive = s.activeSetupModeId && button.getAttribute("data-wizard-setup-mode") === s.activeSetupModeId;
          button.classList.toggle("is-active", !!isActive);
          button.setAttribute("aria-pressed", isActive ? "true" : "false");
        });
      }

  function renderGoals() {
        if ("catalog-ready" !== s.payloadState) {
          return;
        }
        const goals = Array.isArray(s.payload.goals) ? s.payload.goals : [];

        if (!s.goalsNode || s.goalsNode.children.length > 0 || goals.length === 0) {
          return;
        }

        goals.forEach(function (goal) {
          const button = document.createElement("button");
          const label = document.createElement("span");
          const title = document.createElement("strong");
          const detail = document.createElement("small");

          button.type = "button";
          button.className = "uaix-memory-wizard__goal";
          button.setAttribute("data-wizard-goal", goal.id || "");
          label.textContent = s.uiPhrase(goal.label || "Path");
          title.textContent = s.uiPhrase(goal.title || "");
          detail.textContent = s.uiPhrase(goal.description || "");
          button.append(label, title, detail);

          button.addEventListener("click", function () {
            s.invalidateReview();
            s.activeGoalId = goal.id || "";

            if (!s.setupModeWasChosen) {
              s.activeSetupModeId = "";
            }

            if (goal.bundle) {
              s.setPresetValue(goal.bundle);
            }

            s.setFieldValue("audience", goal.audience);
            s.setFieldValue("sensitivity", goal.sensitivity);
            s.setFieldValue("refresh_cadence", goal.refresh_cadence);
            s.setFieldValue("deck_scope", goal.deck_scope);
            s.setFieldValue("target_environment", goal.target_environment);
            s.setFieldValue("collaboration_model", goal.collaboration_model);
            s.setFieldValue("memory_architecture", goal.memory_architecture);
            s.setFieldValue("long_term_memory_storage_mode", goal.long_term_memory_storage_mode || (goal.include_llm_wiki_plan ? "llm_wiki" : "none"));
            s.setFieldValue("workspace_setup", goal.workspace_setup);
            s.setFieldValue("workspace_uai_path", goal.workspace_uai_path);
            s.setFieldValue("workspace_target_policy", goal.workspace_target_policy);
            s.setFieldValue("workspace_site_registry", goal.workspace_site_registry);
            s.setFieldValue("project_scope", goal.project_scope);
            s.setFieldValue("unit_test_policy", goal.unit_test_policy);
            s.setFieldValue("integration_test_policy", goal.integration_test_policy);
            s.setFieldValue("test_run_timing", goal.test_run_timing);
            s.setFieldValue("deployment_strategy", goal.deployment_strategy);
            s.setFieldValue("code_review_strategy", goal.code_review_strategy);
            s.setFieldValue("release_gate", goal.release_gate);
            s.setFieldValue("memory_update_policy", goal.memory_update_policy);
            s.setFieldValue("source_authority_policy", goal.source_authority_policy);
            s.setFieldValue("change_risk_level", goal.change_risk_level);
            s.setFieldValue("conflict_resolution_policy", goal.conflict_resolution_policy);
            s.setFieldValue("evidence_record_path", goal.evidence_record_path);
            s.setFieldValue("memory_update_targets", goal.memory_update_targets);
            s.setFieldValue("rollback_strategy", goal.rollback_strategy);
            s.setFieldValue("environment_discovery_prompt", goal.environment_discovery_prompt);
            s.setFieldValue("next_actor", goal.next_actor);
            s.setFieldValue("first_task", goal.first_task);
            s.setFieldValue("success_evidence", goal.success_evidence);
            s.setFieldValue("trust_boundary", goal.trust_boundary);
            s.setCheckValue("include_stack_overlay", !!goal.include_stack_overlay);
            s.setCheckValue("require_human_review", !!goal.require_human_review);
            s.setCheckValue("require_redaction", !!goal.require_redaction);
            s.setCheckValue("require_checksum_review", !!goal.require_checksum_review);
            s.setCheckValue("require_source_links", !!goal.require_source_links);
            s.setCheckValue("include_agent_file_handoff", !!goal.include_agent_file_handoff);
            s.setCheckValue("include_llm_wiki_plan", !!goal.include_llm_wiki_plan);
            s.setFieldValue("llm_wiki_system", goal.llm_wiki_system);
            s.setFieldValue("llm_wiki_strategy", goal.llm_wiki_strategy);
            s.setFieldValue("llm_wiki_root_path", goal.llm_wiki_root_path);
            s.setFieldValue("llm_wiki_index_path", goal.llm_wiki_index_path);
            s.setFieldValue("llm_wiki_coding_standards_path", goal.llm_wiki_coding_standards_path);
            s.setFieldValue("llm_wiki_entity_pattern", goal.llm_wiki_entity_pattern);
            s.setFieldValue("llm_wiki_log_pattern", goal.llm_wiki_log_pattern);
            s.setFieldValue("llm_wiki_steward", goal.llm_wiki_steward);
            s.setFieldValue("llm_wiki_source_collection", goal.llm_wiki_source_collection);
            s.setFieldValue("llm_wiki_update_policy", goal.llm_wiki_update_policy);
            s.setFieldValue("llm_wiki_archive_target", goal.llm_wiki_archive_target);
            s.setFieldValue("llm_wiki_evidence_log", goal.llm_wiki_evidence_log);
            s.setFieldValue("llm_wiki_promotion_targets", goal.llm_wiki_promotion_targets);
            s.setFieldValue("llm_wiki_source_boundary", goal.llm_wiki_source_boundary);
            s.setFieldValue("llm_wiki_workspace_strategy", goal.llm_wiki_workspace_strategy);
            s.setFieldValue("llm_wiki_workspace_interaction", goal.llm_wiki_workspace_interaction);
            s.enforceChosenSetupModeExtras();
            s.setOutputMode(goal.output_mode || "copy");
            render();
            s.scheduleDraftSave();
            status(s.uiFormat("Path applied: {label}", { label: s.uiPhrase(goal.label || s.displayTitle(goal.id)) }));
          });

          s.goalsNode.appendChild(button);
        });
      }

  function updateGoalState() {
        if (!s.goalsNode) {
          return;
        }

        s.goalsNode.querySelectorAll("[data-wizard-goal]").forEach(function (button) {
          const isActive = s.activeGoalId && button.getAttribute("data-wizard-goal") === s.activeGoalId;
          button.classList.toggle("is-active", !!isActive);
          button.setAttribute("aria-pressed", isActive ? "true" : "false");
        });
      }

  function buildLivePreviewContent(bundle, overlay) {
  const overlayContent = JSON.stringify(overlay, null, 2) + "\n";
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
        const nextRecursivePrompt = s.nextRecursivePromptText(bundle, overlay);
        const progress = s.progressText(bundle, overlay);
        const memoryMaintenance = s.memoryMaintenanceText(bundle, overlay);
        const identity = s.identityText(bundle, overlay);
        const worldContext = s.worldContextText(bundle, overlay);
        const totem = s.totemText(bundle, overlay);
        const taboo = s.tabooText(bundle, overlay);
        const talisman = s.talismanText(bundle, overlay);
        const manifest = s.manifestText(bundle, overlay);
        const jsonld = s.jsonLdGraphText(bundle, overlay);
        const llms = s.llmsText(bundle, overlay);
        const llmsFull = s.llmsFullText(bundle, overlay);
        const followGoalJson = overlay.follow_goal && overlay.follow_goal.enabled ? s.followGoalJsonText(bundle, overlay) : "";
        const hierarchicalGoalMemory = overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? s.hierarchicalGoalMemoryText(bundle, overlay) : "";
        const hierarchicalGoalMemoryJson = overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? s.hierarchicalGoalMemoryJsonText(bundle, overlay) : "";
        const dtmiPolicy = s.dtmiPolicyText(bundle, overlay);
        const generatedNames = s.generatedFileNames(overlay);
        const hotMemoryRepairReport = JSON.stringify(s.hotMemoryDateRepairReport(s.generatedFiles(bundle).concat(bundle.files || [])), null, 2) + "\n";

        return {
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
          nextRecursivePrompt: nextRecursivePrompt,
          progress: progress,
          memoryMaintenance: memoryMaintenance,
          identity: identity,
          worldContext: worldContext,
          totem: totem,
          taboo: taboo,
          talisman: talisman,
          manifest: manifest,
          jsonld: jsonld,
          llms: llms,
          llmsFull: llmsFull,
          followGoalJson: followGoalJson,
          hierarchicalGoalMemory: hierarchicalGoalMemory,
          hierarchicalGoalMemoryJson: hierarchicalGoalMemoryJson,
          dtmiPolicy: dtmiPolicy,
          generatedNames: generatedNames,
          hotMemoryRepairReport: hotMemoryRepairReport
        };
      }

  function buildLivePreviewCoreOptions(bundle, overlay, livePreviewContent) {
        const {
          startupPacket, progress, agentPickup, memoryMaintenance, identity, worldContext,
          totem, taboo, talisman, codingStandards, architecture, nextRecursivePrompt,
          systemProfile, receiverBrief, dtmiPolicy, generatedNames
        } = livePreviewContent;

        return [{
          id: "startup-packet",
          label: "Startup packet",
          path: ".uai/startup-packet.uai",
          source: "generated:startup-packet@2",
          content: startupPacket,
          enabled: true
        }, {
          id: "progress",
          label: "Progress",
          path: ".uai/progress.uai",
          source: "generated:progress@1",
          content: progress,
          enabled: true
        }, {
          id: "agent-pickup",
          label: "Agent pickup",
          path: s.agentPickupPath(),
          source: "generated:agent-pickup@1",
          content: agentPickup,
          enabled: true
        }, {
          id: "memory-maintenance",
          label: "Memory maintenance",
          path: s.memoryMaintenancePath(),
          source: "generated:memory-maintenance@1",
          content: memoryMaintenance,
          enabled: true
        }, {
          id: "identity",
          label: "Identity",
          path: s.identityFilePath(),
          source: "generated:identity@2",
          content: identity,
          enabled: true
        }, {
          id: "world-context",
          label: "World context",
          path: s.worldContextFilePath(),
          source: "generated:world-context@2",
          content: worldContext,
          enabled: true
        }, {
          id: "totem",
          label: "Totem",
          path: s.safetyAnchorTotemPath(),
          source: "generated:totem@2",
          content: totem,
          enabled: generatedNames.indexOf(s.safetyAnchorTotemPath()) !== -1
        }, {
          id: "taboo",
          label: "Taboo",
          path: s.safetyAnchorTabooPath(),
          source: "generated:taboo@2",
          content: taboo,
          enabled: generatedNames.indexOf(s.safetyAnchorTabooPath()) !== -1
        }, {
          id: "talisman",
          label: "Talisman",
          path: s.safetyAnchorTalismanPath(),
          source: "generated:talisman@2",
          content: talisman,
          enabled: generatedNames.indexOf(s.safetyAnchorTalismanPath()) !== -1
        }, {
          id: "coding-standards",
          label: "Coding standards",
          path: ".uai/coding-standards.uai",
          source: "generated:coding-standards@2",
          content: codingStandards,
          enabled: generatedNames.indexOf(".uai/coding-standards.uai") !== -1
        }, {
          id: "architecture",
          label: "Architecture",
          path: ".uai/architecture.uai",
          source: "generated:architecture@1",
          content: architecture,
          enabled: generatedNames.indexOf(".uai/architecture.uai") !== -1
        }, {
          id: "next-recursive-prompt",
          label: "Next recursive prompt",
          path: s.nextRecursivePromptPath(),
          source: "generated:next-recursive-prompt@1",
          content: nextRecursivePrompt,
          enabled: generatedNames.indexOf(s.nextRecursivePromptPath()) !== -1
        }, {
          id: "system-profile",
          label: "System profile",
          path: ".uai/system-profile.uai",
          source: "generated:system-profile@2",
          content: systemProfile,
          enabled: true
        }, {
          id: "receiver-brief",
          label: "Receiver brief",
          path: ".uai/receiver-brief.uai",
          source: "generated:receiver-brief@2",
          content: receiverBrief,
          enabled: true
        }, {
          id: "assistant-profile",
          label: "Assistant profile",
          path: ".uai/assistant-profile.uai",
          source: "generated:assistant-memory@1",
          content: s.assistantMemoryFileText(".uai/assistant-profile.uai", bundle, overlay),
          enabled: true
        }, {
          id: "relationship-boundary",
          label: "Relationship",
          path: ".uai/relationship-boundary.uai",
          source: "generated:assistant-memory@1",
          content: s.assistantMemoryFileText(".uai/relationship-boundary.uai", bundle, overlay),
          enabled: true
        }, {
          id: "privacy-boundary",
          label: "Privacy",
          path: ".uai/privacy-boundary.uai",
          source: "generated:assistant-memory@1",
          content: s.assistantMemoryFileText(".uai/privacy-boundary.uai", bundle, overlay),
          enabled: true
        }, {
          id: "memory-update-rules",
          label: "Memory rules",
          path: ".uai/memory-update-rules.uai",
          source: "generated:assistant-memory@1",
          content: s.assistantMemoryFileText(".uai/memory-update-rules.uai", bundle, overlay),
          enabled: true
        }, {
          id: "tool-permissions",
          label: "Tool permissions",
          path: ".uai/tool-permissions.uai",
          source: "generated:assistant-memory@1",
          content: s.assistantMemoryFileText(".uai/tool-permissions.uai", bundle, overlay),
          enabled: true
        }, {
          id: "public-facing-boundary",
          label: "Public boundary",
          path: ".uai/public-facing-boundary.uai",
          source: "generated:assistant-memory@1",
          content: s.assistantMemoryFileText(".uai/public-facing-boundary.uai", bundle, overlay),
          enabled: true
        }, {
          id: "dtmi-policy",
          label: "DTMI policy",
          path: ".uai/dtmi-memory-policy.uai",
          source: "generated:dtmi-policy@2",
          content: dtmiPolicy,
          enabled: true
        }];
      }

  function buildLivePreviewCollaborationOptions(overlay, livePreviewContent) {
        const {
          agentFileHandoffPlan, intakeOutcomeLedger, llmPlan, agentIdentity, communicationRules, meetingPacket,
          relayPacket, memoryProposalRules, finalReportTemplate, capabilityStatement, idempotencyPolicy, correlationPolicy,
          handoffPolicy, blockerPolicy, conformanceSummary
        } = livePreviewContent;

        return [{
          id: "agent-file-handoff-plan",
          label: "File Handoff plan",
          path: ".uai/file-handoff.uai",
          source: "generated:agent-file-handoff-plan@2",
          content: agentFileHandoffPlan || s.wizardStrings[1739],
          enabled: !!(overlay.agent_file_handoff && overlay.agent_file_handoff.enabled)
        }, {
          id: "intake-outcome-ledger",
          label: "Intake ledger",
          path: ".uai/intake-outcome-ledger.uai",
          source: "generated:intake-outcome-ledger@2",
          content: intakeOutcomeLedger || s.intakeOutcomeLedgerPreview(overlay),
          enabled: !!(overlay.agent_file_handoff && overlay.agent_file_handoff.enabled)
        }, {
          id: "long-term-memory-ledger",
          label: "Long-term pointer ledger",
          path: ".uai/long-term-memory.uai",
          source: "generated:long-term-pointer-ledger@1",
          content: llmPlan || s.wizardStrings[1740],
          enabled: !!(overlay.long_term_memory && overlay.long_term_memory.enabled)
        }, {
          id: "agent-identity",
          label: "Agent identity",
          path: ".uai/agent-identity.uai",
          source: "generated:agent-identity@2",
          content: agentIdentity || s.wizardStrings[1741],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "communication-rules",
          label: "Communication rules",
          path: ".uai/communication-rules.uai",
          source: "generated:communication-rules@2",
          content: communicationRules || s.wizardStrings[1742],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "meeting-packet",
          label: "Meeting packet",
          path: ".uai/meeting-packet.uai",
          source: "generated:meeting-packet@2",
          content: meetingPacket || s.wizardStrings[1743],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "relay-packet",
          label: "Relay packet",
          path: ".uai/relay-packet.uai",
          source: "generated:relay-packet@2",
          content: relayPacket || s.wizardStrings[1744],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "memory-proposal-rules",
          label: "Memory proposal",
          path: ".uai/memory-proposal-rules.uai",
          source: "generated:memory-proposal-rules@2",
          content: memoryProposalRules || s.wizardStrings[1745],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "final-report-template",
          label: "Final report",
          path: ".uai/final-report-template.uai",
          source: "generated:final-report-template@2",
          content: finalReportTemplate || s.wizardStrings[1746],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "capability-statement",
          label: "Capability",
          path: ".uai/capability-statement.uai",
          source: "generated:capability-statement@2",
          content: capabilityStatement || s.wizardStrings[1747],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "idempotency-policy",
          label: "Idempotency",
          path: ".uai/idempotency-policy.uai",
          source: "generated:idempotency-policy@2",
          content: idempotencyPolicy || s.wizardStrings[1748],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "correlation-policy",
          label: "Correlation",
          path: ".uai/correlation-policy.uai",
          source: "generated:correlation-policy@2",
          content: correlationPolicy || s.wizardStrings[1749],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "handoff-policy",
          label: "Handoff",
          path: ".uai/handoff-policy.uai",
          source: "generated:handoff-policy@2",
          content: handoffPolicy || s.wizardStrings[1750],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "blocker-policy",
          label: "Blocker",
          path: ".uai/blocker-policy.uai",
          source: "generated:blocker-policy@2",
          content: blockerPolicy || s.wizardStrings[1751],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }, {
          id: "conformance-summary",
          label: "Conformance",
          path: ".uai/conformance-summary.uai",
          source: "generated:conformance-summary@2",
          content: conformanceSummary || s.wizardStrings[1752],
          enabled: !!(overlay.agent_communication && overlay.agent_communication.enabled)
        }];
      }

  function buildLivePreviewCapabilityOptions(overlay, livePreviewContent) {
        const {
          uaixCapabilities, uaixDiscovery, agentExecutability, capabilityProfile, fallbackNotes, trustEvidencePolicy,
          agentConsentBoundaries, capabilityHandoffTemplate, capabilityMemoryProposalTemplate, capabilityFinalReportTemplate
        } = livePreviewContent;

        return [{
          id: "uaix-capabilities",
          label: "Capabilities",
          path: ".uai/uaix-capabilities.json",
          source: "generated:capability-adaptive-capabilities@2",
          content: uaixCapabilities || s.wizardStrings[1753],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "uaix-discovery",
          label: "Discovery",
          path: ".uai/uaix-discovery.json",
          source: "generated:capability-adaptive-discovery@2",
          content: uaixDiscovery || s.wizardStrings[1754],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "agent-executability-matrix",
          label: "Executability",
          path: ".uai/agent-executability-matrix.json",
          source: "generated:agent-executability-matrix@2",
          content: agentExecutability || s.wizardStrings[1755],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "capability-profile",
          label: "Capability profile",
          path: ".uai/capability-profile.uai",
          source: "generated:capability-adaptive-profile@2",
          content: capabilityProfile || s.wizardStrings[1756],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "fallback-notes",
          label: "Fallbacks",
          path: ".uai/fallback-notes.uai",
          source: "generated:capability-adaptive-fallbacks@2",
          content: fallbackNotes || s.wizardStrings[1757],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "trust-evidence-policy",
          label: "Trust evidence",
          path: ".uai/trust-evidence-policy.uai",
          source: s.wizardStrings[1735],
          content: trustEvidencePolicy || s.wizardStrings[1758],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "agent-consent-boundaries",
          label: "Consent",
          path: ".uai/agent-consent-boundaries.uai",
          source: "generated:capability-adaptive-consent@2",
          content: agentConsentBoundaries || s.wizardStrings[1759],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "capability-handoff-template",
          label: "Capability handoff",
          path: ".uai/handoff-template.uai",
          source: s.wizardStrings[1736],
          content: capabilityHandoffTemplate || s.wizardStrings[1760],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "capability-memory-proposal-template",
          label: "Capability memory",
          path: ".uai/memory-proposal-template.uai",
          source: s.wizardStrings[1737],
          content: capabilityMemoryProposalTemplate || s.wizardStrings[1761],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }, {
          id: "capability-final-report-template",
          label: "Capability report",
          path: ".uai/capability-final-report-template.uai",
          source: s.wizardStrings[1738],
          content: capabilityFinalReportTemplate || s.wizardStrings[1762],
          enabled: !!(overlay.capability_adaptive && overlay.capability_adaptive.enabled)
        }];
      }

  function buildLivePreviewExportOptions(overlay, livePreviewContent) {
        const {
          llms, llmsFull, followGoalJson, hierarchicalGoalMemory, hierarchicalGoalMemoryJson, jsonld,
          manifest, overlayContent, hotMemoryRepairReport
        } = livePreviewContent;

        return [{
          id: "llms",
          label: "llms.uai",
          path: ".uai/exports/llms.uai",
          source: "generated:llms-uai@2",
          content: llms,
          enabled: true
        }, {
          id: "llms-full",
          label: "llms-full.uai",
          path: ".uai/exports/llms-full.uai",
          source: "generated:llms-full-uai@2",
          content: llmsFull,
          enabled: true
        }, {
          id: "follow-goal",
          label: "Follow Goal",
          path: ".uai/exports/follow-goal.json",
          source: "generated:follow-goal@1",
          content: followGoalJson || "{\n  \"enabled\": false\n}\n",
          enabled: !!(overlay.follow_goal && overlay.follow_goal.enabled && overlay.follow_goal.generated_file)
        }, {
          id: "hierarchical-goal-memory",
          label: "Hierarchical Goal Memory",
          path: ".uai/hierarchical-goal-memory.uai",
          source: "generated:hierarchical-goal-memory@1",
          content: hierarchicalGoalMemory || s.wizardStrings[1763],
          enabled: !!(overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled)
        }, {
          id: "hierarchical-goal-memory-json",
          label: "Goal memory JSON",
          path: ".uai/exports/hierarchical-goal-memory.json",
          source: "generated:hierarchical-goal-memory@1",
          content: hierarchicalGoalMemoryJson || "{\n  \"enabled\": false\n}\n",
          enabled: !!(overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled)
        }, {
          id: "jsonld-graph",
          label: "JSON-LD graph",
          path: ".uai/exports/knowledge-graph.json",
          source: "generated:jsonld-graph@2",
          content: jsonld,
          enabled: true
        }, {
          id: "manifest",
          label: "Manifest",
          path: ".uai/exports/manifest.json",
          source: "generated:manifest@2",
          content: manifest,
          enabled: true
        }, {
          id: "overlay-json",
          label: "Overlay JSON",
          path: ".uai/exports/manifest-overlay.json",
          source: "generated:wizard-overlay@2",
          content: overlayContent,
          enabled: true
        }, {
          id: "hot-memory-repair-report",
          label: "Hot memory repair",
          path: "reports/hot-uai-date-repair-report.json",
          source: "generated:hot-memory-date-repair@1",
          content: hotMemoryRepairReport,
          enabled: true
        }];
      }

  function livePreviewOptions(bundle, overlay) {


              const livePreviewContent = buildLivePreviewContent(bundle, overlay);
        const { generatedNames } = livePreviewContent;
        const options = buildLivePreviewCoreOptions(bundle, overlay, livePreviewContent).concat(
          buildLivePreviewCollaborationOptions(overlay, livePreviewContent),
          buildLivePreviewCapabilityOptions(overlay, livePreviewContent),
          buildLivePreviewExportOptions(overlay, livePreviewContent)
        );

        return options.map(function (option) {
          if (option && option.path) {
            option.enabled = !!option.enabled && generatedNames.indexOf(option.path) !== -1;
            if (!option.enabled && !option.disabled_title) {
              option.disabled_title = s.uiText(s.wizardStrings[1764]);
            }
          }

          return option;
        });
      }

  function addMetric(label, value, tone) {
        if (!s.liveMetrics) {
          return;
        }

        const item = document.createElement("div");
        const small = document.createElement("span");
        const strong = document.createElement("strong");

        item.className = "uaix-memory-wizard__metric";
        if (tone) {
          item.classList.add("is-" + tone);
        }
        small.textContent = label;
        strong.textContent = value;
        item.append(small, strong);
        s.liveMetrics.appendChild(item);
      }

  function renderLivePreview(bundle) {
        if (!bundle || !s.livePreview) {
          return;
        }

        if (s.activeStep !== s.totalSteps) {
          return;
        }

        const overlay = s.buildOverlay(bundle);
        const scope = s.deckScope();
        const generated = s.generatedFiles(bundle);
        const canonical = s.decoratedCanonicalFiles(bundle, overlay);
        const visibleCount = generated.concat(canonical).filter(function (file) {
          return s.isPackageFileEnabled(file) && s.fileMatchesDeckScope(file, scope);
        }).length;
        const warnings = s.buildReadinessItems(bundle).filter(function (item) {
          return "warn" === item.state;
        }).length;
        const options = livePreviewOptions(bundle, overlay);
        const enabledOptions = options.filter(function (item) {
          return item.enabled;
        });
        const selected = enabledOptions.filter(function (item) {
          return item.id === s.activeLivePreviewId;
        })[0] || enabledOptions[0] || options[0];

        if (!selected) {
          return;
        }

        s.activeLivePreviewId = selected.id;
        s.activeLivePreviewText = selected.content || "";

        if (s.liveMetrics) {
          s.liveMetrics.textContent = "";
          addMetric(s.uiText("Generated"), s.uiFormat("{count} files", { count: generated.filter(s.isPackageFileEnabled).length }), "generated");
          addMetric(s.uiText("Visible deck"), s.uiFormat("{count} files", { count: visibleCount }), "visible");
          addMetric(s.uiText("Preview size"), s.uiFormat("{count} bytes", { count: s.byteLength(selected.content) }), "size");
          addMetric(s.uiText("Review"), warnings > 0 ? s.uiFormat("{count} item(s)", { count: warnings }) : s.uiText("Ready"), warnings > 0 ? "warn" : "ready");
        }

        if (s.liveTabs) {
          s.liveTabs.textContent = "";
          options.forEach(function (option) {
            const button = document.createElement("button");

            button.type = "button";
            button.role = "tab";
            button.textContent = s.uiPhrase(option.label);
            button.disabled = !option.enabled;
            button.className = option.id === selected.id ? "is-active" : "";
            button.setAttribute("aria-selected", option.id === selected.id ? "true" : "false");
            button.setAttribute("data-wizard-live-preview-tab", option.id);
            if (!option.enabled) {
              button.title = option.disabled_title || s.uiText(s.wizardStrings[1765]);
            }
            button.addEventListener("click", function () {
              s.activeLivePreviewId = option.id;
              renderLivePreview(bundle);
            });
            s.liveTabs.appendChild(button);
          });
        }

        if (s.livePreviewTitle) {
          s.livePreviewTitle.textContent = selected.path;
        }

        if (s.livePreviewMeta) {
          s.livePreviewMeta.textContent = selected.source + " / " + s.uiFormat("{count} bytes", { count: s.byteLength(selected.content) });
        }

        s.livePreview.textContent = selected.content || "";
      }

  function renderSummary(bundle) {
        if (!s.summary || !bundle) {
          return;
        }

        const overlay = s.buildOverlay(bundle);
        const profile = overlay.operating_profile || {};
        const protocols = overlay.memory_system_protocols || {};
        const workspace = overlay.workspace_coordination || {};
        const standards = overlay.coding_standards_policy || {};
        const multiAgent = overlay.multi_agent_workload || {};
        const generated = s.generatedFiles(bundle);
        const canonical = s.decoratedCanonicalFiles(bundle, overlay);
        const advancedPersonaValidation = s.currentAdvancedPersonaValidation(bundle, overlay, generated, canonical);
        const visibleCount = generated.concat(canonical).filter(function (file) {
          return s.isPackageFileEnabled(file) && s.fileMatchesDeckScope(file, overlay.file_deck_scope);
        }).length;
        const items = [
          ["Preset", s.uiPhrase(bundle.label) + " (" + bundle.id + ")"],
          ["Package family", s.uiPhrase(overlay.package_family_name || s.packageFamilyName(bundle))],
          ["Package", overlay.package_name || s.uiText("(unnamed)")],
          ["Owner", overlay.owner || s.uiText("(not set)")],
          ["Audience", s.displayTitle(overlay.audience)],
          ["Sensitivity", s.displayTitle(overlay.sensitivity)],
          ["Locale", overlay.locale],
          ["Output mode", s.displayTitle(overlay.output_mode)],
          ["Deck scope", s.displayTitle(overlay.file_deck_scope)],
          ["Wizard update URL", overlay.wizard_update_url],
          ["Package target", s.packageTargetLabel(overlay.package_target)],
          ["Installability", overlay.platform_installability && overlay.platform_installability.evidence_required ? s.oneLine(overlay.platform_installability.evidence, s.uiText("Evidence required")) : s.uiText("Memory package only")],
          ["Collaboration", s.displayTitle(profile.collaboration_model)],
          ["Advanced workload", multiAgent.enabled ? s.displayTitle(multiAgent.workload_class) + " / " + (multiAgent.declared_surfaces || []).map(s.surfaceLabel).join(", ") : s.uiText("Not configured")],
          ["Workspace setup", s.displayTitle(workspace.setup || "single-site-uai")],
          ["Workspace coordinator", s.oneLine(workspace.coordinator_path, s.uiText("(not configured)"))],
          ["Memory architecture", s.displayTitle(profile.memory_architecture)],
          ["Project scope", s.displayTitle(profile.project_scope)],
          ["Coding standards", standards.required ? s.codingStandardProfileSummary(standards.selected_profiles || []) : s.uiText(s.wizardStrings[1038])],
          ["Tests", s.displayTitle(profile.unit_test_policy) + " / " + s.displayTitle(profile.integration_test_policy)],
          ["Deployment", s.displayTitle(profile.deployment_strategy)],
          ["Credential inventory", s.CREDENTIAL_INVENTORY_PATH],
          ["Deploy readiness", overlay.deploy_readiness && overlay.deploy_readiness.explicit_request_required ? s.uiText("Explicit request required") : s.uiText("Not configured")],
          ["Live proof selection", overlay.live_proof_selection ? s.uiText(s.wizardStrings[1779]) : s.uiText("Not configured")],
          ["Renderer coverage", overlay.route_renderer_coverage && overlay.route_renderer_coverage.coverage_table_required ? s.uiText("Coverage table required") : s.uiText("Not configured")],
          ["Code review", s.displayTitle(profile.code_review_strategy)],
          ["Source authority", s.displayTitle(protocols.source_authority_policy)],
          ["Memory update", s.displayTitle(protocols.memory_update_policy)],
          ["Change risk", s.displayTitle(protocols.change_risk_level)],
          ["Evidence ledger", s.oneLine(protocols.evidence_record_path, s.uiText("(not set)"))],
          ["Files", s.uiFormat(s.wizardStrings[1780], { visible: visibleCount, canonical: (bundle.files || []).length, generated: generated.filter(s.isPackageFileEnabled).length })],
          ["System profile", ".uai/system-profile.uai"],
          ["Receiver brief", ".uai/receiver-brief.uai"],
          ["Startup packet", ".uai/startup-packet.uai"],
          ["Alternative: Follow Goals", overlay.follow_goal && overlay.follow_goal.enabled ? s.followGoalModeLabel(overlay.follow_goal.mode) + " / " + s.displayTitle(overlay.follow_goal.status || "active") : s.uiText("Not selected")],
          ["Hierarchical Goal Memory", overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled ? s.uiText("Selected; local source-linked folding export") : s.uiText("Not selected")],
          ["JSON-LD graph", ".uai/exports/knowledge-graph.json"],
          ["llms.txt", ".uai/exports/llms.uai"],
          ["ZIP", bundle.filename],
          ["Fingerprint", bundle.fingerprint || s.uiText("(not available)")],
          ["Multi-Agent Communication", overlay.agent_communication && overlay.agent_communication.enabled ? s.uiText(s.wizardStrings[252]) : s.uiText("Out of scope for this package")],
          ["Agent File Handoff", overlay.agent_file_handoff && overlay.agent_file_handoff.enabled ? s.uiText("Required for Agent File Handoff packages") : s.uiText("Out of scope for this package")],
          ["Advanced Persona readiness", overlay.advanced_persona_profile && overlay.advanced_persona_profile.enabled ? s.advancedPersonaReadinessLabel(advancedPersonaValidation) : s.uiText("Out of scope for this package")],
          ["Memory maintenance", s.memoryMaintenancePath()],
          ["Totem, Taboo, and Talisman", s.wizardStrings[1781]],
          ["LLM Wiki", overlay.llm_wiki && overlay.llm_wiki.enabled ? s.uiText("Required for LLM Wiki packages") : s.uiText("Out of scope for this package")],
          ["LLM Wiki coding standards", overlay.llm_wiki && overlay.llm_wiki.enabled ? s.oneLine(overlay.llm_wiki.coding_standards_path, "wiki/coding-standards.md") : s.uiText("Not configured")],
          ["MATM endpoint", overlay.matm_endpoint && overlay.matm_endpoint.enabled ? s.oneLine(overlay.matm_endpoint.update_url, s.uiText("MATM update URL required")) : s.uiText("Not configured")],
          ["Next actor", overlay.next_actor || s.uiText("(not set)")],
          ["Review due", overlay.review_due_date || s.uiText("(not set)")],
          ["Boundary", overlay.trust_boundary_note || bundle.trust_boundary]
        ];

        if (s.packageZipButton) {
          s.packageZipButton.textContent = overlay.advanced_persona_profile && overlay.advanced_persona_profile.enabled
            ? ("activation_ready" === (
              advancedPersonaValidation
              && advancedPersonaValidation.readiness
              && advancedPersonaValidation.readiness.state
            ) ? s.uiText(s.wizardStrings[1782]) : (
              "structurally_valid_scaffold" === (
                advancedPersonaValidation
                && advancedPersonaValidation.readiness
                && advancedPersonaValidation.readiness.state
              ) ? s.uiText("Download Advanced Persona review-scaffold ZIP") : s.uiText("Advanced Persona ZIP blocked")
            ))
            : s.uiText("Download generated ZIP package");
        }

        s.summary.textContent = "";

        items.forEach(function (item) {
          const row = document.createElement("div");
          const term = document.createElement("span");
          const detail = document.createElement("strong");

          term.textContent = s.uiText(item[0]);
          detail.textContent = s.uiPhrase(item[1]);
          row.append(term, detail);
          s.summary.appendChild(row);
        });
      }

  function renderRecommendation(bundle) {
        if (!s.recommendation || !bundle) {
          return;
        }

        const overlay = s.buildOverlay(bundle);
        const profile = overlay.operating_profile || {};
        const protocols = overlay.memory_system_protocols || {};
        const workspace = overlay.workspace_coordination || {};
        const standards = overlay.coding_standards_policy || {};
        const lines = [];
        let advancedPersonaValidation;

        lines.push(s.wizardStrings[1783]);

        if (overlay.advanced_persona_profile && overlay.advanced_persona_profile.enabled) {
          advancedPersonaValidation = s.currentAdvancedPersonaValidation(
            bundle,
            overlay,
            s.generatedFiles(bundle),
            s.decoratedCanonicalFiles(bundle, overlay)
          );
          lines.push(s.advancedPersonaReadinessDetail(advancedPersonaValidation));
          lines.push(s.wizardStrings[1784]);
        }

        if ("external-vendor" === overlay.audience || "restricted" === overlay.sensitivity || "confidential" === overlay.sensitivity) {
          lines.push(s.wizardStrings[1785]);
        }

        if ("ai-agent" === overlay.audience) {
          lines.push(s.wizardStrings[1786]);
        }

        if ("multi-user-team" === profile.collaboration_model || "multi-team-or-vendor" === profile.collaboration_model) {
          lines.push(s.wizardStrings[1787]);
        }

        if ("proof-of-concept" === profile.project_scope) {
          lines.push(s.wizardStrings[1788]);
        }

        if ("maintenance-legacy-system" === profile.project_scope) {
          lines.push(s.wizardStrings[1789]);
        }

        if ("greenfield-enterprise-software" === profile.project_scope) {
          lines.push(s.wizardStrings[1790]);
        }

        if (!standards.required) {
          lines.push(s.wizardStrings[1791]);
        } else if (!standards.selected_profiles || !standards.selected_profiles.length) {
          lines.push(s.wizardStrings[1792]);
        } else {
          lines.push(s.wizardStrings[1793] + s.codingStandardProfileSummary(standards.selected_profiles) + ".");
        }

        if ("not-applicable" === profile.unit_test_policy && "not-applicable" === profile.integration_test_policy) {
          lines.push(s.wizardStrings[1794]);
        }

        if ("no-formal-review" === profile.code_review_strategy && ("multi-user-team" === profile.collaboration_model || "multi-team-or-vendor" === profile.collaboration_model)) {
          lines.push(s.wizardStrings[1795]);
        }

        if ("public-claim-change" === protocols.change_risk_level) {
          lines.push(s.wizardStrings[1796]);
        }

        if (protocols.dreaming_memory_strategy && "none" !== protocols.dreaming_memory_strategy) {
          lines.push(s.wizardStrings[1797]);
        }

        if ("production-impacting" === protocols.change_risk_level || "security-privacy-sensitive" === protocols.change_risk_level) {
          lines.push(s.wizardStrings[1798]);
        }

        if ("wordpress" === overlay.target_environment) {
          lines.push(s.wizardStrings[1799]);
        }

        lines.push(s.wizardStrings[1800]);
        lines.push(s.wizardStrings[1801]);
        lines.push(s.wizardStrings[1802]);
        lines.push(s.wizardStrings[1803]);

        lines.push(s.packageTargetGuidance(overlay.package_target));

        if (s.oneLine(overlay.first_task) === "") {
          lines.push(s.wizardStrings[1804]);
        }

        if ("manifest-only" === overlay.file_deck_scope) {
          lines.push(s.wizardStrings[1805]);
        }

        if (overlay.agent_file_handoff && overlay.agent_file_handoff.enabled) {
          lines.push(s.wizardStrings[1806]);
        }

        if (overlay.agent_communication && overlay.agent_communication.enabled) {
          lines.push(s.wizardStrings[1807]);
        }

        if (overlay.capability_adaptive && overlay.capability_adaptive.enabled) {
          lines.push(s.wizardStrings[1808]);
        }

        if (overlay.follow_goal && overlay.follow_goal.enabled) {
          lines.push(s.wizardStrings[1809] + s.followGoalModeLabel(overlay.follow_goal.mode) + s.wizardStrings[1810]);
        }

        if (overlay.hierarchical_goal_memory && overlay.hierarchical_goal_memory.enabled) {
          lines.push(s.wizardStrings[1811]);
        }

        if (overlay.multi_agent_workload && overlay.multi_agent_workload.enabled) {
          lines.push(s.wizardStrings[1812]);
        }

        lines.push(s.wizardStrings[1813]);

        if ((overlay.audience === "external-vendor" || overlay.sensitivity === "restricted" || overlay.sensitivity === "confidential") && !overlay.review_requirements.require_human_review) {
          lines.push(s.wizardStrings[1814]);
        }

        if (overlay.llm_wiki && overlay.llm_wiki.enabled) {
          lines.push(s.wizardStrings[1815]);
          lines.push(s.wizardStrings[1816]);
          if (overlay.llm_wiki.knowledge_graph) {
            lines.push(s.wizardStrings[1817]);
          }
        }

        if (s.isMultisiteWorkspace(workspace.setup)) {
          lines.push(s.wizardStrings[1818] + s.oneLine(workspace.coordinator_path, "workspace.uai") + s.wizardStrings[1819]);
        }

        if (s.isVisualStudioSolution(workspace.setup)) {
          lines.push(s.wizardStrings[1820]);
        }

        s.recommendation.textContent = s.uiPhrase(lines.join(" "));
      }

  function renderReadiness(bundle) {
        if (!s.readiness || !bundle) {
          return;
        }

        const items = s.buildReadinessItems(bundle);
        const blockCount = items.filter(function (item) {
          return "fail" === item.state;
        }).length;
        const warningCount = items.filter(function (item) {
          return "warn" === item.state;
        }).length;

        s.readiness.textContent = "";

        items.forEach(function (item) {
          const row = document.createElement("div");
          const state = document.createElement("span");
          const copy = document.createElement("p");
          const strong = document.createElement("strong");
          const small = document.createElement("small");

          row.className = "uaix-memory-wizard__readiness-item is-" + item.state;
          state.textContent = "fail" === item.state ? s.uiText("Blocked") : ("warn" === item.state ? s.uiText("Review") : ("info" === item.state ? s.uiText("Info") : s.uiText("Ready")));
          strong.textContent = s.uiPhrase(item.label);
          small.textContent = s.uiPhrase(item.detail);
          copy.append(strong, small);
          row.append(state, copy);
          s.readiness.appendChild(row);
        });

        status(blockCount > 0 ? s.uiFormat("Blocked: {count} issue(s)", { count: blockCount }) : (warningCount > 0 ? s.uiFormat("Ready with {count} review item(s)", { count: warningCount }) : "Ready"));
      }

  function renderNextPromptSummary(bundle) {
        if (!s.nextPromptSummary || !bundle) {
          return;
        }

        const overlay = s.buildOverlay(bundle);
        const requiredPaths = Array.isArray(overlay.required_files_effective) ? overlay.required_files_effective : s.universalRequiredFilePaths(bundle);
        const required = requiredPaths.indexOf(s.nextRecursivePromptPath()) !== -1;
        const goalContinuationSelected = s.visibleNextPromptUsesGoalMode(overlay);
        const nextPrompt = s.nextRecursivePromptObject(bundle, overlay);
        const plan = nextPrompt.human_visible_plan || {};
        const heading = document.createElement("strong");
        const detail = document.createElement("p");
        const sections = document.createElement("div");
        const promptLabel = document.createElement("strong");
        const prompt = document.createElement("pre");
        const code = document.createElement("code");

        function nextPromptSummaryText(item) {
          if (item && typeof item === "object") {
            return {
              title: item.title || item.id || "",
              detail: [item.detail, item.expected_output ? "Expected output: " + item.expected_output : ""].filter(Boolean).join(" ")
            };
          }

          return {
            title: item || "",
            detail: ""
          };
        }

        function appendNextPromptSection(titleText, items, limit) {
          const normalized = Array.isArray(items) ? items.filter(Boolean) : [];

          if (!normalized.length) {
            return;
          }

          const section = document.createElement("section");
          const title = document.createElement("h4");
          const list = document.createElement("ul");

          section.className = "uaix-memory-wizard__next-prompt-section";
          title.textContent = titleText;
          section.appendChild(title);

          normalized.slice(0, limit || normalized.length).forEach(function (item) {
            const parts = nextPromptSummaryText(item);
            const row = document.createElement("li");
            const rowTitle = document.createElement("span");
            const rowDetail = document.createElement("small");

            rowTitle.textContent = parts.title;
            row.appendChild(rowTitle);

            if (parts.detail) {
              rowDetail.textContent = parts.detail;
              row.appendChild(rowDetail);
            }

            list.appendChild(row);
          });

          if (limit && normalized.length > limit) {
            const overflowRow = document.createElement("li");
            const overflowText = document.createElement("small");
            overflowText.textContent = s.uiFormat("{count} more item(s) in the generated file.", { count: normalized.length - limit });
            overflowRow.appendChild(overflowText);
            list.appendChild(overflowRow);
          }

          section.appendChild(list);
          sections.appendChild(section);
        }

        s.nextPromptSummary.textContent = "";
        s.nextPromptSummary.hidden = false;
        s.nextPromptSummary.classList.toggle("is-out-of-scope", !required);
        sections.className = "uaix-memory-wizard__next-prompt-grid";

        heading.textContent = required ? s.uiText("Next recursive prompt") : s.uiText("Next recursive prompt out of scope");
        detail.textContent = required ?
          (goalContinuationSelected ?
            s.uiText(s.wizardStrings[1874]) :
            s.uiText(s.wizardStrings[1875])) :
          s.nextRecursivePromptOutOfScopeRule();
        s.nextPromptSummary.append(heading, detail);

        if (!required) {
          return;
        }

        appendNextPromptSection(s.uiText("Work items"), plan.work_items, 6);
        appendNextPromptSection(s.uiText("Feature/improvement focus"), plan.feature_changes, 6);
        appendNextPromptSection(s.uiText("Code/source changes"), plan.code_changes, 6);
        appendNextPromptSection(s.uiText("Automated tests/checks"), plan.test_plan, 6);
        appendNextPromptSection(s.uiText("Files to review"), plan.files_to_review, 12);
        appendNextPromptSection(s.uiText("Done criteria"), plan.done_criteria, 6);
        appendNextPromptSection(s.uiText("Final response must include"), plan.final_response_must_include || (nextPrompt.next_loop && nextPrompt.next_loop.final_response_contract ? nextPrompt.next_loop.final_response_contract.must_include : []), 8);

        promptLabel.className = "uaix-memory-wizard__next-prompt-label";
        promptLabel.textContent = goalContinuationSelected ? s.uiText("Suggested Next /goal Prompt") : s.uiText("Suggested Next Prompt");
        code.textContent = plan.next_detailed_suggested_prompt || "";
        prompt.appendChild(code);
        s.nextPromptSummary.append(sections, promptLabel, prompt);
      }

  function renderAgentPickup(bundle) {
        if (!bundle) {
          return;
        }

        if (s.pickupUrlField) {
          s.pickupUrlField.value = s.agentPickupUrl();
        }

        renderPickupStatus(s.wizardStrings[1876]);
      }

  function renderLLMWikiState() {
        const enabled = s.llmWikiEnabled();
        const ledgerEnabled = s.longTermPointerLedgerEnabled();

        if (enabled && s.isWikiArchitecture(s.fieldValue("memory_architecture"))) {
          s.setCheckValue("include_llm_wiki_plan", true);
        }

        if (s.isMatmArchitecture(s.fieldValue("memory_architecture")) && "none" === s.normalizeLongTermStorageMode(s.fieldValue("long_term_memory_storage_mode"))) {
          s.setFieldValue("long_term_memory_storage_mode", "matm");
        }

        if ((enabled || s.isLocalDocsArchitecture(s.fieldValue("memory_architecture"))) && "none" === s.normalizeLongTermStorageMode(s.fieldValue("long_term_memory_storage_mode"))) {
          s.setFieldValue("long_term_memory_storage_mode", "archive-backed-wiki" === s.fieldValue("memory_architecture") ? "uai_archives" : "local_docs");
        }

        if (s.llmWikiFields) {
          s.llmWikiFields.hidden = !enabled;
        }

        if (s.llmPlanButton) {
          s.llmPlanButton.hidden = !ledgerEnabled;
        }

        if (s.copyLlmPlanButton) {
          s.copyLlmPlanButton.hidden = !ledgerEnabled;
        }

        s.root.classList.toggle("is-llm-wiki-enabled", enabled);
        s.root.classList.toggle("is-long-term-memory-enabled", ledgerEnabled);
      }

  function renderAgentFileHandoffState() {
        const enabled = s.agentFileHandoffEnabled();

        if (s.agentFileHandoffPlanButton) {
          s.agentFileHandoffPlanButton.hidden = !enabled;
        }

        if (s.copyAgentFileHandoffPlanButton) {
          s.copyAgentFileHandoffPlanButton.hidden = !enabled;
        }

        s.root.classList.toggle("is-agent-file-handoff-enabled", enabled);
      }

  function renderSafetyAnchorState() {
        if (s.identityButton) {
          s.identityButton.hidden = false;
        }

        if (s.copyIdentityButton) {
          s.copyIdentityButton.hidden = false;
        }

        if (s.memoryMaintenanceButton) {
          s.memoryMaintenanceButton.hidden = false;
        }

        if (s.copyMemoryMaintenanceButton) {
          s.copyMemoryMaintenanceButton.hidden = false;
        }

        if (s.worldContextButton) {
          s.worldContextButton.hidden = false;
        }

        if (s.copyWorldContextButton) {
          s.copyWorldContextButton.hidden = false;
        }

        s.root.classList.add("is-launch-baseline-files-enabled");
      }

  function renderFiles(bundle) {
        if (!s.files || !bundle) {
          return;
        }

        const scope = s.deckScope();
        const overlay = s.buildOverlay(bundle);
        const previewGenerated = s.generatedFiles(bundle).filter(s.isPackageFileEnabled);
        const previewCanonical = s.decoratedCanonicalFiles(bundle, overlay).filter(s.isPackageFileEnabled);
        const allFiles = (
          s.duplicatePackagePaths(previewGenerated).length
            ? previewGenerated.concat(previewCanonical)
            : s.preferGeneratedPackageFiles(previewGenerated, previewCanonical)
        ).filter(function (file) {
          return s.fileMatchesDeckScope(file, scope);
        });

        s.files.textContent = "";

        allFiles.forEach(function (file) {
          const details = document.createElement("details");
          const summaryNode = document.createElement("summary");
          const title = document.createElement("code");
          const meta = document.createElement("span");
          const actions = document.createElement("div");
          const copy = document.createElement("button");
          const pre = document.createElement("pre");
          const code = document.createElement("code");
          const generated = String(file.source || "").indexOf("generated:") === 0;

          details.className = "uaix-memory-wizard__file";
          details.classList.toggle("uaix-memory-wizard__file--generated", generated);
          details.open = generated;
          title.textContent = file.path;
          meta.textContent = (generated ? s.uiText("generated") + " / " : "") + s.uiFormat("{count} bytes", { count: file.bytes || s.byteLength(file.content) }) + (file.sha256 ? " / sha256 " + file.sha256.slice(0, 16) : "");
          summaryNode.append(title, meta);

          actions.className = "uaix-memory-wizard__file-actions";
          copy.type = "button";
          copy.textContent = s.uiText("Copy file");
          copy.setAttribute("aria-label", s.uiFormat("Copy {path}", { path: file.path }));
          copy.setAttribute("data-wizard-copy-path", file.path);
          copy.disabled = !generated && "string" !== typeof file.content;
          copy.addEventListener("click", function () {
            if (!s.requireFreshReview()) {
              return;
            }
            if ("string" !== typeof file.content) {
              status("File template content is still loading");
              return;
            }
            s.writeClipboard(file.content || "", status);
          });
          actions.appendChild(copy);

          code.textContent = "string" === typeof file.content ?
            file.content :
            s.uiText(s.wizardStrings[1877]);
          pre.appendChild(code);
          details.append(summaryNode, actions, pre);
          s.files.appendChild(details);
        });
      }

  function renderMode() {
        const mode = s.outputMode();
        const panels = s.root.querySelectorAll("[data-wizard-mode-panel]");

        panels.forEach(function (panel) {
          panel.hidden = panel.getAttribute("data-wizard-mode-panel") !== mode;
        });
      }

  function renderRangeOutputs() {
        s.root.querySelectorAll("[data-wizard-range-output]").forEach(function (node) {
          const field = node.getAttribute("data-wizard-range-output") || "";
          const input = s.root.querySelector('[data-wizard-field="' + field + '"]');
          const fallback = input ? input.getAttribute("value") : "0";

          node.textContent = String(s.personaDepthValue(input ? input.value : "", fallback));
        });
      }

  function renderAdvancedPersonaDepthControls(bundle) {
        const enabled = s.personaProfileRequiredForBundle(bundle) && ("advanced-persona" === s.activeSetupModeId || s.checkValue("include_advanced_persona_profile"));

        if (s.advancedPersonaDepthPanel) {
          s.advancedPersonaDepthPanel.hidden = !enabled;
          s.advancedPersonaDepthPanel.setAttribute("aria-hidden", enabled ? "false" : "true");
        }

        renderRangeOutputs();
      }

  // Presentation-only overlay. Do not invent separate configuration state.
  function renderApplicableControls(bundle) {
        const root = s.root;
        const get = (name, kind = "field") => root.querySelector('[data-wizard-' + kind + '="' + name + '"]');
        const label = (name, kind = "field") => get(name, kind)?.closest("label");
        const show = (node, visible) => { if (node) { node.hidden = !visible; node.toggleAttribute("data-wizard-ux-inactive", !visible); } };
        const check = name => s.checkValue(name);
        const field = name => s.fieldValue(name);
        const lang = (document.documentElement.lang || "en").slice(0,2);
        const copy = {
          en: {locked:"Required by the selected configuration or review policy.", code:"No code declared. The receiving agent verifies actual scope; select code or mixed scope if executable work is discovered.", wiki:"Choose a wiki-backed memory option in setup to configure wiki pointers.", fixed:"Required safety rules (not options)", follow:"Required when Follow Goals is enabled: the agent creates and verifies .uai/exports/follow-goal.json.", persona:"Add a separate receiver safety overlay", source:"Keep reviewed source evidence in your authorized environment. Do not enter private source contents in this public tool."},
          es: {locked:"Obligatorio según la configuración o la política de revisión.", code:"No se ha declarado código. El agente verifica el alcance real; seleccione código o alcance mixto si descubre trabajo ejecutable.", wiki:"Seleccione una opción de memoria basada en wiki para configurar los punteros.", fixed:"Reglas de seguridad obligatorias (no son opciones)", follow:"Si Follow Goals está activo, el agente crea y verifica .uai/exports/follow-goal.json.", persona:"Añadir una capa de seguridad separada para el receptor", source:"Conserve las fuentes revisadas en su entorno autorizado. No introduzca contenido privado en esta herramienta pública."},
          fr: {locked:"Requis par la configuration ou la politique de révision.", code:"Aucun code déclaré. L’agent vérifie le périmètre réel ; sélectionnez un périmètre avec code si nécessaire.", wiki:"Choisissez une mémoire adossée à un wiki pour configurer les pointeurs.", fixed:"Règles de sécurité obligatoires (non facultatives)", follow:"Si Follow Goals est activé, l’agent crée et vérifie .uai/exports/follow-goal.json.", persona:"Ajouter une couche de sécurité distincte pour le récepteur", source:"Conservez les sources révisées dans votre environnement autorisé. Ne saisissez pas de contenu privé dans cet outil public."},
          zh: {locked:"由所选配置或审核策略强制要求。", code:"未声明代码。接收代理核实实际范围；如发现可执行工作，请选择包含代码的范围。", wiki:"请在设置中选择基于 Wiki 的记忆选项以配置指针。", fixed:"必需的安全规则（非可选项）", follow:"启用 Follow Goals 后，代理创建并验证 .uai/exports/follow-goal.json。", persona:"添加独立的接收方安全覆盖层", source:"请在授权环境中保存已审核的源证据。不要在此公共工具中输入私人源内容。"}
        }[lang] || null;
        const t = copy || {locked:"Required by the selected configuration or review policy.", code:"No code declared. Verify actual scope locally.", wiki:"Choose a wiki-backed memory option in setup.", fixed:"Required safety rules (not options)", follow:"Required when enabled: .uai/exports/follow-goal.json.", persona:"Add a separate receiver safety overlay", source:"Keep private source evidence in your authorized environment."};
        function note(anchor, key, text, visible) {
          if (!anchor) return;
          let n = root.querySelector('[data-wizard-ux-note="' + key + '"]');
          if (!n) { n = document.createElement("p"); n.className = "uaix-memory-wizard__conditional-note uaix-memory-wizard__field--wide"; n.dataset.wizardUxNote = key; anchor.insertAdjacentElement("afterend", n); }
          n.textContent = text; show(n, visible);
        }
        function lock(name, required) {
          const input = get(name, "check"), row = label(name, "check");
          if (!input || !row) return;
          input.disabled = required;
          let n = row.querySelector(".uaix-memory-wizard__lock-note");
          if (!n) { n = document.createElement("small"); n.className = "uaix-memory-wizard__lock-note"; row.append(n); }
          n.textContent = t.locked; n.hidden = !required;
        }
        // Repair the nested-span checkbox which inherited a full-width text input style.
        const persona = get("include_persona_safety_overlay", "check");
        const personaRow = persona?.closest("label");
        if (personaRow && !personaRow.classList.contains("uaix-memory-wizard__choice-row")) {
          const span = persona.parentElement;
          personaRow.insertBefore(persona, span);
          span.textContent = t.persona;
          personaRow.classList.add("uaix-memory-wizard__choice-row");
        }
        const personaScope = s.personaProfileRequiredForBundle(bundle) || s.packageTargetValue(s.fieldValue) === "chatbot-personality-pack";
        show(personaRow, personaScope);
        show(label("persona_safety_overlay_text"), personaScope && s.personaSafetyOverlaySelected());
        // Keep malformed or existing authority input visible for resolution; never hide a blocking error.
        const authorityPresent = !!String(field("persona_package_required_authorities_json") || "").trim();
        const authorityRow = label("persona_package_required_authorities_json");
        let authorityDetails = root.querySelector("[data-wizard-ux-authorities]");
        if (authorityRow && !authorityDetails) {
          authorityDetails = document.createElement("details");
          authorityDetails.className = "uaix-memory-wizard__advanced uaix-memory-wizard__field--wide";
          authorityDetails.setAttribute("data-wizard-ux-authorities", "");
          const summary = document.createElement("summary");
          const heading = document.createElement("span");
          heading.textContent = authorityRow.querySelector("span")?.textContent || "Package-specific authorities";
          summary.append(heading);
          const guidance = document.createElement("p"); guidance.className = "uaix-memory-wizard__conditional-note"; guidance.textContent = t.source;
          authorityRow.before(authorityDetails); authorityDetails.append(summary, guidance, authorityRow);
        }
        show(authorityDetails, s.packageTargetValue(s.fieldValue) === "chatbot-personality-pack" || authorityPresent);
        if (authorityDetails && authorityPresent) authorityDetails.open = true;
        show(label("platform_validation_evidence"), s.packageTargetRequiresPlatformEvidence(s.packageTargetValue(s.fieldValue)) || !!String(field("platform_validation_evidence") || "").trim());
        // Code scope is the project selector's explicit declaration. Do not change canonical file requirements.
        const scope = root.querySelector("[data-project-code]")?.value || "auto";
        const stack = get("coding_standard_profile_python", "check")?.closest("fieldset");
        const hasSelectedStack = !!stack?.querySelector('input:checked');
        const hideStack = scope === "no" && !hasSelectedStack;
        show(stack, !hideStack);
        show(label("programming_standard_notes"), !hideStack || !!String(field("programming_standard_notes") || "").trim());
        note(stack, "no-code", t.code, scope === "no");
        // These checked/disabled rows are statements, not inputs.
        const safety = root.querySelector("fieldset.uaix-memory-wizard__checks--safety");
        if (safety && !safety.dataset.wizardUxFixed) {
          safety.dataset.wizardUxFixed = "true";
          const legend = safety.querySelector("legend"); if (legend) legend.textContent = t.fixed;
          safety.querySelectorAll('label:has(input[disabled]:not([data-wizard-check]))').forEach(row => {
            const fixed = document.createElement("div"); fixed.className = "uaix-memory-wizard__fixed-rule";
            const mark = document.createElement("span"); mark.textContent = "✓"; mark.setAttribute("aria-hidden", "true");
            const text = document.createElement("span"); text.textContent = row.textContent.trim(); fixed.append(mark, text); row.replaceWith(fixed);
          });
        }
        const sensitive = ["confidential","restricted"].includes(field("sensitivity")) || field("audience") === "external-vendor";
        const risk = field("change_risk_level");
        lock("require_human_review", sensitive || ["production-impacting","security-privacy-sensitive"].includes(risk));
        lock("require_redaction", sensitive || risk === "security-privacy-sensitive");
        const wiki = root.querySelector(".uaix-memory-wizard__advanced--wiki");
        const wikiEnabled = s.llmWikiEnabled();
        show(wiki, wikiEnabled);
        note(wiki, "wiki", t.wiki, !wikiEnabled);
        const wikiFromStorage = ["llm_wiki","hybrid"].includes(s.normalizeLongTermStorageMode(field("long_term_memory_storage_mode")));
        const wikiFromArchitecture = s.isWikiArchitecture(field("memory_architecture"));
        // When the ledger itself selects Wiki, the redundant checkbox must not show a locked unchecked state.
        show(label("include_llm_wiki_plan", "check"), !wikiFromStorage || check("include_llm_wiki_plan"));
        lock("include_llm_wiki_plan", check("include_llm_wiki_plan") && (wikiFromArchitecture || wikiFromStorage));
        const matm = root.querySelector(".uaix-memory-wizard__advanced--matm");
        show(matm, s.isMatmArchitecture(field("memory_architecture")) || ["matm","hybrid"].includes(s.longTermMemoryStorageMode()));
        const follow = s.followGoalsEnabled();
        const followPanel = get("follow_goal_text")?.closest(".uaix-memory-wizard__fields");
        show(followPanel, follow);
        show(label("follow_goal_plan_first", "check"), follow);
        const jsonRow = label("include_follow_goal_json", "check");
        show(jsonRow, false); note(jsonRow, "follow-json", t.follow, follow);
        show(label("follow_goal_pause_reason"), follow && field("follow_goal_status") === "paused");
        show(label("follow_goal_resume_condition"), follow && field("follow_goal_status") === "paused");
        show(get("hierarchical_goal_source_files")?.closest(".uaix-memory-wizard__fields"), s.hierarchicalGoalMemoryEnabled());
        show(label("structured_output_boundary"), check("safe_structured_output_mode"));
        root.dataset.wizardUxReady = "true";
      }

  function renderLightweight(bundle) {
        const presetSummary = s.root.querySelector("[data-wizard-preset-summary]");
        s.modules.validation.enforceReviewGates();
        renderMultiAgentConfiguration();
        if (presetSummary) {
          presetSummary.textContent = s.uiPhrase(bundle.intended_use_case + " " + bundle.trust_boundary);
        }
        if (s.zipLink) {
          s.zipLink.href = bundle.download_url || "#";
          s.zipLink.download = bundle.filename || "";
        }
        renderLLMWikiState();
        renderAgentFileHandoffState();
        renderAdvancedPersonaDepthControls(bundle);
        renderApplicableControls(bundle);
        renderNudges();
        renderAnalyticsSummary();
        renderSetupUrlComposer();
        updateSetupModeState();
        updateGoalState();
      }

  function renderReview(bundle) {
        setReviewExportsDisabled(true);
        s.reviewOverlayCacheActive = true;
        s.reviewOverlayCacheBundle = bundle;
        s.reviewOverlayCache = null;
        try {
          renderSummary(bundle);
          renderRecommendation(bundle);
          renderSafetyAnchorState();
          renderFiles(bundle);
          renderMode();
          renderReadiness(bundle);
          renderNextPromptSummary(bundle);
          renderAgentPickup(bundle);
          renderLivePreview(bundle);
          renderReviewState(bundle);
          if (s.overlayPreview) {
            s.overlayPreview.textContent = s.modules.exporting.overlayText(bundle);
          }
        } finally {
          s.reviewOverlayCacheActive = false;
          s.reviewOverlayCacheBundle = null;
          s.reviewOverlayCache = null;
        }
        s.reviewRenderGeneration = s.reviewGeneration;
        s.root.setAttribute("data-wizard-review-render-generation", String(s.reviewRenderGeneration));
        setReviewExportsDisabled(false);
      }

  function render() {
        if (s.root.hasAttribute("data-wizard-composing")) { return; }
        if (s.refreshDraftPreview) s.refreshDraftPreview();
        const bundle = s.currentBundle();
        if (!bundle) {
          status("No bundles available");
          return;
        }
        if ("catalog-ready" !== s.payloadState) {
          setReviewExportsDisabled(true);
          return;
        }
        renderLightweight(bundle);
        if (s.activeStep !== s.totalSteps || !s.bundlePayloadReady(bundle)) {
          setReviewExportsDisabled(true);
          return;
        }
        renderReview(bundle);
        if (!s.readiness) {
          status("Ready");
        }
      }

    return Object.freeze({
    status: status,
    renderAnalyticsSummary: renderAnalyticsSummary,
    setReviewExportsDisabled: setReviewExportsDisabled,
    setBundlePayloadState: setBundlePayloadState,
    starterFallbackStatus: starterFallbackStatus,
    createRepeaterField: createRepeaterField,
    createRepeaterAction: createRepeaterAction,
    bindRepeaterInput: bindRepeaterInput,
    renderAgentRoster: renderAgentRoster,
    renderWorkAllocation: renderWorkAllocation,
    renderMultiAgentConfiguration: renderMultiAgentConfiguration,
    currentStepPanel: currentStepPanel,
    fieldLabel: fieldLabel,
    fieldError: fieldError,
    clearErrors: clearErrors,
    showErrors: showErrors,
    updateStepShell: updateStepShell,
    finishReviewStep: finishReviewStep,
    requestReviewStep: requestReviewStep,
    warmReviewBundle: warmReviewBundle,
    goToStep: goToStep,
    renderSetupUrlComposer: renderSetupUrlComposer,
    renderPickupStatus: renderPickupStatus,
    attachFieldHelp: attachFieldHelp,
    renderNudges: renderNudges,
    renderReviewState: renderReviewState,
    renderSetupModes: renderSetupModes,
    updateSetupModeState: updateSetupModeState,
    renderGoals: renderGoals,
    updateGoalState: updateGoalState,
    buildLivePreviewContent: buildLivePreviewContent,
    buildLivePreviewCoreOptions: buildLivePreviewCoreOptions,
    buildLivePreviewCollaborationOptions: buildLivePreviewCollaborationOptions,
    buildLivePreviewCapabilityOptions: buildLivePreviewCapabilityOptions,
    buildLivePreviewExportOptions: buildLivePreviewExportOptions,
    livePreviewOptions: livePreviewOptions,
    addMetric: addMetric,
    renderLivePreview: renderLivePreview,
    renderSummary: renderSummary,
    renderRecommendation: renderRecommendation,
    renderReadiness: renderReadiness,
    renderNextPromptSummary: renderNextPromptSummary,
    renderAgentPickup: renderAgentPickup,
    renderLLMWikiState: renderLLMWikiState,
    renderAgentFileHandoffState: renderAgentFileHandoffState,
    renderSafetyAnchorState: renderSafetyAnchorState,
    renderFiles: renderFiles,
    renderMode: renderMode,
    renderRangeOutputs: renderRangeOutputs,
    renderAdvancedPersonaDepthControls: renderAdvancedPersonaDepthControls,
    renderLightweight: renderLightweight,
    renderReview: renderReview,
    render: render
    });
  }

  registry.register("rendering", createRenderingModule);
})();
