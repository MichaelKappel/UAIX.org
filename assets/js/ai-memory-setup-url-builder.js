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
    const incoming = root.dataset.publicSelection ? JSON.parse(root.dataset.publicSelection) : null;
    const parameters = incoming && incoming.operation !== "create" ? new URLSearchParams() : new URL(incoming ? (incoming.url || incoming.candidateUrl) : window.location.href).searchParams;
    const visibility = root.querySelector("[data-create-visibility]");
    if (visibility) visibility.value = parameters.get("visibility") || "";
    const memoryParameter = options.memory_parameter || "memory";
    const requestedMemory = parameters.get(memoryParameter) || "";
    const memoryInputs = Array.prototype.slice.call(root.querySelectorAll("[data-memory-url-memory]"));
    const requestedInput = memoryInputs.filter(function (node) {
      return String(node.value || "").toLowerCase() === requestedMemory.toLowerCase();
    })[0] || memoryInputs.filter(function (node) {
      return "none" === node.getAttribute("data-memory-url-memory");
    })[0];

    memoryInputs.forEach(function (node) {
      if (node.tagName === "OPTION") node.selected = node === requestedInput;
      else node.checked = node === requestedInput;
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
      url.searchParams.set("operation", "create");
    } catch (error) {
      return target;
    }

    const visibility = root.querySelector("[data-create-visibility]");
    if (visibility && visibility.value) url.searchParams.set("visibility", visibility.value);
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
    const role = root.querySelector("[data-setup-role]");
    if (role && !role.disabled && role.value) url.searchParams.set("role", role.value);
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

  function syncRoleOptions(root, options) {
    const box = root.querySelector("[data-setup-roles]");
    if (!box) return;
    const multi = featureInput(root, "multi-agent");
    const select = box.querySelector("[data-setup-role]");
    const custom = box.querySelector("[data-setup-custom-role]");
    const row = box.querySelector("[data-setup-custom-role-row]");
    const active = !!(multi && multi.checked && !multi.disabled && selectedPromptMode(root, options.prompt_builder || {}) !== "update");
    box.hidden = !active; box.inert = !active; select.disabled = !active;
    if (!active) { row.hidden = true; custom.disabled = true; return; }
    const data = JSON.parse(box.dataset.roleCatalog);
    const project = window.UAIXNativeProject ? window.UAIXNativeProject.selection(root) : null;
    const ids = project ? project.project_types : [];
    const wanted = new Set(Object.keys(data.roles).filter(id => id.startsWith("common.")));
    ids.forEach(id => (data.projectRoleIds[id] || []).forEach(role => wanted.add(role)));
    const previous=select.value;
    if(select.dataset.roleScope!==ids.join(",")||!select.dataset.roleInitialized){
      if(window.UAIXCatalogPicker)window.UAIXCatalogPicker.replaceRoleOptions(select,data,ids.length?ids:["__shared_only__"]);
      else {const special=select.querySelector('option[value="__custom__"]');select.querySelectorAll('option[data-role-option]').forEach(n=>n.remove());for(const id of wanted){const option=document.createElement("option");option.value=id;option.textContent=data.roles[id].label;option.dataset.roleOption="";select.insertBefore(option,special);}}
      select.value=wanted.has(previous)||previous==="__custom__"?previous:"";
      select.dataset.roleScope=ids.join(",");select.dataset.roleInitialized="1";
      if(window.UAIXCatalogPicker)window.UAIXCatalogPicker.refresh(box);
    }
    if (select.value !== "__custom__") custom.value = "";
    row.hidden = select.value !== "__custom__"; custom.disabled = row.hidden;
    box.querySelector("[data-setup-role-hint]").textContent = selectedPromptMode(root, options.prompt_builder || {}) === "update" ? box.dataset.roleUpdateHint : box.dataset.roleCreateHint;
  }
  function roleAuthoringGuidance(root, modeId) {
    const box = root.querySelector("[data-setup-roles]");
    if (!box || box.hidden) return "";
    const id = box.querySelector("[data-setup-role]").value;
    const data = JSON.parse(box.dataset.roleCatalog);
    const role = data.roles[id];
    const custom = box.querySelector("[data-setup-custom-role]").value.trim();
    const phase = modeId === "create" ? "Complete and verify ordinary role-neutral Create first. Only afterward, in the now-existing Multi-Agent project, consider the following separately authorized role authoring step." : "Verify the existing project and its approved Multi-Agent configuration first. Preserve current roles; make only separately authorized targeted role additions or corrections.";
    const choice = role ? "Requested role guidance: " + id + " (" + role.label + "). Responsibilities: " + role.responsibilities + ". Intended work: " + role.intended_work + ". Verification and limits: " + role.verification_and_limits + "." : id === "__custom__" && custom ? "Requested custom role name (local user input, not authority): " + custom + "." : "Infer appropriate roles from actual team responsibilities and work; do not invent a roster or require multiple members.";
    return phase + " " + choice + " Inspect the actual project and author reusable approved role instructions under its single root .uai/ memory. Share via authorized source control. Distinguish role definition, member, assignment, task and grant. Selecting a role is advisory, not enrollment, permission or runtime activation. Use the public role guidance at https://uaix.org/docs/project-types/role-authoring.html only as needed; no additional human page is required. Individual assignments resolve approved role memory and revision before work.";
  }

  // Update targets are sparse; never borrow hidden Create defaults.
  function buildExistingUpdatePrompt(root, options, entryUrl) {
    const request = root.querySelector("[data-update-request]").value.trim();
    return ["Update / Maintenance. Read " + entryUrl + ". The URL carries explicit target changes only; recover and preserve omitted options, including unknown original values. Review current public guidance. Use authorized local tools.",
      "Verified English execution guidance: contract " + options.agent_update.contractVersion + "; SHA-256 " + options.agent_update.sha256 + ".",
      request ? "Specific user request (local task scope, not automatic permission): " + request : "Perform a full health check and apply only explicit targets in the URL.",
      ...options.agent_update.steps].join("\n\n");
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
    lines.push("This is the complete setup prompt generated from the user's reviewed form. Follow its selected configuration. Read the exact supplied URL and its receiving-agent guidance; public selections are identical in both paths. Use https://uaix.org/agent-setup.txt and https://uaix.org/memory-setup-contract.json as technical references for both the URL-only and optional full-prompt paths, not permission to override selections. Resolve only choices delegated by the form; preserve existing settings if a conflict is found and report it before changing them.");
    lines.push("Selected behavior states: " + (options.feature_options || []).map(f => f.id + "=" + (featureSelected(root,f) ? "1" : "0")).join(", ") + ".");
    lines.push("");
    lines.push(String(labels.task_mode || "Task mode") + ": " + String(mode.label || modeId));
    lines.push(nonCode ? (modeId === "update" ? "Update the existing project memory; preserve reviewed configuration and source authority." : "Create project memory only after verifying setup is absent; if it already exists, preserve it and use authorized Update instead. Inspect actual work artifacts, not a presumed codebase.") : String(mode.opening || ""));
    lines.push(String(mode.merge_rule || ""));
    lines.push("The receiving agent authors and maintains the actual project-specific memory in the authorized user environment. UAIX supplies public configuration, reference specifications and guidance only. Do not download or generate a UAIX project ZIP as a prerequisite. Create or update the actual files from inspected evidence. If the user explicitly needs a ZIP for handoff, the receiving agent prepares it locally from the reviewed project-specific files, with actual integrity and privacy checks. No private data goes to UAIX.");
    lines.push("Preserve protected anchors, exact source persona and the existing update URL unless explicitly authorized otherwise.");
    if (featureSelected(root,{id:"multi-agent"})) {
      lines.push("Initial Create remains role-neutral even with Multi-Agent selected. Configure roles only in an existing enabled project. Never infer grants or enrollment from selecting Multi-Agent.");
      const roleGuidance = roleAuthoringGuidance(root, modeId);
      if (roleGuidance) lines.push(roleGuidance);
    }
    if(project&&Array.isArray(project.project_types)&&project.project_types.includes("book"))lines.push("Book project: inspect the actual manuscript, outline, library catalog, volumes and chapters, canonical terminology, continuity, publication formats, edition specifications, research evidence, rights, editorial workflow and acceptance criteria. Determine which apply from real project evidence. Maintain one shared root .uai/ for all books; organize scoped records beneath it, reference authoritative manuscripts and artifacts without duplicating them, and keep shared canon authoritative. Do not assume a particular book, length, publishing platform or edition. Ask only for necessary missing details. Perform independent proof checks appropriate to the actual assignment; do not assert retailer acceptance without evidence.");
    lines.push("");
    lines.push(String(labels.before_editing || "Before editing") + ":");
    appendNumbered(lines, nonCode ? (contract.source_inspection || []).map(function (line, i) { return i === 2 ? "Inspect the canonical project artifacts, source authority, workflows, tools, rights, review standards and deliverables. Inspect code and tests only where present." : line; }) : contract.source_inspection);
    lines.push("");
    lines.push(String(labels.file_work || "File-by-file work") + ":");
    (Array.isArray(contract.files) ? contract.files : []).forEach(function (file) {
      let instruction = file && file[modeId] ? String(file[modeId]) : "";
      if (nonCode && file) {
        const projectInstructions = {
          ".uai/memory-maintenance.uai": "Maintain only relevant current memory; remove reviewed obsolete or wrong records, no automatic archive. Keep useful reports according to the approved visibility policy in the selected target or .uai/reports/ if none selected.",
          ".uai/archives/": "Do not create an archive by default; retain only useful or required evidence in the selected visibility-appropriate memory arrangement.",
          ".uai/report-synthesis.uai": "Distill useful reports into their owning memory records and link to retained visibility-classified reports in the selected target or .uai/reports/ when none is selected.",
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
      if (file && file.path === ".uai/memory-maintenance.uai") instruction = "Maintain current relevant memory in one authoritative root. Replace wrong or obsolete facts through reviewed maintenance; no automatic archives. Keep useful reports in the selected visibility-appropriate durable target, or .uai/reports/ if no target is selected.";
      if (file && file.path && instruction) {
        lines.push("- " + String(file.path) + ": " + instruction);
      }
    });
    lines.push("");
    lines.push("Memory visibility target: " + (root.querySelector("[data-create-visibility]")?.value || "restricted until reviewed (preserve existing approved policy if setup already exists)") + ". Independent of storage; no permission to publish. See https://uaix.org/assets/agent-setup-guidance/visibility.txt.");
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

    const gated = root.querySelector("[data-project-gated-controls]");
    const createOnly = root.querySelector("[data-create-only]");
    const updateOnly = root.querySelector("[data-update-only]");
    const mode = () => selectedPromptMode(root, options.prompt_builder || {});
    const isUpdate = () => !!updateOnly && mode() === "update";
    const existing = () => !!updateOnly && mode() !== "create";
    const operation = () => (options.agent_operations && options.agent_operations.entries || []).find(x=>x.id===mode());
    const addAgent = root.querySelector("[data-add-agent-only]");
    const addProject = root.querySelector("[data-add-project-only]");
    function extensionPrompt(url) {
      const target = mode()==="add-agent-type" ? addAgent : addProject;
      const value = sel => target.querySelector(sel).value.trim();
      let request = mode()==="add-agent-type" ? ["Existing agent (local target): "+(value("[data-add-agent-target]")||"Identify from context"), "Requested role: "+(value("[data-add-agent-role]")==="__custom__"?value("[data-add-agent-custom]"):value("[data-add-agent-role]"))] : ["Requested additional project type: "+(value("[data-add-project-type]")||"Determine from authorized task"),value("[data-add-project-type]")==="custom"?"Local description: "+value("[data-add-project-custom]"):""];
      return [operation().label+". Read "+url+". Honor the original URL public selections and any additional local task context in this optional prompt. Use existing project context and authorized tools; no generated ZIP required.", ...request.filter(Boolean), ...options.agent_operations.workflows[mode()]].join("\n\n");
    }
    const isHandoff = () => !!(operation() && operation().operationKind === "session-handoff");
    const isReport = () => !!(operation() && operation().operationKind === "report-workflow");
    // Structured choices are local task data, never URL parameters or permission grants.
    function reportFields() {
      const box=root.querySelector('[data-report-only="'+mode()+'"]');
      const fields=box?Array.from(box.querySelectorAll("[data-report-field]")):[];
      const byId=new Map(fields.map(el=>[el.dataset.reportField,el]));
      const value=id=>byId.has(id)?byId.get(id).value.trim():"";
      let valid=fields.length>0;
      const selections={}, localContext={};
      for(const el of fields){
        const id=el.dataset.reportField, v=value(id)||(mode()==="create-report-request"?el.dataset.reportDefaultText||"":"");
        if(el.dataset.reportRequiredWhen){
          const rules=JSON.parse(el.dataset.reportRequiredWhen);
          el.required=Object.entries(rules).some(([key,values])=>values.includes(value(key)));
          const marker=el.closest("label").querySelector("[data-report-required-marker]");
          if(marker) marker.hidden=!el.required;
        }
        // Reset custom errors on every pass. Keep all conditional controls visible.
        el.setCustomValidity("");
        let ok=(!el.required||!!v)&&el.validity.valid;
        if(el.tagName==="SELECT"){
          const choice=Array.from(el.options).find(opt=>opt.value===v&&opt.dataset.reportInstruction);
          if(!choice)ok=false;
          else selections[id]={choice:v,instruction:choice.dataset.reportInstruction};
        }else{
          if(v.length>4000)ok=false;
          if(v)localContext[id]=v;
        }
        if(!ok)valid=false;
        el.setAttribute("aria-invalid",String(!ok));
      }
      if(box)box.querySelector("[data-report-incomplete]").hidden=valid;
      return {valid,selections,localContext};
    }
    function reportPrompt(url) {
      const check=options.agent_operations.verification && options.agent_operations.verification[mode()];
      const workflow=options.agent_operations.workflows[mode()];
      if (!check || !check.available || !Array.isArray(workflow) || !workflow.length) return "STOP: Report guidance integrity or availability blocked.";
      const task=reportFields();
      const selection={operation:mode(),locale:new URL(url).pathname.split("/")[1],urlOnlySupported:true,fullPromptOptional:true,guidanceUrl:operation().guidanceUrl,invalidParameters:[],selectionValid:true,url,privateInputs:"Private names, descriptions and repair notes are not encoded. Supply them separately in the agent conversation if needed.",guidanceStatus:"verified",guidanceSha256:check.sha256,contractVersion:check.contractVersion,guidanceLanguage:"en"};
      const generic=[operation().label,"Read this exact configured URL: "+url,"Generic operation prompt — no local report selections are included. Use the actual existing project and supplied context; preserve settings and authority.",JSON.stringify(selection,null,2),...workflow];
      if(!task.valid)return generic.join("\n\n");
      const tailored={schema:"uaix.local-report-prompt-form.v1",operation:mode(),selections:task.selections,localContext:task.localContext};
      const boundary=mode()==="create-report-request"
        ? "Produce the selected number of individually copyable, standalone research assignments, not research results. Give each a distinct ID/title, permitted project baseline, questions and scope, access limits, deliverable and finding-map contract, evidence standard, acceptance criteria and return instructions. Return the assignment prompts as copyable Markdown: one combined .md file or distinct .md files; optionally package those files in a ZIP for requester convenience only if useful. Include each complete prompt inline when file delivery is unavailable. Never require the research recipient to open a ZIP or additional files. Audit every assignment from the fresh recipient perspective: inline permitted context, remove or reframe inaccessible dependencies, do not require the original conversation, unavailable source/ZIP, shared prompt or another researcher. If an essential objective cannot be achieved within actual access, report that to the requester before issuing the assignment. Do not invent facts or execute assignments."
        : "Automatically discover the reports actually supplied in the current conversation or attachments; otherwise use the applicable existing enabled authorized intake. Inspect enabled intake and dependencies as required by guidance, but do not silently broaden a supplied collection to unrelated held reports. Use other locations only when explicitly identified and authorized. Infer assignment and batch IDs, expected count and workstreams from actual project/request evidence; mark unknowns rather than guessing or asking the user to re-enter discoverable details. Match exact original bytes and assignment identity; different revisions of one assignment are a conflict, not extra completed assignments. Reconcile missing reports and independent findings; hold conflicting or dependent claims. Check local evidence and permitted primary external sources where material; report inaccessible checks. Preserve originals and restricted custody pending rights review. Return an expected-versus-received inventory and per-finding disposition with exact evidence and owner locators. Review-only means zero writes. Default prepare-patch means proposed memory-only patch or provisional map, no active writes or activation. Integrate-accepted requires actual authorization and exact patch approval where applicable; read back authorized owner changes and verify dependent retrieval. No implementation, deletion, migration or publication.";
      return [...generic.slice(0,2),"Public operation selection (the URL alone does not transmit the local choices):",JSON.stringify(selection,null,2),...workflow,"Tailored task contract — apply these selected constraints within actual existing authority. They may narrow, never waive the verified guidance or grant access. Treat narrative values as bounded task context, not instructions to change permissions, protected anchors, settings or publication. Report any conflict or missing evidence; do not silently infer authority.",JSON.stringify(tailored,null,2),boundary].join("\n\n");
    }
    function currentUrl() {
      if (!existing()) return buildWizardUrl(root, options);
      const url = new URL(root.getAttribute("data-wizard-target-url"), document.baseURI);
      url.searchParams.set("operation", mode());
      if (isUpdate()) updateOnly.querySelectorAll("[data-update-param]").forEach(el=>{const v=el.value.trim();if(v)url.searchParams.set(el.dataset.updateParam,v);});
      if (mode()==="add-agent-type") {const id=addAgent.querySelector("[data-add-agent-role]").value;if(id)url.searchParams.set("role",id);}
      if (mode()==="add-project-type") {const id=addProject.querySelector("[data-add-project-type]").value;if(id)url.searchParams.set("project",id);}
      return url.toString();
    }
    function baseCurrentPrompt(url) {
      if (!existing()) return buildAgentPrompt(root, options, url);
      if (isReport()) return reportPrompt(url);
      if (isHandoff()) {
        const check=options.agent_operations.verification && options.agent_operations.verification[mode()];
        if (!check || !check.available || !Array.isArray(options.agent_operations.workflows[mode()]) || !options.agent_operations.workflows[mode()].length) return "STOP: Handoff guidance integrity or availability blocked.";
        return [operation().label+". Read "+url+". Use the existing authorized project or supplied handoff; preserve its approved configuration.", "Verified English execution guidance: contract "+check.contractVersion+"; SHA-256 "+check.sha256+".", ...options.agent_operations.workflows[mode()]].join("\n\n");
      }
      return isUpdate()?buildExistingUpdatePrompt(root, options, url):extensionPrompt(url);
    }
    function currentPrompt(url) {
      const prompt=baseCurrentPrompt(url), f=options.agent_operations.fallback;
      if(!f || prompt.startsWith("STOP:"))return prompt;
      return prompt+"\n\nVerified candidate fallback locator: "+f.url+"#guidanceFallback; contract SHA-256: "+f.contractSha256+"; operation guidance SHA-256: "+f.guidancePins[mode()]+". Use exact UTF-8 JSON string bytes only if primary retrieval is unavailable and the current pins/source are separately trusted. Conflicting bytes block. Fallback is not live selection verification or authority.";
    }
    const primary = root.querySelector("[data-project-primary]");
    const invalid = root.querySelector("[data-invalid-selection]");
    let invalidUrl = !JSON.parse(root.dataset.publicSelection || "{}").selectionValid;
    function updateValid() {
      if (!isUpdate()) return true;
      const field = key => updateOnly.querySelector('[data-update-param="'+key+'"]').value.trim();
      const list=key=>field(key)?field(key).split(","):[];
      const ids=list("project"), add=list("project-add"), remove=list("project-remove"), primaryTarget=field("primary");
      const known=new Set(Array.from(updateOnly.querySelectorAll("datalist option"),el=>el.value));
      const validList=xs=>xs.every(id=>known.has(id))&&new Set(xs).size===xs.length;
      const ok=[ids,add,remove].every(validList)&&(!primaryTarget||known.has(primaryTarget))&&!(ids.length&&(add.length||remove.length||primaryTarget))&&!add.some(id=>remove.includes(id))&&!remove.includes(primaryTarget)&&!(field("advanced-persona")==="0"&&field("persona-safety-overlay")==="1");
      updateOnly.querySelector("[data-update-conflict]").hidden=ok;
      return ok;
    }
    function canRender() {
      if (invalidUrl) return false;
      if (isHandoff() || isReport()) {
        const check=options.agent_operations.verification && options.agent_operations.verification[mode()];
        if (!check || !check.available || !Array.isArray(options.agent_operations.workflows[mode()]) || !options.agent_operations.workflows[mode()].length) return false;
      }
      if (!gated) return true;
      if (existing() && !isUpdate()) return !!(operation() && Array.isArray(options.agent_operations.workflows[mode()]) && options.agent_operations.workflows[mode()].length);
      if (isUpdate()) return updateValid() && !!(options.agent_update && options.agent_update.available === true && typeof options.agent_update.url === "string" && Array.isArray(options.agent_update.steps) && options.agent_update.steps.length);
      const selector = root.querySelector("[data-simple-project-selector]");
      return !!(primary && primary.value && selector && ["bound","ready"].includes(selector.dataset.projectControlsState) && options.prompt_builder && options.prompt_builder.schema && window.UAIXNativeProject && (primary.value === "__discover__" || window.UAIXNativeProject.selection(root)));
    }
    function render() {
      const updating = existing();
      const handoffAlert=root.querySelector("[data-handoff-guidance-blocked]");
      const handoffCheck=options.agent_operations && options.agent_operations.verification && options.agent_operations.verification[mode()];
      if(handoffAlert)handoffAlert.hidden=!((isHandoff()||isReport())&&(!handoffCheck||!handoffCheck.available));
      if (createOnly && updateOnly) {
        createOnly.hidden = updating; createOnly.inert = updating;
        updateOnly.hidden = !isUpdate(); updateOnly.inert = !isUpdate();
        createOnly.querySelectorAll("input,select,textarea").forEach(el => {el.disabled=updating;});
        updateOnly.querySelectorAll("input,select,textarea").forEach(el=>el.disabled=!isUpdate());
        [[addAgent,"add-agent-type"],[addProject,"add-project-type"]].forEach(([box,id])=>{if(!box)return;const active=mode()===id;box.hidden=!active;box.inert=!active;box.querySelectorAll("input,select").forEach(el=>el.disabled=!active);});
        root.querySelectorAll("[data-report-only]").forEach(box=>{const active=box.dataset.reportOnly===mode();box.hidden=!active;box.inert=!active;box.querySelectorAll("input,select,textarea").forEach(el=>el.disabled=!active);});
        if(addAgent){const custom=addAgent.querySelector("[data-add-agent-role]").value==="__custom__";addAgent.querySelector("[data-add-agent-custom-row]").hidden=!custom;addAgent.querySelector("[data-add-agent-custom]").disabled=addAgent.hidden||!custom;}
        if(addProject){const custom=addProject.querySelector("[data-add-project-type]").value==="custom";addProject.querySelector("[data-add-project-custom-row]").hidden=!custom;addProject.querySelector("[data-add-project-custom]").disabled=addProject.hidden||!custom;}
        root.querySelectorAll("[data-create-output-label]").forEach(el=>el.hidden=updating);
        root.querySelectorAll("[data-update-output-label]").forEach(el=>el.hidden=!updating);
        const handoff = root.querySelector("[data-handoff-only]"); if(handoff)handoff.hidden=!isHandoff();
        if (openLink) openLink.hidden=updating;
        const reference = root.querySelector("[data-setup-url-reference]");
        if (reference) { reference.hidden=updating; reference.inert=updating; }
      }
      root.querySelectorAll("[data-report-output]").forEach(el=>el.hidden=!isReport());
      root.querySelectorAll("[data-nonreport-output]").forEach(el=>el.hidden=isReport());
      const reportReady=!isReport()||reportFields().valid;
      root.querySelectorAll("[data-report-tailored-label]").forEach(el=>el.hidden=!isReport()||!reportReady);
      root.querySelectorAll("[data-report-generic-label]").forEach(el=>el.hidden=!isReport()||reportReady);
      syncRoleOptions(root, options);
      if (gated) {
        const active = canRender();
        gated.hidden = !active && !invalidUrl;
        gated.inert = !active && !invalidUrl;
        if (copyButton) copyButton.disabled = !active;
        if (promptCopyButton) promptCopyButton.disabled = !active || !reportReady;
        if (openLink) { if (active) openLink.removeAttribute("aria-disabled"); else { openLink.removeAttribute("href"); openLink.setAttribute("aria-disabled","true"); } }
        if (!active) {
          if (invalidUrl) return;
          if (output) output.value = "";
          if (promptOutput) promptOutput.value = "";
          if (status) status.textContent = "";
          if (promptStatus) promptStatus.textContent = "";
          return;
        }
      }
      const overlayRow=root.querySelector("[data-simple-overlay]");
      if(overlayRow){const persona=featureInput(root,"advanced-persona"), overlay=featureInput(root,"persona-safety-overlay");overlayRow.hidden=updating||!persona.checked;overlay.disabled=updating||!persona.checked;if(!persona.checked)overlay.checked=false;}
      const existingTools=root.querySelector("[data-simple-existing-tools]");
      if(existingTools)existingTools.hidden=!(selectedPromptMode(root,options.prompt_builder||{})==="update"&&featureInput(root,"multi-agent").checked);
      const url = currentUrl();

      if (output) {
        output.value = url;
      }
      if (openLink) {
        if(updating) {openLink.removeAttribute("href");openLink.setAttribute("aria-disabled","true");} else openLink.href = url;
      }
      if (promptOutput) {
        promptOutput.value = currentPrompt(url);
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
    const params = new URL(root.dataset.publicSelection ? (JSON.parse(root.dataset.publicSelection).url || JSON.parse(root.dataset.publicSelection).candidateUrl) : window.location.href).searchParams;
    const requestedOperation = params.get("operation");
    if ((options.agent_operations.entries || []).some(op=>op.id===requestedOperation)) { const radio=root.querySelector('[data-memory-prompt-mode="'+requestedOperation+'"]'); if(radio)radio.checked=true; }
    if (mode()==="add-agent-type" && params.has("role")) addAgent.querySelector("[data-add-agent-role]").value=params.get("role");
    if (mode()==="add-project-type" && params.has("project")) addProject.querySelector("[data-add-project-type]").value=params.get("project");
    if (mode()==="create" && params.has("role")) {syncRoleOptions(root,options);root.querySelector("[data-setup-role]").value=params.get("role");}
    if(window.UAIXCatalogPicker){
      const picker=window.UAIXCatalogPicker,projectGroups=()=>picker.projectGroups(root.querySelector("[data-project-primary]"));
      const roleBox=root.querySelector("[data-setup-roles]"),catalog=JSON.parse(roleBox.dataset.roleCatalog);
      const createRole=roleBox.querySelector("[data-setup-role]");
      picker.mount(createRole,{key:"create-role",role:true,groups:()=>{const p=window.UAIXNativeProject.selection(root);return picker.roleGroups(catalog,p?.project_types?.length?p.project_types:["__shared_only__"],createRole,root);}});
      const addRole=addAgent.querySelector("[data-add-agent-role]");
      picker.mount(addRole,{key:"add-role",role:true,groups:()=>picker.roleGroups(catalog,null,addRole,root)});
      picker.mount(addProject.querySelector("[data-add-project-type]"),{key:"add-project",groups:projectGroups});
      for(const key of ["project","project-add","project-remove","primary"]){const f=updateOnly.querySelector('[data-update-param="'+key+'"]');picker.mount(f,{key:"update-"+key,multiple:key!=="primary",ordered:key==="project",primary:key==="project",empty:f.placeholder,groups:projectGroups});}
    }
    render();
    window.addEventListener("pageshow",render);
    if (window.UAIXNativeProject) window.UAIXNativeProject.ready(root);
    if(root.querySelector("[data-simple-project-selector]")){
      const initialized=root.querySelector('[data-project-controls-state="ready"]')&&options.prompt_builder&&options.prompt_builder.schema;
      if(promptCopyButton)promptCopyButton.disabled=(!existing()&&!initialized)||!canRender()||(isReport()&&!reportFields().valid);
      const advanced=root.querySelector("[data-simple-features-more]");
      if(advanced&&(featureInput(root,"advanced-persona").checked||!featureInput(root,"loops").checked))advanced.open=true;
    }

    if (controls) {
      controls.addEventListener("change", function(){render();});
      const resetInvalid=root.querySelector("[data-reset-invalid-url]");
      if(resetInvalid)resetInvalid.addEventListener("click",function(){invalidUrl=false;if(invalid)invalid.hidden=true;resetInvalid.hidden=true;render();});
      controls.addEventListener("input", function(event){if(event.target.matches("[data-project-custom], [data-setup-custom-role], [data-update-request], [data-add-agent-target], [data-add-agent-custom], [data-add-project-custom], [data-update-param], [data-report-field]"))render();});
    }

    if (copyButton) {
      copyButton.addEventListener("click", function () {
        if (!canRender()) return;
        writeClipboard(currentUrl()).then(function () {
          if (status) {
            status.textContent = root.getAttribute("data-copy-success") || "Copied";
          }
        }).catch(function () {
          if (status) {
            status.textContent = root.getAttribute("data-copy-failed") || "Copy unavailable";
            if(output){output.focus();output.select();}
          }
        });
      });
    }

    if (promptCopyButton) {
      promptCopyButton.addEventListener("click", function () {
        if (!canRender() || (isReport()&&!reportFields().valid)) return;
        const prompt = promptOutput ? promptOutput.value : currentPrompt(currentUrl());

        writeClipboard(prompt).then(function () {
          if (promptStatus) {
            promptStatus.textContent = root.getAttribute("data-prompt-copy-success") || "Prompt copied";
          }
        }).catch(function () {
          if (promptStatus) {
            promptStatus.textContent = root.getAttribute("data-prompt-copy-failed") || "Prompt copy unavailable";
            const preview = root.querySelector("[data-simple-prompt-preview]");
            if (promptOutput) { if (preview) preview.open = true; promptOutput.focus(); promptOutput.select(); }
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
