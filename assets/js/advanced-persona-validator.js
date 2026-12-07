(function (root, factory) {
  "use strict";

  const api = factory();

  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }

  if (root) {
    root.UAIXAdvancedPersonaValidator = api;
  }
}(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  function textEncoder() {
    if (typeof TextEncoder !== "undefined") {
      return new TextEncoder();
    }
    throw new Error("A UTF-8 TextEncoder is required.");
  }

  function textDecoder(fatal) {
    if (typeof TextDecoder !== "undefined") {
      return new TextDecoder("utf-8", { fatal: !!fatal });
    }
    throw new Error("A UTF-8 TextDecoder is required.");
  }

  function asBytes(value) {
    if (value instanceof Uint8Array) {
      return new Uint8Array(value);
    }
    if (value instanceof ArrayBuffer) {
      return new Uint8Array(value);
    }
    if (ArrayBuffer.isView(value)) {
      return new Uint8Array(value.buffer, value.byteOffset, value.byteLength);
    }
    return textEncoder().encode(String(value === undefined || value === null ? "" : value));
  }

  function decodeUtf8(bytes) {
    return textDecoder(true).decode(bytes);
  }

  function read16(bytes, offset) {
    return bytes[offset] | (bytes[offset + 1] << 8);
  }

  function read32(bytes, offset) {
    return (
      bytes[offset] |
      (bytes[offset + 1] << 8) |
      (bytes[offset + 2] << 16) |
      (bytes[offset + 3] << 24)
    ) >>> 0;
  }

  function requireByteRange(bytes, offset, length, label) {
    if (
      !Number.isSafeInteger(offset)
      || !Number.isSafeInteger(length)
      || offset < 0
      || length < 0
      || offset + length > bytes.length
    ) {
      throw new Error((label || "Byte range") + " is outside the available data.");
    }
  }

  function bytesEqual(left, right) {
    if (left.length !== right.length) {
      return false;
    }
    for (let index = 0; index < left.length; index += 1) {
      if (left[index] !== right[index]) {
        return false;
      }
    }
    return true;
  }

  function rightRotate(value, amount) {
    return (value >>> amount) | (value << (32 - amount));
  }

  function sha256Hex(value) {
    const bytes = asBytes(value);
    const bitLength = bytes.length * 8;
    const paddedLength = Math.ceil((bytes.length + 9) / 64) * 64;
    const message = new Uint8Array(paddedLength);
    const words = new Uint32Array(64);
    const hash = new Uint32Array([
      0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
      0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
    ]);
    const constants = new Uint32Array([
      0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5,
      0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
      0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3,
      0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
      0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc,
      0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
      0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7,
      0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
      0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
      0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
      0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3,
      0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
      0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5,
      0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
      0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208,
      0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
    ]);
    let offset;

    message.set(bytes);
    message[bytes.length] = 0x80;
    message[paddedLength - 8] = Math.floor(bitLength / 0x100000000) >>> 24;
    message[paddedLength - 7] = Math.floor(bitLength / 0x100000000) >>> 16;
    message[paddedLength - 6] = Math.floor(bitLength / 0x100000000) >>> 8;
    message[paddedLength - 5] = Math.floor(bitLength / 0x100000000);
    message[paddedLength - 4] = bitLength >>> 24;
    message[paddedLength - 3] = bitLength >>> 16;
    message[paddedLength - 2] = bitLength >>> 8;
    message[paddedLength - 1] = bitLength;

    for (offset = 0; offset < message.length; offset += 64) {
      let index;
      for (index = 0; index < 16; index += 1) {
        words[index] = read32(new Uint8Array([
          message[offset + (index * 4) + 3],
          message[offset + (index * 4) + 2],
          message[offset + (index * 4) + 1],
          message[offset + (index * 4)]
        ]), 0);
      }
      for (index = 16; index < 64; index += 1) {
        const prior15 = words[index - 15];
        const prior2 = words[index - 2];
        const sigma0 = rightRotate(prior15, 7) ^ rightRotate(prior15, 18) ^ (prior15 >>> 3);
        const sigma1 = rightRotate(prior2, 17) ^ rightRotate(prior2, 19) ^ (prior2 >>> 10);
        words[index] = (words[index - 16] + sigma0 + words[index - 7] + sigma1) >>> 0;
      }

      let a = hash[0];
      let b = hash[1];
      let c = hash[2];
      let d = hash[3];
      let e = hash[4];
      let f = hash[5];
      let g = hash[6];
      let h = hash[7];

      for (index = 0; index < 64; index += 1) {
        const sum1 = rightRotate(e, 6) ^ rightRotate(e, 11) ^ rightRotate(e, 25);
        const choice = (e & f) ^ ((~e) & g);
        const temp1 = (h + sum1 + choice + constants[index] + words[index]) >>> 0;
        const sum0 = rightRotate(a, 2) ^ rightRotate(a, 13) ^ rightRotate(a, 22);
        const majority = (a & b) ^ (a & c) ^ (b & c);
        const temp2 = (sum0 + majority) >>> 0;

        h = g;
        g = f;
        f = e;
        e = (d + temp1) >>> 0;
        d = c;
        c = b;
        b = a;
        a = (temp1 + temp2) >>> 0;
      }

      hash[0] = (hash[0] + a) >>> 0;
      hash[1] = (hash[1] + b) >>> 0;
      hash[2] = (hash[2] + c) >>> 0;
      hash[3] = (hash[3] + d) >>> 0;
      hash[4] = (hash[4] + e) >>> 0;
      hash[5] = (hash[5] + f) >>> 0;
      hash[6] = (hash[6] + g) >>> 0;
      hash[7] = (hash[7] + h) >>> 0;
    }

    return Array.prototype.map.call(hash, function (word) {
      return ("00000000" + word.toString(16)).slice(-8);
    }).join("");
  }

  let crcTable;

  function crc32(bytes) {
    if (!crcTable) {
      crcTable = new Uint32Array(256);
      for (let tableIndex = 0; tableIndex < 256; tableIndex += 1) {
        let tableValue = tableIndex;
        for (let bit = 0; bit < 8; bit += 1) {
          tableValue = (tableValue & 1) ? (0xedb88320 ^ (tableValue >>> 1)) : (tableValue >>> 1);
        }
        crcTable[tableIndex] = tableValue >>> 0;
      }
    }

    let crc = 0xffffffff;
    for (let index = 0; index < bytes.length; index += 1) {
      crc = crcTable[(crc ^ bytes[index]) & 0xff] ^ (crc >>> 8);
    }
    return (crc ^ 0xffffffff) >>> 0;
  }

  function parseZip(value, options) {
    const bytes = asBytes(value);
    const settings = options || {};
    const maxEntries = Number(settings.maxEntries || 2048);
    const maxEntryBytes = Number(settings.maxEntryBytes || (16 * 1024 * 1024));
    const maxTotalBytes = Number(settings.maxTotalBytes || (64 * 1024 * 1024));
    const minimumEocd = Math.max(0, bytes.length - 65557);
    let eocd = -1;
    let cursor;

    if (bytes.length < 22) {
      throw new Error("ZIP end-of-central-directory record is missing.");
    }

    for (cursor = bytes.length - 22; cursor >= minimumEocd; cursor -= 1) {
      if (
        read32(bytes, cursor) === 0x06054b50
        && cursor + 22 + read16(bytes, cursor + 20) === bytes.length
      ) {
        eocd = cursor;
        break;
      }
    }
    if (eocd < 0) {
      throw new Error("ZIP end-of-central-directory record is missing.");
    }

    const diskNumber = read16(bytes, eocd + 4);
    const centralDisk = read16(bytes, eocd + 6);
    const diskEntryCount = read16(bytes, eocd + 8);
    const entryCount = read16(bytes, eocd + 10);
    const centralSize = read32(bytes, eocd + 12);
    const centralOffset = read32(bytes, eocd + 16);
    const entries = [];
    const seenNames = Object.create(null);
    const localRanges = [];
    let declaredTotalBytes = 0;
    let actualTotalBytes = 0;

    if (diskNumber !== 0 || centralDisk !== 0 || diskEntryCount !== entryCount) {
      throw new Error("Multi-disk ZIP archives are not supported.");
    }
    if (entryCount === 0xffff || centralSize === 0xffffffff || centralOffset === 0xffffffff) {
      throw new Error("ZIP64 archives are not supported.");
    }
    if (!Number.isFinite(maxEntries) || maxEntries < 0 || entryCount > maxEntries) {
      throw new Error("ZIP entry count exceeds the configured safety limit.");
    }
    if (centralOffset + centralSize !== eocd) {
      throw new Error("ZIP central-directory size or offset is inconsistent.");
    }
    requireByteRange(bytes, centralOffset, centralSize, "ZIP central directory");

    cursor = centralOffset;

    for (let entryIndex = 0; entryIndex < entryCount; entryIndex += 1) {
      requireByteRange(bytes, cursor, 46, "ZIP central-directory header");
      if (read32(bytes, cursor) !== 0x02014b50) {
        throw new Error("ZIP central-directory entry is malformed.");
      }

      const versionMadeBy = read16(bytes, cursor + 4);
      const flags = read16(bytes, cursor + 8);
      const method = read16(bytes, cursor + 10);
      const expectedCrc = read32(bytes, cursor + 16);
      const compressedSize = read32(bytes, cursor + 20);
      const uncompressedSize = read32(bytes, cursor + 24);
      const nameLength = read16(bytes, cursor + 28);
      const extraLength = read16(bytes, cursor + 30);
      const commentLength = read16(bytes, cursor + 32);
      const externalAttributes = read32(bytes, cursor + 38);
      const localOffset = read32(bytes, cursor + 42);
      const centralEntryLength = 46 + nameLength + extraLength + commentLength;
      requireByteRange(bytes, cursor, centralEntryLength, "ZIP central-directory entry");
      if (cursor + centralEntryLength > centralOffset + centralSize) {
        throw new Error("ZIP central-directory entry exceeds the declared directory.");
      }
      const nameBytes = bytes.slice(cursor + 46, cursor + 46 + nameLength);
      const name = decodeUtf8(nameBytes);

      if ((flags & 1) !== 0) {
        throw new Error("Encrypted ZIP entries are not supported.");
      }
      if ((flags & 8) !== 0) {
        throw new Error("ZIP data descriptors are not supported.");
      }
      if (method !== 0 && method !== 8) {
        throw new Error("Unsupported ZIP compression method " + method + " for " + name + ".");
      }
      if (compressedSize === 0xffffffff || uncompressedSize === 0xffffffff || localOffset === 0xffffffff) {
        throw new Error("ZIP64 entry metadata is not supported: " + name);
      }
      if (!name || Object.prototype.hasOwnProperty.call(seenNames, name)) {
        throw new Error("ZIP paths must be non-empty and unique: " + (name || "(empty)"));
      }
      seenNames[name] = true;
      if (
        ((versionMadeBy >>> 8) === 3 || (versionMadeBy >>> 8) === 19)
        && (((externalAttributes >>> 16) & 0xf000) === 0xa000)
      ) {
        throw new Error("Symbolic-link ZIP entries are not supported: " + name);
      }
      if (uncompressedSize > maxEntryBytes) {
        throw new Error("ZIP entry exceeds the configured expanded-size limit: " + name);
      }
      declaredTotalBytes += uncompressedSize;
      if (!Number.isSafeInteger(declaredTotalBytes) || declaredTotalBytes > maxTotalBytes) {
        throw new Error("ZIP expanded size exceeds the configured safety limit.");
      }

      requireByteRange(bytes, localOffset, 30, "ZIP local header for " + name);
      if (read32(bytes, localOffset) !== 0x04034b50) {
        throw new Error("ZIP local entry is malformed: " + name);
      }

      const localFlags = read16(bytes, localOffset + 6);
      const localMethod = read16(bytes, localOffset + 8);
      const localCrc = read32(bytes, localOffset + 14);
      const localCompressedSize = read32(bytes, localOffset + 18);
      const localUncompressedSize = read32(bytes, localOffset + 22);
      const localNameLength = read16(bytes, localOffset + 26);
      const localExtraLength = read16(bytes, localOffset + 28);
      requireByteRange(
        bytes,
        localOffset,
        30 + localNameLength + localExtraLength,
        "ZIP local metadata for " + name
      );
      const localNameBytes = bytes.slice(localOffset + 30, localOffset + 30 + localNameLength);
      const localName = decodeUtf8(localNameBytes);
      const dataOffset = localOffset + 30 + localNameLength + localExtraLength;
      requireByteRange(bytes, dataOffset, compressedSize, "ZIP compressed content for " + name);
      if (dataOffset + compressedSize > centralOffset) {
        throw new Error("ZIP local entry overlaps the central directory: " + name);
      }
      const compressed = bytes.slice(dataOffset, dataOffset + compressedSize);
      let contentBytes;

      if (
        localName !== name
        || !bytesEqual(localNameBytes, nameBytes)
        || localMethod !== method
        || localFlags !== flags
        || localCrc !== expectedCrc
        || localCompressedSize !== compressedSize
        || localUncompressedSize !== uncompressedSize
      ) {
        throw new Error("ZIP central/local metadata mismatch for " + name + ".");
      }
      if (method === 0) {
        contentBytes = compressed;
      } else if (method === 8 && typeof settings.inflateRaw === "function") {
        contentBytes = asBytes(settings.inflateRaw(compressed));
      } else {
        throw new Error("A raw DEFLATE implementation is required for " + name + ".");
      }

      if (contentBytes.length !== uncompressedSize) {
        throw new Error("ZIP size mismatch for " + name + ".");
      }
      if (crc32(contentBytes) !== expectedCrc) {
        throw new Error("ZIP CRC mismatch for " + name + ".");
      }
      actualTotalBytes += contentBytes.length;
      if (!Number.isSafeInteger(actualTotalBytes) || actualTotalBytes > maxTotalBytes) {
        throw new Error("ZIP expanded size exceeds the configured safety limit.");
      }

      if (!/\/$/.test(name)) {
        entries.push({ path: name, bytes: contentBytes });
      }
      localRanges.push({
        start: localOffset,
        end: dataOffset + compressedSize,
        name: name
      });
      cursor += centralEntryLength;
    }

    if (cursor !== centralOffset + centralSize) {
      throw new Error("ZIP central-directory entry count does not match its declared size.");
    }

    localRanges.sort(function (left, right) { return left.start - right.start; });
    let coveredLocalBytes = 0;
    for (let coverageIndex = 0; coverageIndex < localRanges.length; coverageIndex += 1) {
      if (localRanges[coverageIndex].start !== coveredLocalBytes) {
        throw new Error("ZIP contains undeclared or gapped local-entry bytes.");
      }
      coveredLocalBytes = localRanges[coverageIndex].end;
    }
    if (coveredLocalBytes !== centralOffset) {
      throw new Error("ZIP local entries do not exactly cover the declared pre-directory bytes.");
    }
    for (let rangeIndex = 1; rangeIndex < localRanges.length; rangeIndex += 1) {
      if (localRanges[rangeIndex].start < localRanges[rangeIndex - 1].end) {
        throw new Error("ZIP local entries overlap: " + localRanges[rangeIndex].name);
      }
    }

    return entries;
  }

  function normalizePath(value) {
    return String(value || "");
  }

  function normalizeEntries(input) {
    const entries = [];

    if (Array.isArray(input)) {
      input.forEach(function (entry) {
        if (!entry || !entry.path) {
          return;
        }
        entries.push({
          path: normalizePath(entry.path),
          bytes: asBytes(entry.bytes !== undefined ? entry.bytes : entry.content)
        });
      });
      return entries;
    }

    Object.keys(input || {}).forEach(function (path) {
      const value = input[path];
      entries.push({
        path: normalizePath(path),
        bytes: asBytes(value && value.bytes !== undefined ? value.bytes : (value && value.content !== undefined ? value.content : value))
      });
    });

    return entries;
  }

  function trimScalar(value) {
    let text = String(value === undefined || value === null ? "" : value).trim().replace(/,\s*$/, "");
    if (text.length >= 2) {
      const first = text.charAt(0);
      const last = text.charAt(text.length - 1);
      if ((first === '"' && last === '"') || (first === "'" && last === "'") || (first === "`" && last === "`")) {
        text = text.slice(1, -1);
      }
    }
    return text.trim();
  }

  function parseJsonObject(content) {
    try {
      const decoded = JSON.parse(content);
      return decoded && typeof decoded === "object" && !Array.isArray(decoded) ? decoded : null;
    } catch (error) {
      return null;
    }
  }

  function jsonStructure(content) {
    const source = String(content);
    const decoded = parseJsonObject(source);
    let index = 0;
    const entries = [];

    if (!decoded) {
      return null;
    }

    function skipWhitespace() {
      while (index < source.length && /\s/.test(source.charAt(index))) {
        index += 1;
      }
    }

    function parseStringToken() {
      const start = index;
      let escaped = false;
      index += 1;
      while (index < source.length) {
        const character = source.charAt(index);
        index += 1;
        if (escaped) {
          escaped = false;
        } else if (character === "\\") {
          escaped = true;
        } else if (character === "\"") {
          return JSON.parse(source.slice(start, index));
        }
      }
      throw new Error("Unterminated JSON string.");
    }

    function parseValue(parentPath) {
      skipWhitespace();
      const character = source.charAt(index);
      if (character === "{") {
        parseObject(parentPath);
        return { kind: "object" };
      }
      if (character === "[") {
        parseArray(parentPath);
        return { kind: "array" };
      }
      if (character === "\"") {
        return { kind: "scalar", value: parseStringToken() };
      }

      const start = index;
      while (index < source.length && !/[\s,\]}]/.test(source.charAt(index))) {
        index += 1;
      }
      const token = source.slice(start, index);
      return { kind: "scalar", value: JSON.parse(token) };
    }

    function parseObject(parentPath) {
      index += 1;
      skipWhitespace();
      if (source.charAt(index) === "}") {
        index += 1;
        return;
      }
      while (index < source.length) {
        skipWhitespace();
        const key = parseStringToken();
        skipWhitespace();
        if (source.charAt(index) !== ":") {
          throw new Error("Malformed JSON object.");
        }
        index += 1;
        const value = parseValue(parentPath.concat([key]));
        entries.push({
          parentPath: parentPath.slice(),
          key: key,
          kind: value.kind,
          value: value.value
        });
        skipWhitespace();
        if (source.charAt(index) === "}") {
          index += 1;
          return;
        }
        if (source.charAt(index) !== ",") {
          throw new Error("Malformed JSON object.");
        }
        index += 1;
      }
    }

    function parseArray(parentPath) {
      let itemIndex = 0;
      index += 1;
      skipWhitespace();
      if (source.charAt(index) === "]") {
        index += 1;
        return;
      }
      while (index < source.length) {
        const value = parseValue(parentPath.concat([String(itemIndex)]));
        if (value.kind === "scalar") {
          entries.push({
            parentPath: parentPath.slice(),
            key: String(itemIndex),
            kind: value.kind,
            value: value.value
          });
        }
        itemIndex += 1;
        skipWhitespace();
        if (source.charAt(index) === "]") {
          index += 1;
          return;
        }
        if (source.charAt(index) !== ",") {
          throw new Error("Malformed JSON array.");
        }
        index += 1;
      }
    }

    parseValue([]);
    skipWhitespace();
    if (index !== source.length) {
      throw new Error("Unexpected JSON content.");
    }

    return {
      decoded: decoded,
      entries: entries
    };
  }

  function structuralLines(content) {
    const lines = String(content).split("\n");
    let fenceCharacter = "";
    let literalIndent = null;

    return lines.map(function (rawLine) {
      const line = rawLine.replace(/\r$/, "");
      const trimmed = line.trim();
      const indentation = (line.match(/^[ \t]*/) || [""])[0].replace(/\t/g, "  ").length;
      const fence = trimmed.match(/^(`{3,}|~{3,})/);

      if (fenceCharacter) {
        if (fence && fence[1].charAt(0) === fenceCharacter) {
          fenceCharacter = "";
        }
        return "";
      }
      if (fence) {
        fenceCharacter = fence[1].charAt(0);
        return "";
      }
      if (literalIndent !== null) {
        if (!trimmed || indentation > literalIndent) {
          return "";
        }
        literalIndent = null;
      }
      if (/^\s*(?:-\s*)?["']?[A-Za-z][A-Za-z0-9 _-]*["']?\s*:\s*[|>][+-]?\s*(?:#.*)?$/.test(line)) {
        literalIndent = indentation;
      }
      return line;
    });
  }

  function yamlScalar(value, preserveQuotedWhitespace) {
    const text = String(value === undefined || value === null ? "" : value).trim().replace(/,\s*$/, "");
    if (text.length >= 2) {
      const first = text.charAt(0);
      const last = text.charAt(text.length - 1);
      let parsed;
      if (first === "\"" && last === "\"") {
        try {
          parsed = JSON.parse(text);
        } catch (error) {
          parsed = text.slice(1, -1);
        }
      } else if (first === "'" && last === "'") {
        parsed = text.slice(1, -1).replace(/''/g, "'");
      } else if (first === "`" && last === "`") {
        parsed = text.slice(1, -1);
      } else {
        return text;
      }
      return preserveQuotedWhitespace ? String(parsed) : String(parsed).trim();
    }
    return text;
  }

  function topLevelYamlFieldValues(content, field, preserveQuotedWhitespace) {
    const escaped = field.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const pattern = new RegExp("^(?:-\\s*)?[\"']?" + escaped + "[\"']?\\s*:\\s*(.*?)\\s*$", "i");
    const lines = String(content).split("\n").map(function (line) {
      return line.replace(/\r$/, "");
    });
    const values = [];
    let fenceCharacter = "";

    for (let lineIndex = 0; lineIndex < lines.length; lineIndex += 1) {
      const trimmed = lines[lineIndex].trim();
      const fence = trimmed.match(/^(`{3,}|~{3,})/);
      if (fenceCharacter) {
        if (fence && fence[1].charAt(0) === fenceCharacter) {
          fenceCharacter = "";
        }
        continue;
      }
      if (fence) {
        fenceCharacter = fence[1].charAt(0);
        continue;
      }

      const match = lines[lineIndex].match(pattern);
      if (!match) {
        continue;
      }
      const blockMarker = String(match[1]).trim().match(/^([|>])[+-]?\s*(?:#.*)?$/);
      if (!blockMarker) {
        values.push(yamlScalar(match[1], preserveQuotedWhitespace));
        continue;
      }

      const blockLines = [];
      let childIndex = lineIndex + 1;
      for (; childIndex < lines.length; childIndex += 1) {
        const child = lines[childIndex];
        if (!child.trim()) {
          blockLines.push("");
          continue;
        }
        if (!/^[ \t]+/.test(child)) {
          break;
        }
        blockLines.push(child);
      }
      const nonemptyIndents = blockLines.filter(function (line) {
        return line.trim();
      }).map(function (line) {
        return (line.match(/^[ \t]*/) || [""])[0].replace(/\t/g, "  ").length;
      });
      const minimumIndent = nonemptyIndents.length ? Math.min.apply(Math, nonemptyIndents) : 0;
      const normalizedBlock = blockLines.map(function (line) {
        return line.slice(Math.min(minimumIndent, line.length)).trim();
      });
      values.push(
        blockMarker[1] === ">"
          ? normalizedBlock.filter(Boolean).join(" ")
          : normalizedBlock.join("\n").trim()
      );
      lineIndex = childIndex - 1;
    }
    return values;
  }

  function exactFieldMatches(content, field, options) {
    const settings = options || {};
    const structure = jsonStructure(content);
    if (structure) {
      return structure.entries
        .filter(function (entry) {
          return entry.parentPath.length === 0 && entry.key === field;
        })
        .map(function (entry) {
          if (entry.kind === "scalar") {
            return entry.value;
          }
          return structure.decoded[field];
        });
    }

    return topLevelYamlFieldValues(content, field, !!settings.preserveQuotedWhitespace);
  }

  function parseListField(content, field) {
    const structure = jsonStructure(content);
    if (structure && Object.prototype.hasOwnProperty.call(structure.decoded, field)) {
      return (Array.isArray(structure.decoded[field]) ? structure.decoded[field] : [structure.decoded[field]])
        .map(trimScalar)
        .filter(Boolean);
    }

    const escaped = field.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const lines = structuralLines(content);
    const linePattern = new RegExp("^(?:-\\s*)?[\"']?" + escaped + "[\"']?\\s*:\\s*(.*?)\\s*$", "i");
    const values = [];

    for (let lineIndex = 0; lineIndex < lines.length; lineIndex += 1) {
      const match = lines[lineIndex].match(linePattern);
      if (!match) {
        continue;
      }

      const inline = yamlScalar(match[1], false);
      if (inline.charAt(0) === "[" && inline.charAt(inline.length - 1) === "]") {
        inline.slice(1, -1).split(",").map(function (value) {
          return yamlScalar(value, false);
        }).filter(Boolean).forEach(function (value) {
          values.push(value);
        });
      } else if (inline) {
        values.push(inline);
      } else {
        for (let childIndex = lineIndex + 1; childIndex < lines.length; childIndex += 1) {
          if (!lines[childIndex].trim() || /^\s*#/.test(lines[childIndex])) {
            continue;
          }
          const child = lines[childIndex].match(/^[ \t]+-\s+(.+?)\s*$/);
          if (!child) {
            break;
          }
          values.push(yamlScalar(child[1], false));
        }
      }
    }

    return values;
  }

  function addExcerptId(ids, id) {
    const key = String(id);
    ids[key] = (Object.prototype.hasOwnProperty.call(ids, key) ? ids[key] : 0) + 1;
  }

  function sourceExcerptIds(content) {
    const ids = Object.create(null);
    const structure = jsonStructure(content);
    const idPattern = /^[A-Za-z0-9][A-Za-z0-9._:-]*$/;
    const containerPattern = /^(?:excerpts|source_excerpts|records|items)$/i;

    if (structure) {
      structure.entries.forEach(function (entry) {
        if (
          /^(?:id|excerpt_id|stable_id)$/.test(entry.key)
          && entry.kind === "scalar"
          && (typeof entry.value === "string" || typeof entry.value === "number")
        ) {
          addExcerptId(ids, entry.value);
        }
        if (
          entry.kind === "object"
          && entry.parentPath.length
          && containerPattern.test(entry.parentPath[entry.parentPath.length - 1])
          && idPattern.test(entry.key)
        ) {
          addExcerptId(ids, entry.key);
        }
      });
      return ids;
    }

    const structuralContent = structuralLines(content).join("\n");
    const patterns = [
      /^\s*(?:-\s*)?(?:id|excerpt_id|stable_id)\s*:\s*["'`]?([A-Za-z0-9][A-Za-z0-9._:-]*)["'`]?\s*,?\s*$/gmi,
      /^\s*-\s*`([A-Za-z0-9][A-Za-z0-9._:-]*)`\s*(?=\||:|\u2014|\u2013|-)/gmi,
      /^\s*-\s*([A-Za-z0-9][A-Za-z0-9._:-]*)\s*(?=\||\u2014|\u2013|\s-\s)/gmi,
      /^#{1,6}\s+`([A-Za-z0-9][A-Za-z0-9._:-]*)`\s*$/gmi
    ];
    patterns.forEach(function (pattern) {
      let match;
      while ((match = pattern.exec(structuralContent)) !== null) {
        addExcerptId(ids, match[1]);
      }
    });

    return ids;
  }

  function referenceId(reference, contract) {
    const value = trimScalar(reference);
    const bare = new RegExp(contract.sourceExcerptRefs.bareIdPattern);
    const qualified = new RegExp(contract.sourceExcerptRefs.qualifiedPattern);
    if (bare.test(value)) {
      return value;
    }
    const match = value.match(qualified);
    return match ? match[1] : "";
  }

  function containsPlaceholderToken(value, placeholderTokens) {
    const text = String(value).toUpperCase();
    return (placeholderTokens || []).some(function (token) {
      const normalized = String(token).toUpperCase();
      if (!normalized) {
        return false;
      }
      if (/^[A-Z0-9_]+$/.test(normalized)) {
        const escaped = normalized.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
        return new RegExp("(^|[^A-Z0-9_])" + escaped + "($|[^A-Z0-9_])").test(text);
      }
      return text.indexOf(normalized) !== -1;
    });
  }

  function meaningfulReason(value, minimum, placeholderTokens) {
    const text = trimScalar(value)
      .replace(/\{[^}]*\}/g, " ")
      .replace(/[_|]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
    if (containsPlaceholderToken(text, placeholderTokens) || text.length < minimum) {
      return false;
    }
    try {
      return (text.match(/[\p{L}\p{N}]/gu) || []).length >= Math.min(8, minimum);
    } catch (error) {
      return (text.match(/[A-Za-z0-9\u0080-\uffff]/g) || []).length >= Math.min(8, minimum);
    }
  }

  function substantiveReviewedContent(content, minimumBytes) {
    const decoded = parseJsonObject(String(content));
    let stripped;

    if (decoded) {
      const contentFields = {};
      Object.keys(decoded).forEach(function (key) {
        if (!/^(source_excerpt_refs|update_route|population_state|population_review_reason|schema|package_id|review_state|status|path|authority_boundary)$/.test(key)) {
          contentFields[key] = decoded[key];
        }
      });
      stripped = JSON.stringify(contentFields);
    } else {
      stripped = String(content)
        .replace(/^---\s*$[\s\S]*?^---\s*$/m, "")
        .replace(/^\s*(?:-\s*)?(?:source_excerpt_refs|update_route|population_state|population_review_reason|schema|package_id|review_state|status|path|authority_boundary)\s*:.*$/gmi, "")
        .replace(/\{[^}]*\}/g, " ");
    }

    stripped = stripped
      .replace(/[#*`_\-|:]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
    return asBytes(content).length >= minimumBytes && stripped.length >= 48;
  }

  function normalizeAssignmentKey(value) {
    return String(value)
      .replace(/([a-z0-9])([A-Z])/g, "$1_$2")
      .replace(/[^A-Za-z0-9]+/g, "_")
      .replace(/^_+|_+$/g, "")
      .toLowerCase();
  }

  function normalizedAssignmentKeys(content) {
    const keys = Object.create(null);
    const structure = jsonStructure(content);
    if (structure) {
      structure.entries.forEach(function (entry) {
        keys[normalizeAssignmentKey(entry.key)] = true;
      });
      return keys;
    }

    const pattern = /^\s*(?:-\s*)?["']?([A-Za-z][A-Za-z0-9 _-]*)["']?\s*[:=]/gmi;
    let match;
    const structuralContent = structuralLines(content).join("\n");
    while ((match = pattern.exec(structuralContent)) !== null) {
      keys[normalizeAssignmentKey(match[1])] = true;
    }
    return keys;
  }

  function containsAsciiControlCharacter(value) {
    return String(value).split("").some(function (character) {
      const code = character.charCodeAt(0);

      return code <= 31 || code === 127;
    });
  }

  function validUpdateRoute(route, contract) {
    try {
      const literalRoute = String(route);
      if (literalRoute !== literalRoute.trim() || containsAsciiControlCharacter(literalRoute)) {
        return false;
      }
      const url = new URL(literalRoute);
      const schemes = contract.updateRoute.requiredScheme || ["http", "https"];
      if (schemes.indexOf(url.protocol.replace(/:$/, "").toLowerCase()) === -1) {
        return false;
      }
      const requiredQuery = contract.updateRoute.requiredQuery || {};
      return Object.keys(requiredQuery).every(function (key) {
        return url.searchParams.getAll(key).length === 1 && url.searchParams.get(key) === String(requiredQuery[key]);
      });
    } catch (error) {
      return false;
    }
  }

  function diagnosticRegistry(contract) {
    const registry = {};
    (contract.diagnostics || []).forEach(function (diagnostic, index) {
      registry[diagnostic.code] = {
        severity: diagnostic.severity,
        summary: diagnostic.summary,
        order: index
      };
    });
    return registry;
  }

  function lexicalCompare(left, right) {
    return left < right ? -1 : (left > right ? 1 : 0);
  }

  function contentSetSha256(input) {
    const lines = normalizeEntries(input)
      .map(function (entry) {
        return {
          path: entry.path,
          bytes: entry.bytes,
          sha256: sha256Hex(entry.bytes)
        };
      })
      .sort(function (left, right) {
        return lexicalCompare(left.path, right.path);
      })
      .map(function (entry) {
        return entry.path + "\0" + entry.bytes.length + "\0" + entry.sha256 + "\n";
      });
    return sha256Hex(textEncoder().encode(lines.join("")));
  }

  function meaningfulFieldValue(content, field, minimum) {
    const values = exactFieldMatches(content, field);
    return values.length === 1 && trimScalar(values[0]).length >= Number(minimum || 8);
  }

  function normalizeEvidenceText(value) {
    return String(value === undefined || value === null ? "" : value)
      .replace(/\s+/g, " ")
      .trim();
  }

  function indentationWidth(line) {
    return (String(line).match(/^[ \t]*/) || [""])[0].replace(/\t/g, "  ").length;
  }

  function yamlStructuralEvents(content) {
    const lines = String(content).split("\n").map(function (line) {
      return line.replace(/\r$/, "");
    });
    const events = [];
    let fenceCharacter = "";

    for (let lineIndex = 0; lineIndex < lines.length; lineIndex += 1) {
      const line = lines[lineIndex];
      const trimmed = line.trim();
      const fence = trimmed.match(/^(`{3,}|~{3,})/);
      if (fenceCharacter) {
        if (fence && fence[1].charAt(0) === fenceCharacter) {
          fenceCharacter = "";
        }
        continue;
      }
      if (fence) {
        fenceCharacter = fence[1].charAt(0);
        continue;
      }
      if (!trimmed || /^\s*#/.test(line)) {
        continue;
      }

      const assignment = line.match(/^([ \t]*)(-\s*)?["']?([A-Za-z][A-Za-z0-9 _-]*)["']?\s*:\s*(.*?)\s*$/);
      if (assignment) {
        const rawValue = String(assignment[4] || "");
        const blockMarker = rawValue.match(/^([|>])[+-]?\s*(?:#.*)?$/);
        let value;
        if (blockMarker) {
          const blockLines = [];
          let childIndex = lineIndex + 1;
          const parentIndent = indentationWidth(line);
          for (; childIndex < lines.length; childIndex += 1) {
            const child = lines[childIndex];
            if (!child.trim()) {
              blockLines.push("");
              continue;
            }
            if (indentationWidth(child) <= parentIndent) {
              break;
            }
            blockLines.push(child);
          }
          const nonemptyIndents = blockLines.filter(function (blockLine) {
            return blockLine.trim();
          }).map(indentationWidth);
          const minimumIndent = nonemptyIndents.length ? Math.min.apply(Math, nonemptyIndents) : 0;
          const normalizedBlock = blockLines.map(function (blockLine) {
            return blockLine.slice(Math.min(minimumIndent, blockLine.length)).trim();
          });
          value = blockMarker[1] === ">"
            ? normalizedBlock.filter(Boolean).join(" ")
            : normalizedBlock.join("\n").trim();
          lineIndex = childIndex - 1;
        } else {
          value = yamlScalar(rawValue, true);
        }
        events.push({
          kind: "assignment",
          field: assignment[3],
          indent: indentationWidth(line),
          listItem: !!assignment[2],
          value: value,
          rawValue: rawValue
        });
        continue;
      }

      const listScalar = line.match(/^([ \t]*)-\s+(.+?)\s*$/);
      if (listScalar) {
        events.push({
          kind: "list_scalar",
          field: "",
          indent: indentationWidth(line),
          listItem: true,
          value: yamlScalar(listScalar[2], true),
          rawValue: listScalar[2]
        });
      }
    }
    return events;
  }

  function yamlEvidenceQuotesById(content, idFields, quoteFields) {
    const quotesById = Object.create(null);
    let currentId = "";
    let currentIndent = -1;

    yamlStructuralEvents(content).forEach(function (event) {
      if (event.kind !== "assignment") {
        return;
      }
      if (idFields.indexOf(event.field) !== -1) {
        currentId = trimScalar(event.value);
        currentIndent = event.indent;
        return;
      }
      if (currentId && event.indent < currentIndent) {
        currentId = "";
        currentIndent = -1;
      }
      if (currentId && quoteFields.indexOf(event.field) !== -1) {
        const quote = normalizeEvidenceText(event.value);
        if (quote) {
          if (!quotesById[currentId]) {
            quotesById[currentId] = [];
          }
          quotesById[currentId].push(quote);
        }
      }
    });
    return quotesById;
  }

  function yamlStructuredContainerTexts(content, containerFields, metadataFields) {
    const values = [];
    let activeContainer = null;
    const parentFields = [];

    yamlStructuralEvents(content).forEach(function (event) {
      while (parentFields.length && event.indent <= parentFields[parentFields.length - 1].indent) {
        parentFields.pop();
      }
      if (activeContainer && event.indent <= activeContainer.indent) {
        activeContainer = null;
      }

      if (event.kind === "assignment" && containerFields.indexOf(event.field) !== -1) {
        activeContainer = {
          field: event.field,
          indent: event.indent
        };
        if (event.value && ["[", "{"].indexOf(String(event.value).charAt(0)) === -1) {
          values.push(normalizeEvidenceText(event.value));
        }
        if (!event.value) {
          parentFields.push({
            field: event.field,
            indent: event.indent
          });
        }
        return;
      }

      if (!activeContainer || event.indent <= activeContainer.indent) {
        return;
      }
      if (event.kind === "assignment") {
        if (!event.value) {
          parentFields.push({
            field: event.field,
            indent: event.indent
          });
          return;
        }
        if (metadataFields.indexOf(event.field) === -1) {
          values.push(normalizeEvidenceText(event.value));
        }
        return;
      }
      if (event.kind === "list_scalar") {
        const parentField = parentFields.length
          ? parentFields[parentFields.length - 1].field
          : activeContainer.field;
        if (metadataFields.indexOf(parentField) === -1) {
          values.push(normalizeEvidenceText(event.value));
        }
      }
    });
    return values.filter(Boolean);
  }

  function referencedEvidenceQuotes(sourceContent, evidenceContent, contract) {
    const policy = contract.sourceDerivationPolicy || {};
    const decoded = parseJsonObject(evidenceContent);
    let quotesById = Object.create(null);
    const allowed = Object.create(null);
    const idFields = policy.evidenceIdFields || ["id", "excerpt_id", "stable_id"];
    const quoteFields = policy.evidenceQuoteFields || ["quoted_text", "reviewed_excerpt", "verbatim_text", "excerpt_text"];

    function visit(value, implicitId) {
      if (Array.isArray(value)) {
        value.forEach(function (item) {
          visit(item, "");
        });
        return;
      }
      if (!value || typeof value !== "object") {
        return;
      }

      let id = "";
      idFields.some(function (field) {
        if (
          Object.prototype.hasOwnProperty.call(value, field)
          && (typeof value[field] === "string" || typeof value[field] === "number")
        ) {
          id = String(value[field]);
          return true;
        }
        return false;
      });
      if (!id && /^[A-Za-z0-9][A-Za-z0-9._:-]*$/.test(String(implicitId || ""))) {
        id = String(implicitId);
      }
      if (id) {
        quoteFields.forEach(function (field) {
          if (typeof value[field] === "string") {
            const quote = normalizeEvidenceText(value[field]);
            if (quote) {
              if (!quotesById[id]) {
                quotesById[id] = [];
              }
              quotesById[id].push(quote);
            }
          }
        });
      }

      Object.keys(value).forEach(function (key) {
        visit(value[key], key);
      });
    }

    if (decoded) {
      visit(decoded, "");
    } else {
      quotesById = yamlEvidenceQuotesById(evidenceContent, idFields, quoteFields);
    }
    parseListField(sourceContent, contract.sourceExcerptRefs.field).forEach(function (reference) {
      const id = referenceId(reference, contract);
      (quotesById[id] || []).forEach(function (quote) {
        allowed[quote] = true;
      });
    });
    return allowed;
  }

  function structuredExemplarTexts(content, contract) {
    const policy = contract.sourceDerivationPolicy || {};
    const decoded = parseJsonObject(content);
    const containerFields = policy.structuredContainerFields || ["examples", "examples_dialogue", "dialogue_examples", "responses"];
    const metadataFields = policy.structuredMetadataFields || [
      "id", "pattern", "context", "label", "name", "role", "speaker", "type",
      "user", "prompt", "source_excerpt_refs", "source_ref"
    ];
    let values = [];

    function visit(value, inContainer, field) {
      if (Array.isArray(value)) {
        value.forEach(function (item) {
          visit(item, inContainer, field);
        });
        return;
      }
      if (value && typeof value === "object") {
        Object.keys(value).forEach(function (key) {
          visit(value[key], inContainer || containerFields.indexOf(key) !== -1, key);
        });
        return;
      }
      if (
        inContainer
        && typeof value === "string"
        && metadataFields.indexOf(field) === -1
      ) {
        const text = normalizeEvidenceText(value);
        if (text) {
          values.push(text);
        }
      }
    }

    if (decoded) {
      visit(decoded, false, "");
    } else {
      values = yamlStructuredContainerTexts(content, containerFields, metadataFields);
    }
    return values;
  }

  function reviewedProjectionIsAuthorized(provenance, contract) {
    const fields = (contract.sourceDerivationPolicy || {}).projectionAuthorizationFields || [
      "source_projection_policy",
      "source_projection_authority",
      "source_projection_scope"
    ];
    return fields.length > 0 && fields.every(function (field) {
      return meaningfulFieldValue(provenance, field, 12);
    });
  }

  function uniqueStrings(values) {
    const seen = Object.create(null);
    return (values || []).filter(function (value) {
      const text = String(value || "");
      if (!text || seen[text]) {
        return false;
      }
      seen[text] = true;
      return true;
    });
  }

  function readinessRequirement(policy, id) {
    const requirements = policy.requirements || [];
    for (let index = 0; index < requirements.length; index += 1) {
      if (requirements[index] && requirements[index].id === id) {
        return requirements[index];
      }
    }
    throw new Error("Advanced Persona readiness policy does not declare requirement " + id + ".");
  }

  function templateMarkerCount(value, contract) {
    const patterns = (
      (contract.readinessPolicy || {}).operativeTemplateMarkers || {}
    ).patterns || [];
    const text = String(value === undefined || value === null ? "" : value);
    let count = 0;

    patterns.forEach(function (patternText) {
      const pattern = new RegExp(patternText, "g");
      let match;
      while ((match = pattern.exec(text)) !== null) {
        count += 1;
        if (!match[0]) {
          pattern.lastIndex += 1;
        }
      }
    });
    return count;
  }

  function operativeTemplateMarkerFindings(content, contract) {
    const structure = jsonStructure(content);
    const findings = [];

    function add(value, field) {
      const count = templateMarkerCount(value, contract);
      for (let index = 0; index < count; index += 1) {
        findings.push({
          field: String(field || "")
        });
      }
    }

    if (structure) {
      structure.entries.forEach(function (entry) {
        if (entry.kind !== "scalar") {
          return;
        }
        const field = /^\d+$/.test(entry.key)
          ? (entry.parentPath.length ? entry.parentPath[entry.parentPath.length - 1] : "")
          : entry.key;
        add(entry.value, field);
      });
      return findings;
    }

    const parentFields = [];
    yamlStructuralEvents(content).forEach(function (event) {
      while (parentFields.length && event.indent <= parentFields[parentFields.length - 1].indent) {
        parentFields.pop();
      }
      if (event.kind === "assignment") {
        if (event.value) {
          add(event.value, event.field);
        } else {
          parentFields.push({
            field: event.field,
            indent: event.indent
          });
        }
        return;
      }
      if (event.kind === "list_scalar") {
        add(
          event.value,
          parentFields.length ? parentFields[parentFields.length - 1].field : ""
        );
      }
    });
    return findings;
  }

  function invalidReadinessProvenanceFields(provenance, contract) {
    const readinessPolicy = contract.readinessPolicy || {};
    const provenancePolicy = readinessPolicy.provenance || {};
    const requiredFields = provenancePolicy.requiredFields || [];
    const invalid = [];

    requiredFields.forEach(function (requirement) {
      const field = String(requirement.field || "");
      const values = exactFieldMatches(provenance, field);
      const value = values.length === 1 ? trimScalar(values[0]) : "";
      let isValid = values.length === 1;

      if (isValid && requirement.kind === "literal") {
        isValid = value === String(requirement.value);
      } else if (isValid && requirement.kind === "substantive") {
        isValid = value.length >= Number(requirement.minimumCharacters || 1)
          && !containsPlaceholderToken(value, contract.validation.placeholderTokens || [])
          && templateMarkerCount(value, contract) === 0;
      } else if (isValid && requirement.kind === "same_as") {
        const referencedValues = exactFieldMatches(provenance, String(requirement.fieldReference || ""));
        isValid = referencedValues.length === 1
          && value !== ""
          && value === trimScalar(referencedValues[0]);
      } else if (isValid && requirement.kind === "sha256") {
        isValid = /^[A-Fa-f0-9]{64}$/.test(value)
          && (!requirement.rejectAllZero || !/^0{64}$/.test(value));
      } else if (isValid && ["literal", "substantive", "same_as", "sha256"].indexOf(requirement.kind) === -1) {
        isValid = false;
      }

      if (!isValid) {
        invalid.push({
          field: field,
          requirement: String(requirement.requirement || "")
        });
      }
    });
    return invalid;
  }

  function evaluateReadiness(contract, sourcePaths, canonicalPaths, byPath, decodedByPath, diagnostics, packageRequiredAuthorities) {
    const policy = contract.readinessPolicy || {};
    const states = policy.resultStates || {};
    const blockingSeverities = policy.blockingDiagnosticSeverities || ["error", "warning"];
    const errorDiagnostics = diagnostics.filter(function (diagnostic) {
      return diagnostic.severity === "error";
    });
    const blockingDiagnostics = diagnostics.filter(function (diagnostic) {
      return blockingSeverities.indexOf(diagnostic.severity) !== -1;
    });
    const authorityDiagnostics = diagnostics.filter(function (diagnostic) {
      return diagnostic.code === "UAI-AP-REQUIRED-AUTHORITY-MISSING";
    });
    const canonicalErrorDiagnostics = errorDiagnostics.filter(function (diagnostic) {
      return diagnostic.code !== "UAI-AP-REQUIRED-AUTHORITY-MISSING";
    });
    const pendingPaths = [];
    const markerFindings = [];
    const provenancePolicy = policy.provenance || {};
    const provenancePath = String(provenancePolicy.path || ".uai/evidence/provenance.uai");
    const provenance = decodedByPath[provenancePath] || "";
    const invalidProvenance = invalidReadinessProvenanceFields(provenance, contract);
    const requirements = policy.requirements || [];
    const blockers = [];

    sourcePaths.forEach(function (path) {
      const content = decodedByPath[path];
      if (content === undefined) {
        return;
      }
      const populationStates = exactFieldMatches(content, "population_state");
      if (
        populationStates.length === 1
        && trimScalar(populationStates[0]) === policy.pendingPopulationState
      ) {
        pendingPaths.push(path);
      }
      operativeTemplateMarkerFindings(content, contract).forEach(function (finding) {
        markerFindings.push({
          path: path,
          field: finding.field
        });
      });
    });

    function canonicalPathOrder(values) {
      return uniqueStrings(values).sort(function (left, right) {
        const leftIndex = canonicalPaths.indexOf(left);
        const rightIndex = canonicalPaths.indexOf(right);
        if (leftIndex === -1 && rightIndex === -1) {
          return lexicalCompare(left, right);
        }
        if (leftIndex === -1) {
          return 1;
        }
        if (rightIndex === -1) {
          return -1;
        }
        return leftIndex - rightIndex;
      });
    }

    function addBlocker(id, count, paths, fields) {
      if (!count) {
        return;
      }
      const requirement = readinessRequirement(policy, id);
      blockers.push({
        id: id,
        count: Number(count),
        paths: canonicalPathOrder(paths || []),
        fields: uniqueStrings(fields || []).sort(lexicalCompare),
        action: String(requirement.action || "")
      });
    }

    addBlocker(
      "canonical_structure_conforms",
      canonicalErrorDiagnostics.length,
      canonicalErrorDiagnostics.map(function (diagnostic) { return diagnostic.path; }),
      []
    );
    addBlocker(
      "source_review_complete",
      pendingPaths.length,
      pendingPaths,
      ["population_state"]
    );
    addBlocker(
      "operative_values_resolved",
      markerFindings.length,
      markerFindings.map(function (finding) { return finding.path; }),
      markerFindings.map(function (finding) { return finding.field; })
    );
    ["source_authority_complete", "source_integrity_verified"].forEach(function (requirementId) {
      const invalid = invalidProvenance.filter(function (item) {
        return item.requirement === requirementId;
      });
      addBlocker(
        requirementId,
        invalid.length,
        invalid.length ? [provenancePath] : [],
        invalid.map(function (item) { return item.field; })
      );
    });
    addBlocker(
      "package_required_authorities_complete",
      authorityDiagnostics.length,
      authorityDiagnostics.map(function (diagnostic) { return diagnostic.path; }),
      []
    );
    addBlocker(
      "no_blocking_diagnostics",
      blockingDiagnostics.length,
      blockingDiagnostics.map(function (diagnostic) { return diagnostic.path; }),
      []
    );

    const state = blockingDiagnostics.length
      ? String(states.blocked || "activation_blocked")
      : (blockers.length
        ? String(states.scaffold || "structurally_valid_scaffold")
        : String(states.ready || "activation_ready"));

    return {
      resultFormat: String(policy.resultFormat || "uaix.advanced-persona.readiness.v1"),
      state: state,
      activationReady: state === String(states.ready || "activation_ready"),
      expectedCanonicalRecordCount: canonicalPaths.length,
      presentCanonicalRecordCount: canonicalPaths.filter(function (path) {
        return !!byPath[path];
      }).length,
      pendingSourceRecordCount: pendingPaths.length,
      unresolvedTemplateMarkerCount: markerFindings.length,
      incompleteProvenanceFieldCount: invalidProvenance.length,
      packageRequiredAuthorityCount: (packageRequiredAuthorities || []).length,
      packageRequiredAuthorities: (packageRequiredAuthorities || []).slice(),
      blockingDiagnosticCount: blockingDiagnostics.length,
      blockers: requirements.reduce(function (ordered, requirement) {
        const blocker = blockers.filter(function (candidate) {
          return candidate.id === requirement.id;
        })[0];
        if (blocker) {
          ordered.push(blocker);
        }
        return ordered;
      }, [])
    };
  }

  function conflictReadiness(contract, input, diagnostics) {
    const policy = contract.readinessPolicy || {};
    const states = policy.resultStates || {};
    const canonicalPaths = (contract.sourcePersonaFiles || []).concat(contract.evidenceFiles || []);
    const presentPaths = Object.create(null);
    normalizeEntries(input).forEach(function (entry) {
      presentPaths[entry.path] = true;
    });
    const requirement = readinessRequirement(policy, "no_blocking_diagnostics");
    const blockingSeverities = policy.blockingDiagnosticSeverities || ["error", "warning"];
    const blocking = diagnostics.filter(function (diagnostic) {
      return blockingSeverities.indexOf(diagnostic.severity) !== -1;
    });

    return {
      resultFormat: String(policy.resultFormat || "uaix.advanced-persona.readiness.v1"),
      state: String(states.blocked || "activation_blocked"),
      activationReady: false,
      expectedCanonicalRecordCount: canonicalPaths.length,
      presentCanonicalRecordCount: canonicalPaths.filter(function (path) {
        return !!presentPaths[path];
      }).length,
      pendingSourceRecordCount: 0,
      unresolvedTemplateMarkerCount: 0,
      incompleteProvenanceFieldCount: 0,
      packageRequiredAuthorityCount: 0,
      packageRequiredAuthorities: [],
      blockingDiagnosticCount: blocking.length,
      blockers: [{
        id: "no_blocking_diagnostics",
        count: blocking.length,
        paths: uniqueStrings(blocking.map(function (diagnostic) {
          return diagnostic.path;
        })),
        fields: [],
        action: String(requirement.action || "")
      }]
    };
  }

  function additiveRevisionProofIsValid(proof, predecessor, candidate, changedSources, contract) {
    const policy = contract.updateProof || {};
    if (
      !proof
      || proof.receipt_format !== policy.additiveRevisionReceiptFormat
      || proof.operation !== "update"
      || typeof proof.artifact_id !== "string"
      || proof.artifact_id.trim().length < 3
      || !proof.authorization
      || proof.authorization.decision !== "approved_additive_revision"
      || typeof proof.authorization.reviewer !== "string"
      || proof.authorization.reviewer.trim().length < 3
      || proof.predecessor_content_set_sha256 !== contentSetSha256(predecessor)
      || proof.candidate_content_set_sha256 !== contentSetSha256(candidate)
      || !Array.isArray(proof.changes)
    ) {
      return false;
    }

    const proofByPath = Object.create(null);
    let duplicate = false;
    proof.changes.forEach(function (change) {
      const path = change && String(change.path || "");
      if (!path || Object.prototype.hasOwnProperty.call(proofByPath, path)) {
        duplicate = true;
        return;
      }
      proofByPath[path] = change;
    });
    if (duplicate || Object.keys(proofByPath).length !== changedSources.length) {
      return false;
    }

    return changedSources.every(function (change) {
      const declared = proofByPath[change.path];
      return !!declared
        && declared.predecessor_sha256 === change.predecessorSha256
        && declared.candidate_sha256 === change.candidateSha256
        && Number(declared.predecessor_bytes) === change.predecessorBytes
        && Number(declared.candidate_bytes) === change.candidateBytes
        && typeof declared.difference_summary === "string"
        && declared.difference_summary.trim().length >= 12;
    });
  }

    function createAdvancedPersonaValidationContext(input, contract, options) {
const settings = options || {};
    const entries = normalizeEntries(input);
    const sourcePaths = (contract.sourcePersonaFiles || []).slice();
    const evidencePaths = (contract.evidenceFiles || []).slice();
    const canonicalPaths = sourcePaths.concat(evidencePaths);
    const canonicalOrder = Object.create(null);
    const registry = diagnosticRegistry(contract);
    const diagnostics = [];
    const seenDiagnostics = Object.create(null);
    const byPath = Object.create(null);
    const duplicatePaths = Object.create(null);
    const decodedByPath = Object.create(null);
    const operation = String(settings.operation || "create").toLowerCase();

    canonicalPaths.forEach(function (path, index) {
      canonicalOrder[path] = index;
    });

    function add(code, path, message, context) {
      if (!registry[code]) {
        throw new Error("Advanced Persona contract does not declare diagnostic " + code + ".");
      }
      const key = code + "\n" + String(path || "") + "\n" + String(message || "");
      if (seenDiagnostics[key]) {
        return;
      }
      seenDiagnostics[key] = true;
      const diagnostic = {
        code: code,
        severity: registry[code].severity,
        path: String(path || ""),
        message: String(message || registry[code].summary)
      };
      if (context && Object.keys(context).length) {
        diagnostic.context = context;
      }
      diagnostics.push(diagnostic);
    }

    return {
      settings: settings,
      entries: entries,
      sourcePaths: sourcePaths,
      canonicalPaths: canonicalPaths,
      canonicalOrder: canonicalOrder,
      registry: registry,
      diagnostics: diagnostics,
      byPath: byPath,
      duplicatePaths: duplicatePaths,
      decodedByPath: decodedByPath,
      operation: operation,
      add: add
    };
  }

  function validateAdvancedPersonaCanonicalMembers(context, contract) {
    const {
      settings, entries, sourcePaths, canonicalPaths, canonicalOrder, byPath,
      duplicatePaths, decodedByPath, add
    } = context;

entries.forEach(function (entry) {
      if (
        !entry.path
        || entry.path.indexOf("\\") !== -1
        || entry.path.indexOf("\0") !== -1
        || entry.path.indexOf("./") === 0
        || entry.path.charAt(0) === "/"
        || /^[A-Za-z]:\//.test(entry.path)
        || entry.path.split("/").some(function (segment) {
          return !segment || segment === "." || segment === "..";
        })
      ) {
        add("UAI-AP-FILESET-MISSING", entry.path, "Unsafe or non-relative package path is not a canonical Advanced Persona member.");
        return;
      }
      if (Object.prototype.hasOwnProperty.call(byPath, entry.path)) {
        duplicatePaths[entry.path] = true;
      } else {
        byPath[entry.path] = entry;
      }
    });

    Object.keys(duplicatePaths).forEach(function (path) {
      add("UAI-AP-FILESET-MISSING", path, "Canonical package paths must be unique.");
    });

    canonicalPaths.forEach(function (path) {
      if (!byPath[path]) {
        add("UAI-AP-FILESET-MISSING", path, "Required canonical Advanced Persona record is missing.");
        if (path === ".uai/evidence/provenance.uai") {
          add("UAI-AP-PROVENANCE-MISSING", path, "Canonical provenance evidence is missing.");
        }
      }
    });

    const lowerCanonical = Object.create(null);
    canonicalPaths.forEach(function (path) {
      lowerCanonical[path.toLowerCase()] = path;
    });

    entries.forEach(function (entry) {
      if (canonicalOrder[entry.path] !== undefined) {
        return;
      }
      const lowerMatch = lowerCanonical[entry.path.toLowerCase()];
      let text;
      try {
        text = decodeUtf8(entry.bytes);
      } catch (error) {
        text = "";
      }
      const recordClassValues = exactFieldMatches(text, "record_class");
      const recordClass = recordClassValues.length === 1 ? trimScalar(recordClassValues[0]) : "";
      const canonicalClaimValues = exactFieldMatches(text, "canonical_advanced_persona_source_record");
      const canonicalClaim = canonicalClaimValues.length === 1 ? trimScalar(canonicalClaimValues[0]) : "";
      const isPersonalityExtra = entry.path.indexOf(".uai/personality/") === 0;
      const isPersonaSupportNamespace = entry.path.indexOf(".uai/persona/") === 0 || entry.path.indexOf(".uai/evidence/") === 0;
      const allowedSupportClasses = contract.recordClasses.noncanonicalSupport || [];
      const isExplicitNoncanonicalSupport = allowedSupportClasses.indexOf(recordClass) !== -1
        && String(canonicalClaim).toLowerCase() === "false";
      const declaresCanonicalClass = recordClass === contract.recordClasses.sourcePersona
        || recordClass === contract.recordClasses.personaEvidence;
      if (
        lowerMatch ||
        isPersonalityExtra ||
        recordClassValues.length > 1 ||
        canonicalClaimValues.length > 1 ||
        declaresCanonicalClass ||
        String(canonicalClaim).toLowerCase() === "true" ||
        (isPersonaSupportNamespace && !isExplicitNoncanonicalSupport)
      ) {
        add("UAI-AP-FILESET-MISSING", entry.path, "Extra or aliased canonical Advanced Persona member is not allowed.", {
          canonical_path: lowerMatch || null
        });
      }
    });

    const omnibusPaths = [];
    (contract.legacyOmnibusPathPatterns || []).forEach(function (patternText) {
      const pattern = new RegExp(patternText, "i");
      entries.forEach(function (entry) {
        if (pattern.test(entry.path) && omnibusPaths.indexOf(entry.path) === -1) {
          omnibusPaths.push(entry.path);
        }
      });
    });
    if (omnibusPaths.length && canonicalPaths.some(function (path) { return !byPath[path]; })) {
      omnibusPaths.forEach(function (path) {
        add("UAI-AP-OMNIBUS-COLLAPSE", path, "A legacy omnibus record cannot substitute for separately addressable canonical records.");
      });
      if (!byPath[".uai/evidence/provenance.uai"]) {
        add("UAI-AP-PROVENANCE-MISSING", ".uai/evidence/provenance.uai", "Legacy migration requires predecessor identity, bytes, hash, authority, and review provenance.");
      }
    }

    canonicalPaths.forEach(function (path) {
      const entry = byPath[path];
      if (!entry) {
        return;
      }
      if (entry.bytes.length >= 3 && entry.bytes[0] === 0xef && entry.bytes[1] === 0xbb && entry.bytes[2] === 0xbf) {
        add("UAI-AP-ROUNDTRIP-MISMATCH", path, "Canonical records must not contain a UTF-8 byte-order mark.");
      }
      try {
        decodedByPath[path] = decodeUtf8(entry.bytes);
      } catch (error) {
        add("UAI-AP-ROUNDTRIP-MISMATCH", path, "Canonical record is not valid UTF-8.");
        return;
      }
      if (decodedByPath[path].indexOf("\r") !== -1) {
        add("UAI-AP-ROUNDTRIP-MISMATCH", path, "Canonical records must use LF newlines so bytes and hashes remain portable.");
      }
      if (entry.bytes.length < Number(contract.validation.minimumRecordBytes || 120)) {
        add("UAI-AP-PLACEHOLDER-ONLY", path, "Canonical record is too thin to prove reviewed content or a reasoned explicit state.");
      }
      if (containsPlaceholderToken(decodedByPath[path], contract.validation.placeholderTokens || [])) {
        add("UAI-AP-PLACEHOLDER-ONLY", path, "Canonical record contains an unresolved placeholder token.");
      }

      const expectedRecordClass = sourcePaths.indexOf(path) !== -1
        ? contract.recordClasses.sourcePersona
        : contract.recordClasses.personaEvidence;
      const canonicalRecordClasses = exactFieldMatches(decodedByPath[path], "record_class");
      if (
        canonicalRecordClasses.length !== 1
        || trimScalar(canonicalRecordClasses[0]) !== expectedRecordClass
      ) {
        add("UAI-AP-FILESET-MISSING", path, "Canonical record must declare exactly one expected record_class.", {
          expected: expectedRecordClass,
          actual: canonicalRecordClasses.map(trimScalar)
        });
      }
      const canonicalPolicy = contract.canonicalRecordPolicy || {};
      const canonicalClaimField = canonicalPolicy.canonicalClaimField || "canonical_advanced_persona_source_record";
      const canonicalClaims = exactFieldMatches(decodedByPath[path], canonicalClaimField);
      const expectedCanonicalClaim = sourcePaths.indexOf(path) !== -1
        ? String(canonicalPolicy.sourcePersonaCanonicalClaim !== false)
        : String(canonicalPolicy.evidenceCanonicalClaim === true);
      if (
        canonicalClaims.length !== 1
        || String(canonicalClaims[0]).toLowerCase() !== expectedCanonicalClaim
      ) {
        add("UAI-AP-FILESET-MISSING", path, "Canonical record must carry exactly one expected canonical-source claim.");
      }
    });

    const routeByPath = Object.create(null);
    let expectedRoute = String(settings.expectedRoute || "");
    canonicalPaths.forEach(function (path) {
      const content = decodedByPath[path];
      if (content === undefined) {
        return;
      }
      const routes = exactFieldMatches(content, contract.updateRoute.field, {
        preserveQuotedWhitespace: true
      });
      const aliases = [];
      (contract.updateRoute.rejectedAliases || []).forEach(function (alias) {
        if (exactFieldMatches(content, alias).length) {
          aliases.push(alias);
        }
      });

      if (routes.length !== 1) {
        add("UAI-AP-UPDATE-ROUTE-MISSING", path, "Canonical record must carry exactly one literal update_route.", {
          occurrences: routes.length
        });
      } else {
        routeByPath[path] = String(routes[0]);
        if (!validUpdateRoute(routeByPath[path], contract)) {
          add("UAI-AP-UPDATE-ROUTE-MISMATCH", path, "update_route must be an absolute HTTP(S) URL selecting advanced-persona=1.", {
            actual: routeByPath[path]
          });
        } else if (!expectedRoute) {
          expectedRoute = routeByPath[path];
        }
      }

      if (aliases.length) {
        add("UAI-AP-UPDATE-ROUTE-MISMATCH", path, "Route aliases are not part of the Advanced Persona contract.", {
          aliases: aliases
        });
      }
    });

    if (expectedRoute && !validUpdateRoute(expectedRoute, contract)) {
      canonicalPaths.forEach(function (path) {
        if (routeByPath[path]) {
          add("UAI-AP-UPDATE-ROUTE-MISMATCH", path, "The expected selected update route is invalid.", {
            expected: expectedRoute
          });
        }
      });
    } else if (expectedRoute) {
      canonicalPaths.forEach(function (path) {
        if (routeByPath[path] && routeByPath[path] !== expectedRoute) {
          add("UAI-AP-UPDATE-ROUTE-MISMATCH", path, "Canonical record does not carry the exact selected update route.", {
            actual: routeByPath[path],
            expected: expectedRoute
          });
        }
      });
    }

    return expectedRoute;
  }

  function validateAdvancedPersonaSourcesAndDerivatives(context, contract) {
    const { entries, sourcePaths, decodedByPath, add } = context;

const excerptIds = sourceExcerptIds(decodedByPath[".uai/evidence/source-excerpts.uai"] || "");
    sourcePaths.forEach(function (path) {
      const content = decodedByPath[path];
      if (content === undefined) {
        return;
      }

      const refFieldOccurrences = exactFieldMatches(content, contract.sourceExcerptRefs.field);
      const refs = refFieldOccurrences.length === 1
        ? parseListField(content, contract.sourceExcerptRefs.field)
        : [];
      if (refFieldOccurrences.length === 0) {
        add("UAI-AP-EVIDENCE-REF-MISSING", path, "Source-persona record must declare at least one source_excerpt_refs value.");
      } else if (refFieldOccurrences.length !== 1) {
        add("UAI-AP-EVIDENCE-REF-UNRESOLVED", path, "source_excerpt_refs must be declared exactly once.", {
          occurrences: refFieldOccurrences.length
        });
      } else if (!refs.length) {
        add("UAI-AP-EVIDENCE-REF-MISSING", path, "Source-persona record must declare at least one source_excerpt_refs value.");
      } else {
        const unresolved = [];
        refs.forEach(function (reference) {
          const id = referenceId(reference, contract);
          if (!id || excerptIds[id] !== 1) {
            unresolved.push(reference);
          }
        });
        if (unresolved.length) {
          add("UAI-AP-EVIDENCE-REF-UNRESOLVED", path, "source_excerpt_refs must use an accepted form and resolve in source-excerpts.uai.", {
            refs: unresolved
          });
        }
      }

      const stateValues = exactFieldMatches(content, "population_state");
      const state = stateValues.length === 1 ? trimScalar(stateValues[0]) : "";
      if (stateValues.length !== 1 || (contract.populationStates || []).indexOf(state) === -1) {
        add("UAI-AP-PLACEHOLDER-ONLY", path, "Source-persona record must carry exactly one canonical population_state.", {
          actual: state || null,
          occurrences: stateValues.length
        });
      } else if (state === "reviewed_substantive") {
        if (!substantiveReviewedContent(content, Number(contract.validation.minimumRecordBytes || 120))) {
          add("UAI-AP-PLACEHOLDER-ONLY", path, "reviewed_substantive requires real source-backed record content.");
        }
      } else {
        const reasons = exactFieldMatches(content, "population_review_reason");
        if (
          reasons.length !== 1 ||
          !meaningfulReason(
            reasons[0],
            Number(contract.validation.minimumPopulationReviewReasonCharacters || 24),
            contract.validation.placeholderTokens || []
          )
        ) {
          add("UAI-AP-PLACEHOLDER-ONLY", path, "Non-substantive population states require one meaningful population_review_reason.", {
            population_state: state,
            occurrences: reasons.length
          });
        }
      }

      const assignments = normalizedAssignmentKeys(content);
      const injected = (contract.forbiddenSourceAssignmentKeys || []).filter(function (key) {
        return assignments[key];
      });
      if (injected.length) {
        add("UAI-AP-SOURCE-CONSTRAINT-INJECTION", path, "Receiving-environment constraints must remain outside immutable source-persona records.", {
          keys: injected
        });
      }

      const inferencePolicy = contract.privateDimensionInference || {};
      const confidenceValues = exactFieldMatches(content, inferencePolicy.confidenceField || "source_confidence");
      const forbiddenConfidence = (inferencePolicy.forbiddenConfidencePrefixes || []).some(function (prefix) {
        return confidenceValues.some(function (value) {
          return new RegExp("^\\s*" + String(prefix).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", "i")
            .test(String(value));
        });
      });
      const inferenceAssignments = (inferencePolicy.forbiddenAssignmentFields || []).filter(function (field) {
        return assignments[normalizeAssignmentKey(field)];
      });
      if (forbiddenConfidence || inferenceAssignments.length) {
        add("UAI-AP-PRIVATE-DIMENSION-INFERENCE", path, "Structured inference markers cannot substitute for reviewed evidence or an explicit population state.", {
          fields: inferenceAssignments,
          source_confidence: confidenceValues.map(trimScalar)
        });
      }
    });

    const derivativePolicy = contract.publicDerivativePolicy || {};
    entries.forEach(function (entry) {
      let content;
      try {
        content = decodedByPath[entry.path] !== undefined
          ? decodedByPath[entry.path]
          : decodeUtf8(entry.bytes);
      } catch (error) {
        return;
      }
      const classes = exactFieldMatches(content, "record_class");
      if (classes.length !== 1 || trimScalar(classes[0]) !== "public_derivative") {
        return;
      }

      const missingDerivativeFields = (derivativePolicy.requiredFields || []).filter(function (field) {
        const values = exactFieldMatches(content, field);
        if (values.length !== 1) {
          return true;
        }
        if (field === "transformations" || field === "omissions") {
          return parseListField(content, field).length === 0;
        }
        if (trimScalar(values[0])) {
          return false;
        }
        return parseListField(content, field).length === 0;
      });
      const derivativeHashField = derivativePolicy.sha256Field || "derivative_sha256";
      const derivativeHashes = exactFieldMatches(content, derivativeHashField);
      const derivativeHashPattern = new RegExp(derivativePolicy.sha256Pattern || "^[A-Fa-f0-9]{64}$");
      const derivativeClaims = exactFieldMatches(content, "canonical_advanced_persona_source_record");
      if (
        missingDerivativeFields.length
        || derivativeHashes.length !== 1
        || !derivativeHashPattern.test(trimScalar(derivativeHashes[0] || ""))
        || derivativeClaims.length !== 1
        || String(derivativeClaims[0]).toLowerCase() !== "false"
      ) {
        add("UAI-AP-PUBLIC-DERIVATIVE-UNAUTHORIZED", entry.path, "Public derivative requires explicit source revision, consent, disclosure authority, transformations, omissions, and its own hash.", {
          missing_fields: missingDerivativeFields
        });
      }
    });
  }

  function validateAdvancedPersonaRequiredAuthorities(context, contract) {
    const { canonicalPaths, byPath, decodedByPath, add } = context;

const provenance = decodedByPath[".uai/evidence/provenance.uai"] || "";
    const authorityPolicy = contract.packageRequiredAuthorities || {};
    const authorityDeclarationPath = String(authorityPolicy.declarationPath || ".uai/exports/package-required-authorities.json");
    const packageRequiredAuthorities = [];

    function jsonAtPath(path, reportInvalid) {
      const entry = byPath[path];
      if (!entry) {
        return null;
      }
      try {
        return JSON.parse(decodeUtf8(entry.bytes));
      } catch (error) {
        if (reportInvalid) {
          add("UAI-AP-REQUIRED-AUTHORITY-MISSING", path, "Required-authority support record is not valid JSON.");
        }
        return null;
      }
    }

    function authorityProjectionFromProvenance() {
      const field = String(authorityPolicy.provenanceField || "package_required_authorities");
      const values = exactFieldMatches(provenance, field, { preserveQuotedWhitespace: true });
      if (values.length !== 1) {
        return null;
      }
      try {
        const parsed = JSON.parse(String(values[0]).trim());
        return Array.isArray(parsed) ? parsed : null;
      } catch (error) {
        return null;
      }
    }

    function authorityListsMatch(left, right) {
      return Array.isArray(left) && Array.isArray(right)
        && JSON.stringify(left) === JSON.stringify(right);
    }

    const authorityDeclaration = jsonAtPath(authorityDeclarationPath, true);
    const manifestPath = String(authorityPolicy.manifestPath || ".uai/exports/manifest.json");
    const receiverPath = String((contract.receiverDeploymentPolicy || {}).supportRecordPath || ".uai/exports/persona-receiver-binding.json");
    const manifestObject = jsonAtPath(manifestPath, false);
    const receiverObject = jsonAtPath(receiverPath, false);
    const manifestAuthorities = manifestObject && Array.isArray(manifestObject[String(authorityPolicy.manifestField || "packageRequiredAuthorities")])
      ? manifestObject[String(authorityPolicy.manifestField || "packageRequiredAuthorities")]
      : null;
    const receiverAuthorities = receiverObject && Array.isArray(receiverObject[String(authorityPolicy.receiverBindingField || "packageRequiredAuthorities")])
      ? receiverObject[String(authorityPolicy.receiverBindingField || "packageRequiredAuthorities")]
      : null;
    const provenanceAuthorities = authorityProjectionFromProvenance();

    if (authorityDeclaration) {
      const declaredAuthorities = authorityDeclaration.packageRequiredAuthorities;
      const expectedKeys = (authorityPolicy.authorityFields || ["id", "label", "sourceUrl", "packagePath", "mediaType", "sha256"]).slice().sort();
      const seenAuthorityIds = Object.create(null);
      const seenAuthorityPaths = Object.create(null);
      const declarationValid = authorityDeclaration.format === String(authorityPolicy.format || "uaix.advanced-persona.package-required-authorities.v1")
        && authorityDeclaration.recordClass === String(authorityPolicy.recordClass || "package_authority")
        && authorityDeclaration.canonicalContentSetExcluded === true
        && authorityDeclaration.requiredStatus === String(authorityPolicy.requiredStatus || "configuration_specific_required")
        && Array.isArray(declaredAuthorities)
        && declaredAuthorities.length > 0;

      if (!declarationValid) {
        add("UAI-AP-REQUIRED-AUTHORITY-MISSING", authorityDeclarationPath, "Required-authority declaration metadata is incomplete or inconsistent with the contract.");
      }

      (Array.isArray(declaredAuthorities) ? declaredAuthorities : []).forEach(function (authority) {
        const keys = authority && typeof authority === "object" && !Array.isArray(authority)
          ? Object.keys(authority).sort()
          : [];
        const id = authority && String(authority.id || "");
        const packagePath = authority && String(authority.packagePath || "");
        const sourceUrl = authority && String(authority.sourceUrl || "");
        const mediaType = authority && String(authority.mediaType || "");
        const digest = authority && String(authority.sha256 || "");
        const allowedAuthorityPrefixes = authorityPolicy.allowedPackagePathPrefixes || ["authorities/"];
        const safePath = allowedAuthorityPrefixes.some(function (prefix) { return packagePath.indexOf(String(prefix)) === 0; })
          && packagePath.indexOf("\\") === -1
          && packagePath.charAt(0) !== "/"
          && !packagePath.split("/").some(function (segment) { return !segment || segment === "." || segment === ".."; });
        const valid = JSON.stringify(keys) === JSON.stringify(expectedKeys)
          && /^[a-z0-9][a-z0-9._-]{1,127}$/.test(id)
          && typeof authority.label === "string" && authority.label.trim() !== ""
          && /^https?:\/\/[^\s]+$/.test(sourceUrl)
          && safePath
          && /^[A-Za-z0-9!#$&^_.+-]+\/[A-Za-z0-9!#$&^_.+-]+$/.test(mediaType)
          && new RegExp(authorityPolicy.sha256Pattern || "^[a-f0-9]{64}$").test(digest)
          && !seenAuthorityIds[id]
          && !seenAuthorityPaths[packagePath];

        if (!valid) {
          add("UAI-AP-REQUIRED-AUTHORITY-MISSING", packagePath || authorityDeclarationPath, "A required-authority entry has invalid fields, an unsafe path, or a duplicate identifier/path.");
          return;
        }
        seenAuthorityIds[id] = true;
        seenAuthorityPaths[packagePath] = true;
        packageRequiredAuthorities.push({
          id: id,
          label: authority.label,
          sourceUrl: sourceUrl,
          packagePath: packagePath,
          mediaType: mediaType,
          sha256: digest
        });
        if (!byPath[packagePath]) {
          add("UAI-AP-REQUIRED-AUTHORITY-MISSING", packagePath, "Declared required-authority bytes are missing from the package.");
        } else if (sha256Hex(byPath[packagePath].bytes) !== digest) {
          add("UAI-AP-REQUIRED-AUTHORITY-MISSING", packagePath, "Declared required-authority SHA-256 does not match the bundled exact bytes.");
        }
      });

      if (!authorityListsMatch(packageRequiredAuthorities, manifestAuthorities)) {
        add("UAI-AP-REQUIRED-AUTHORITY-MISSING", manifestPath, "Manifest packageRequiredAuthorities must exactly match the package declaration.");
      }
      if (!authorityListsMatch(packageRequiredAuthorities, provenanceAuthorities)) {
        add("UAI-AP-REQUIRED-AUTHORITY-MISSING", ".uai/evidence/provenance.uai", "Provenance package_required_authorities must exactly match the package declaration.");
      }
      if (!authorityListsMatch(packageRequiredAuthorities, receiverAuthorities)) {
        add("UAI-AP-REQUIRED-AUTHORITY-MISSING", receiverPath, "Receiver packageRequiredAuthorities must exactly match the package declaration.");
      }

      const loadOrder = receiverObject && Array.isArray(receiverObject.loadOrder) ? receiverObject.loadOrder : [];
      const receiverCanonicalOrder = loadOrder.filter(function (path) {
        return canonicalPaths.indexOf(path) !== -1;
      });
      if (JSON.stringify(receiverCanonicalOrder) !== JSON.stringify(canonicalPaths)) {
        add("UAI-AP-REQUIRED-AUTHORITY-MISSING", receiverPath, "Receiver loadOrder must contain every canonical record once in canonical order before package-specific authorities.");
      }
      const lastCanonicalIndex = canonicalPaths.reduce(function (maximum, path) {
        return Math.max(maximum, loadOrder.indexOf(path));
      }, -1);
      const safetyPath = String(((contract.exportProfiles || {}).profiles || {}).safety_overlay
        ? contract.exportProfiles.profiles.safety_overlay.safetyOverlayPath
        : "receiver/generic-chatbot/safety-overlay.txt");
      const safetyIndex = loadOrder.indexOf(safetyPath);
      packageRequiredAuthorities.forEach(function (authority) {
        const firstIndex = loadOrder.indexOf(authority.packagePath);
        const occurrences = loadOrder.filter(function (path) { return path === authority.packagePath; }).length;
        if (occurrences !== 1 || firstIndex <= lastCanonicalIndex || (safetyIndex !== -1 && firstIndex >= safetyIndex)) {
          add("UAI-AP-REQUIRED-AUTHORITY-MISSING", receiverPath, "Each required authority must occur once after every canonical record and before the optional safety overlay.", {
            package_path: authority.packagePath
          });
        }
      });
    } else if (
      (manifestAuthorities && manifestAuthorities.length)
      || (receiverAuthorities && receiverAuthorities.length)
      || (provenanceAuthorities && provenanceAuthorities.length)
    ) {
      add("UAI-AP-REQUIRED-AUTHORITY-MISSING", authorityDeclarationPath, "A package surface declares required authorities but the authoritative declaration is missing.");
    }

    return {
      provenance: provenance,
      packageRequiredAuthorities: packageRequiredAuthorities
    };
  }

  function validateAdvancedPersonaDerivationAndUpdate(context, contract, provenance) {
    const { settings, entries, sourcePaths, byPath, decodedByPath, operation, add } = context;

const derivationPolicy = contract.sourceDerivationPolicy || {};
    const projectionAuthorized = reviewedProjectionIsAuthorized(provenance, contract);
    (derivationPolicy.exemplarPaths || []).forEach(function (path) {
      const content = decodedByPath[path] || "";
      const states = exactFieldMatches(content, "population_state");
      if (states.length !== 1 || trimScalar(states[0]) !== "reviewed_substantive") {
        return;
      }
      const exemplarTexts = structuredExemplarTexts(content, contract);
      if (!exemplarTexts.length || projectionAuthorized) {
        return;
      }
      const allowedQuotes = referencedEvidenceQuotes(
        content,
        decodedByPath[".uai/evidence/source-excerpts.uai"] || "",
        contract
      );
      const unmatched = exemplarTexts.filter(function (text) {
        return !allowedQuotes[text];
      });
      if (unmatched.length) {
        add("UAI-AP-SOURCE-MUTATION-BLOCKED", path, "Structured exemplar dialogue must be verbatim referenced evidence or covered by explicit reviewed projection authority.", {
          unmatched_count: unmatched.length,
          unmatched_sha256: unmatched.map(function (text) {
            return sha256Hex(textEncoder().encode(text));
          })
        });
      }
    });

    if (
      byPath[".uai/evidence/provenance.uai"] &&
      !(
        /\b(?:source|authority|provenance|review)\b/i.test(provenance) &&
        /\b(?:sha-?256|checksum|hash|source[_ ](?:path|files?|identity)|review)\b/i.test(provenance)
      )
    ) {
      add("UAI-AP-PROVENANCE-MISSING", ".uai/evidence/provenance.uai", "Provenance must identify reviewed source authority and integrity evidence.");
    }

    if (settings.conflictingSourceEvidence) {
      add("UAI-AP-SOURCE-CONFLICT-REVIEW", settings.conflictPath || ".uai/evidence/source-excerpts.uai", "Ambiguous source ordering requires predecessor preservation and human review.");
      if (!settings.humanDecision || String(settings.humanDecision).trim().length < 12) {
        add("UAI-AP-PROVENANCE-MISSING", ".uai/evidence/provenance.uai", "Conflict no-op validation must name the exact human decision required.");
      }
    }

    if (operation === "update" && !settings.predecessorEntries) {
      add("UAI-AP-PROVENANCE-MISSING", ".uai/evidence/provenance.uai", "Update validation requires predecessor entries or an explicit preserved no-op.");
    }

    if (operation === "update" && settings.predecessorEntries) {
      const predecessor = normalizeEntries(settings.predecessorEntries);
      const predecessorByPath = Object.create(null);
      const duplicatePredecessorPaths = Object.create(null);
      predecessor.forEach(function (entry) {
        if (Object.prototype.hasOwnProperty.call(predecessorByPath, entry.path)) {
          duplicatePredecessorPaths[entry.path] = true;
        } else {
          predecessorByPath[entry.path] = entry;
        }
      });
      if (predecessor.length === 0) {
        add("UAI-AP-PROVENANCE-MISSING", ".uai/evidence/provenance.uai", "Update validation received no predecessor bytes to preserve.");
      }
      Object.keys(duplicatePredecessorPaths).forEach(function (path) {
        add("UAI-AP-PROVENANCE-MISSING", path, "Update predecessor paths must be unique.");
      });

      const changedSources = [];
      sourcePaths.forEach(function (path) {
        if (!byPath[path]) {
          return;
        }
        if (!predecessorByPath[path]) {
          add("UAI-AP-PROVENANCE-MISSING", path, "Update is missing predecessor bytes for a canonical source record.");
          return;
        }
        const predecessorHash = sha256Hex(predecessorByPath[path].bytes);
        const candidateHash = sha256Hex(byPath[path].bytes);
        if (predecessorHash !== candidateHash) {
          changedSources.push({
            path: path,
            predecessorSha256: predecessorHash,
            candidateSha256: candidateHash,
            predecessorBytes: predecessorByPath[path].bytes.length,
            candidateBytes: byPath[path].bytes.length
          });
        }
      });

      const proofValid = changedSources.length > 0 && additiveRevisionProofIsValid(
        settings.additiveRevisionProof,
        predecessor,
        entries,
        changedSources,
        contract
      );
      if (!proofValid) {
        changedSources.forEach(function (change) {
          add("UAI-AP-SOURCE-MUTATION-BLOCKED", change.path, "Update changed predecessor source bytes without a validated additive-revision receipt.", {
            predecessor_sha256: change.predecessorSha256,
            candidate_sha256: change.candidateSha256
          });
        });
      }

      const updateProof = contract.updateProof || {};
      const predecessorDigestField = updateProof.predecessorContentSetSha256Field || "predecessor_content_set_sha256";
      const declaredPredecessorDigests = exactFieldMatches(provenance, predecessorDigestField);
      const actualPredecessorDigest = contentSetSha256(predecessor);
      if (
        declaredPredecessorDigests.length !== 1
        || trimScalar(declaredPredecessorDigests[0]).toLowerCase() !== actualPredecessorDigest
        || !meaningfulFieldValue(
          provenance,
          updateProof.predecessorIdentityField || "predecessor_identity",
          3
        )
        || !meaningfulFieldValue(
          provenance,
          updateProof.differenceReceiptField || "difference_receipt",
          12
        )
      ) {
        add("UAI-AP-PROVENANCE-MISSING", ".uai/evidence/provenance.uai", "Update provenance must bind predecessor identity, exact content-set SHA-256, and a substantive difference receipt.", {
          expected_predecessor_content_set_sha256: actualPredecessorDigest
        });
      }
    }
  }

  function buildAdvancedPersonaValidationReport(
    context,
    contract,
    expectedRoute,
    packageRequiredAuthorities
  ) {
    const {
      sourcePaths, canonicalPaths, canonicalOrder, registry, diagnostics, byPath,
      decodedByPath
    } = context;

diagnostics.sort(function (left, right) {
      const codeOrder = registry[left.code].order - registry[right.code].order;
      if (codeOrder !== 0) {
        return codeOrder;
      }
      const leftPathOrder = canonicalOrder[left.path] === undefined ? canonicalPaths.length : canonicalOrder[left.path];
      const rightPathOrder = canonicalOrder[right.path] === undefined ? canonicalPaths.length : canonicalOrder[right.path];
      if (leftPathOrder !== rightPathOrder) {
        return leftPathOrder - rightPathOrder;
      }
      return (left.path + left.message).localeCompare(right.path + right.message);
    });

    const errorCount = diagnostics.filter(function (diagnostic) {
      return diagnostic.severity === "error";
    }).length;
    const readiness = evaluateReadiness(
      contract,
      sourcePaths,
      canonicalPaths,
      byPath,
      decodedByPath,
      diagnostics,
      packageRequiredAuthorities
    );

    return {
      contractId: contract.contractId,
      valid: diagnostics.length === 0,
      status: diagnostics.length === 0 ? "pass" : (errorCount ? "fail" : "blocked"),
      expectedCanonicalFileCount: canonicalPaths.length,
      presentCanonicalFileCount: canonicalPaths.filter(function (path) { return !!byPath[path]; }).length,
      expectedUpdateRoute: expectedRoute,
      packageRequiredAuthorities: packageRequiredAuthorities,
      readiness: readiness,
      diagnostics: diagnostics,
      canonicalHashes: canonicalPaths.filter(function (path) {
        return !!byPath[path];
      }).map(function (path) {
        return {
          path: path,
          bytes: byPath[path].bytes.length,
          sha256: sha256Hex(byPath[path].bytes)
        };
      })
    };
  }

  function validateEntries(input, contract, options) {
    const context = createAdvancedPersonaValidationContext(input, contract, options);
    const expectedRoute = validateAdvancedPersonaCanonicalMembers(context, contract);
    validateAdvancedPersonaSourcesAndDerivatives(context, contract);
    const authorityState = validateAdvancedPersonaRequiredAuthorities(context, contract);
    validateAdvancedPersonaDerivationAndUpdate(context, contract, authorityState.provenance);

    return buildAdvancedPersonaValidationReport(
      context,
      contract,
      expectedRoute,
      authorityState.packageRequiredAuthorities
    );
  }

  function validateConflictNoOp(candidateInput, predecessorInput, contract, options) {
    const settings = options || {};
    const candidate = normalizeEntries(candidateInput);
    const predecessor = normalizeEntries(predecessorInput);
    const canonicalPaths = (contract.sourcePersonaFiles || []).concat(contract.evidenceFiles || []);
    const registry = diagnosticRegistry(contract);
    const roundTrip = validateRoundTrip(predecessor, candidate, contract);
    const diagnostics = roundTrip.diagnostics.slice();
    const humanDecision = String(settings.humanDecision || "").trim();

    if (!roundTrip.valid) {
      diagnostics.push({
        code: "UAI-AP-SOURCE-MUTATION-BLOCKED",
        severity: registry["UAI-AP-SOURCE-MUTATION-BLOCKED"].severity,
        path: "",
        message: "Conflict no-op candidate does not preserve the predecessor path, order, and bytes exactly."
      });
    } else {
      diagnostics.push({
        code: "UAI-AP-SOURCE-CONFLICT-REVIEW",
        severity: registry["UAI-AP-SOURCE-CONFLICT-REVIEW"].severity,
        path: settings.conflictPath || ".uai/evidence/source-excerpts.uai",
        message: "Ambiguous source ordering remains a byte-preserving no-op pending human review."
      });
    }
    if (humanDecision.length < 12) {
      diagnostics.push({
        code: "UAI-AP-PROVENANCE-MISSING",
        severity: registry["UAI-AP-PROVENANCE-MISSING"].severity,
        path: ".uai/evidence/provenance.uai",
        message: "Conflict no-op validation must name the exact human decision required."
      });
    }

    diagnostics.sort(function (left, right) {
      return registry[left.code].order - registry[right.code].order;
    });
    const errorCount = diagnostics.filter(function (diagnostic) {
      return diagnostic.severity === "error";
    }).length;
    const candidateByPath = Object.create(null);
    candidate.forEach(function (entry) {
      if (!Object.prototype.hasOwnProperty.call(candidateByPath, entry.path)) {
        candidateByPath[entry.path] = entry;
      }
    });

    return {
      contractId: contract.contractId,
      valid: false,
      status: errorCount ? "fail" : "blocked",
      expectedCanonicalFileCount: canonicalPaths.length,
      presentCanonicalFileCount: canonicalPaths.filter(function (path) {
        return Object.prototype.hasOwnProperty.call(candidateByPath, path);
      }).length,
      expectedUpdateRoute: "",
      readiness: conflictReadiness(contract, candidate, diagnostics),
      diagnostics: diagnostics,
      canonicalHashes: canonicalPaths.filter(function (path) {
        return Object.prototype.hasOwnProperty.call(candidateByPath, path);
      }).map(function (path) {
        return {
          path: path,
          bytes: candidateByPath[path].bytes.length,
          sha256: sha256Hex(candidateByPath[path].bytes)
        };
      })
    };
  }

  function validateRoundTrip(beforeInput, afterInput, contract) {
    const before = normalizeEntries(beforeInput);
    const after = normalizeEntries(afterInput);
    const beforeByPath = Object.create(null);
    const afterByPath = Object.create(null);
    const beforeCounts = Object.create(null);
    const afterCounts = Object.create(null);
    const diagnostics = [];

    before.forEach(function (entry) {
      beforeCounts[entry.path] = (beforeCounts[entry.path] || 0) + 1;
      if (!Object.prototype.hasOwnProperty.call(beforeByPath, entry.path)) {
        beforeByPath[entry.path] = entry;
      }
    });
    after.forEach(function (entry) {
      afterCounts[entry.path] = (afterCounts[entry.path] || 0) + 1;
      if (!Object.prototype.hasOwnProperty.call(afterByPath, entry.path)) {
        afterByPath[entry.path] = entry;
      }
    });

    Object.keys(beforeCounts).filter(function (path) {
      return beforeCounts[path] !== 1;
    }).forEach(function (path) {
      diagnostics.push({
        code: "UAI-AP-ROUNDTRIP-MISMATCH",
        severity: "error",
        path: path,
        message: "Export declaration contains a duplicate path."
      });
    });
    Object.keys(afterCounts).filter(function (path) {
      return afterCounts[path] !== 1;
    }).forEach(function (path) {
      diagnostics.push({
        code: "UAI-AP-ROUNDTRIP-MISMATCH",
        severity: "error",
        path: path,
        message: "ZIP readback contains a duplicate path."
      });
    });

    const orderedPathsMatch = before.length === after.length && before.every(function (entry, index) {
      return entry.path === after[index].path;
    });
    if (!orderedPathsMatch) {
      diagnostics.push({
        code: "UAI-AP-ROUNDTRIP-MISMATCH",
        severity: "error",
        path: "",
        message: "ZIP readback changed the declared exact path order."
      });
    }

    const allPaths = Object.keys(beforeByPath).concat(Object.keys(afterByPath)).filter(function (path, index, values) {
      return values.indexOf(path) === index;
    }).sort();

    allPaths.forEach(function (path) {
      const beforeEntry = beforeByPath[path];
      const afterEntry = afterByPath[path];
      if (!beforeEntry || !afterEntry) {
        diagnostics.push({
          code: "UAI-AP-ROUNDTRIP-MISMATCH",
          severity: "error",
          path: path,
          message: beforeEntry ? "ZIP readback omitted an exported path." : "ZIP readback added an undeclared path."
        });
        return;
      }
      const beforeHash = sha256Hex(beforeEntry.bytes);
      const afterHash = sha256Hex(afterEntry.bytes);
      if (beforeEntry.bytes.length !== afterEntry.bytes.length || beforeHash !== afterHash) {
        diagnostics.push({
          code: "UAI-AP-ROUNDTRIP-MISMATCH",
          severity: "error",
          path: path,
          message: "ZIP readback changed exact exported UTF-8 bytes.",
          context: {
            expected_bytes: beforeEntry.bytes.length,
            actual_bytes: afterEntry.bytes.length,
            expected_sha256: beforeHash,
            actual_sha256: afterHash
          }
        });
      }
    });

    return {
      contractId: contract.contractId,
      valid: diagnostics.length === 0,
      status: diagnostics.length === 0 ? "pass" : "fail",
      expectedPathCount: before.length,
      actualPathCount: after.length,
      diagnostics: diagnostics
    };
  }

  function diagnosticText(result, limit) {
    const diagnostics = result && Array.isArray(result.diagnostics) ? result.diagnostics : [];
    const maximum = Number(limit || 3);
    if (!diagnostics.length) {
      return "Advanced Persona preflight passed.";
    }
    let text = diagnostics.slice(0, maximum).map(function (diagnostic) {
      return diagnostic.code + (diagnostic.path ? " " + diagnostic.path : "") + ": " + diagnostic.message;
    }).join(" ");
    if (diagnostics.length > maximum) {
      text += " +" + (diagnostics.length - maximum) + " more.";
    }
    return text;
  }

  return {
    normalizeEntries: normalizeEntries,
    parseZip: parseZip,
    sha256Hex: sha256Hex,
    contentSetSha256: contentSetSha256,
    validateEntries: validateEntries,
    validateConflictNoOp: validateConflictNoOp,
    validateRoundTrip: validateRoundTrip,
    diagnosticText: diagnosticText
  };
}));
