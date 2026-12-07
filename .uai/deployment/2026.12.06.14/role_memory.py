#!/usr/bin/env python3
"""Optional UAIX pilot. Local trusted checkout; serialized owner-reviewed edits only."""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile
from pathlib import Path
FMT='uaix.role-attachment-proposal.v1-pilot'
REG='uaix.role-registry.v1-pilot'
SETUP='https://uaix.org/docs/project-types/project-member-setup.html'
ROLE=re.compile(r'[a-z][a-z0-9_-]{0,63}\.[a-z0-9][a-z0-9_-]{0,79}\Z')
ROOT_FILES=('identity.uai','startup-packet.uai','index.uai','totem.uai','taboo.uai','talisman.uai')
MAX=4*1024*1024
class Invalid(ValueError): pass
def require(ok,msg):
    if not ok: raise Invalid(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def encode(x): return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode('utf-8')
def unique(pairs):
    d={}
    for k,v in pairs:
        require(k not in d,'Duplicate JSON key');d[k]=v
    return d
def parse(b):
    require(len(b)<=MAX,'File too large')
    return json.loads(b.decode('utf-8'),object_pairs_hook=unique,parse_constant=lambda _: (_ for _ in ()).throw(Invalid('Invalid JSON constant')))
def read(p):
    require(not p.is_symlink() and p.is_file(),f'Not a regular file: {p.name}')
    require(p.stat().st_size<=MAX,'File too large');return p.read_bytes()
def text(v,limit): return isinstance(v,str) and bool(v.strip()) and len(v)<=limit and '\x00' not in v

def fields(x,keys): require(isinstance(x,dict) and set(x)==set(keys),'Unexpected/missing record fields')
def validate_role(r):
    fields(r,('role_id','version','purpose','scope','seed','source_write_default','grants_access'))
    require(isinstance(r['role_id'],str) and ROLE.fullmatch(r['role_id']),'Invalid role ID')
    require(type(r['version']) is int and 1<=r['version']<=999999999,'Invalid version')
    require(text(r['purpose'],4000) and text(r['scope'],1500),'Invalid purpose/scope')
    require(r['source_write_default']==[] and r['grants_access'] is False,'Role must not grant access or default source write')
    seed=r['seed'];required={'label','responsibilities','intended_work','verification_and_limits','compatible_types'}
    require(isinstance(seed,dict) and required<=set(seed)<=required|{'read_order'},'Invalid guidance fields')
    require(all(text(v,4000) for v in seed.values()),'Invalid guidance text')
    return r

def validate_proposal(p):
    fields(p,('format','project','role_id','version','purpose','scope','seed','source_write_default','grants_access','expected_revision'))
    require(p['format']==FMT and text(p['project'],160),'Invalid proposal format/project')
    require(p['expected_revision'] is None or text(p['expected_revision'],200),'Invalid revision')
    return validate_role({k:v for k,v in p.items() if k not in ('format','project','expected_revision')})

def state(root,project,confirmed):
    require(confirmed,'Owner must confirm existing Multi-Agent configuration and adoption of this pilot')
    root=Path(root).absolute();require(not root.is_symlink() and root.is_dir(),'Invalid project root')
    u=root/'.uai';require(not u.is_symlink() and u.is_dir(),'Existing root .uai required')
    blobs={n:read(u/n) for n in ROOT_FILES}
    identity=blobs['identity.uai'].decode('utf-8-sig')
    front=identity.splitlines();require(front and front[0].strip()=='---','Identity frontmatter required')
    try: end=front[1:].index('---')+1
    except ValueError: raise Invalid('Identity frontmatter missing end')
    matches=[l.split(':',1)[1].strip() for l in front[1:end] if l.startswith('project:')]
    require(len(matches)==1,'Ambiguous project identity')
    val=matches[0]
    if val.startswith('"'): val=json.loads(val)
    elif val.startswith("'") and val.endswith("'"): val=val[1:-1].replace("''", "'")
    require(val==project,'Project identifier does not match identity.uai project field')
    m=u/'membership'; require(not m.is_symlink(),'Symlink membership directory')
    f=m/'roles.uai'
    # Refuse unknown competing ownership; pilot is deliberately not a migration tool.
    if m.exists():
        require(m.is_dir(),'Membership path is not directory')
        require(all(p.name=='roles.uai' for p in m.iterdir()),'Existing membership owners or incomplete operation; reconcile manually')
    require(not f.is_symlink(),'Symlink role registry')
    raw=read(f) if f.exists() else b''
    reg=parse(raw) if raw else {'format':REG,'project':project,'revision':0,'roles':[]}
    if f.exists(): require(bool(raw),'Empty existing registry; reconcile manually')
    fields(reg,('format','project','revision','roles'))
    require(reg['format']==REG and reg['project']==project and type(reg['revision']) is int and reg['revision']>=0 and isinstance(reg['roles'],list),'Incompatible role registry')
    seen=set()
    for r in reg['roles']:
        validate_role(r);require(r['role_id'] not in seen,'Duplicate stored role ID');seen.add(r['role_id'])
    require(reg['revision']==len(reg['roles']),'Registry revision inconsistent with additive pilot')
    return root,m,f,reg,raw,{n:sha(b) for n,b in blobs.items()}

def git_head(root,expected):
    if expected is None:return None
    require(re.fullmatch(r'[0-9a-fA-F]{40}|[0-9a-fA-F]{64}',expected),'Pilot expects a full Git commit hash; otherwise leave revision blank')
    try:
        actual=subprocess.run(['git','-C',str(root),'rev-parse','HEAD'],capture_output=True,text=True,check=True,timeout=5).stdout.strip()
    except (OSError,subprocess.SubprocessError): raise Invalid('Cannot verify Git HEAD')
    require(actual.lower()==expected.lower(),'Expected Git HEAD does not match');return actual

def preview(root,p,confirmed):
    r=validate_proposal(p);root,m,f,reg,raw,anchors=state(root,p['project'],confirmed)
    head=git_head(root,p['expected_revision'])
    current=next((v for v in reg['roles'] if v['role_id']==r['role_id']),None)
    require(current is None or current==r,'Conflicting existing role/version; reviewed migration required')
    candidate=reg if current else {**reg,'revision':reg['revision']+1,'roles':sorted(reg['roles']+[r],key=lambda x:x['role_id'])}
    data={'project':p['project'],'proposal_digest':sha(encode(p)),'base_registry_digest':sha(raw) if raw else None,'root_file_digests':anchors,'git_head':head,'operation':'no-op' if current else 'add role','path':'.uai/membership/roles.uai','candidate':candidate,'grants_access':False}
    return {**data,'review_token':sha(encode(data))}

def apply(root,p,confirmed,token):
    plan=preview(root,p,confirmed);require(plan['review_token']==token,'Stale or incorrect review token; preview again')
    if plan['operation']=='no-op': return {'status':'no-op','path':plan['path'],'grants_access':False}
    root=Path(root).absolute();m=root/'.uai/membership';f=m/'roles.uai';m.mkdir(exist_ok=True)
    # Create temp outside membership so preview can reject unknown membership owners.
    fd,tmp=tempfile.mkstemp(prefix='.uaix-role-stage-',dir=root/'.uai')
    try:
        with os.fdopen(fd,'wb') as h:
            h.write(encode(plan['candidate']));h.flush();os.fsync(h.fileno())
        require(preview(root,p,confirmed)['review_token']==token,'State changed during review; preview again')
        if plan['base_registry_digest'] is None: os.link(tmp,f) # fail rather than replace concurrent creation
        else: os.replace(tmp,f) # serialized owner workflow; not a lock against other writers
        require(read(f)==encode(plan['candidate']),'Readback mismatch; reconcile manually')
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
    return {'status':'applied','path':plan['path'],'sha256':sha(read(f)),'grants_access':False,'next':'Review diff; reconcile index/integrity exports before authorized commit.'}

def resolve(root,project,role,confirmed,version=None):
    require(isinstance(role,str) and ROLE.fullmatch(role),'Invalid role ID')
    _,_,_,reg,_,_=state(root,project,confirmed)
    for r in reg['roles']:
        if r['role_id']==role:
            require(version is None or version==r['version'],'Role version mismatch; reconcile, do not install duplicate')
            return {'status':'configured','role':r,'authority':'unverified; validate scope, member binding and real permissions separately'}
    return {'status':'missing_role','role_id':role,'setup_url':SETUP,'action':'Pause role-dependent work; attach reviewed role and resume after revalidation.'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='command',required=True)
    for name in ('preview','apply','resolve'):
        a=sub.add_parser(name);a.add_argument('--root',required=True);a.add_argument('--confirm-multi-agent',action='store_true',help='Owner attests current project is Multi-Agent and adopts pilot')
        if name=='resolve':a.add_argument('--project',required=True);a.add_argument('--role',required=True);a.add_argument('--version',type=int)
        else:a.add_argument('--proposal',required=True)
        if name=='apply':a.add_argument('--review-token',required=True)
    a=ap.parse_args()
    try:
        if a.command=='resolve': out=resolve(a.root,a.project,a.role,a.confirm_multi_agent,a.version)
        else:
            p=parse(read(Path(a.proposal)));out=preview(a.root,p,a.confirm_multi_agent) if a.command=='preview' else apply(a.root,p,a.confirm_multi_agent,a.review_token)
        print(encode(out).decode(),end='');return 0 if out.get('status')!='missing_role' else 3
    except (ValueError,OSError,UnicodeError) as e:print('Blocked: '+str(e),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
