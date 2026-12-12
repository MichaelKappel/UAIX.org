"""Release identity gate. Read-only; never infers deployment acceptance.
Usage: python -B test_release_identity.py ROOT [--archive ZIP] [--parent ZIP]
Archive mode also checks structural preflight and exact manifest parity.
"""
from pathlib import Path
import argparse, hashlib, json, re, subprocess, sys, tempfile, zipfile, shutil, os
from lxml import html
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
from archive_preflight import inspect, verify_manifest

def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def identity(root,archive=None,parent=None):
    release=load(root/'uaix-release.json'); manifest=load(root/'.uai/exports/private-handoff-manifest.json'); p=release['privateHandoffPackage']; v=manifest['package_version']; expected='UAIX.org-'+v+'.zip';
    assert re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)',v)
    assert p['version']==manifest['private_candidate']==manifest['version_lineage']['candidate']==v, 'release/package/lineage version mismatch'
    assert p['name']==manifest['package_name']=='UAIX.org'
    assert p['filename']==manifest['archive_filename']==expected
    assert p['parentArchiveSha256']==manifest['parent_archive_sha256']==manifest['parent_handoff_sha256']
    assert p['manifest']==manifest['self_excluded']=='.uai/exports/private-handoff-manifest.json'
    assert p['status']==manifest['status'] and manifest['version_lineage']['official_release'] is False
    assert release['deployment_version']==manifest['base_deployment']
    binding=load(root/'.uaix-runtime/config/release-identity.json');assert binding=={'schema':'uaix.root-release-identity.v1','release_sha256':sha(root/'uaix-release.json')}
    if parent:
        assert sha(parent)==p['parentArchiveSha256']
        with zipfile.ZipFile(parent) as z: m=json.loads(z.read(manifest['self_excluded']))
        assert m['package_version']==manifest['version_lineage']['parent_candidate']; assert tuple(map(int,v.split('.')))>tuple(map(int,m['package_version'].split('.')))
        assert parent.name==manifest['parent_archive']==m['archive_filename']
    if archive:
        assert archive.name==expected
        result=inspect(archive);verify_manifest(result,manifest)
        with zipfile.ZipFile(archive) as z: assert z.read('uaix-release.json')==(root/'uaix-release.json').read_bytes() and z.read(manifest['self_excluded'])==(root/manifest['self_excluded']).read_bytes()
    return v,release['deployment_version'],release['application_version']

def render(root,path):
    out=subprocess.run(['php',str(D.parent/'localization-4.52.38/render.php'),str(root),path],capture_output=True,check=True,timeout=40)
    h,b=out.stdout.split(b'\n',1);m=json.loads(h)
    if out.stderr:
        assert m['status']==503,out.stderr.decode()
        for line in out.stderr.decode().splitlines():
            j=json.loads(line);assert j['event']=='request.completed' and j['route']==path and j['status']==503,j
    return m,b

def check_runtime(root,v,base,app):
    for endpoint in ['/healthz','/readyz']:
        h,b=render(root,endpoint);j=json.loads(b);assert h['status']==200 and h['headers']['Cache-Control']=='no-store';assert (j['package_version'],j['base_deployment'],j['version'],j['package_identity_status'])==(v,base,app,'valid')
        if endpoint=='/readyz':assert j['checks']['package_identity']=='ok'
    translations=load(D/'footer-translations.json')
    for i,l in enumerate(['en-US','fr-FR','es-ES','zh-CN']):
        h,b=render(root,'/'+l.lower()+'/');t=html.fromstring(b.decode());assert h['status']==200 and h['headers']['X-UAIX-Package-Version']==v
        node=t.xpath('//*[@data-uaix-package-version]');assert len(node)==1 and node[0].get('data-uaix-package-version')==v
        for key,attr,expected in [('Package version','data-uaix-package-version',v),('Base deployment','data-uaix-base-deployment',base)]:
            node=t.xpath('//*[@'+attr+']');assert len(node)==1 and node[0].get(attr)==expected;assert ' '.join(node[0].text_content().split())==(key if i==0 else translations[key][i-1])+' '+expected
    # Direct isolated metadata-loader negative tests (no mutation of project root).
    php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; echo json_encode(\\Uaix\\Support\\ReleaseIdentity::load($argv[2]));'
    release=load(root/'uaix-release.json');cases=[('missing',None,'missing'),('malformed','{','invalid'),('list','[]','invalid'),('missing-package','{}','invalid'),('bad-version',json.dumps({**release,'privateHandoffPackage':{**release['privateHandoffPackage'],'version':'4.52.39<script>'}}),'invalid'),('filename-mismatch',json.dumps({**release,'privateHandoffPackage':{**release['privateHandoffPackage'],'filename':'UAIX.org-4.52.32.zip'}}),'invalid'),('base-missing',json.dumps({**release,'deployment_version':None}),'invalid'),('oversize',' '*1048577,'invalid')]
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'uaix-release.json'
        for name,raw,status in cases:
            if p.exists():p.unlink()
            if raw is not None:p.write_text(raw)
            j=json.loads(subprocess.check_output(['php','-r',php,str(root),td]));assert j=={'package_version':'','base_deployment':'','package_identity_status':status},(name,j)
    # Even internally consistent stale release metadata is rejected against the build binding.
    php_bound='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; echo json_encode(\\Uaix\\Support\\ReleaseIdentity::load($argv[2], $argv[3]));'
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'uaix-release.json';p.write_bytes((root/'uaix-release.json').read_bytes());binding=root/'.uaix-runtime/config/release-identity.json'
        def bound(bp):return json.loads(subprocess.check_output(['php','-r',php_bound,str(root),td,str(bp)]))
        assert bound(binding)=={'package_version':v,'base_deployment':base,'package_identity_status':'valid'}
        release['privateHandoffPackage'].update(version='4.52.32',filename='UAIX.org-4.52.32.zip');p.write_text(json.dumps(release));assert bound(binding)['package_identity_status']=='invalid'
        p.write_bytes((root/'uaix-release.json').read_bytes());assert bound(Path(td)/'missing.json')['package_identity_status']=='invalid'
        invalid=Path(td)/'bad.json';invalid.write_text('{}');assert bound(invalid)['package_identity_status']=='invalid'
    # Test the actual application in a disposable mixed-root fixture, not just the parser.
    with tempfile.TemporaryDirectory() as td:
        mixed=Path(td)/'mixed';shutil.copytree(root,mixed,copy_function=os.link)
        f=mixed/'uaix-release.json';f.unlink();f.write_text(json.dumps(release))
        h,b=render(mixed,'/readyz');assert h['status']==503 and json.loads(b)['checks']['package_identity']=='failed'
        h,b=render(mixed,'/en-us/');assert h['status']==200 and h['headers']['X-UAIX-Package-Version']=='unavailable' and h['headers']['Cache-Control']=='no-store';t=html.fromstring(b.decode());assert t.xpath('//*[@data-uaix-package-version]/@data-uaix-package-version')==[''] and not t.xpath('//*[@data-uaix-base-deployment]')
    print('PASS: 2 runtime status endpoints, 4 localized rendered home footers, 8 invalid/missing identity cases, 4 binding cases, 2 mixed-root runtime cases')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('root',type=Path);ap.add_argument('--archive',type=Path);ap.add_argument('--parent',type=Path);args=ap.parse_args();v,b,a=identity(args.root,args.archive,args.parent);check_runtime(args.root,v,b,a);print('PASS: package, lineage, public release, private manifest, archive and parent identity:',v)
