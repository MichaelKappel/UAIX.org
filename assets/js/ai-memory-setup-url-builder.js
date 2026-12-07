(function () {
  "use strict";

  function parseOptions(root) {
    let serialized = root.getAttribute("data-memory-setup-options") || "";
    const node = root.querySelector(".uaix-memory-setup-url-builder__data");

    if (!serialized && node) {
      serialized = node.textContent || "";
    }

    if (!serialized) {
      return {};
    }

    try {
      return JSON.parse(serialized);
    } catch (error) {
      return {};
    }
  }

  function trueQueryValue(value) {
    return ["1", "true", "yes", "on"].indexOf(String(value || "").toLowerCase()) !== -1;
  }

  function selectedMemoryValue(root) {
    const selected = root.querySelector("[data-memory-url-memory]:checked");

    return selected ? String(selected.value || "") : "";
  }

  function selectedMemoryId(root) {
    const selected = root.querySelector("[data-memory-url-memory]:checked");

    return selected ? String(selected.getAttribute("data-memory-url-memory") || "none") : "none";
  }

  function selectedPromptMode(root, contract) {
    const selected = root.querySelector("[data-memory-prompt-mode]:checked");

    return selected ? String(selected.value || "") : String(contract.default_mode || "create");
  }

  function featureInput(root, id) {
    return root.querySelector('[data-memory-url-feature="' + id + '"]');
  }

  function setSelectionFromLocation(root, options) {
    const parameters = new URLSearchParams(String(window.location.search || ""));
    const memoryParameter = options.memory_parameter || "memory";
    const requestedMemory = parameters.get(memoryParameter) || "";
    const memoryInputs = Array.prototype.slice.call(root.querySelectorAll("[data-memory-url-memory]"));
    const requestedInput = memoryInputs.filter(function (node) {
      return String(node.value || "").toLowerCase() === requestedMemory.toLowerCase();
    })[0] || memoryInputs.filter(function (node) {
      return "none" === node.getAttribute("data-memory-url-memory");
    })[0];

    memoryInputs.forEach(function (node) {
      node.checked = node === requestedInput;
    });

    (Array.isArray(options.feature_options) ? options.feature_options : []).forEach(function (feature) {
      const input = featureInput(root, feature.id);

      if (!input) {
        return;
      }

      input.checked = parameters.has(feature.query_parameter) ?
        trueQueryValue(parameters.get(feature.query_parameter)) :
        !!feature.default_selected;
    });
  }

  function buildWizardUrl(root, options) {
    const target = root.getAttribute("data-wizard-target-url") || "";
    const memoryParameter = options.memory_parameter || "memory";
    const trueValue = options.boolean_true_value || "1";
    const falseValue = options.boolean_false_value || "0";
    const memoryValue = selectedMemoryValue(root);
    let url;

    try {
      url = new URL(target, document.baseURI);
    } catch (error) {
      return target;
    }

    if (memoryValue) {
      url.searchParams.set(memoryParameter, memoryValue);
    }

    (Array.isArray(options.feature_options) ? options.feature_options : []).forEach(function (feature) {
      const input = featureInput(root, feature.id);
      const selected = !!(input && input.checked);

      if (selected) {
        url.searchParams.set(feature.query_parameter, trueValue);
      } else if (feature.default_selected) {
        url.searchParams.set(feature.query_parameter, falseValue);
      }
    });

    if (window.UAIXNativeProject) window.UAIXNativeProject.writeUrl(url, root);
    return url.toString();
  }

  function optionById(items, id) {
    return (Array.isArray(items) ? items : []).filter(function (item) {
      return item && String(item.id || "") === String(id || "");
    })[0] || null;
  }

  function featureSelected(root, feature) {
    const input = featureInput(root, feature.id);

    return !!(input && input.checked);
  }

  function appendNumbered(lines, items) {
    (Array.isArray(items) ? items : []).forEach(function (item, index) {
      if (String(item || "").trim()) {
        lines.push(String(index + 1) + ". " + String(item));
      }
    });
  }

  function buildAgentPrompt(root, options, setupUrl) {
    const contract = options.prompt_builder || {};
    const labels = contract.labels || {};
    const modeId = selectedPromptMode(root, contract);
    const mode = optionById(contract.modes, modeId) || optionById(contract.modes, contract.default_mode) || {};
    const memoryId = selectedMemoryId(root);
    const memoryOption = optionById(options.long_term_memory_options, memoryId) || {};
    const memoryModes = contract.memory_modes || {};
    const memoryGuidance = memoryModes[memoryId] || memoryModes.none || {};
    const featureGuidance = contract.features || {};
    const lines = [];
    const project = window.UAIXNativeProject ? window.UAIXNativeProject.selection(root) : null;
    const nonCode = !project || project.effective_code_scope !== "required-for-code-scope";

    if (!contract.schema) {
      return setupUrl;
    }

    lines.push(nonCode ? "You are working on a declared project; inspect the actual source artifacts before assuming a codebase." : String(labels.introduction || "Inspect the actual project."));
    lines.push("");
    lines.push(String(labels.setup_url || ""));
    lines.push(String(setupUrl || ""));
    lines.push("");
    lines.push(String(labels.task_mode || "Task mode") + ": " + String(mode.label || modeId));
    lines.push(nonCode ? (modeId === "update" ? "Update the existing project memory; preserve reviewed configuration and source authority." : "Create or normalize the selected project memory from actual work artifacts, not a presumed codebase.") : String(mode.opening || ""));
    lines.push(String(mode.merge_rule || ""));
    lines.push("The receiving agent authors and maintains the actual project-specific memory in the authorized user environment. UAIX supplies public configuration, reference specifications and guidance only. Do not download or generate a UAIX project ZIP as a prerequisite. Create or update the actual files from inspected evidence. If the user explicitly needs a ZIP for handoff, the receiving agent prepares it locally from the reviewed project-specific files, with actual integrity and privacy checks. No private data goes to UAIX.");
    lines.push("Initial Create remains role-neutral even with Multi-Agent selected. Configure roles only in an existing enabled project. Preserve protected anchors, exact source persona and the existing update URL unless explicitly authorized otherwise.");
    lines.push("");
    lines.push(String(labels.before_editing || "Before editing") + ":");
    appendNumbered(lines, nonCode ? (contract.source_inspection || []).map(function (line, i) { return i === 2 ? "Inspect the canonical project artifacts, source authority, workflows, tools, rights, review standards and deliverables. Inspect code and tests only where present." : line; }) : contract.source_inspection);
    lines.push("");
    lines.push(String(labels.file_work || "File-by-file work") + ":");
    (Array.isArray(contract.files) ? contract.files : []).forEach(function (file) {
      let instruction = file && file[modeId] ? String(file[modeId]) : "";
      if (nonCode && file) {
        const projectInstructions = {
          ".uai/memory-maintenance.uai": "Maintain only relevant current memory; remove reviewed obsolete or wrong records, no automatic archive. Keep useful reports private in the selected target or .uai/reports/ if none selected.",
          ".uai/archives/": "Do not create an archive by default; retain only useful or required evidence in the selected private memory arrangement.",
          ".uai/report-synthesis.uai": "Distill useful reports into their owning memory records and link to retained private reports in the selected target or .uai/reports/ when none is selected.",
          ".uai/stack.uai": "Describe actual authoring, production, research and delivery tools. Do not invent a software stack.",
          ".uai/architecture.uai": "Describe the actual project structure and source relationships; document software architecture only for real code.",
          ".uai/coding-standards.uai": "Preserve the canonical required record; state software-specific rules are not applicable if inspection confirms no code. Apply coding standards to any code found.",
          ".uai/operations.uai": "Describe the real workflow, editing, review, export, publication and recovery procedures. Include build and deployment only if relevant.",
          ".uai/test-plan.uai": "Document domain-specific verification and evidence, plus applicable automated tests for any actual code. Do not invent a test stack."
        };
        if (projectInstructions[file.path]) instruction = projectInstructions[file.path];
      }

      // Owner direction applies to every project type, not only non-code projects.
      if (file && file.path === ".uai/archives/") return;
      if (file && file.path === ".uai/memory-maintenance.uai") instruction = "Maintain current relevant memory in one authoritative root. Replace wrong or obsolete facts through reviewed maintenance; no automatic archives. Keep useful reports in the selected private durable target, or .uai/reports/ if no target is selected.";
      if (file && file.path && instruction) {
        lines.push("- " + String(file.path) + ": " + instruction);
      }
    });
    lines.push("");
    lines.push(String(labels.selected_memory || "Selected long-term memory") + ": " + String(memoryOption.label || memoryId));
    if (memoryGuidance[modeId]) {
      lines.push(String(memoryGuidance[modeId]));
    }
    lines.push("");
    lines.push(String(labels.selected_features || "Selected behaviors") + ":");
    (Array.isArray(options.feature_options) ? options.feature_options : []).forEach(function (feature) {
      const selected = featureSelected(root, feature);
      const guidance = featureGuidance[feature.id] || {};
      let instruction = selected ? guidance["enabled_" + modeId] : ("loops" === feature.id ? guidance.disabled : "");

      if (selected && instruction) {
        instruction = String(instruction).split("{{SELECTED_SETUP_URL}}").join(String(setupUrl || ""));
        lines.push("- " + String(feature.label || feature.id) + ": " + instruction);
      } else if (!selected && "loops" === feature.id && instruction) {
        lines.push("- " + String(feature.label || feature.id) + ": " + String(instruction));
      }
    });
    lines.push("");
    lines.push(String(labels.completion_gate || "Completion gate") + ":");
    appendNumbered(lines, nonCode ? (contract.completion || []).map(function (line,i) { return i === 2 ? "Run relevant editorial, creative, research or delivery checks and applicable software tests. Record results, skipped checks and residual risk." : line; }) : contract.completion);
    lines.push("");
    lines.push(String(labels.final_response || "Final response") + ":");
    (Array.isArray(contract.final_notes) ? contract.final_notes : []).forEach(function (note) {
      if (String(note || "").trim()) {
        lines.push("- " + String(note));
      }
    });

    const result = lines.filter(function (line, index, allLines) {
      return line !== "" || index === 0 || allLines[index - 1] !== "";
    }).join("\n").trim();
    return window.UAIXNativeProject ? window.UAIXNativeProject.planningPrompt(root, result) : result;
  }

  function writeClipboard(value) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(value);
    }

    return Promise.reject(new Error("clipboard unavailable"));
  }

  function initBuilder(root) {

    if (!root || "true" === root.getAttribute("data-builder-initialized")) {
      return;
    }

    root.setAttribute("data-builder-initialized", "true");
    const options = parseOptions(root);
    const controls = root.querySelector("[data-memory-setup-url-controls]");
    const output = root.querySelector("[data-memory-setup-url]");
    const openLink = root.querySelector("[data-memory-open-wizard]");
    const copyButton = root.querySelector("[data-memory-copy-setup-url]");
    const promptOutput = root.querySelector("[data-memory-setup-prompt]");
    const promptCopyButton = root.querySelector("[data-memory-copy-setup-prompt]");
    const status = root.querySelector("[data-memory-setup-url-status]");
    const promptStatus = root.querySelector("[data-memory-setup-prompt-status]");

    function render() {
      const url = buildWizardUrl(root, options);

      if (output) {
        output.value = url;
      }
      if (openLink) {
        openLink.href = url;
      }
      if (promptOutput) {
        promptOutput.value = buildAgentPrompt(root, options, url);
      }
      if (status) {
        status.textContent = "";
      }
      if (promptStatus) {
        promptStatus.textContent = "";
      }
    }

    if (window.UAIXNativeProject) window.UAIXNativeProject.mount(root, controls, false);
    setSelectionFromLocation(root, options);
    render();
    if (window.UAIXNativeProject) window.UAIXNativeProject.ready(root);

    if (controls) {
      controls.addEventListener("change", render);
    }

    if (copyButton) {
      copyButton.addEventListener("click", function () {
        writeClipboard(buildWizardUrl(root, options)).then(function () {
          if (status) {
            status.textContent = root.getAttribute("data-copy-success") || "Copied";
          }
        }).catch(function () {
          if (status) {
            status.textContent = root.getAttribute("data-copy-failed") || "Copy unavailable";
          }
        });
      });
    }

    if (promptCopyButton) {
      promptCopyButton.addEventListener("click", function () {
        const prompt = promptOutput ? promptOutput.value : buildAgentPrompt(root, options, buildWizardUrl(root, options));

        writeClipboard(prompt).then(function () {
          if (promptStatus) {
            promptStatus.textContent = root.getAttribute("data-prompt-copy-success") || "Prompt copied";
          }
        }).catch(function () {
          if (promptStatus) {
            promptStatus.textContent = root.getAttribute("data-prompt-copy-failed") || "Prompt copy unavailable";
          }
        });
      });
    }
  }

  function initAllBuilders() {
    document.querySelectorAll("[data-memory-setup-url-builder]").forEach(initBuilder);
  }

  if ("loading" === document.readyState) {
    document.addEventListener("DOMContentLoaded", initAllBuilders);
  } else {
    initAllBuilders();
  }
}());
