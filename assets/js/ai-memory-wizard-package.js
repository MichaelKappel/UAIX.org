/**
 * Deterministic, bounded ZIP32 writer for the UAIX AI Memory Package Wizard.
 * Loaded only when the user signals ZIP export intent.
 */
(function () {
  "use strict";

  const UTF8_FLAG = 0x0800;
  const ZIP32_MAX = 0xffffffff;
  const MAX_ENTRIES = 4096;
  const MAX_ENTRY_BYTES = 8 * 1024 * 1024;
  const MAX_ARCHIVE_BYTES = 32 * 1024 * 1024;
  const MAX_PATH_BYTES = 1024;

  function makeCrcTable() {
    const table = [];

    for (let number = 0; number < 256; number += 1) {
      let checksum = number;
      for (let bit = 0; bit < 8; bit += 1) {
        checksum = (checksum & 1) ? (0xedb88320 ^ (checksum >>> 1)) : (checksum >>> 1);
      }
      table[number] = checksum >>> 0;
    }

    return Object.freeze(table);
  }

  const crcTable = makeCrcTable();

  function crc32(bytes) {
    let crc = 0xffffffff;

    for (let index = 0; index < bytes.length; index += 1) {
      crc = crcTable[(crc ^ bytes[index]) & 0xff] ^ (crc >>> 8);
    }

    return (crc ^ 0xffffffff) >>> 0;
  }

  function push16(target, value) {
    target.push(value & 0xff, (value >>> 8) & 0xff);
  }

  function push32(target, value) {
    target.push(
      value & 0xff,
      (value >>> 8) & 0xff,
      (value >>> 16) & 0xff,
      (value >>> 24) & 0xff,
    );
  }

  function fail(message) {
    const error = new Error(message);
    error.name = "UAIXMemoryWizardZipError";
    throw error;
  }

  function checkedPath(value) {
    if (typeof value !== "string" || value === "" || value.trim() !== value) {
      fail("AI Memory Wizard ZIP paths must be non-empty strings without surrounding whitespace.");
    }
    if (value.normalize("NFC") !== value) {
      fail("AI Memory Wizard ZIP paths must use NFC-normalized Unicode.");
    }
    if (
      value.includes(String.fromCharCode(92)) ||
      Array.from(value).some((character) => {
        const code = character.charCodeAt(0);
        return code <= 31 || (code >= 127 && code <= 159);
      })
    ) {
      fail("AI Memory Wizard ZIP paths cannot contain backslashes or control characters.");
    }
    if (value.startsWith("/") || /^[A-Za-z]:/u.test(value) || /^[A-Za-z][A-Za-z0-9+.-]*:/u.test(value)) {
      fail("AI Memory Wizard ZIP paths must be relative.");
    }
    if (value.endsWith("/") || value.split("/").some((segment) => segment === "" || segment === "." || segment === "..")) {
      fail("AI Memory Wizard ZIP paths cannot contain empty, current-directory, or traversal segments.");
    }

    return value;
  }

  function checkedBytes(file, encoder) {
    if (Object.prototype.hasOwnProperty.call(file, "bytes") && !(file.bytes instanceof Uint8Array)) {
      fail("AI Memory Wizard ZIP entry bytes must be a Uint8Array.");
    }

    const bytes = file.bytes instanceof Uint8Array
      ? file.bytes
      : encoder.encode(String(file.content || ""));

    if (bytes.byteLength > MAX_ENTRY_BYTES) {
      fail("AI Memory Wizard ZIP entry exceeds the " + MAX_ENTRY_BYTES + "-byte limit.");
    }

    return bytes;
  }

  function equalBytes(left, right) {
    if (left.byteLength !== right.byteLength) {
      return false;
    }
    for (let index = 0; index < left.byteLength; index += 1) {
      if (left[index] !== right[index]) {
        return false;
      }
    }
    return true;
  }

  function verifyManifest(entries, options, encoder) {
    if (!options || !options.manifestPath) {
      return;
    }

    const manifestPath = checkedPath(options.manifestPath);
    const manifestEntries = entries.filter((entry) => entry.path === manifestPath);
    if (manifestEntries.length !== 1) {
      fail("AI Memory Wizard ZIP manifest must exist exactly once.");
    }

    const manifestEntry = manifestEntries[0];
    if (typeof options.expectedManifestContent === "string") {
      const expectedBytes = encoder.encode(options.expectedManifestContent);
      if (!equalBytes(manifestEntry.data, expectedBytes)) {
        fail("AI Memory Wizard ZIP manifest differs from the reviewed package model.");
      }
    }

    let manifest;
    try {
      manifest = JSON.parse(new window.TextDecoder("utf-8", { fatal: true }).decode(manifestEntry.data));
    } catch (error) {
      fail("AI Memory Wizard ZIP manifest must be valid UTF-8 JSON.");
    }
    if (!manifest || manifest.schema !== "uaix.memory_package.manifest.v2") {
      fail("AI Memory Wizard ZIP manifest schema is invalid.");
    }
    if (options.bundleId && manifest.bundle_id !== options.bundleId) {
      fail("AI Memory Wizard ZIP manifest bundle identity is inconsistent.");
    }
    if (!Array.isArray(manifest.generated_files)) {
      fail("AI Memory Wizard ZIP manifest generated_files must be an array.");
    }

    const pathSet = new Set(entries.map((entry) => entry.path));
    const declared = new Set();
    for (const path of manifest.generated_files) {
      const checked = checkedPath(path);
      if (declared.has(checked)) {
        fail("AI Memory Wizard ZIP manifest contains duplicate generated paths.");
      }
      declared.add(checked);
      if (!pathSet.has(checked)) {
        fail("AI Memory Wizard ZIP manifest declares a missing path: " + checked + ".");
      }
    }

    if (Object.prototype.hasOwnProperty.call(options, "expectedGeneratedPaths")) {
      if (!Array.isArray(options.expectedGeneratedPaths)) {
        fail("AI Memory Wizard ZIP expected generated paths must be an array.");
      }
      const expected = new Set();
      for (const path of options.expectedGeneratedPaths) {
        const checked = checkedPath(path);
        if (expected.has(checked)) {
          fail("AI Memory Wizard ZIP expected generated paths contain a duplicate.");
        }
        expected.add(checked);
      }
      if (
        expected.size !== declared.size ||
        Array.from(expected).some((path) => !declared.has(path))
      ) {
        fail("AI Memory Wizard ZIP generated files differ from the reviewed manifest.");
      }
    }
  }

  function createZipBlob(files, options = {}) {
    if (!Array.isArray(files) || files.length < 1) {
      fail("AI Memory Wizard ZIP input must contain at least one entry.");
    }
    if (files.length > MAX_ENTRIES || files.length > 0xffff) {
      fail("AI Memory Wizard ZIP entry count exceeds the " + MAX_ENTRIES + "-entry limit.");
    }

    const encoder = new window.TextEncoder();
    const paths = new Set();
    const entries = [];
    let projectedLocalBytes = 0;
    let projectedCentralBytes = 0;

    for (const file of files) {
      if (!file || typeof file !== "object") {
        fail("AI Memory Wizard ZIP entries must be objects.");
      }
      const entryPath = checkedPath(file.path);
      if (paths.has(entryPath)) {
        fail("AI Memory Wizard ZIP path is duplicated: " + entryPath + ".");
      }
      paths.add(entryPath);

      const nameBytes = encoder.encode(entryPath);
      if (nameBytes.byteLength > MAX_PATH_BYTES || nameBytes.byteLength > 0xffff) {
        fail("AI Memory Wizard ZIP path exceeds the " + MAX_PATH_BYTES + "-byte limit.");
      }
      const data = checkedBytes(file, encoder);
      projectedLocalBytes += 30 + nameBytes.byteLength + data.byteLength;
      projectedCentralBytes += 46 + nameBytes.byteLength;
      if (
        !Number.isSafeInteger(projectedLocalBytes) ||
        !Number.isSafeInteger(projectedCentralBytes) ||
        projectedLocalBytes > ZIP32_MAX ||
        projectedCentralBytes > ZIP32_MAX ||
        projectedLocalBytes + projectedCentralBytes + 22 > ZIP32_MAX ||
        projectedLocalBytes + projectedCentralBytes + 22 > MAX_ARCHIVE_BYTES
      ) {
        fail("AI Memory Wizard ZIP archive exceeds the " + MAX_ARCHIVE_BYTES + "-byte limit.");
      }
      entries.push({ path: entryPath, nameBytes, data });
    }

    verifyManifest(entries, options, encoder);

    const parts = [];
    const central = [];
    let offset = 0;

    for (const entry of entries) {
      const crc = crc32(entry.data);
      const local = [];
      const centralHeader = [];

      push32(local, 0x04034b50);
      push16(local, 20);
      push16(local, UTF8_FLAG);
      push16(local, 0);
      push16(local, 0);
      push16(local, 0x0021);
      push32(local, crc);
      push32(local, entry.data.byteLength);
      push32(local, entry.data.byteLength);
      push16(local, entry.nameBytes.byteLength);
      push16(local, 0);
      parts.push(new Uint8Array(local), entry.nameBytes, entry.data);

      push32(centralHeader, 0x02014b50);
      push16(centralHeader, 20);
      push16(centralHeader, 20);
      push16(centralHeader, UTF8_FLAG);
      push16(centralHeader, 0);
      push16(centralHeader, 0);
      push16(centralHeader, 0x0021);
      push32(centralHeader, crc);
      push32(centralHeader, entry.data.byteLength);
      push32(centralHeader, entry.data.byteLength);
      push16(centralHeader, entry.nameBytes.byteLength);
      push16(centralHeader, 0);
      push16(centralHeader, 0);
      push16(centralHeader, 0);
      push16(centralHeader, 0);
      push32(centralHeader, 0);
      push32(centralHeader, offset);
      central.push(new Uint8Array(centralHeader), entry.nameBytes);

      offset += local.length + entry.nameBytes.byteLength + entry.data.byteLength;
    }

    const centralSize = central.reduce((total, part) => total + part.byteLength, 0);
    const end = [];
    push32(end, 0x06054b50);
    push16(end, 0);
    push16(end, 0);
    push16(end, entries.length);
    push16(end, entries.length);
    push32(end, centralSize);
    push32(end, offset);
    push16(end, 0);

    return new Blob(parts.concat(central, [new Uint8Array(end)]), {
      type: "application/zip",
    });
  }

  window.__uaixMemoryWizardPackageModule = Object.freeze({
    createZipBlob,
    limits: Object.freeze({
      archiveBytes: MAX_ARCHIVE_BYTES,
      entries: MAX_ENTRIES,
      entryBytes: MAX_ENTRY_BYTES,
      pathBytes: MAX_PATH_BYTES,
      zip32Maximum: ZIP32_MAX,
    }),
  });
})();
