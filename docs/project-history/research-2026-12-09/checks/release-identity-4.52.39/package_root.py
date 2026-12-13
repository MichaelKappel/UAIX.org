"""Local private-root packaging. Stage explicit identity before tests; seal after tests.
No deployment/publication/retirement. Do not use for healthy-repeat version churn.
  python -B package_root.py stage ROOT PARENT_ZIP NEW_VERSION PARENT_SHA256
  python -B package_root.py seal ROOT PARENT_ZIP NEW_VERSION PARENT_SHA256 --output ZIP
"""
from pathlib import Path
import argparse, hashlib, json, re, zipfile, sys
from test_release_identity import identity, check_runtime
from archive_preflight import inspect, verify_manifest
M='.uai/exports/private-handoff-manifest.json'
B='.uaix-runtime/config/release-identity.json'
def digest(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def write(p,j):p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def stage(root,parent,version,trust):
    assert re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)',version)
    result=inspect(parent);assert result['archive_sha256']==trust,'parent trust mismatch'
    with zipfile.ZipFile(parent) as z:m=json.loads(z.read(M));verify_manifest(result,m)
    old=m['package_version'];assert tuple(map(int,version.split('.')))>tuple(map(int,old.split('.'))),'version must advance on material change'
    assert parent.name==m['archive_filename']
    status='private local candidate; not a production deployment'
    release=read(root/'uaix-release.json');release['privateHandoffPackage'].update(name='UAIX.org',version=version,filename=f'UAIX.org-{version}.zip',parentArchiveSha256=trust,status=status,manifest=M)
    assert release['deployment_version']==m['base_deployment']
    write(root/'uaix-release.json',release);write(root/B,{'schema':'uaix.root-release-identity.v1','release_sha256':digest((root/'uaix-release.json').read_bytes())})
    m.update(status=status,parent_handoff_sha256=trust,package_version=version,archive_filename=f'UAIX.org-{version}.zip',parent_archive=parent.name,parent_archive_sha256=trust,private_candidate=version)
    m['version_lineage'].update(candidate=version,parent_candidate=old,official_release=False);write(root/M,m)
    identity(root,parent=parent);print('Staged identity',version,'; run all material-change checks before seal.')
def seal(root,parent,version,trust,output):
    assert output is not None and not output.exists() and not output.resolve().is_relative_to(root.resolve()),'new external ZIP path required'
    result=inspect(parent);assert result['archive_sha256']==trust
    with zipfile.ZipFile(parent) as z:prior=json.loads(z.read(M));verify_manifest(result,prior)
    v,base,app=identity(root,parent=parent);assert v==version and output.name==f'UAIX.org-{version}.zip'
    check_runtime(root,v,base,app);m=read(root/M)
    old={x['path']:x for x in prior['entries']}
    for path in prior['historical_release_manifests']+['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']:
        assert digest((root/path).read_bytes())==old[path]['sha256'],path
    policy=root/"docs/project-history/research-2026-12-09/checks/package-retention/policy.json"
    policy_rel=policy.relative_to(root).as_posix()
    if policy_rel in old and not policy.is_file():raise ValueError("required retention policy missing")
    if policy.is_file():
        sys.path.insert(0,str(policy.parent))
        import retention
        approval=read(policy)
        if policy_rel not in old or digest(policy.read_bytes())!=old[policy_rel]['sha256']:
            assert approval['review_parent_sha256']==trust and approval['review_reason'].strip(), 'new retention baseline requires explicit parent-bound purpose review'
        retention.check(root)
    entries=[]
    for p in sorted(root.rglob('*')):
        assert not p.is_symlink(),p
        if p.is_file():
            rel=p.relative_to(root).as_posix()
            if rel==M:continue
            assert '__pycache__' not in p.parts and p.suffix!='.pyc',rel
            assert not rel.startswith('.uaix-runtime/var/cache/') or rel in old,rel
            b=p.read_bytes();entries.append({'path':rel,'bytes':len(b),'sha256':digest(b)})
    assert any(x['path'] not in old or old[x['path']]['sha256']!=x['sha256'] for x in entries if x['path'] not in {'uaix-release.json',B}), 'metadata-only change cannot justify churn'
    m['entries']=entries;write(root/M,m)
    with zipfile.ZipFile(output,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(root.rglob('*')):
            if not p.is_file():continue
            rel=p.relative_to(root).as_posix()
            # Optional stronger lossless DEFLATE for large existing locale mirrors.
            # No source/evidence bytes change; standard ZIP readers remain compatible.
            if rel in {'.uaix-runtime/content/locales/fr-FR.json','.uaix-runtime/content/locales/es-ES.json','.uaix-runtime/content/locales/zh-CN.json'}:
                try:import zopfli.zlib
                except ImportError:z.write(p,rel);continue
                class DenseDeflate:
                    def __init__(self):self.parts=[]
                    def compress(self,b):self.parts.append(b);return b''
                    def flush(self):return zopfli.zlib.compress(b''.join(self.parts),numiterations=1)[2:-4]
                original=zipfile._get_compressor
                try:
                    zipfile._get_compressor=lambda *a,**kw:DenseDeflate()
                    z.write(p,rel)
                finally:zipfile._get_compressor=original
            else:z.write(p,rel)
    if policy.is_file() and output.stat().st_size>read(policy)["approved_archive_max_bytes"]:
        output.unlink();raise ValueError("unapproved compressed archive growth")
    identity(root,archive=output,parent=parent);print('Sealed',output.name,'SHA-256',inspect(output)['archive_sha256'])
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('action',choices=['stage','seal']);ap.add_argument('root',type=Path);ap.add_argument('parent',type=Path);ap.add_argument('version');ap.add_argument('parent_sha256');ap.add_argument('--output',type=Path);a=ap.parse_args();root=a.root.resolve();parent=a.parent.resolve()
    if a.action=='stage':stage(root,parent,a.version,a.parent_sha256)
    else:seal(root,parent,a.version,a.parent_sha256,a.output)
