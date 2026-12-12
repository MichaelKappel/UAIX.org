"""Read-only local evidence gate for this campaign, not an authorization engine.

Run with python -B. No input is executed, no files are retired, no remote access.
Trusted reviewer must independently approve actual semantic coverage, rights and
any action; structured fields alone cannot establish those judgments.
"""
import argparse
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path, PurePosixPath

CAMPAIGN = Path('docs/project-history/research-2026-12-09')
INTAKE = Path('agent-file-handoff')
TERMINAL = {'apply-now', 'convert-into-roadmap-progress', 'preserve-as-duplicate',
            'defer-with-reason', 'block-as-unsafe-or-out-of-scope'}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_file(root, rel):
    if not isinstance(rel, str) or not rel or '\\' in rel or ':' in rel:
        raise ValueError('invalid relative path')
    p = PurePosixPath(rel)
    if p.is_absolute() or '..' in p.parts or p.as_posix() != rel:
        raise ValueError('noncanonical relative path')
    target = root
    for part in p.parts:
        target = target / part
        if target.is_symlink():
            raise ValueError('symlink')
    if not target.is_file() or not target.resolve().is_relative_to(root.resolve()):
        raise ValueError('missing or outside root')
    return target


def section_bytes(root, owner):
    file, sep, section = owner.partition('#')
    if not sep or not file.startswith('.uai/') or not file.endswith('.uai'):
        raise ValueError('invalid typed owner')
    lines = safe_file(root, file).read_bytes().splitlines(keepends=True)
    def slug(line):
        return re.sub(r'[^\w -]', '', line.decode().strip()[3:].lower()).replace(' ', '-')
    matches = [i for i, line in enumerate(lines) if line.startswith(b'## ') and slug(line) == section]
    if len(matches) != 1:
        raise ValueError('owner section missing or ambiguous')
    start = matches[0]
    stop = next((i for i in range(start+1, len(lines)) if lines[i].startswith(b'## ')), len(lines))
    return b''.join(lines[start:stop])


def scan(root):
    live = {}
    for directory in (root / INTAKE, root / INTAKE / 'Content', root / INTAKE / 'Improvement'):
        if not directory.is_dir() or directory.is_symlink():
            raise ValueError('missing or symlinked intake directory')
    for p in sorted((root / INTAKE).rglob('*')):
        rel = p.relative_to(root).as_posix()
        if p.is_symlink():
            raise ValueError('symlink in intake: ' + rel)
        if p.is_file() and not (p.name == '.gitkeep' and p.stat().st_size == 0):
            live[rel] = digest(p.read_bytes())
    keys = [unicodedata.normalize('NFC', p).casefold() for p in live]
    if len(keys) != len(set(keys)):
        raise ValueError('intake path collision')
    return live


