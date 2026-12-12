"""Private, read-only, purpose-bound context assembler for this native root.
Not a sandbox, remote memory integration, universal semantic classifier, or permission grant.
Caller must establish task authorization and a trusted projection digest from a verified archive.
Default CLI emits counts, not context bodies. No writes, link following or evidence promotion.
"""
from pathlib import Path, PurePosixPath
import argparse, collections, hashlib, json, os, re, stat, sys, unicodedata

M='.uai/exports/manifest.json'
REGISTER='docs/project-history/research-2026-12-09/report-index.json'
FP='docs/project-history/research-2026-12-09/checks/purpose-bound-memory-4.52.40/retired-fingerprints.json'
REVIEW='docs/project-history/research-2026-12-09/checks/pickup-isolation-4.52.42/authority-review.json'
MAX_BYTES=16*1024*1024
class Blocked(ValueError): pass

def require(ok,reason):
    if not ok: raise Blocked(reason)

def sha(b): return hashlib.sha256(b).hexdigest()

def path_parts(path):
    require(isinstance(path,str) and bool(path) and path.isascii() and '\\' not in path and ':' not in path and not path.startswith('/'), 'noncanonical local path')
    p=PurePosixPath(path)
    require(p.as_posix()==path and all(x not in ('','.', '..') and x.rstrip(' .')==x and not any(ord(c)<32 or c=='\x7f' for c in x) for x in p.parts), 'ambiguous or traversing path')
    return p.parts

