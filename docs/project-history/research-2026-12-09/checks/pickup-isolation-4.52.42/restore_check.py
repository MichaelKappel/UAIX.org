"""Private Restore diagnostic. No execution, publication or semantic acceptance grant.
Run a trusted copy, not code from an unauthenticated incoming archive.
"""
from pathlib import Path
import argparse, json, re, sys, zipfile, tempfile
from pickup import Pickup, Blocked, require, sha, strict_json, M, REGISTER, read_bytes
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from archive_preflight import inspect, verify_manifest, inventory
SNAP='.uai/exports/private-handoff-manifest.json'
GUIDE='assets/agent-setup-guidance/open-project.txt'

def trusted(value):
    return isinstance(value,str) and re.fullmatch('[0-9a-f]{64}',value) is not None

def archive_gate(archive, archive_sha, projection_sha):
    require(trusted(archive_sha) and trusted(projection_sha),'both independently supplied SHA-256 values required')
    result=inspect(archive)
    require(result['archive_sha256']==archive_sha,'archive digest mismatch')
    with zipfile.ZipFile(archive) as z:
        verify_manifest(result,strict_json(z.read(SNAP)))
        require(sha(z.read(M))==projection_sha,'projection digest mismatch')
    return result

def extract_verified(archive, result, root):
    # Empty isolated root; verify actual extracted member identities, including self-excluded manifest.
    root=Path(root); require(root.is_dir() and not root.is_symlink() and not any(root.iterdir()),'empty isolated root required')
    expected={x['path']:x for x in result['members']}
    with zipfile.ZipFile(archive) as z:
        for item in inventory(z):
            if item.is_dir(): continue
            data=z.read(item); row=expected.pop(item.filename,None)
            require(row is not None and len(data)==row['bytes'] and sha(data)==row['sha256'],'archive changed during extraction')
            p=root/item.filename;p.parent.mkdir(parents=True,exist_ok=True)
            with p.open('xb') as f:f.write(data)
    require(not expected,'archive members missing at extraction')

def delivery_status(assembled, received):
    # Adapter supplies actual received bodies, not its planned manifest or claimed hashes.
    expected={r['path']:r for r in assembled['records']}; seen=set(); invalid=[]
    for path, body in received:
        if path in seen or path not in expected or not isinstance(body,bytes) or sha(body)!=expected[path]['sha256'] or len(body)!=expected[path]['bytes']:
            invalid.append(path);continue
        seen.add(path)
    missing=[p for p in expected if p not in seen]
    return {'status':'mismatch' if invalid else 'partial' if missing else 'byte-complete', 'missing':missing,'invalid':invalid,'received_records':len(seen), 'scope':'adapter byte readback only; not model comprehension'}

def guidance_status(root, fetch=None):
    if fetch is None:return 'not-checked'
    expected=read_bytes(root,GUIDE)
    try:actual=fetch('https://uaix.org/'+GUIDE)
    except (OSError,TimeoutError):return 'unavailable'
    return 'byte-match' if isinstance(actual,bytes) and actual==expected else 'mismatch'

def intake_status(root):
    j=strict_json(read_bytes(root,REGISTER)); expected={x['intake_path']:x for r in j['expected_reports'] for x in r['received_revisions']}
    found={}; base=root/'agent-file-handoff'
    require(base.is_dir() and not base.is_symlink(),'intake root unavailable')
    for bucket in ('Content','Improvement'):
        p=base/bucket;require(p.is_dir() and not p.is_symlink(),'intake bucket unavailable')
    for p in base.rglob('*'):
        require(not p.is_symlink(),'unsafe intake path')
        if p.is_file() and not (p.name=='.gitkeep' and p.stat().st_size==0):
            rel=p.relative_to(root).as_posix();found[rel]=sha(read_bytes(root,rel))
    return {'status':'held' if found else 'empty-local-only','registered_exact':sum(found.get(p)==x['sha256'] for p,x in expected.items()),'unregistered_or_changed':sorted(p for p,h in found.items() if p not in expected or expected[p]['sha256']!=h),'missing_registered':sorted(set(expected)-set(found)),'active_paths':sorted(found),'semantic_rights_review':'not-established-by-scan'}

