(function () {
  "use strict";

  const rootSelector = ".uaix-memory-wizard";
  const stringPool = Object.freeze({
    readableUrl: "/assets/js/ai-memory-wizard-strings.json?v=12f274b73b9f4b47",
    readableIntegrity: "sha384-ufxRvWcFeUF0uZBpoA35IVKX7oRYS1M84d2fnIpClKwaK3uIt/sLHRDbQSweWPxL",
    compressedUrl: "/assets/js/ai-memory-wizard-strings.bin?v=14f986555051a0a0",
    compressedIntegrity: "sha384-KCvyMvLGeE4lVUtKkF7ULAVx+65axfmjVli71nXTAdRZJ9MDXDdUtKuXEcD9+MkC",
  });
  const httpModule = Object.freeze({
    id: "http",
    url: "/assets/js/core/http.js?v=52141e7035c0aeb3",
    integrity: "sha384-Yf/quzjRFwW5S8DW7qUcVzeRFQ98dIUuty+MfSnUboUh0Fo2aFVjq1/HibRvTfQ8",
    type: "module",
  });
  const physicalModules = Object.freeze([
  {
    "id": "controller",
    "integrity": "sha384-N/3TIUsXEtUkxpY1U+ViJCqOsK78ynrpGHCLaFmKREM6vx8gkiS7ls6JvUHPcq28",
    "url": "/assets/js/memory-wizard/controller.js?v=8d8354766c2b99ae"
  },
  {
    "id": "model",
    "integrity": "sha384-Co3ME2nTQ9WiYD+4E/phC9r4G6zDf16XgtV5yKt/FgGEQoAjnrkQ1TtLgJT62ACL",
    "url": "/assets/js/memory-wizard/model.js?v=92bcc2e6775ab057"
  },
  {
    "id": "rendering",
    "integrity": "sha384-FiSGguVU3lEI5g4f8X9LWemCXzDjUFYpW5VFygVyR0DU2rrAtP4SUpJT6DUMxCsb",
    "url": "/assets/js/memory-wizard/renderer.js?v=60c750e4879b4119"
  },
  {
    "id": "validation",
    "integrity": "sha384-S+DRnMAfnhgoU+V83CavLkMlB6ERbfw19wYYuNCZGcOGMVXm4cM8CHLvWIi63cOd",
    "url": "/assets/js/memory-wizard/validation.js?v=442cc2b55203e473"
  },
  {
    "id": "persistence",
    "integrity": "sha384-xE/NAId5H4qwdhsjZvdts8mMnwc4pzrGDTWyG+yaUgUCW/Jex1THw/Saa+VZ6hAA",
    "url": "/assets/js/memory-wizard/persistence.js?v=2a31131266d3629a"
  },
  {
    "id": "url-serialization",
    "integrity": "sha384-J480f17kaD/F2zVPRD3GWtxev4weBeXNawPZxucfiAXDo8pYxYSa+Ly4ZJfcUSen",
    "url": "/assets/js/memory-wizard/url-state.js?v=c513bae4bf05bf9f"
  },
  {
    "id": "export-documents",
    "integrity": "sha384-2oBYBP3y5ZRTCXCWxoTDlkYWp1cUaUfbT7v1INallsY7KLuyKbh7E9rfyUO+TjBM",
    "url": "/assets/js/memory-wizard/exporters.js?v=7889e48060697a14"
  },
  {
    "id": "export-persona",
    "integrity": "sha384-e52+2V7BMqCcxnq819+XEZuxD3jx0NA8HXVBcdhXsO68YrnwEJy8p04syRAEbh1w",
    "url": "/assets/js/memory-wizard/persona-exporters.js?v=4ec5bb66547b6ab1"
  },
  {
    "id": "package-handling",
    "integrity": "sha384-+uXea8nMpgFHmROCrgfJxbG37yhCTOprqnQkdKqBb1PG3YqMcerk3mLAzEgvoGFU",
    "url": "/assets/js/memory-wizard/package.js?v=1d38bf9a17134127"
  }
]);
  const coreModule = Object.freeze({
    id: "core",
    url: "/assets/js/ai-memory-wizard-core.js?v=ab141ba77a73f355",
    integrity: "sha384-ayNbEo2wCTPlYm4VMSomS8i5Qa5/0pbkSg0KKjHTC3OU5/9c759b4ra6636lBUJ6",
    type: "classic",
  });

  function setState(state) {
    document.querySelectorAll(rootSelector).forEach(function (root) {
      root.setAttribute("data-wizard-module-state", state);
    });
  }

  function loadScript(record) {
    return new Promise(function (resolve, reject) {
      const script = document.createElement("script");

      if (record.type !== "classic") {
        script.type = "module";
      }
      script.src = record.url;
      script.integrity = record.integrity;
      script.addEventListener(
        "load",
        function () {
          resolve(record.id);
        },
        { once: true },
      );
      script.addEventListener(
        "error",
        function () {
          reject(new Error("AI Memory Wizard " + record.id + " integrity or loading check failed."));
        },
        { once: true },
      );
      document.head.appendChild(script);
    });
  }

  function loadReadableStringPool(http) {
    return http.requestJson(stringPool.readableUrl, {
      credentials: "same-origin",
      integrity: stringPool.readableIntegrity,
      timeoutMs: 12_000,
    });
  }

  function loadStringPool(http) {
    if (typeof window.DecompressionStream !== "function") {
      return loadReadableStringPool(http);
    }

    return http.requestBytes(stringPool.compressedUrl, {
      credentials: "same-origin",
      integrity: stringPool.compressedIntegrity,
      timeoutMs: 12_000,
    })
      .then(function (bytes) {
        const stream = new Blob([bytes]).stream().pipeThrough(
          new window.DecompressionStream("gzip"),
        );
        return new Response(stream).text();
      })
      .then(function (text) {
        return http.parseJson(text, "AI Memory Wizard string pool");
      })
      .catch(function () {
        return loadReadableStringPool(http);
      });
  }

  function createModuleRegistry() {
    const factories = Object.create(null);
    const expected = new Set(physicalModules.map(function (record) { return record.id; }));

    return Object.freeze({
      register(id, factory) {
        if (!expected.has(id) || typeof factory !== "function" || factories[id]) {
          throw new Error("AI Memory Wizard rejected module registration: " + String(id) + ".");
        }
        factories[id] = factory;
      },
      snapshot() {
        const snapshot = Object.create(null);
        expected.forEach(function (id) {
          if (typeof factories[id] !== "function") {
            throw new Error("AI Memory Wizard module did not register: " + id + ".");
          }
          snapshot[id] = factories[id];
        });
        return Object.freeze(snapshot);
      },
    });
  }

  if (!document.querySelector(rootSelector)) {
    return;
  }

  setState("loading");
  Object.defineProperty(window, "__uaixMemoryWizardModuleRegistry", {
    configurable: true,
    value: createModuleRegistry(),
  });
  loadScript(httpModule)
    .then(function () {
      const http = window.UAIXHttp;
      if (!http || typeof http.requestJson !== "function" || typeof http.requestBytes !== "function") {
        throw new Error("AI Memory Wizard HTTP client contract check failed.");
      }
      return Promise.all([
        loadStringPool(http),
        Promise.all(physicalModules.map(function (record) {
          return loadScript({ ...record, type: "module" });
        })),
      ]);
    })
    .then(function (loaded) {
      const data = loaded[0];
      if (
        data.schema !== "uaix.native-memory-wizard-string-pool.v1" ||
        data.source_sha256 !== "91f341a9e2544a884d89359a199ddafff61ec536a819e92c144a93aaa25d79c9" ||
        !Array.isArray(data.strings) ||
        data.strings.length !== 1883
      ) {
        throw new Error("AI Memory Wizard string pool contract check failed.");
      }

      window.__uaixMemoryWizardStrings = Object.freeze(data.strings.slice());
      return loadScript(coreModule);
    })
    .then(function () {
      delete window.__uaixMemoryWizardStrings;
      delete window.__uaixMemoryWizardModuleRegistry;
      setState("ready");
    })
    .catch(function (error) {
      delete window.__uaixMemoryWizardStrings;
      delete window.__uaixMemoryWizardModuleRegistry;
      setState("error");
      console.error("AI Memory Wizard failed to load safely.", error);
    });
})();
