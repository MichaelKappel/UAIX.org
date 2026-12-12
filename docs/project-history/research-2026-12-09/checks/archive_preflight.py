"""Private root handoff ZIP preflight and bounded readback (stdlib only).

Never runs members, approves rights, checks nested archives, or grants restore
or publication authority. Limits apply to this private workflow, not UAI-1.
Run with python -B; default CLI is read-only, including the original ZIP.
"""
from dataclasses import dataclass
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
import unicodedata
import zipfile


@dataclass(frozen=True)
class Limits:
    archive_bytes: int = 256 * 1024 * 1024
    members: int = 20000
    total_bytes: int = 512 * 1024 * 1024
    member_bytes: int = 64 * 1024 * 1024
    ratio: int = 250
    ratio_floor: int = 64 * 1024


def fail(message):
    raise ValueError(message)


def safe_parts(name):
    # Validate the original name, not a normalized/truncated extraction name.
    if not name or '\\' in name or ':' in name or name.startswith('/'):
        fail('absolute, drive or nonportable path')
    parts = name.removesuffix('/').split('/')
    for part in parts:
        if part in ('', '.', '..') or part.endswith((' ', '.')):
            fail('empty, traversal or ambiguous path component')
        if any(ord(c) < 32 or ord(c) == 127 or c in '<>"|?*' for c in part):
            fail('control or nonportable path character')
        stem = part.split('.')[0].upper()
        if re.fullmatch(r'CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³]', stem):
            fail('reserved device path')
    return parts


def key(parts):
    return tuple(unicodedata.normalize('NFC', part).casefold() for part in parts)


def inventory(z, limits=Limits(), require_root=True):
    infos = z.infolist()
    if not infos or len(infos) > limits.members:
        fail('empty archive or member-count ceiling')
    entries, prefixes, names = {}, {}, set()
    total = 0
    for info in infos:
        name = info.orig_filename
        if name != info.filename:
            fail('truncated or rewritten ZIP filename')
        parts = safe_parts(name)
        k = key(parts)
        if k in entries:
            fail('duplicate, case or normalization collision')
        # Reject ambiguous implicit directory names, not just whole filenames.
        for n in range(1, len(parts)+1):
            prefix = k[:n]
            spelling = tuple(parts[:n])
            if prefixes.setdefault(prefix, spelling) != spelling:
                fail('case or normalization collision in path prefix')
        mode_type = stat.S_IFMT(info.external_attr >> 16)
        directory = info.is_dir()
        if mode_type not in (0, stat.S_IFREG, stat.S_IFDIR):
            fail('symlink or special file')
        if (directory and mode_type == stat.S_IFREG) or (not directory and mode_type == stat.S_IFDIR):
            fail('directory/file type mismatch')
        if info.flag_bits & (1 | 0x40 | 0x2000):
            fail('encrypted or masked member')
        if info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
            fail('unsupported compression method')
        if info.file_size < 0 or info.compress_size < 0 or info.file_size > limits.member_bytes:
            fail('member size ceiling')
        if directory and info.file_size:
            fail('directory has data')
        if info.file_size and not info.compress_size:
            fail('invalid compressed size')
        if info.file_size >= limits.ratio_floor and info.file_size > limits.ratio * max(1, info.compress_size):
            fail('compression ratio ceiling')
        total += info.file_size
        if total > limits.total_bytes:
            fail('total expansion ceiling')
        entries[k] = directory
        if not directory:
            names.add(name)
    for k in entries:
        if any(entries.get(k[:n]) is False for n in range(1, len(k))):
            fail('file is also a parent directory')
    if require_root:
        required = {'AGENTS.md', '.uai/readme.human', '.uai/startup-packet.uai',
                    '.uai/totem.uai', '.uai/taboo.uai', '.uai/talisman.uai'}
        if not required <= names:
            fail('required root startup files absent')
        if any('.uai' in key(safe_parts(n))[1:] for n in names):
            fail('nested active-root candidate requires review')
    return infos


def inspect(archive, limits=Limits(), require_root=True):
    archive = Path(archive)
    if archive.is_symlink() or not archive.is_file():
        fail('archive is not a regular local file')
    if archive.stat().st_size > limits.archive_bytes:
        fail('container byte ceiling')
    # Same open handle for container hash, preflight and member reads.
    with archive.open('rb') as raw:
        archive_hash = hashlib.file_digest(raw, 'sha256').hexdigest()
        raw.seek(0)
        with zipfile.ZipFile(raw) as z:
            infos = inventory(z, limits, require_root)
            members = []
            for info in infos:
                h, n = hashlib.sha256(), 0
                # Read to EOF: zipfile checks local headers and CRC; enforce actual bytes too.
                with z.open(info) as f:
                    while chunk := f.read(65536):
                        n += len(chunk)
                        if n > info.file_size or n > limits.member_bytes:
                            fail('actual member expansion exceeds declaration')
                        h.update(chunk)
                if n != info.file_size:
                    fail('actual member length differs from declaration')
                if not info.is_dir():
                    members.append({'path': info.filename, 'bytes': n, 'sha256': h.hexdigest()})
            raw.seek(0)
            if hashlib.file_digest(raw, 'sha256').hexdigest() != archive_hash:
                fail('archive changed during inspection')
    return {'archive_sha256': archive_hash, 'file_count': len(members),
            'uncompressed_bytes': sum(m['bytes'] for m in members), 'members': members,
            'scope': 'local structure, CRC and byte fixity only; not rights, nested-content, delivery or semantic acceptance'}


def verify_manifest(result, manifest, manifest_path='.uai/exports/private-handoff-manifest.json'):
    if manifest.get('self_excluded') != manifest_path:
        fail('unexpected manifest self-exclusion')
    actual = {m['path']: m for m in result['members']}
    if manifest_path not in actual:
        fail('manifest absent from archive')
    expected = {}
    for row in manifest['entries']:
        name = row['path']
        safe_parts(name)
        if name in expected or name == manifest_path:
            fail('duplicate or self-referential manifest path')
        expected[name] = {k: row[k] for k in ('path', 'bytes', 'sha256')}
    if {k: v for k, v in actual.items() if k != manifest_path} != expected:
        fail('manifest inventory or byte digest mismatch')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--manifest', type=Path, help='trusted local snapshot manifest to compare')
    parser.add_argument('--sha256', help='trusted container digest')
    args = parser.parse_args()
    try:
        result = inspect(args.archive)
        if args.sha256 and result['archive_sha256'] != args.sha256:
            fail('trusted archive digest mismatch')
        if args.manifest:
            verify_manifest(result, json.loads(args.manifest.read_text()))
            result['manifest_match'] = True
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, KeyError, TypeError, zipfile.BadZipFile, NotImplementedError, RuntimeError) as exc:
        parser.exit(2, 'BLOCKED: ' + str(exc) + '\n')


if __name__ == '__main__':
    main()
