"""Versioned exact-baseline MEMORY-ONLY overlay, restricted reference.
Stages an isolated checkout; never activates it, publishes, changes source release
identity or rewrites the sealed archive receipt. Caller must supply exact approved
patch digest and trusted baseline projection + snapshot digests out of band.
No live/in-place multi-file writes. Stage is deliberately NOT a sealed handoff.
"""
from pathlib import Path
import base64, json, shutil, tempfile, os
from report_workflow import require,sha,digest,strict_json,Blocked
from pickup import Pickup,human_continuation,detect,FP,M,REVIEW,HUMAN_CONTINUATION
SNAP='.uai/exports/private-handoff-manifest.json';GRAPH='.uai/exports/knowledge-graph.json'; FORMAT='uaix.memory-patch.v1'
# Narrow ordinary current-owner replacements only. No policy, persona, settings,
# protected, evidence-only, source files, new owners, root changes, or deletions.
ALLOWED=frozenset('.uai/'+x+'.uai' for x in ('architecture','context','decisions','operations','progress','short-term-memory','report-synthesis','test-plan','next-recursive-prompt'))
MAX_PATCH=4*1024*1024

def pretty(obj):return (json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def raw(root,p):
    q=root
    for x in p.split('/'):
        require(x not in ('','.','..') and '\\' not in x and ':' not in x,'unsafe patch path');q=q/x
        require(not q.is_symlink(),'symlink in patch path')
    require(q.is_file(),'owner or baseline unavailable');return q.read_bytes()
def load(root,p):return strict_json(raw(root,p))
def baseline(root,projection_pin,snapshot_pin):
    require(digest(projection_pin) and digest(snapshot_pin) and sha(raw(root,M))==projection_pin and sha(raw(root,SNAP))==snapshot_pin,'baseline conflict')
    m=load(root,M);s=load(root,SNAP);paths=set()
    for e in s['entries']:
        p=e['path'];require(p not in paths,'duplicate snapshot path');paths.add(p);b=raw(root,p);require(len(b)==e['bytes'] and sha(b)==e['sha256'],'baseline file mismatch: '+p)
    actual=set()
    for q in root.rglob('*'):
        require(not q.is_symlink(),'symlink in baseline')
        if q.is_file():actual.add(q.relative_to(root).as_posix())
    require(actual==paths|{SNAP},'baseline inventory conflict')
    return m,s

def prepare(root,projection_pin,snapshot_pin,replacements,evidence):
    root=Path(root).resolve(strict=True);m,s=baseline(root,projection_pin,snapshot_pin);owners={x['path']:x for x in m['files']}
    require(replacements and set(replacements)<=ALLOWED&set(owners),'unapproved owner scope')
    changes=[]
    for p,b in sorted(replacements.items()):
        old=raw(root,p);require(sha(old)==owners[p]['sha256'] and isinstance(b,bytes) and bool(b) and b!=old,'owner identity or no-op')
        b.decode('utf-8','strict');refs=evidence.get(p);require(isinstance(refs,list) and refs and all(isinstance(x,str) and x.strip() for x in refs),'exact evidence references required')
        changes.append({'path':p,'before':sha(old),'after':sha(b),'bytes':len(b),'contentBase64':base64.b64encode(b).decode('ascii'),'evidence':refs})
    obj={'format':FORMAT,'version':'1.0.0','kind':'proposed-memory-only','baseProjectionSha256':projection_pin,'baseSnapshotSha256':snapshot_pin,'changes':changes}
    result=pretty(obj);require(len(result)<=MAX_PATCH,'patch exceeds reference budget');return result

def apply_staged(root,patch,*,approved_patch_pin,projection_pin,snapshot_pin,output,authorized=False,local_rights_verified=False,interrupt=None):
    """Atomic publication of a private STAGING directory, not active persistence.
    Interrupted construction is removed; retry of exact completed stage is read-only.
    Source checkout must be quiescent and held under caller's exclusive authority.
    """
    require(local_rights_verified is True,'local use and custody rights not established')
    require(authorized is True and digest(approved_patch_pin) and sha(patch)==approved_patch_pin,'explicit exact patch authorization required')
    require(len(patch)<=MAX_PATCH,'patch exceeds reference budget');p=strict_json(patch)
    require(set(p)=={'format','version','kind','baseProjectionSha256','baseSnapshotSha256','changes'} and p['format']==FORMAT and p['version']=='1.0.0' and p['kind']=='proposed-memory-only','unsupported patch')
    require(p['baseProjectionSha256']==projection_pin and p['baseSnapshotSha256']==snapshot_pin,'patch baseline mismatch')
    root=Path(root).resolve(strict=True);requested=Path(output).absolute();require(not requested.is_symlink(),'symlink output');out=requested.parent.resolve(strict=True)/requested.name;require(root not in out.parents and out not in root.parents and out!=root,'stage must be external to active root')
    m,s=baseline(root,projection_pin,snapshot_pin);owners={x['path']:x for x in m['files']};changes={}
    fps=load(root,FP)['fingerprints']
    for row in p['changes']:
        require(set(row)=={'path','before','after','bytes','contentBase64','evidence'},'unknown patch field');n=row['path'];require(n in ALLOWED&set(owners) and n not in changes,'forbidden or duplicate owner')
        b=base64.b64decode(row['contentBase64'],validate=True);require(base64.b64encode(b).decode('ascii')==row['contentBase64'],'noncanonical encoding')
        require(sha(raw(root,n))==row['before']==owners[n]['sha256'] and sha(b)==row['after'] and len(b)==row['bytes'] and bool(b) and row['before']!=row['after'],'owner identity conflict')
        require(isinstance(row['evidence'],list) and row['evidence'] and all(isinstance(x,str) and x.strip() for x in row['evidence']),'missing evidence')
        require(not detect(b.decode('utf-8','strict'),fps),'retired instruction fingerprint');changes[n]=b
    require(bool(changes),'empty patch')
    # Validate prospective typed and human continuation, no automatic task activation.
    if '.uai/next-recursive-prompt.uai' in changes:changes[HUMAN_CONTINUATION]=human_continuation(strict_json(changes['.uai/next-recursive-prompt.uai'])).encode()
    # Rebuild only established projections / exact review binding from approved bytes.
    rev=load(root,REVIEW);graph=load(root,GRAPH)
    for n,b in changes.items():
        if n in rev['owners']:rev['owners'][n]=sha(b)
        if n in rev['derivatives']:rev['derivatives'][n]=sha(b)
    rev['basis']='Exact owner-approved memory-only stage; not independent or complete semantic acceptance.';rev['locally_reviewed_changed_owners']=sorted(set(changes)&set(rev['owners']))
    for r in graph['@graph']:
        if r.get('path') in changes:r['sha256']=sha(changes[r['path']])
    changes[GRAPH]=pretty(graph);rev['derivatives'][GRAPH]=sha(changes[GRAPH]);changes[REVIEW]=pretty(rev)
    for row in m['files']+m['pickup_dependencies']:
        if row['path'] in changes:row.update(bytes=len(changes[row['path']]),sha256=sha(changes[row['path']]))
    changes[M]=pretty(m)
    expected={e['path']:e['sha256'] for e in s['entries']};expected[SNAP]=snapshot_pin;expected.update({n:sha(b) for n,b in changes.items()})
    result={'format':'uaix.memory-patch-stage.v1','patchSha256':approved_patch_pin,'baseProjectionSha256':projection_pin,'baseSnapshotSha256':snapshot_pin,'resultProjectionSha256':sha(changes[M]),'changed':{n:sha(b) for n,b in sorted(changes.items())},'status':'staged-verified','activePersistence':False,'softwareVersionChanged':False,'deployment':False,'sealedSnapshotStatus':'historical baseline only; stage is not an archive restore or new release'}
    def verify_stage(stage):
        require(not stage.is_symlink(),'symlink stage');actual={}
        for q in stage.rglob('*'):
            require(not q.is_symlink(),'symlink stage entry')
            if q.is_file():actual[q.relative_to(stage).as_posix()]=sha(q.read_bytes())
        require(actual==expected,'staged readback mismatch')
    if out.exists():
        require(not (out/'result.json').is_symlink() and (out/'result.json').is_file() and strict_json((out/'result.json').read_bytes())==result,'existing output conflict');verify_stage(out/'checkout');return result
    require(out.parent.is_dir(),'stage parent unavailable')
    with tempfile.TemporaryDirectory(prefix='.uaix-memory-stage-',dir=out.parent) as td:
        tmp=Path(td)/'prepared';tmp.mkdir();stage=tmp/'checkout';shutil.copytree(root,stage)
        for n,b in changes.items(): (stage/n).write_bytes(b)
        if interrupt:interrupt() # fixture only; no production side effect
        verify_stage(stage);baseline(root,projection_pin,snapshot_pin)
        # Assembly enforces exact current owner and derivative checks; not comprehension.
        gate=Pickup(stage,result['resultProjectionSha256']);gate.assemble(sorted(set(changes)&set(gate.routing['focus'])),600000,[])
        import sys
        sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
        from review_gate import audit,CAMPAIGN
        register=load(root,(CAMPAIGN/'report-index.json').as_posix())
        require(audit(root,register)==audit(stage,register),'existing report/source proof reconciliation required; stage blocked')
        (tmp/'result.json').write_bytes(pretty(result));require(not out.exists(),'output raced');os.rename(tmp,out)
        verify_stage(out/'checkout')
    return result

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action',choices=['prepare','stage']);ap.add_argument('root',type=Path)
    ap.add_argument('--projection-sha',required=True);ap.add_argument('--snapshot-sha',required=True)
    ap.add_argument('--output',required=True,type=Path);ap.add_argument('--replace',action='append',default=[],metavar='OWNER=REPLACEMENT_FILE');ap.add_argument('--evidence',type=Path)
    ap.add_argument('--patch',type=Path);ap.add_argument('--approved-patch-sha');ap.add_argument('--owner-authorized',action='store_true');ap.add_argument('--local-rights-verified',action='store_true')
    a=ap.parse_args()
    try:
        if a.action=='prepare':
            require(a.evidence and a.replace and not a.patch and not a.approved_patch_sha,'replacement files and evidence required')
            root=a.root.resolve(strict=True);dest=a.output.parent.resolve(strict=True)/a.output.name;require(root not in dest.parents and dest!=root,'output outside active root required')
            replacements={}
            for v in a.replace:
                n,path=v.split('=',1);require(n not in replacements,'duplicate owner');replacements[n]=Path(path).read_bytes()
            b=prepare(root,a.projection_sha,a.snapshot_sha,replacements,strict_json(a.evidence.read_bytes()))
            with dest.open('xb') as f:f.write(b)
            print(json.dumps({'status':'proposed','patchSha256':sha(b),'activePersistence':False}))
        else:
            require(a.patch and not a.replace and not a.evidence,'exact patch file required')
            print(json.dumps(apply_staged(a.root,a.patch.read_bytes(),approved_patch_pin=a.approved_patch_sha,projection_pin=a.projection_sha,snapshot_pin=a.snapshot_sha,output=a.output,authorized=a.owner_authorized,local_rights_verified=a.local_rights_verified),indent=2))
    except (ValueError,KeyError,TypeError,OSError) as e:ap.exit(2,'BLOCKED: '+str(e)+'\n')