def audit(root, register):
    """Return blockers, not permission to publish/retire. Review data is local only."""
    live = scan(root)
    known = set()
    revisions = []
    missing = []
    indexed = register['findings_register']['rows']
    revision_ids = {(e['report_id'], v['sha256']) for e in register['expected_reports'] for v in e['received_revisions']}
    if any((r['report_id'],r['revision_sha256']) not in revision_ids for r in indexed):
        raise ValueError('orphan finding revision')
    ids = set()
    for e in register['expected_reports']:
        rid = e['report_id']
        if rid in ids or not re.fullmatch(r'R\d{2}', rid):
            raise ValueError('invalid or duplicate report ID')
        ids.add(rid)
        if not e['received_revisions']:
            missing.append(rid)
        assignment = safe_file(root, (CAMPAIGN / e['assignment']).as_posix()).read_bytes()
        if digest(assignment) != e['assignment_sha256']:
            raise ValueError('assignment integrity mismatch')
        for v in e['received_revisions']:
            reasons = []
            h = v['sha256']; rel = v['intake_path']; known.add(rel)
            if not re.fullmatch(r'[a-f0-9]{64}', h) or h == e['assignment_sha256']:
                raise ValueError('invalid report digest or assignment masquerading as report')
            if not rel.startswith(INTAKE.as_posix() + '/') or PurePosixPath(rel).name != v['original_filename']:
                raise ValueError('invalid intake identity')
            if live.get(rel) != h:
                reasons.append('active original missing or revised')
            source = None
            if live.get(rel) == h:
                source = safe_file(root, rel).read_bytes()
                if len(source) != v['bytes']:
                    reasons.append('source byte length mismatch')
                actual_headings = [(i, l) for i,l in enumerate(source.decode('utf-8').splitlines(),1) if re.match(r'^#{1,6} ',l)]
                recorded_headings = [(s.get('line'),s.get('heading')) for s in v.get('coverage',{}).get('headings',[])]
                if actual_headings != recorded_headings:
                    reasons.append('heading inventory mismatch')
                if v.get('coverage',{}).get('reviewed_heading_lines') != [i for i,_ in actual_headings]:
                    reasons.append('section review receipts incomplete')
            rows = [r for r in indexed if r['report_id'] == rid and r['revision_sha256'] == h]
            coverage = v.get('coverage', {})
            if coverage.get('full_semantic_review') is not True or coverage.get('all_material_findings_dispositioned') is not True or coverage.get('embedded_images_reviewed') is not True or not coverage.get('reviewer'):
                reasons.append('full review attestation missing')
            if v.get('visibility') != 'public-compatible-reviewed' or v.get('rights_decision') != 'redistribution-cleared' or not v.get('rights_review_reference'):
                reasons.append('rights/visibility clearance missing; protected original must remain')
            expected = (CAMPAIGN / 'reports' / rid / h / v['original_filename']).as_posix()
            if v.get('retained_path') != expected:
                reasons.append('canonical retained path missing')
            else:
                try:
                    retained = safe_file(root, expected).read_bytes()
                    if len(retained) != v['bytes'] or digest(retained) != h or (source is not None and retained != source):
                        reasons.append('retained bytes mismatch')
                except ValueError:
                    reasons.append('retained source unavailable')
            if not rows or len({r['finding_id'] for r in rows}) != len(rows):
                reasons.append('missing or duplicate finding dispositions')
            for row in rows:
                fid = row['finding_id']; loc = row.get('source_locator', {})
                if source is not None:
                    lines = source.decode('utf-8').splitlines()
                    ln = loc.get('line', 0)
                    if loc.get('path') != rel or not isinstance(ln, int) or not 1 <= ln <= len(lines) or not loc.get('heading') or (fid not in lines[ln-1] and not row.get('source_excerpt')) or (row.get('source_excerpt') and row['source_excerpt'] not in lines[ln-1]):
                        reasons.append(fid + ': source locator mismatch')
                if row.get('intake_disposition') not in TERMINAL or not row.get('applicability') or not row.get('acceptance_test') or not row.get('blocker_next_action'):
                    reasons.append(fid + ': terminal disposition/evidence missing')
                if row.get('disposition') in {'accepted direction', 'accepted', 'superseded'} or row.get('intake_disposition') == 'apply-now':
                    try:
                        sec = section_bytes(root, row.get('authoritative_owner') or '')
                        proof = row.get('owner_readback') or {}
                        quote = proof.get('exact_text') or ''
                        if not quote or quote.encode() not in sec or proof.get('section_sha256') != digest(sec):
                            raise ValueError('owner proof stale')
                    except ValueError:
                        reasons.append(fid + ': owner byte proof missing/stale')
                if row.get('intake_disposition') == 'apply-now' and (row.get('implementation_status') != 'implemented-local' or not row.get('actual_test_evidence')):
                    reasons.append(fid + ': actual implementation/test proof missing')
            revisions.append({'report_id':rid,'sha256':h,'active_path':rel,'retirement_candidate':not reasons,'blockers':reasons})
    by_hash = {}
    for rel,h in live.items():
        by_hash.setdefault(h, []).append(rel)
    for rev in revisions:
        if len(by_hash.get(rev['sha256'],[])) > 1:
            rev['blockers'].append('duplicate active copy requires explicit custody disposition')
            rev['retirement_candidate'] = False
    return {'revisions':revisions,'missing_report_ids':missing,'unexpected_active_paths':sorted(set(live)-known),
            'duplicate_active_paths':[v for v in by_hash.values() if len(v)>1],
            'active_count':len(live),'retirement_candidates':sum(x['retirement_candidate'] for x in revisions),
            'authority':'Read-only evidence check; no execution, publication, rights or retirement authorization.'}


def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[4]);a=p.parse_args()
    try:
        root=a.root.resolve();d=json.loads(safe_file(root,(CAMPAIGN/'report-index.json').as_posix()).read_text());print(json.dumps(audit(root,d),indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f'BLOCKED: {exc}',file=sys.stderr);return 2
    return 0

if __name__=='__main__':
    sys.exit(main())