def diagnose(root,projection_sha,budget,focus=(),instructions=(),received=None,fetch=None):
    root=Path(root)
    out={'assembly':'blocked','delivery':{'status':'not-assessed'},'semantic_reconciliation':'not-assessed','receiver_acceptance':'not-assessed','readiness':'blocked','guidance_live':'not-checked','intake':{'status':'not-assessed'}}
    try:
        out['intake']=intake_status(root)
        a=Pickup(root,projection_sha).assemble(focus,budget,instructions)
        out['guidance_live']=guidance_status(root,fetch)
    except (ValueError,OSError,KeyError,TypeError,UnicodeError) as e:
        out['assembly_reason']=str(e);return out
    out.update(assembly='verified',assembled_bytes=a['bytes'],selected_records=[{k:r[k] for k in ('path','bytes','sha256')} for r in a['records']],delivery=delivery_status(a,received) if received is not None else {'status':'not-assessed','missing':[r['path'] for r in a['records']]},readiness='partial')
    # No automatic readiness transition: human/model contextual review and independent acceptance remain separate.
    return out

def outer_handoff(archive):
    # Sender-only calculation, after sealing. Never use this to establish trust on receipt.
    result=inspect(archive)
    with zipfile.ZipFile(archive) as z:
        m=strict_json(z.read(SNAP));verify_manifest(result,m);projection=sha(z.read(M));snapshot=sha(z.read(SNAP));contract=sha(z.read('memory-setup-contract.json'))
    require(Path(archive).name==m['archive_filename'],'sealed filename mismatch')
    return f"""Restore from Handoff — {m['archive_filename']}

Authorized private recipient only. Do not publish or upload this archive to UAIX.
The sender calculated these exact digests after sealing; convey this text separately
from the ZIP via an authenticated owner channel. A digest alone is not authorization.

Archive SHA-256: {result['archive_sha256']}
Pickup projection SHA-256: {projection}
Projection path: {M}
Snapshot manifest SHA-256: {snapshot}
Public operation contract SHA-256: {contract}
These extra pins support exact-baseline memory-only staging and verified guidance fallback; they do not grant authorization.
Base deployment: {m['base_deployment']} (historical, not a new deployment)

Read https://uaix.org/en-us/tools/ai-memory-setup-url-builder/?operation=restore-from-handoff
and preserve the effective local configuration. If live retrieval fails, verify bundled
guidance and report the limitation separately. Use a trusted local preflight before
opening or running any archive member. Verify both supplied digests; missing, wrong
or stale values block trusted restoration. Extract into an empty isolated root.
Use the private restore_check.py with both hashes, an explicit capacity and scoped
focus. Its result is a mechanical diagnostic, not delivered or reconciled context.
Read each required startup record completely; record missing or truncated paths,
semantic conflicts, unresolved intake, unavailable sources and receiver acceptance
separately. Report partial or blocked until actual applicable gates are satisfied.
Do not execute the saved continuation without explicit current authorization.
"""

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive',type=Path);p.add_argument('--archive-sha');p.add_argument('--projection-sha');p.add_argument('--budget-bytes',type=int);p.add_argument('--sender-outer',action='store_true',help='sender only: emit outer digest instructions for an already sealed ZIP');p.add_argument('--focus',action='append',default=[]);p.add_argument('--instruction',action='append',default=[]);a=p.parse_args()
    try:
        if a.sender_outer:
            require(a.archive_sha is None and a.projection_sha is None and a.budget_bytes is None and not a.focus and not a.instruction,'sender generation is separate from receiver verification')
            print(outer_handoff(a.archive),end='');return 0
        require(a.budget_bytes is not None,'explicit context capacity required')
        result=archive_gate(a.archive,a.archive_sha,a.projection_sha)
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);extract_verified(a.archive,result,root);out=diagnose(root,a.projection_sha,a.budget_bytes,a.focus,a.instruction)
        out['file_integrity']='verified-against-supplied-digests';out['archive_sha256']=result['archive_sha256'];out['projection_sha256']=a.projection_sha
        print(json.dumps(out,indent=2));return 2 if out['readiness']=='blocked' else 0
    except (ValueError,OSError,KeyError,TypeError,zipfile.BadZipFile,RuntimeError) as e:
        print(json.dumps({'readiness':'blocked','file_integrity':'not-verified','reason':str(e)}));return 2
if __name__=='__main__':sys.exit(main())
