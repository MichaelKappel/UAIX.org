/**
 * Bounded same-origin HTTP client shared by UAIX browser tools.
 *
 * Public interface: window.UAIXHttp.request(), requestJson(), requestBytes().
 */
(function () {
  "use strict";

  const DEFAULT_TIMEOUT_MS = 12_000;
  const MAX_TIMEOUT_MS = 30_000;
  const DEFAULT_MAX_RESPONSE_BYTES = 4 * 1024 * 1024;
  const MAX_RESPONSE_BYTES = 16 * 1024 * 1024;

  class UaixHttpError extends Error {
    constructor(code, message, details = {}) {
      super(message);
      this.name = "UaixHttpError";
      this.code = code;
      this.status = Number.isInteger(details.status) ? details.status : 0;
      this.url = typeof details.url === "string" ? details.url : "";
      if (details.cause) {
        this.cause = details.cause;
      }
    }
  }

  function timeoutValue(value) {
    const timeout = typeof value === "undefined" ? DEFAULT_TIMEOUT_MS : Number(value);

    if (!Number.isInteger(timeout) || timeout < 1 || timeout > MAX_TIMEOUT_MS) {
      throw new UaixHttpError(
        "invalid-timeout",
        "HTTP timeout must be an integer from 1 to " + MAX_TIMEOUT_MS + " milliseconds.",
      );
    }

    return timeout;
  }

  function responseByteLimit(value) {
    const limit = typeof value === "undefined" ? DEFAULT_MAX_RESPONSE_BYTES : Number(value);

    if (!Number.isInteger(limit) || limit < 1 || limit > MAX_RESPONSE_BYTES) {
      throw new UaixHttpError(
        "invalid-response-limit",
        "HTTP response limit must be an integer from 1 to " + MAX_RESPONSE_BYTES + " bytes.",
      );
    }

    return limit;
  }

  function acceptedHttpStatuses(value) {
    if (typeof value === "undefined") {
      return [];
    }

    if (!Array.isArray(value) || value.length > 16) {
      throw new UaixHttpError(
        "invalid-accepted-statuses",
        "Accepted HTTP statuses must be an array containing no more than 16 error status codes.",
      );
    }

    const statuses = [];
    for (const candidate of value) {
      const status = candidate;
      if (!Number.isInteger(status) || status < 400 || status > 599 || statuses.includes(status)) {
        throw new UaixHttpError(
          "invalid-accepted-statuses",
          "Accepted HTTP statuses must contain unique integers from 400 to 599.",
        );
      }
      statuses.push(status);
    }

    return statuses;
  }

  async function readResponseBytes(response, limit, url) {
    const declaredLength = String(response.headers.get("Content-Length") || "").trim();
    if (/^\d+$/u.test(declaredLength) && Number(declaredLength) > limit) {
      throw new UaixHttpError(
        "response-too-large",
        "HTTP response exceeds the " + limit + "-byte limit.",
        { url },
      );
    }

    if (!response.body || typeof response.body.getReader !== "function") {
      const bytes = new Uint8Array(await response.arrayBuffer());
      if (bytes.byteLength > limit) {
        throw new UaixHttpError(
          "response-too-large",
          "HTTP response exceeds the " + limit + "-byte limit.",
          { url },
        );
      }
      return bytes;
    }

    const reader = response.body.getReader();
    const chunks = [];
    let total = 0;

    while (true) {
      const result = await reader.read();
      if (result.done) {
        break;
      }
      const chunk = result.value instanceof Uint8Array
        ? result.value
        : new Uint8Array(result.value);
      total += chunk.byteLength;
      if (!Number.isSafeInteger(total) || total > limit) {
        try {
          await reader.cancel();
        } catch {
          // Preserve the size failure.
        }
        throw new UaixHttpError(
          "response-too-large",
          "HTTP response exceeds the " + limit + "-byte limit.",
          { url },
        );
      }
      chunks.push(chunk);
    }

    const bytes = new Uint8Array(total);
    let offset = 0;
    for (const chunk of chunks) {
      bytes.set(chunk, offset);
      offset += chunk.byteLength;
    }
    return bytes;
  }

  function parseJson(text, label = "HTTP response") {
    if (typeof text !== "string" || text.trim() === "") {
      throw new UaixHttpError("malformed-response", label + " did not contain JSON.");
    }

    try {
      return JSON.parse(text);
    } catch (cause) {
      throw new UaixHttpError("malformed-response", label + " contained malformed JSON.", {
        cause,
      });
    }
  }

  async function request(url, options = {}) {
    const {
      timeoutMs,
      maxResponseBytes,
      acceptedStatuses,
      responseType = "json",
      json,
      headers: suppliedHeaders = {},
      signal: suppliedSignal,
      ...fetchOptions
    } = options;
    const timeout = timeoutValue(timeoutMs);
    const responseLimit = responseByteLimit(maxResponseBytes);
    const permittedErrorStatuses = acceptedHttpStatuses(acceptedStatuses);
    const controller = new AbortController();
    const headers = new Headers(suppliedHeaders);
    let timedOut = false;
    let abortListener = null;

    if (!["bytes", "json", "text"].includes(responseType)) {
      throw new UaixHttpError(
        "invalid-response-type",
        "Unsupported HTTP response type: " + String(responseType) + ".",
      );
    }

    if (typeof json !== "undefined") {
      if (typeof fetchOptions.body !== "undefined") {
        throw new UaixHttpError(
          "invalid-request",
          "HTTP request cannot provide both body and json options.",
        );
      }
      headers.set("Content-Type", "application/json; charset=utf-8");
      try {
        fetchOptions.body = JSON.stringify(json);
      } catch (cause) {
        throw new UaixHttpError("serialization-failed", "HTTP JSON serialization failed.", {
          cause,
        });
      }
    }

    if (suppliedSignal) {
      abortListener = () => controller.abort(suppliedSignal.reason);
      if (suppliedSignal.aborted) {
        abortListener();
      } else {
        suppliedSignal.addEventListener("abort", abortListener, { once: true });
      }
    }

    const timeoutId = window.setTimeout(() => {
      timedOut = true;
      controller.abort();
    }, timeout);

    try {
      const response = await window.fetch(String(url), {
        ...fetchOptions,
        headers,
        signal: controller.signal,
      });

      if (!response.ok && !permittedErrorStatuses.includes(response.status)) {
        throw new UaixHttpError(
          "http-status",
          "HTTP request failed with status " + response.status + ".",
          { status: response.status, url: response.url || String(url) },
        );
      }

      const responseUrl = response.url || String(url);
      if (responseType === "json") {
        const contentType = String(response.headers.get("Content-Type") || "")
          .split(";", 1)[0]
          .trim()
          .toLowerCase();
        if (contentType !== "application/json" && !contentType.endsWith("+json")) {
          throw new UaixHttpError(
            "unexpected-content-type",
            "HTTP JSON response used an unexpected Content-Type.",
            { contentType, url: responseUrl },
          );
        }
      }

      const responseBytes = await readResponseBytes(response, responseLimit, responseUrl);
      if (responseType === "bytes") {
        return responseBytes;
      }

      let responseText;
      try {
        responseText = new window.TextDecoder("utf-8", { fatal: true }).decode(responseBytes);
      } catch (cause) {
        throw new UaixHttpError(
          "malformed-response",
          "HTTP response was not valid UTF-8.",
          { cause, url: responseUrl },
        );
      }
      return responseType === "json" ? parseJson(responseText) : responseText;
    } catch (error) {
      if (error instanceof UaixHttpError) {
        throw error;
      }
      if (controller.signal.aborted) {
        throw new UaixHttpError(
          timedOut ? "timeout" : "aborted",
          timedOut ? "HTTP request timed out after " + timeout + " milliseconds." : "HTTP request was cancelled.",
          { cause: error, url: String(url) },
        );
      }
      throw new UaixHttpError("network-error", "HTTP request could not be completed.", {
        cause: error,
        url: String(url),
      });
    } finally {
      window.clearTimeout(timeoutId);
      if (suppliedSignal && abortListener) {
        suppliedSignal.removeEventListener("abort", abortListener);
      }
    }
  }

  const client = Object.freeze({
    Error: UaixHttpError,
    limits: Object.freeze({
      defaultTimeoutMs: DEFAULT_TIMEOUT_MS,
      defaultResponseBytes: DEFAULT_MAX_RESPONSE_BYTES,
      maximumTimeoutMs: MAX_TIMEOUT_MS,
      maximumResponseBytes: MAX_RESPONSE_BYTES,
    }),
    parseJson,
    request,
    requestBytes(url, options = {}) {
      return request(url, { ...options, responseType: "bytes" });
    },
    requestJson(url, options = {}) {
      return request(url, { ...options, responseType: "json" });
    },
  });

  Object.defineProperty(window, "UAIXHttp", {
    configurable: true,
    value: client,
  });
})();