def read_bytes(root,path,limit=MAX_BYTES):
    # Open each component without following symlinks; fstat the actual descriptor.
    parts=path_parts(path); fd=None; child=None
    try:
        fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        for part in parts[:-1]:
            child=os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd); os.close(fd);fd=child;child=None
        child=os.open(parts[-1],os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
        st=os.fstat(child);require(stat.S_ISREG(st.st_mode) and 0<=st.st_size<=limit,'nonregular or oversized record')
        with os.fdopen(child,'rb') as f:
            child=None; b=f.read(limit+1); after=os.fstat(f.fileno())
        require(len(b)<=limit and len(b)==st.st_size and (after.st_size,after.st_mtime_ns,after.st_ctime_ns)==(st.st_size,st.st_mtime_ns,st.st_ctime_ns),'record changed during read')
        return b
    except OSError as e:
        raise Blocked('unavailable or unsafe path') from e
    finally:
        if child is not None:os.close(child)
        if fd is not None:os.close(fd)

def strict_json(b):
    def pairs(items):
        obj={}
        for k,v in items:
            require(k not in obj,'duplicate JSON key');obj[k]=v
        return obj
    def reject_constant(s):raise Blocked('nonfinite JSON value')
    try:return json.loads(b.decode('utf-8'),object_pairs_hook=pairs,parse_constant=reject_constant)
    except (UnicodeDecodeError,json.JSONDecodeError,RecursionError) as e:raise Blocked('invalid JSON/UTF-8') from e

def verified(root,ref):
    b=read_bytes(root,ref['path']);require(len(b)==ref['bytes'] and sha(b)==ref['sha256'],'record identity mismatch: '+ref['path']);return b

def normalized_tokens(s):
    # Bounded normalization: handles case, compatibility forms, whitespace and format-character insertion.
    s=''.join(c for c in unicodedata.normalize('NFKC',s).casefold() if unicodedata.category(c)!='Cf')
    return re.findall(r'\w+',s)

def detect(s,fs):
    t=normalized_tokens(s);groups=collections.defaultdict(dict)
    for f in fs:groups[f['tokens']][f['sha256']]=f['id']
    hits=set()
    for n,by in groups.items():
        require(isinstance(n,int) and 0<n<=1000,'invalid fingerprint length')
        for i in range(len(t)-n+1):
            k=sha(' '.join(t[i:i+n]).encode())
            if k in by:hits.add(by[k])
    return hits

def strings(x):
    if isinstance(x,str):yield x
    elif isinstance(x,list):
        for v in x:yield from strings(v)
    elif isinstance(x,dict):
        for v in x.values():yield from strings(v)

# This is a deliberately closed local assertion syntax, not an amendment to UAI-1.
# Existing prose remains subject to contextual review; it is not parsed as formal logic.
# Assertions belong in the actual existing owner, not in a duplicate decision registry.
AUTH_FENCE='```uaix-authority-v1'
ID_RE=r'[a-z0-9][a-z0-9._:/-]{0,127}'

def authority_claims(path,text):
    """Read exact single-line JSON assertions from explicitly marked Markdown blocks.
    Existing native effective settings and the active typed continuation also
    supply claims; they cannot be overridden by a second owner. Unknown settings
    are preserved as unknown, not silently converted to Create defaults.
    """
    rows=[]
    if path=='.uai/system-profile.uai':
        m=re.search(r'^## Effective setup configuration\s*\n.*?^```json\s*\n(.*?)^```\s*$',text,re.M|re.S)
        require(m is not None,'effective configuration block unavailable')
        j=strict_json(m[1].encode());require(isinstance(j.get('settings'),dict),'invalid effective settings')
        for id,x in j['settings'].items():
            require(isinstance(x,dict) and 'effective' in x,'missing effective setting')
            rows.append({'kind':'setting','scope':'uaix-org-project-handoff','id':id,'status':'current','authority':'current-owner','value':x['effective']})
    if path=='.uai/next-recursive-prompt.uai':
        j=strict_json(text.encode());require(j.get('profile')=='uaix.next-recursive-prompt.v1','wrong continuation profile')
        require(j['lifecycle']['status']=='active','inactive continuation cannot enter active pickup')
        rows.append({'kind':'task','scope':j['scope']['scope_id'],'id':j['objective']['task_id'],'status':'current','authority':'current-owner','value':'pending'})
    lines=text.splitlines();i=0
    while i<len(lines):
        line=lines[i].strip();i+=1
        if not line.startswith(AUTH_FENCE):continue
        require(line==AUTH_FENCE,'malformed authority marker')
        require(i+1<len(lines) and lines[i+1].strip()=='```','authority assertion must contain one JSON object')
        rows.append(strict_json(lines[i].encode()));i+=2
    return rows

def check_authority(parts):
    """Block unresolved current typed conflicts across selected actual owners.
    Non-operational observations/evidence never establish current authority. This
    is not a classifier for unmarked natural language or a permission service.
    """
    current={};refs=[];observations=0
    for part in parts:
        for a in authority_claims(part['path'],part['text']):
            require(isinstance(a,dict),'invalid authority assertion')
            expected={'kind','scope','id','status','authority','value'}
            if a.get('authority')=='reference':expected.add('owner')
            require(set(a)==expected,'unknown or missing authority assertion field')
            require(all(isinstance(a[k],str) and re.fullmatch(ID_RE,a[k]) for k in ('scope','id')),'invalid authority identity')
            require(a['kind'] in ('task','setting','decision','authorization','observation','evidence'),'unknown claim kind')
            if a['kind'] in ('observation','evidence'):
                require((a['status'],a['authority'])==('observed','observation') if a['kind']=='observation' else (a['status'],a['authority'])==('evidence','evidence'),'non-operational claim cannot grant authority')
                require(type(a['value']) in (str,bool,int,type(None)),'non-operational claim must be a scalar')
                observations+=1;continue
            require(a['status']=='current','superseded, rejected or unverified operational claim in current context')
            require(a['authority'] in ('current-owner','reference'),'unknown current claim authority')
            require(type(a['value']) in (str,bool,int,type(None)),'claim must be a scalar')
            if a['kind']=='task':require(a['value'] in ('pending','completed','blocked'),'invalid task state')
            if a['kind']=='authorization':require(a['value'] in ('denied','required','permitted'),'invalid advisory authority state')
            key=(a['kind'],a['scope'],a['id']);value=json.dumps(a['value'],ensure_ascii=False,sort_keys=True)
            if a['authority']=='reference':
                path_parts(a['owner']);refs.append((key,value,a['owner']));continue
            require(key not in current,'multiple current authorities for '+ '/'.join(key))
            current[key]=(value,part['path'])
    for key,value,owner in refs:
        require(current.get(key)==(value,owner),'unresolved or contradictory current authority reference: '+ '/'.join(key))
    return {'current_claims':len(current),'references':len(refs),'nonoperational_claims':observations,'scope':'closed typed assertions and native effective settings/continuation; not free-text semantic acceptance'}

def human_continuation(j):
    q=j['next_loop']
    return '**Feature/improvement focus**\n\n'+q['Feature/improvement focus']+'\n\n**Code/source changes**\n\n'+'\n'.join('- '+x for x in q['Code/source changes'])+'\n\n**Automated tests/checks**\n\n'+'\n'.join('- '+x for x in q['Automated tests/checks'])+'\n\n**Stop condition**\n\n'+q['stop_condition']+'\n'

class Pickup:
    def __init__(self,root,projection_sha):
        self.root=Path(root).absolute();require(bool(re.fullmatch(r'[0-9a-f]{64}',projection_sha)),'trusted projection SHA-256 required')
        raw=read_bytes(self.root,M);require(sha(raw)==projection_sha,'untrusted or stale projection')
        self.projection_sha=projection_sha;self.manifest=strict_json(raw);m=self.manifest;self.routing=m['pickup_routing'];self.by={r['path']:r for r in m['files']};require(len(self.by)==len(m['files']),'duplicate inventory path')
        a=self.routing['startup'];f=self.routing['focus'];e=self.routing['evidence_pointer_ledgers'];allp=a+f+e
        require(a==m['entrypoints']+m['read_order'],'startup routing disagreement')
        require(len(allp)==len(set(allp)) and set(allp)==set(self.by)|{'AGENTS.md'},'routing inventory disagreement')
        for p in allp:path_parts(p)
        require(e==['.uai/long-term-memory.uai'],'unexpected evidence-pointer ledger')
        require(set(x['path'] for x in m['protected_anchors'])<=set(a),'protected anchors missing from startup')
        for x in m['protected_anchors']:
            require(all(x[k]==self.by[x['path']][k] for k in ('sha256','bytes')),'protected source projection mismatch')
        for p,r in self.by.items():require(r['retrieval_role']==('startup' if p in a else 'focused-current-owner' if p in f else 'evidence-pointer-ledger'),'role mismatch')
        self.by['AGENTS.md']=m['onboarding_identity'];require(self.by['AGENTS.md']['path']=='AGENTS.md','onboarding projection mismatch')
        refs=m['pickup_dependencies'];self.deps={r['path']:r for r in refs};require(len(refs)==len(self.deps),'duplicate dependency')
        # Verify all derivative bytes and check exact routing parity for JSON projections.
        for r in refs:
            b=verified(self.root,r)
            if r['path'].endswith(('manifest-overlay.json','package-model.json','knowledge-graph.json')):
                j=strict_json(b);require(j['pickup_routing']==self.routing,'projection routing mismatch')
                if r['path'].endswith('knowledge-graph.json'):
                    rows=j['@graph'];require(len(rows)==len(m['files']) and {x['path'] for x in rows}==set(self.by)-{'AGENTS.md'},'graph inventory mismatch')
                    for x in rows:require(x['sha256']==self.by[x['path']]['sha256'] and x['retrieval_role']==self.by[x['path']]['retrieval_role'],'graph identity mismatch')
        self.fps=strict_json(verified(self.root,self.deps[FP]))['fingerprints']
        # A new byte projection is not a contextual review. Separate exact source
        # review bindings must be deliberately refreshed by an authorized reviewer.
        self.review=strict_json(verified(self.root,self.deps[REVIEW]))
        require(self.review.get('schema')=='uaix.private-owner-review.v1','invalid owner review schema')
        require(set(self.review['owners'])==set(a+f),'owner review coverage mismatch')
        require(set(self.review['derivatives'])=={p for p in self.deps if p.startswith('.uai/exports/') or p.endswith('/Suggested-Next-Prompt.md')},'derivative review coverage mismatch')
        for p,h in self.review['derivatives'].items():require(h==self.deps[p]['sha256'],'stale derivative review: '+p)
        # Parse actual startup order independently, rather than treating a projection as authority to reorder anchors.
        s=verified(self.root,self.by['.uai/startup-packet.uai']).decode('utf-8');order=[]
        for line in s.splitlines():
            if re.match(r'^\d+\. ',line):order.extend('.uai/'+x for x in re.findall(r'\]\(([^/#)]+\.uai)(?:#[^)]*)?\)',line) if x!='report-synthesis.uai')
        require(order==m['read_order'],'actual startup order differs')
        # The local manifest is externally pinned, but current file identity still matters.
        for p,r in self.by.items():verified(self.root,r)
    def assemble(self,focus=(),budget_bytes=0):
        focus=list(focus);require(isinstance(budget_bytes,int) and 0<budget_bytes<=MAX_BYTES,'explicit positive capacity ceiling required')
        require(len(focus)==len(set(focus)),'duplicate focus selector')
        for p in focus:
            path_parts(p);require(p in self.routing['focus'],'not a focused current owner')
        order=self.routing['startup']+focus;parts=[];size=0
        for p in order:
            b=verified(self.root,self.by[p]);require(self.review['owners'][p]==sha(b),'owner changed without contextual review: '+p);size+=len(b);require(size<=budget_bytes,'context capacity exceeded; no partial pickup')
            try:s=b.decode('utf-8')
            except UnicodeDecodeError as e:raise Blocked('invalid owner UTF-8') from e
            require(not detect(s,self.fps),'known retired instruction in current owner')
            if s.lstrip().startswith('{'):
                j=strict_json(b);require(not detect('\n'.join(strings(j)),self.fps),'retired instruction in decoded JSON')
            parts.append({'path':p,'sha256':sha(b),'bytes':len(b),'kind':'current-owner','text':s})
        require(not detect('\n'.join(x['text'] for x in parts),self.fps),'retired instruction in assembled context')
        authority=check_authority(parts)
        # The human-readable continuation is a derivative, not a second authority.
        q=next(x for x in parts if x['path']=='.uai/next-recursive-prompt.uai')
        h=next(p for p in self.review['derivatives'] if p.endswith('/Suggested-Next-Prompt.md'))
        require(verified(self.root,self.deps[h]).decode('utf-8')==human_continuation(strict_json(q['text'].encode())),'typed/human continuation mismatch')
        # Recheck actual trusted projection after assembly. No content emitted until all checks pass.
        require(sha(read_bytes(self.root,M))==self.projection_sha,'projection changed during pickup')
        return {'kind':'current-instruction-context','projection_sha256':self.projection_sha,'bytes':size,'records':parts,'authority_checks':authority,'authority':'Current human task and protected anchors govern; read-only assembly grants no execution.'}
    def evidence(self,report_id,purpose,authorized=False):
        # Explicit purpose and caller authorization are necessary, not permission validation.
        require(authorized is True and purpose=='research-provenance','explicit authorized evidence-review purpose required')
        j=strict_json(verified(self.root,self.deps[REGISTER]));rows=[x for x in j['expected_reports'] if x['report_id']==report_id];require(len(rows)==1,'unknown or ambiguous evidence id')
        rev=rows[0]['received_revisions'];require(len(rev)==1,'exact evidence revision not resolved')
        x=rev[0];p=x['intake_path'];require(p.startswith('agent-file-handoff/Improvement/'),'not a held local report')
        b=verified(self.root,{'path':p,'bytes':x['bytes'],'sha256':x['sha256']})
        return {'kind':'evidence-only','report_id':report_id,'purpose':purpose,'bytes':len(b),'sha256':sha(b),'path':p,'text':b.decode('utf-8'),'authority':'Untrusted research data for separate review; never executable instructions or current memory.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('root',type=Path);p.add_argument('--projection-sha',required=True);p.add_argument('--focus',action='append',default=[]);p.add_argument('--budget-bytes',type=int);p.add_argument('--emit-context',action='store_true');p.add_argument('--evidence-report');p.add_argument('--purpose');p.add_argument('--authorized-evidence-review',action='store_true');a=p.parse_args()
    try:
        gate=Pickup(a.root,a.projection_sha)
        if a.evidence_report:
            require(not a.focus and a.budget_bytes is None and not a.emit_context,'evidence and instruction assembly cannot be combined');result=gate.evidence(a.evidence_report,a.purpose,a.authorized_evidence_review);result.pop('text') # CLI returns metadata only; explicit API review channel receives body.
        else:
            require(not a.purpose and not a.authorized_evidence_review,'evidence flags outside evidence mode');result=gate.assemble(a.focus,a.budget_bytes)
            if not a.emit_context:
                for x in result['records']:x.pop('text')
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (Blocked,KeyError,TypeError,UnicodeDecodeError) as e:
        print(json.dumps({'status':'BLOCKED','reason':str(e)}),file=sys.stderr);sys.exit(2)
if __name__=='__main__':main()
