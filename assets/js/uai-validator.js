(function () {
  if (window.uaiValidatorWorkbenchReady) {
    return;
  }

  window.uaiValidatorWorkbenchReady = true;

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function parseExamples(root) {
    let serialized = root.getAttribute("data-validator-examples") || "";
    const script = root.querySelector(".uai-validator-examples");

    if (!serialized && script && script.textContent) {
      serialized = script.textContent;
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

  function checkedAtTimestamp() {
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
    } catch (error) {
      timestamp = new Date(NaN);
    }

    if (isNaN(timestamp.getTime())) {
      timestamp = new Date();
    }

    return timestamp.toISOString();
  }

  function httpClientError(code, message) {
    const error = new Error(message);

    error.code = code;
    return error;
  }

  function requestJson(url, options) {
    if (!window.UAIXHttp || typeof window.UAIXHttp.requestJson !== "function") {
      return Promise.reject(
        httpClientError(
          "client-unavailable",
          "The shared HTTP client is unavailable. Reload this page before retrying."
        )
      );
    }

    return window.UAIXHttp.requestJson(url, options);
  }

  function requestErrorMessage(error, label) {
    const code = error && error.code ? String(error.code) : "";
    const status = error && error.status ? Number(error.status) : 0;

    if (code === "client-unavailable") {
      return "The shared HTTP client is unavailable. Reload this page before retrying.";
    }
    if (code === "timeout") {
      return label + " timed out. Check your connection and retry.";
    }
    if (code === "aborted") {
      return label + " was cancelled before it completed.";
    }
    if (code === "response-too-large") {
      return label + " returned more data than this page accepts.";
    }
    if (code === "unexpected-content-type" || code === "malformed-response") {
      return label + " returned an invalid JSON response.";
    }
    if (code === "unexpected-payload") {
      return label + " returned JSON that did not match the published response shape.";
    }
    if (code === "http-status") {
      return label + " failed with HTTP status " + String(status || "unknown") + ".";
    }
    if (code === "network-error") {
      return label + " could not reach the UAIX API. Check your connection and retry.";
    }

    return label + " could not be completed. Retry the request.";
  }

  function abortRequest(controller) {
    if (controller && !controller.signal.aborted) {
      controller.abort();
    }
  }

  function normalizeJson(value) {
    try {
      return JSON.stringify(value);
    } catch (error) {
      return "";
    }
  }

  function parseJsonValue(value) {
    try {
      return {
        ok: true,
        value: JSON.parse(value)
      };
    } catch (error) {
      return {
        ok: false,
        error: error
      };
    }
  }

  function formatDateTime(value) {

    if (!value) {
      return "Not run yet";
    }

    const parsed = new Date(value);

    if (isNaN(parsed.getTime())) {
      return String(value);
    }

    try {
      return parsed.toLocaleString(undefined, {
        dateStyle: "medium",
        timeStyle: "short"
      });
    } catch (error) {
      return parsed.toLocaleString();
    }
  }

  function formatScenarioLabel(scenario) {
    if (scenario === "completed-response") {
      return "Completed response";
    }

    if (scenario === "typed-error") {
      return "Typed error";
    }

    return "Accepted async task";
  }

  function formatNormalizationLabel(mode) {
    if (mode === "keyless-json") {
      return "Keyless JSON";
    }

    if (mode === "minified-keyed-json") {
      return "Minified keyed JSON";
    }

    return "Keyed JSON";
  }

  function formatPathLabel(url) {
    let parsed;
    let path;

    if (!url) {
      return "";
    }

    try {
      parsed = new URL(url, window.location.href);
      path = parsed.pathname + (parsed.search || "");

      if (parsed.origin !== window.location.origin) {
        return parsed.host + path;
      }

      return path || parsed.href;
    } catch (error) {
      return String(url);
    }
  }

  function safeNavigationUrl(value) {
    const raw = String(value || "").trim();
    let parsed;

    if (!raw) {
      return "";
    }

    try {
      parsed = new URL(raw, window.location.href);
      if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
        return "";
      }
      if (parsed.origin === window.location.origin) {
        return parsed.pathname + parsed.search + parsed.hash;
      }

      return parsed.href;
    } catch (error) {
      return "";
    }
  }

  function resolveRecordPayload(payload) {
    if (!payload) {
      return null;
    }

    if (payload.conformance_record) {
      return payload.conformance_record;
    }

    if (payload.profile === "uai.conformance.result.v1" && payload.body) {
      return payload;
    }

    return null;
  }

  function buildDownloadFilename(record) {
    const messageId = record && record.message_id ? String(record.message_id) : "uai-conformance-record";
    const safeId = messageId.replace(/[^A-Za-z0-9._-]+/g, "-").replace(/^-+|-+$/g, "");

    return (safeId || "uai-conformance-record") + ".json";
  }

  function buildMockDownloadFilename(payload) {
    const response = payload && payload.response_message ? payload.response_message : null;
    const messageId = response && response.message_id ? String(response.message_id) : "";
    const safeId = messageId.replace(/[^A-Za-z0-9._-]+/g, "-").replace(/^-+|-+$/g, "");

    if (safeId) {
      return safeId + ".json";
    }

    return "uai-mock-exchange-" + (payload && payload.scenario ? payload.scenario : "response") + ".json";
  }

  function downloadJson(payload, filename) {
    const blob = new Blob([payload], { type: "application/json;charset=utf-8" });
    const url = window.URL.createObjectURL(blob);
    const anchor = document.createElement("a");

    anchor.href = url;
    anchor.download = filename;
    document.body.appendChild(anchor);
    anchor.click();
    document.body.removeChild(anchor);
    window.URL.revokeObjectURL(url);
  }

  function setBusyLabel(button, busy, busyLabel) {
    if (!button) {
      return;
    }

    if (!button.dataset.originalLabel) {
      button.dataset.originalLabel = button.textContent;
    }

    button.disabled = !!busy;
    button.textContent = busy ? busyLabel : button.dataset.originalLabel;
  }

  function setDownloadState(button, payload, filename) {
    if (!button) {
      return;
    }

    if (!payload) {
      button.disabled = true;
      delete button.dataset.payload;
      delete button.dataset.filename;
      return;
    }

    button.disabled = false;
    button.dataset.payload = payload;
    button.dataset.filename = filename;
  }

  function renderIssueItems(issues) {
    return issues
      .map(function (issue) {
        const code = issue && issue.code ? String(issue.code) : "issue";
        const severity = issue && issue.severity ? String(issue.severity).toUpperCase() : "NOTE";
        const help = issue && issue.help_url ? String(issue.help_url) : "";
        const safeHelp = safeNavigationUrl(help);
        const parts = [
          '<li><div class="uai-validator-issue-meta">',
          '<span class="uai-validator-issue-pill">' + escapeHtml(severity) + "</span>",
          '<span class="uai-validator-issue-pill uai-validator-issue-pill--code">' + escapeHtml(code) + "</span>",
          "</div>",
          '<p class="uai-validator-issue-message">' + escapeHtml(issue && issue.message ? issue.message : "Issue details unavailable.") + "</p>",
          '<code class="uai-validator-issue-path">' + escapeHtml(issue && issue.path ? issue.path : "$") + "</code>"
        ];

        if (safeHelp) {
          parts.push(
            '<a class="uai-validator-issue-help" href="' +
              escapeHtml(safeHelp) +
              '">Open supporting route</a>'
          );
        }

        parts.push("</li>");
        return parts.join("");
      })
      .join("");
  }

  function setCardValue(root, selector, value) {
    const node = root.querySelector(selector);

    if (node) {
      node.textContent = value;
    }
  }

  function setPanelMessage(panel, title, detail) {
    if (!panel) {
      return;
    }

    panel.innerHTML =
      "<h4>" +
      escapeHtml(title) +
      "</h4><p>" +
      escapeHtml(detail) +
      "</p>";
  }

  function updateIssuePanel(panel, countNode, listNode, issues) {
    if (!panel || !countNode || !listNode) {
      return;
    }

    countNode.textContent = String(issues.length);
    panel.hidden = !issues.length;
    listNode.innerHTML = issues.length ? renderIssueItems(issues) : "";
  }

  function routeEntriesFromMap(map, definitions) {
    const entries = [];
    const seen = {};

    definitions.forEach(function (definition) {
      const url = map && map[definition.key] ? String(map[definition.key]) : "";

      if (!url || seen[url]) {
        return;
      }

      seen[url] = true;
      entries.push({
        label: definition.label,
        detail: definition.detail,
        url: url,
        eyebrow: definition.eyebrow || "Route"
      });
    });

    return entries;
  }

  function resolveValidationArtifacts(payload) {
    const record = resolveRecordPayload(payload);
    const artifactMap =
      record &&
      record.body &&
      record.body.artifacts &&
      typeof record.body.artifacts === "object"
        ? record.body.artifacts
        : null;
    const artifactDefinitions = [
      {
        key: "catalog_url",
        label: "REST catalog",
        detail: "Resolve the machine-facing route inventory behind this proof run."
      },
      {
        key: "schema_url",
        label: "Schema route",
        detail: "Inspect the exact profile schema used during validation."
      },
      {
        key: "registry_url",
        label: "Registry route",
        detail: "Confirm the published profile identity and pairing metadata."
      },
      {
        key: "example_url",
        label: "Example fixture",
        detail: "Compare the checked packet against the published source fixture."
      },
      {
        key: "field_registry_url",
        label: "Field registry",
        detail: "Verify keyed-to-keyless field ordering and nested body order."
      },
      {
        key: "transport_bindings_url",
        label: "Transport bindings",
        detail: "Review the current published transport guidance for the packet."
      },
      {
        key: "trust_channels_url",
        label: "Trust channels",
        detail: "Check the trust and identity lane guidance attached to the record."
      },
      {
        key: "conformance_levels_url",
        label: "Conformance levels",
        detail: "Carry the right public support claim after the validation result."
      },
      {
        key: "error_registry_url",
        label: "Error registry",
        detail: "Use the published error vocabulary when an issue has to be resolved."
      },
      {
        key: "validate_url",
        label: "Validate route",
        detail: "Re-run the machine-facing POST route with the same packet."
      }
    ];

    if (artifactMap) {
      return routeEntriesFromMap(artifactMap, artifactDefinitions);
    }

    return routeEntriesFromMap(
      {
        schema_url: payload && payload.schema_route_url ? payload.schema_route_url : "",
        registry_url: payload && payload.registry_route_url ? payload.registry_route_url : ""
      },
      [
        {
          key: "schema_url",
          label: "Schema route",
          detail: "Inspect the matching profile schema."
        },
        {
          key: "registry_url",
          label: "Registry route",
          detail: "Check the matching published profile entry."
        }
      ]
    );
  }

  function buildNextStepEntries(root, payload, artifactEntries) {
    const entries = [];
    const examplesPage = root.getAttribute("data-examples-page") || "";
    const apiReferencePage = root.getAttribute("data-api-reference-page") || "";
    const conformancePackPage = root.getAttribute("data-conformance-pack-page") || "";
    const implementationsPage = root.getAttribute("data-implementations-page") || "";
    let fieldRegistryEntry = null;
    let schemaEntry = null;
    let errorEntry = null;

    function push(url, label, detail, eyebrow) {
      if (!url) {
        return;
      }

      entries.push({
        url: url,
        label: label,
        detail: detail,
        eyebrow: eyebrow || "Next"
      });
    }

    artifactEntries.forEach(function (entry) {
      if (entry.label === "Field registry") {
        fieldRegistryEntry = entry;
      }

      if (entry.label === "Schema route") {
        schemaEntry = entry;
      }

      if (entry.label === "Error registry") {
        errorEntry = entry;
      }
    });

    if (payload && payload.valid) {
      push(
        implementationsPage,
        "Implementation tracks",
        "Carry the passing packet into the named public support lane instead of inventing a broader runtime claim.",
        "Support"
      );
      push(
        conformancePackPage,
        "Conformance pack",
        "Attach the validator record to the broader reusable launch packet when review widens.",
        "Release"
      );
      push(
        apiReferencePage,
        "API reference",
        "Keep the live route contract beside the exported validator record when automation is the next step.",
        "Machine"
      );
      push(
        examplesPage,
        "Examples",
        "Compare the passing packet against the published fixtures before release notes or support claims are written.",
        "Review"
      );
    } else {
      push(
        examplesPage,
        "Examples",
        "Start from the nearest published fixture before changing your envelope or workflow assumptions.",
        "Debug"
      );

      if (schemaEntry) {
        push(
          schemaEntry.url,
          schemaEntry.label,
          "Check the exact structure that the current packet failed to satisfy.",
          "Schema"
        );
      }

      if (fieldRegistryEntry) {
        push(
          fieldRegistryEntry.url,
          fieldRegistryEntry.label,
          "Review the canonical field order when compact transport or nested-body alignment is involved.",
          "Order"
        );
      }

      if (errorEntry) {
        push(
          errorEntry.url,
          errorEntry.label,
          "Use the published error vocabulary instead of inventing local failure names.",
          "Errors"
        );
      }

      push(
        apiReferencePage,
        "API reference",
        "Use the live route handbook when debugging the machine-facing contract around the failing packet.",
        "Routes"
      );
    }

    return entries;
  }

  function renderLinkCards(entries, className) {
    return entries
      .map(function (entry) {
        const detail = entry && entry.detail ? String(entry.detail) : "";
        const eyebrow = entry && entry.eyebrow ? String(entry.eyebrow) : "Open";
        const safeUrl = safeNavigationUrl(entry && entry.url ? entry.url : "");
        const pathLabel = formatPathLabel(safeUrl);

        if (!safeUrl) {
          return "";
        }

        return (
          '<a class="' +
          escapeHtml(className) +
          '" href="' +
          escapeHtml(safeUrl) +
          '">' +
          '<span>' +
          escapeHtml(eyebrow) +
          "</span>" +
          "<strong>" +
          escapeHtml(entry.label) +
          "</strong>" +
          (pathLabel ? "<code>" + escapeHtml(pathLabel) + "</code>" : "") +
          (detail ? "<small>" + escapeHtml(detail) + "</small>" : "") +
          "</a>"
        );
      })
      .join("");
  }

  function updateRecordPanel(root, payload) {
    const recordPanel = root.querySelector("[data-validator-record-panel]");
    const recordCode = root.querySelector("[data-validator-record]");
    const downloadButton = root.querySelector("[data-validator-download]");
    const record = resolveRecordPayload(payload);

    if (!record || !recordPanel || !recordCode || !downloadButton) {
      if (recordPanel) {
        recordPanel.hidden = true;
      }

      setDownloadState(downloadButton, "", "");
      return;
    }

    const recordJson = JSON.stringify(record, null, 2);
    recordCode.textContent = recordJson;
    recordPanel.hidden = false;
    setDownloadState(
      downloadButton,
      recordJson,
      payload.download_filename || buildDownloadFilename(record)
    );
  }

  function renderValidationResult(root, payload) {
    const summary = root.querySelector("[data-validator-summary]");
    const meta = root.querySelector("[data-validator-meta]");
    const emptyPanel = root.querySelector("[data-validator-empty-panel]");
    const errors = [].concat(payload && payload.errors ? payload.errors : []);
    const warnings = [].concat(payload && payload.warnings ? payload.warnings : []);
    const artifacts = resolveValidationArtifacts(payload);
    const nextSteps = buildNextStepEntries(root, payload, artifacts);
    const artifactsPanel = root.querySelector("[data-validator-artifacts-panel]");
    const artifactsContainer = root.querySelector("[data-validator-artifacts]");
    const nextStepsPanel = root.querySelector("[data-validator-next-steps-panel]");
    const nextStepsContainer = root.querySelector("[data-validator-next-steps]");
    const state = payload && payload.valid ? (warnings.length ? "warn" : "pass") : "fail";

    root.setAttribute("data-validator-state", state);
    updateRecordPanel(root, payload);

    setCardValue(
      root,
      "[data-validator-stat-status]",
      payload && payload.valid ? (warnings.length ? "Pass with warnings" : "Pass") : "Fail"
    );
    setCardValue(root, "[data-validator-stat-profile]", payload && payload.profile ? payload.profile : "unknown");
    setCardValue(root, "[data-validator-stat-errors]", String(payload && payload.error_count ? payload.error_count : errors.length));
    setCardValue(root, "[data-validator-stat-warnings]", String(payload && payload.warning_count ? payload.warning_count : warnings.length));
    setCardValue(
      root,
      "[data-validator-stat-normalization]",
      formatNormalizationLabel(
        payload && payload.normalization && payload.normalization.mode
          ? payload.normalization.mode
          : "keyed-json"
      )
    );
    setCardValue(root, "[data-validator-stat-checked]", formatDateTime(payload && payload.checked_at ? payload.checked_at : ""));

    if (summary) {
      summary.textContent =
        payload && payload.valid
          ? warnings.length
            ? "Message passes required checks with warnings to review"
            : "Message passes the published profile and policy checks"
          : "Message failed one or more published profile or policy checks";

      try {
        summary.focus({ preventScroll: true });
      } catch (error) {
        summary.focus();
      }
    }

    if (meta) {
      meta.textContent =
        "Profile: " +
        (payload && payload.profile ? payload.profile : "unknown") +
        " | Normalization: " +
        formatNormalizationLabel(
          payload && payload.normalization && payload.normalization.mode
            ? payload.normalization.mode
            : "keyed-json"
        ) +
        " | Checked: " +
        formatDateTime(payload && payload.checked_at ? payload.checked_at : "");
    }

    updateIssuePanel(
      root.querySelector("[data-validator-errors-panel]"),
      root.querySelector("[data-validator-errors-count]"),
      root.querySelector("[data-validator-errors-list]"),
      errors
    );
    updateIssuePanel(
      root.querySelector("[data-validator-warnings-panel]"),
      root.querySelector("[data-validator-warnings-count]"),
      root.querySelector("[data-validator-warnings-list]"),
      warnings
    );

    if (emptyPanel) {
      emptyPanel.hidden = !!(errors.length || warnings.length);
      setPanelMessage(
        emptyPanel,
        payload && payload.valid ? "Ready for the next proof step" : "Fix the packet and re-run",
        payload && payload.valid
          ? "This packet can now move into the live mock exchange, the conformance pack, and the named implementation lane without relying on private review notes."
          : "Use the grouped issues and the resolved public artifacts below to correct the packet, then validate again before you move into release or support claims."
      );
    }

    if (artifactsPanel && artifactsContainer) {
      artifactsPanel.hidden = !artifacts.length;
      artifactsContainer.innerHTML = artifacts.length
        ? renderLinkCards(artifacts, "uai-validator-artifact")
        : "";
    }

    if (nextStepsPanel && nextStepsContainer) {
      nextStepsPanel.hidden = !nextSteps.length;
      nextStepsContainer.innerHTML = nextSteps.length
        ? renderLinkCards(nextSteps, "uai-validator-action")
        : "";
    }
  }

  function renderValidationClientError(root, message) {
    renderValidationResult(root, {
      valid: false,
      checked_at: checkedAtTimestamp(),
      profile: "unknown",
      error_count: 1,
      warning_count: 0,
      errors: [
        {
          severity: "error",
          code: "client_error",
          path: "$",
          message: message
        }
      ],
      warnings: []
    });
  }

  function renderMockIdle(root, options) {
    const emptyPanel = root.querySelector("[data-validator-mock-empty-panel]");
    const issuesPanel = root.querySelector("[data-validator-mock-issues-panel]");
    const linksPanel = root.querySelector("[data-validator-mock-links-panel]");
    const responsePanel = root.querySelector("[data-validator-mock-response-panel]");
    const downloadButton = root.querySelector("[data-validator-download-mock]");

    root.setAttribute("data-validator-mock-state", "idle");
    setCardValue(
      root,
      "[data-validator-mock-scenario]",
      options && options.scenario ? options.scenario : "Accepted async task"
    );
    setCardValue(root, "[data-validator-mock-http]", "Not run yet");
    setCardValue(root, "[data-validator-mock-profile]", "No response yet");
    setCardValue(root, "[data-validator-mock-validation]", "Awaiting proof run");

    if (root.querySelector("[data-validator-mock-summary]")) {
      root.querySelector("[data-validator-mock-summary]").textContent =
        options && options.summary
          ? options.summary
          : "Ready when the packet is validated";
    }

    if (root.querySelector("[data-validator-mock-meta]")) {
      root.querySelector("[data-validator-mock-meta]").textContent =
        options && options.meta
          ? options.meta
          : "Run a passing packet through the live mock exchange to inspect one deterministic response shape before a runtime-specific track exists.";
    }

    if (emptyPanel) {
      emptyPanel.hidden = false;
      setPanelMessage(
        emptyPanel,
        options && options.title
          ? options.title
          : "Use the mock exchange after a passing validation",
        options && options.detail
          ? options.detail
          : "The live reference route returns deterministic accepted, completed, and typed-error envelopes so you can inspect one conforming response shape before a runtime track publishes its own server behavior."
      );
    }

    if (issuesPanel) {
      issuesPanel.hidden = true;
    }

    if (linksPanel) {
      linksPanel.hidden = true;
    }

    if (responsePanel) {
      responsePanel.hidden = true;
    }

    setDownloadState(downloadButton, "", "");
  }

  function resolveMockLinks(root, payload) {
    const entries = routeEntriesFromMap(payload && payload.links ? payload.links : {}, [
      {
        key: "catalog_url",
        label: "REST catalog",
        detail: "Keep the route inventory beside the response proof."
      },
      {
        key: "validate_url",
        label: "Validate route",
        detail: "Re-run the checked request against the machine-facing validation route."
      },
      {
        key: "field_registry_url",
        label: "Field registry",
        detail: "Confirm the published order for the request and response shapes."
      },
      {
        key: "response_example_url",
        label: "Response example",
        detail: "Compare the returned envelope against the published response-side fixture."
      },
      {
        key: "task_status_example_url",
        label: "Task-status example",
        detail: "Use the async follow-up fixture when the accepted-task scenario is the next proof step."
      }
    ]);

    function push(url, label, detail, eyebrow) {
      if (!url) {
        return;
      }

      entries.push({
        url: url,
        label: label,
        detail: detail,
        eyebrow: eyebrow || "Open"
      });
    }

    push(
      root.getAttribute("data-api-reference-page") || "",
      "API reference",
      "Use the live route handbook when the mock proof needs a documented HTTP contract.",
      "Machine"
    );
    push(
      root.getAttribute("data-implementations-page") || "",
      "Implementation tracks",
      "Carry the response proof into the named public support lane instead of treating it as a generic runtime claim.",
      "Support"
    );

    return entries;
  }

  function renderMockResult(root, payload) {
    const response = payload && payload.response_message ? payload.response_message : payload;
    const responseValidation =
      payload &&
      payload.response_validation &&
      typeof payload.response_validation === "object"
        ? payload.response_validation
        : {};
    const issues = []
      .concat(responseValidation.errors || [])
      .concat(responseValidation.warnings || []);
    const links = resolveMockLinks(root, payload);
    const responseJson = JSON.stringify(response, null, 2);
    const issuesPanel = root.querySelector("[data-validator-mock-issues-panel]");
    const issuesCount = root.querySelector("[data-validator-mock-issues-count]");
    const issuesList = root.querySelector("[data-validator-mock-issues]");
    const linksPanel = root.querySelector("[data-validator-mock-links-panel]");
    const linksContainer = root.querySelector("[data-validator-mock-links]");
    const responsePanel = root.querySelector("[data-validator-mock-response-panel]");
    const responseCode = root.querySelector("[data-validator-mock-response]");
    const emptyPanel = root.querySelector("[data-validator-mock-empty-panel]");
    const downloadButton = root.querySelector("[data-validator-download-mock]");
    const mockState =
      responseValidation && responseValidation.valid === false
        ? "fail"
        : issues.length
          ? "warn"
          : "pass";

    root.setAttribute("data-validator-mock-state", mockState);

    if (root.querySelector("[data-validator-mock-summary]")) {
      root.querySelector("[data-validator-mock-summary]").textContent =
        payload && payload.summary
          ? payload.summary
          : "The live mock exchange returned a deterministic response.";
    }

    if (root.querySelector("[data-validator-mock-meta]")) {
      root.querySelector("[data-validator-mock-meta]").textContent =
        "Scenario: " +
        formatScenarioLabel(payload && payload.scenario ? payload.scenario : "accepted-task") +
        " | HTTP: " +
        String(payload && payload.http_status ? payload.http_status : "n/a") +
        " | Response profile: " +
        (payload && payload.response_profile
          ? payload.response_profile
          : response && response.profile
            ? response.profile
            : "unknown");
    }

    setCardValue(
      root,
      "[data-validator-mock-scenario]",
      formatScenarioLabel(payload && payload.scenario ? payload.scenario : "accepted-task")
    );
    setCardValue(root, "[data-validator-mock-http]", String(payload && payload.http_status ? payload.http_status : "n/a"));
    setCardValue(
      root,
      "[data-validator-mock-profile]",
      payload && payload.response_profile
        ? payload.response_profile
        : response && response.profile
          ? response.profile
          : "unknown"
    );
    setCardValue(
      root,
      "[data-validator-mock-validation]",
      responseValidation && responseValidation.valid === false
        ? "Response needs review"
        : issues.length
          ? "Pass with notes"
          : "Response passes checks"
    );

    if (emptyPanel) {
      emptyPanel.hidden = true;
    }

    if (issuesPanel && issuesCount && issuesList) {
      issuesPanel.hidden = !issues.length;
      issuesCount.textContent = String(issues.length);
      issuesList.innerHTML = issues.length ? renderIssueItems(issues) : "";
    }

    if (linksPanel && linksContainer) {
      linksPanel.hidden = !links.length;
      linksContainer.innerHTML = links.length
        ? renderLinkCards(links, "uai-validator-action")
        : "";
    }

    if (responsePanel && responseCode) {
      responsePanel.hidden = false;
      responseCode.textContent = responseJson;
    }

    setDownloadState(
      downloadButton,
      responseJson,
      buildMockDownloadFilename(payload)
    );
  }

  function renderMockClientError(root, message) {
    renderMockIdle(root, {
      summary: "Mock exchange request could not run",
      meta: message,
      title: "Revalidate before running the mock exchange",
      detail: message
    });

    root.setAttribute("data-validator-mock-state", "fail");
    setCardValue(root, "[data-validator-mock-validation]", "Blocked");
  }

  function updateExampleButtons(root, activeIdentifier) {
    root.querySelectorAll(".uai-validator-load-example").forEach(function (button) {
      const isActive = button.getAttribute("data-example") === activeIdentifier;

      button.classList.toggle("is-active", isActive);
      button.setAttribute("aria-pressed", isActive ? "true" : "false");
    });
  }

  function runJsonRequest(url, body, signal, acceptedStatuses) {
    return requestJson(url, {
      method: "POST",
      headers: {
        Accept: "application/json"
      },
      json: body,
      signal: signal,
      acceptedStatuses: acceptedStatuses,
      timeoutMs: 12000,
      maxResponseBytes: 2 * 1024 * 1024
    }).then(function (payload) {
      return {
        body: payload
      };
    });
  }

  document.querySelectorAll(".uai-validator-workbench").forEach(function (root) {
    const validateEndpoint = root.getAttribute("data-validate-endpoint");
    const mockEndpoint = root.getAttribute("data-mock-endpoint");
    const examples = parseExamples(root);
    const defaultExample = root.getAttribute("data-default-example") || "";
    const form = root.querySelector(".uai-validator-form");
    const textarea = root.querySelector(".uai-validator-textarea");
    const submitButton = root.querySelector("[data-validator-submit]");
    const downloadRecordButton = root.querySelector("[data-validator-download]");
    const formatButton = root.querySelector(".uai-validator-format-json");
    const resetButton = root.querySelector(".uai-validator-reset-input");
    const mockButton = root.querySelector("[data-validator-run-mock]");
    const mockScenario = root.querySelector(".uai-validator-mock-scenario");
    const normalizationMode = root.querySelector(".uai-validator-normalization-mode");
    const mockDownloadButton = root.querySelector("[data-validator-download-mock]");
    let activeRequestController = null;

    function beginRequest() {
      abortRequest(activeRequestController);
      activeRequestController = new window.AbortController();
      return activeRequestController;
    }

    function isCurrentRequest(controller) {
      return activeRequestController === controller;
    }

    function finishRequest(controller) {
      if (isCurrentRequest(controller)) {
        activeRequestController = null;
      }
    }

    function cancelActiveRequest() {
      if (!activeRequestController) {
        return;
      }

      abortRequest(activeRequestController);
      activeRequestController = null;
      if (submitButton && submitButton.dataset.originalLabel) {
        setBusyLabel(submitButton, false, "");
      }
      if (mockButton && mockButton.dataset.originalLabel) {
        setBusyLabel(mockButton, false, "");
      }
    }

    function setMockEnabled(enabled) {
      if (!mockButton) {
        return;
      }

      mockButton.disabled = !enabled;
    }

    function markDirty() {
      cancelActiveRequest();
      root.dataset.validationDirty = "true";
      setMockEnabled(false);

      if (root.dataset.validationCompleted === "true") {
        renderMockIdle(root, {
          summary: "Revalidate before running the live mock exchange",
          meta: "The message changed after the last validation run.",
          title: "Validate the updated packet first",
          detail: "The mock exchange should only run against the same packet that most recently passed the validator."
        });
      }
    }

    function applyExample(identifier, focusEditor) {
      if (!identifier || !examples[identifier] || !textarea) {
        return false;
      }

      textarea.value = JSON.stringify(examples[identifier].message, null, 2);
      updateExampleButtons(root, identifier);
      markDirty();

      if (focusEditor) {
        textarea.focus();
      }

      return true;
    }

    function useExample(identifier, focusEditor, button) {
      const exampleUrl = button
        ? button.getAttribute("data-example-url") || ""
        : "";

      if (applyExample(identifier, focusEditor) || !identifier || !exampleUrl || !textarea) {
        return;
      }

      button.disabled = true;
      button.setAttribute("aria-busy", "true");
      const requestController = beginRequest();

      requestJson(exampleUrl, {
        method: "GET",
        headers: {
          Accept: "application/json"
        },
        signal: requestController.signal,
        timeoutMs: 12000,
        maxResponseBytes: 1024 * 1024
      })
        .then(function (payload) {
          if (!isCurrentRequest(requestController)) {
            return;
          }
          if (!payload || !payload.message || typeof payload.message !== "object") {
            throw httpClientError(
              "unexpected-payload",
              "The validator fixture did not match the published response shape."
            );
          }

          finishRequest(requestController);
          examples[identifier] = {
            title: payload.title || identifier,
            message: payload.message
          };
          applyExample(identifier, focusEditor);
        })
        .catch(function (error) {
          if (!isCurrentRequest(requestController)) {
            return;
          }
          renderValidationClientError(root, requestErrorMessage(error, "Fixture request"));
        })
        .finally(function () {
          finishRequest(requestController);
          button.disabled = false;
          button.removeAttribute("aria-busy");
        });
    }

    root.querySelectorAll(".uai-validator-load-example").forEach(function (button) {
      button.addEventListener("click", function () {
        useExample(button.getAttribute("data-example"), true, button);
      });
    });

    if (downloadRecordButton) {
      downloadRecordButton.addEventListener("click", function () {
        if (!downloadRecordButton.dataset.payload) {
          return;
        }

        downloadJson(
          downloadRecordButton.dataset.payload,
          downloadRecordButton.dataset.filename || "uai-conformance-record.json"
        );
      });
    }

    if (mockDownloadButton) {
      mockDownloadButton.addEventListener("click", function () {
        if (!mockDownloadButton.dataset.payload) {
          return;
        }

        downloadJson(
          mockDownloadButton.dataset.payload,
          mockDownloadButton.dataset.filename || "uai-mock-exchange-response.json"
        );
      });
    }

    if (formatButton && textarea) {
      formatButton.addEventListener("click", function () {
        const parsed = parseJsonValue(textarea.value);

        if (!parsed.ok) {
          renderValidationClientError(root, "The validator input must be valid JSON before it can be formatted.");
          renderMockIdle(root, {
            summary: "Formatting is blocked until the JSON parses",
            meta: "Fix the editor contents, then validate again.",
            title: "Correct the JSON first",
            detail: "Formatting only works on valid JSON input."
          });
          return;
        }

        textarea.value = JSON.stringify(parsed.value, null, 2);
        markDirty();
      });
    }

    if (resetButton) {
      resetButton.addEventListener("click", function () {
        useExample(defaultExample, true);
      });
    }

    if (textarea) {
      textarea.addEventListener("input", markDirty);
    }

    if (normalizationMode) {
      normalizationMode.addEventListener("change", markDirty);
    }

    window.addEventListener("pagehide", function () {
      abortRequest(activeRequestController);
      activeRequestController = null;
    }, { once: true });

    renderMockIdle(root, null);
    updateExampleButtons(root, defaultExample);

    if (!form || !textarea || !validateEndpoint) {
      return;
    }

    form.addEventListener("submit", function (event) {
      let requestMessage = null;
      const mode = normalizationMode ? normalizationMode.value : "keyed-json";

      event.preventDefault();
      const parsed = parseJsonValue(textarea.value);

      if (!parsed.ok) {
        renderValidationClientError(root, "The validator input must be valid JSON.");
        renderMockIdle(root, {
          summary: "Revalidate after correcting the JSON",
          meta: "The current editor contents could not be parsed.",
          title: "Correct the JSON first",
          detail: "The live mock exchange stays disabled until the packet parses and passes the validator."
        });
        return;
      }

      requestMessage = parsed.value;
      setBusyLabel(submitButton, true, "Validating...");
      setMockEnabled(false);

      const requestController = beginRequest();
      runJsonRequest(
        validateEndpoint,
        {
          message: requestMessage,
          normalization_mode: mode
        },
        requestController.signal,
        [422]
      )
        .then(function (result) {
          if (!isCurrentRequest(requestController)) {
            return;
          }
          if (!result.body || (!result.body.status && !result.body.errors && typeof result.body.valid === "undefined")) {
            renderValidationClientError(
              root,
              "The validator endpoint returned an unexpected response."
            );
            renderMockIdle(root, {
              summary: "Validation did not finish cleanly",
              meta: "The response body did not match the published validator shape.",
              title: "Resolve the validator response first",
              detail: "The live mock exchange stays locked until the validator returns a usable result packet."
            });
            return;
          }

          renderValidationResult(root, result.body);
          root.dataset.validationCompleted = "true";
          root.dataset.validationDirty = "false";
          root.dataset.lastValidatedMessage = normalizeJson(requestMessage);
          root.dataset.lastValidationMode = mode;

          if (result.body.valid && mockEndpoint) {
            setMockEnabled(true);
            renderMockIdle(root, {
              summary: "Validated packet ready for live response proof",
              meta: "Choose a scenario and run the same packet against the deterministic mock exchange.",
              title: "Choose the next response shape",
              detail: "Use accepted-task for async handoff, completed-response for an immediate result, or typed-error for a deterministic failure envelope."
            });
          } else {
            setMockEnabled(false);
            renderMockIdle(root, {
              summary: "Fix the packet before running the live mock exchange",
              meta: "Only the latest passing validator result unlocks the next proof step.",
              title: "Use the grouped issues first",
              detail: "Resolve the errors above, then re-run validation before you ask the live reference route for a response shape."
            });
          }
        })
        .catch(function (error) {

          if (!isCurrentRequest(requestController)) {
            return;
          }
          const message = requestErrorMessage(error, "Validator request");
          renderValidationClientError(root, message);
          renderMockIdle(root, {
            summary: "Validation request failed",
            meta: message,
            title: "Retry the validator first",
            detail: "The live mock exchange stays locked until the validator request succeeds."
          });
        })
        .finally(function () {
          if (!isCurrentRequest(requestController)) {
            return;
          }
          finishRequest(requestController);
          setBusyLabel(submitButton, false, "");
        });
    });

    if (!mockButton || !mockEndpoint) {
      return;
    }

    mockButton.addEventListener("click", function () {
      const parsed = parseJsonValue(textarea.value);
      const scenario = mockScenario ? mockScenario.value : "accepted-task";
      const mode = normalizationMode ? normalizationMode.value : "keyed-json";

      if (!parsed.ok) {
        renderMockClientError(root, "The editor contents must be valid JSON before the live mock exchange can run.");
        return;
      }

      if (root.dataset.validationDirty === "true" || root.dataset.validationCompleted !== "true") {
        renderMockClientError(root, "Re-run the validator on the current packet before using the live mock exchange.");
        return;
      }

      const requestMessage = parsed.value;

      if (normalizeJson(requestMessage) !== root.dataset.lastValidatedMessage) {
        renderMockClientError(root, "The packet changed after validation. Validate the current message again before using the live mock exchange.");
        return;
      }

      if (mode !== root.dataset.lastValidationMode) {
        renderMockClientError(root, "The normalization mode changed after validation. Validate the current message again before using the live mock exchange.");
        return;
      }

      const requestBody = {
        scenario: scenario,
        format: "exchange",
        normalization_mode: mode,
        message: requestMessage
      };

      if (scenario === "typed-error") {
        requestBody.error_code = "capability_not_supported";
      }

      setBusyLabel(mockButton, true, "Running mock exchange...");

      const requestController = beginRequest();
      runJsonRequest(mockEndpoint, requestBody, requestController.signal, [422, 501])
        .then(function (result) {
          if (!isCurrentRequest(requestController)) {
            return;
          }
          if (!result.body || (!result.body.kind && !result.body.response_message)) {
            renderMockClientError(root, "The mock exchange route returned an unexpected response.");
            return;
          }

          renderMockResult(root, result.body);
        })
        .catch(function (error) {
          if (!isCurrentRequest(requestController)) {
            return;
          }
          renderMockClientError(root, requestErrorMessage(error, "Mock exchange request"));
        })
        .finally(function () {
          if (!isCurrentRequest(requestController)) {
            return;
          }
          finishRequest(requestController);
          setBusyLabel(mockButton, false, "");
          setMockEnabled(true);
        });
    });
  });
})();
