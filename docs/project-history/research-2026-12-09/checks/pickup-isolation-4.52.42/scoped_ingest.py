"""Restricted execution reference: reviewed ordinary-owner ingestion into a returned local artifact.
Inputs are authenticated caller policy and independently adjudicated findings, NOT report instructions.
No autonomous source verification, semantic judgment, live activation, public upload, or permissions grants.
The caller owns a quiescent, rights-cleared local baseline and explicitly chooses the execution mode.
"""
from pathlib import Path
import json, os, tempfile, shutil, re
from memory_patch import baseline, prepare, apply_staged, raw, pretty, SNAP, M, ALLOWED
from report_workflow import sha, require, Blocked, strict_json, digest, adjudicate_claim

MODES={'review-only','prepare-patch','integrate-accepted'}
# This reference supports the existing Markdown ordinary owners only; no generic policy/root writes.
OWNERS=ALLOWED-{'.uai/next-recursive-prompt.uai','.uai/report-synthesis.uai'}


def execute(root, *, projection_pin, snapshot_pin, mode, authority, findings, output=None,
            formal_guidance='unavailable', approved_patch_pin=None):
    """Apply local in-scope accepted knowledge, not an independently proposed patch.
    Authority and review observations are supplied by a trusted caller after actual policy/source review.
    `output` is a new private transfer directory, not an active remote root. No writes to root.
    Proposal-only mode returns proposed bytes; integration mode creates a verified updated checkout.
    """
    require(mode in MODES,'unknown selected action')
    require(formal_guidance in {'live-verified','fallback-verified','unavailable','conflicting'},'unknown formal status')
    root=Path(root).resolve(strict=True)
    # A global integrity/root/authority failure is not treated as a finding-local error.
    m,s=baseline(root,projection_pin,snapshot_pin)
    require(authority.get('rootVerified') is True and authority.get('reviewAuthorized') is True,'global root/review authority missing')
    require(authority.get('policyInspected') is True,'applicable project authority not established')
    require(type(authority.get('requiresExactPatchApproval')) is bool,'actual patch policy unresolved')
    if mode=='integrate-accepted':require(authority.get('currentAuthorizedExecution') is True,'global write authorization missing')
    policy=authority.get('owners',{}); require(isinstance(policy,dict),'owner authority required')
    read_coverage={}; record_cache={}; source_cache={}; finding_sources={}
    # Review-phase reuse only: same invocation, pinned root and trusted caller policy.
    # Byte reuse is not semantic review; reviewedSha256 / reviewedStartup remain mandatory.
    def review_record(name):
        if name not in record_cache:
            record_cache[name]=raw(root,name);read_coverage[name]=sha(record_cache[name])
        return record_cache[name]
    def source_file(value):
        src=Path(value)
        require(src.is_absolute() and src.is_file() and not any(q.is_symlink() for q in [src,*src.parents]),'source unavailable or unsafe path')
        require(any(Path(x).resolve(strict=True) in src.resolve(strict=True).parents for x in authority.get('sourceRoots',[])),'source outside authorized custody roots')
        return src
    def review_source(src):
        if src not in source_cache:
            b=src.read_bytes();source_cache[src]=(b,sha(b))
        return source_cache[src]
    def changed_sources(paths):
        changed=set()
        for src in paths:
            try:
                if sha(source_file(src).read_bytes())!=source_cache[src][1]:changed.add(src)
            except (ValueError,TypeError,OSError):changed.add(src)
        return changed
    for p in authority.get('globalStartup',[]):
        b=review_record(p)
        require(authority.get('reviewedStartup',{}).get(p)==sha(b),'global required startup review missing: '+p)
    # Do not confuse an optional/unrelated record with an applicable owner dependency.
    dispositions={}; additions={}; refs={}; seen={}; input_ids={}; conflicts=set()
    for f in findings:
        require(isinstance(f,dict) and isinstance(f.get('id'),str) and re.fullmatch(r'[A-Za-z0-9._-]{1,100}',f['id']) is not None,'invalid finding identity')
        if f['id'] in input_ids and f!=input_ids[f['id']]:conflicts.add(f['id'])
        input_ids.setdefault(f['id'],f)
    for f in sorted(input_ids.values(),key=lambda row:row['id']):
        k=f['id']; owner=f.get('owner'); category=f.get('kind'); text=f.get('text',''); disposition=None
        def stop(reason):return {'status':'blocked','scope':'finding','reason':reason,'owner':owner}
        if k in conflicts:
            dispositions[k]=stop('conflicting revisions of finding');continue
        if owner not in OWNERS or owner not in policy:
            dispositions[k]=stop('owner outside ordinary authorized scope');continue
        p=policy[owner]
        if p.get('writeAuthorized') is not True or p.get('restrictedLocal') is not True:
            dispositions[k]=stop('owner authority or local custody not established');continue
        try:
            b=review_record(owner)
            require(p.get('reviewedSha256')==sha(b),'applicable owner semantic review not established')
            for dep in p.get('startup',[]):
                d=review_record(dep)
                require(authority.get('reviewedStartup',{}).get(dep)==sha(d),'applicable startup review not established: '+dep)
            # Verified custody source is an existing private durable file, supplied by trusted caller.
            src=source_file(f['sourcePath']); source, source_pin=review_source(src)
            require(digest(f.get('sourceSha256')) and source_pin==f['sourceSha256'],'source bytes mismatch')
            finding_sources[k]=src
            require(f.get('localRightsVerified') is True,'local use/custody rights unknown')
            loc=f.get('sourceLocator');require(isinstance(loc,str) and bool(loc.strip()) and '\n' not in loc and '\r' not in loc and loc.encode() in source,'exact source locator unavailable')
            require(category in {'fact','proposal','unresolved'},'unsupported finding category')
            require(category in p.get('kinds',[]),'owner is not appropriate for disposition')
            require(isinstance(text,str) and 0<len(text)<=2000 and text==text.strip() and '\n' not in text and '\r' not in text and not any(ord(c)<32 for c in text),'reviewed single-line owner text required')
            require(f.get('reviewedOwnerText') is True,'owner text not independently reviewed')
            # Dependency observations are supplied by reviewer, not inferred from report labels.
            require(not f.get('unresolvedDependencies'),'finding dependency unresolved')
            obs=f.get('observed',{})
            if obs.get('unsafe') is True or obs.get('contradicted') is True:
                dispositions[k]={'status':'rejected','scope':'claim','reason':'contradicted or unsafe','owner':owner};continue
            if obs.get('conflict') is True:
                dispositions[k]=stop('conflicting claim');continue
            if category=='fact':
                if adjudicate_claim({'kind':'fact'},obs)!='verified-fact':
                    dispositions[k]=stop('insufficient claim evidence');continue
                status='integrated-fact'
            elif category=='proposal':
                require(obs.get('applicability') is True and obs.get('owner-authority') is True,'proposal relevance/authority unresolved');status='recorded-proposal'
            else:
                require(obs.get('applicability') is True and obs.get('owner-authority') is True,'blocker relevance/authority unresolved');status='recorded-unresolved'
            # Never automatically merge differently worded claims or conflicting owner text.
            evidence=src.as_uri()+'; sha256:'+f['sourceSha256']+'; '+loc
            text_bytes=text.encode('utf-8')
            exact_line=('- '+text).encode('utf-8')
            # Existing representation can be proved by caller-supplied exact owner text with current readback.
            overlap=f.get('existingExactText')
            if overlap is not None:
                require(isinstance(overlap,str) and bool(overlap.strip()) and overlap.encode() in b and f.get('equivalenceVerified') is True,'overlap not established')
                dispositions[k]={'status':'already-represented','owner':owner,'evidence':evidence};continue
            line=('- ['+status+'] '+text+' — Evidence: '+evidence+'\n').encode('utf-8')
            if line in b or line in seen.get(owner,set()):
                dispositions[k]={'status':'already-represented','owner':owner,'evidence':evidence};continue
            seen.setdefault(owner,set()).add(line);additions.setdefault(owner,[]).append((k,line,b));refs.setdefault(owner,[]).append(evidence)
            dispositions[k]={'status':status,'owner':owner,'evidence':evidence}
        except (ValueError,KeyError,TypeError,OSError) as exc:
            dispositions[k]=stop(str(exc))
    # Recheck every relied-upon source once before preparing or applying a patch.
    # If a source changed, invalidate only observations that depended on it.
    relied={finding_sources[k] for k,v in dispositions.items() if k in finding_sources and v['status'] in {'integrated-fact','recorded-proposal','recorded-unresolved','already-represented'}}
    changed=changed_sources(relied)
    if changed:
        for k,v in dispositions.items():
            if finding_sources.get(k) in changed and v['status'] in {'integrated-fact','recorded-proposal','recorded-unresolved','already-represented'}:
                v.update(status='blocked',scope='finding',reason='reviewed source changed before finalization')
    replacements={}; refs={}
    for owner,rows in sorted(additions.items()):
        rows=[x for x in rows if dispositions[x[0]]['status'] in {'integrated-fact','recorded-proposal','recorded-unresolved'}]
        if not rows:continue
        refs[owner]=[dispositions[k]['evidence'] for k,_,_ in rows]
        before=rows[0][2]
        # Append only reviewed owner-specific entries. Never duplicate a complete fact across owners.
        # A stable new section avoids changing existing exact report owner-section proofs.
        heading=b'## Scoped ingestion - reviewed owner entries '+sha(b''.join(x[1] for x in rows))[:16].encode()+b'\n'
        replacements[owner]=before+heading+b'\n'+b''.join(x[1] for x in rows)
    result={'format':'uaix.scoped-ingest-result.v1','action':mode,'formalGuidance':formal_guidance,
            'formalCompletion':'partial' if formal_guidance!='live-verified' else 'local-execution-only',
            'findings':dispositions,'readCoverage':read_coverage,'ownerReadback':{},'artifactReturned':False,
            'activeRemotePersistence':False,'publication':False,'deployment':False,'softwareVersionChanged':False,
            'reviewInputReuse':{'uniqueRootRecords':len(record_cache),'uniqueReportSources':len(source_cache),'sourceRechecks':len(relied),'invalidatedSources':len(changed),'semanticReviewInferred':False}}
    def finalize_summary():
        groups={}
        for k,v in dispositions.items():
            if v['status'] in {'blocked','rejected'}:
                key=(v['status'],v.get('scope','finding'),v.get('reason','unknown'),v.get('owner') or '')
                groups.setdefault(key,[]).append(k)
        result['exceptionGroups']=[{'status':k[0],'scope':k[1],'reason':k[2],'owner':k[3] or None,'findings':sorted(ids)} for k,ids in sorted(groups.items())]
        result['partial']=any(v['status']=='blocked' for v in dispositions.values())
        return result
    if not replacements:result['status']='no-owner-changes';return finalize_summary()
    if mode=='review-only':
        for v in dispositions.values():
            if v['status'] in {'integrated-fact','recorded-proposal','recorded-unresolved'}:v['status']='review-'+v['status']
        result['status']='reviewed-no-writes';return finalize_summary()
    patch=prepare(root,projection_pin,snapshot_pin,replacements,refs);pin=sha(patch)
    result['patchSha256']=pin
    if mode=='prepare-patch':
        for v in dispositions.values():
            if v['status'] in {'integrated-fact','recorded-proposal','recorded-unresolved'}:v['status']='proposed-'+v['status']
        result['status']='patch-prepared-not-applied';result['patch']=patch;return finalize_summary()
    if authority['requiresExactPatchApproval'] and approved_patch_pin!=pin:
        for v in dispositions.values():
            if v['status'] in {'integrated-fact','recorded-proposal','recorded-unresolved'}:v.update(status='blocked',scope='owner',reason='actual project exact-patch approval policy')
        result['status']='blocked-by-established-patch-policy';result['requiredApproval']={'patchSha256':pin,'reason':'actual project exact-patch approval policy','affectedOwners':sorted(replacements)};return finalize_summary()
    # Internal digest pin binds bytes reviewed under the current request; not another confirmation.
    require(output is not None,'authorized output destination required')
    requested=Path(output).absolute();require(not requested.is_symlink(),'symlink output');out=requested.parent.resolve(strict=True)/requested.name
    require(root!=out and root not in out.parents and out not in root.parents,'output must be outside baseline')
    def verify_return(folder,expected):
        receipt=strict_json((folder/'result.json').read_bytes());require(receipt==expected,'existing output conflict')
        q=folder/'checkout';baseline(q,receipt['resultProjectionSha256'],receipt['resultSnapshotSha256'])
        require(sha((folder/'baseline-snapshot.json').read_bytes())==snapshot_pin,'historical snapshot mismatch')
        for name,contents in replacements.items():require(raw(q,name)==contents,'actual returned owner readback mismatch')
        return receipt
    with tempfile.TemporaryDirectory(prefix='.uaix-ingest-',dir=out.parent) as td:
        work=Path(td);stage=work/'stage';final=work/'return';final.mkdir()
        stage_result=apply_staged(root,patch,approved_patch_pin=pin,projection_pin=projection_pin,snapshot_pin=snapshot_pin,
                                  output=stage,authorized=True,local_rights_verified=True)
        os.rename(stage/'checkout',final/'checkout');q=final/'checkout'
        # Return a fresh exact local memory snapshot; keep sealed baseline receipt separately.
        # This is not a software release or a claim that the original archive hash changed.
        original=raw(root,SNAP);(final/'baseline-snapshot.json').write_bytes(original)
        new_snapshot=strict_json(original);new_snapshot['memoryOnlyHandoff']={'baseSnapshotSha256':snapshot_pin,'baseProjectionSha256':projection_pin,'patchSha256':pin,'kind':'local-returned-checkout-not-software-release'}
        new_snapshot['entries']=[{'path':f.relative_to(q).as_posix(),'bytes':f.stat().st_size,'sha256':sha(f.read_bytes())} for f in sorted(q.rglob('*')) if f.is_file() and f.relative_to(q).as_posix()!=SNAP]
        (q/SNAP).write_bytes(pretty(new_snapshot));sp=sha(raw(q,SNAP));pp=sha(raw(q,M));baseline(q,pp,sp)
        for name,contents in replacements.items():require(raw(q,name)==contents,'actual owner readback failed');result['ownerReadback'][name]=sha(contents)
        result.update(status='integrated-returned-artifact',artifactReturned=True,baseSnapshotSha256=snapshot_pin,resultProjectionSha256=pp,resultSnapshotSha256=sp,partial=any(v['status']=='blocked' for v in dispositions.values()))
        finalize_summary();(final/'result.json').write_bytes(pretty(result));baseline(root,projection_pin,snapshot_pin)
        # Reject a late evidence race before the atomic return; never present a stale stage as committed.
        committed_sources={finding_sources[k] for k,v in dispositions.items() if k in finding_sources and v['status'] in {'integrated-fact','recorded-proposal','recorded-unresolved','already-represented'}}
        require(not changed_sources(committed_sources),'evidence changed during staging; returned artifact not committed')
        # Deterministic regeneration from the trusted baseline verifies an existing returned artifact, without modifying it.
        if out.exists():return verify_return(out,result)
        os.rename(final,out)
        return verify_return(out,result)
