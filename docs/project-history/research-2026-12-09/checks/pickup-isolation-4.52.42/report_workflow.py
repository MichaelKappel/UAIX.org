"""Restricted local reference for report lifecycle and exact guidance recovery.
No network, automatic acceptance, rights grants, external writes or source mutation.
Inputs describing evidence/authorization must be independently established by caller.
"""
import hashlib, json, re, uuid
from urllib.parse import urlsplit, parse_qsl

OPS=('create','add-agent-type','add-project-type','update','restore-from-handoff','reinforce-and-clean-for-pre-handoff','create-report-request','ingest-report-results')
STATES={'verified','partial','blocked','failed','not-run','unknown','not-applicable'}
GATES=('identity','structure','reading','claim-evidence','applicability','authority','rights','persistence','derivatives','independent-artifact','live-public','live-restricted','independent-pickup')
class Blocked(ValueError): pass

def require(ok,msg):
    if not ok: raise Blocked(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(x):return isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x) is not None

def strict_json(raw):
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,'duplicate JSON key');d[k]=v
        return d
    def bad(_):raise Blocked('nonfinite JSON')
    return json.loads(raw.decode('utf-8','strict'),object_pairs_hook=pairs,parse_constant=bad)

def recover_guidance(raw_contract,*,contract_pin,operation,guide_pin,requested_url,authorized_source,live_bytes=None,selection_verified=False):
    """The supplied pins are from a trusted channel, NOT from this raw object.
    A missing live body is distinct from a mismatched live body. An unavailable
    server selection is not inferred from an embedded guide. No I/O or grants.
    """
    require(authorized_source is True,'fallback source not authorized')
    require(digest(contract_pin) and sha(raw_contract)==contract_pin,'untrusted or stale contract')
    require(operation in OPS and digest(guide_pin),'operation or independent guide pin missing')
    c=strict_json(raw_contract);e=c['agentEntry'];f=c['guidanceFallback'];u=urlsplit(requested_url)
    require(f['format']=='uaix.guidance-fallback.v1' and f['version']=='1.0.0','unknown fallback contract')
    require(u.scheme=='https' and u.netloc=='uaix.org' and not u.fragment and u.path in {'/'+l+'/tools/ai-memory-setup-url-builder/' for l in c['locales']},'not an exact public builder route')
    q=parse_qsl(u.query,keep_blank_values=True,strict_parsing=True);keys=[k for k,v in q]
    require(len(keys)==len(set(keys)) and dict(q).get('operation')==operation,'ambiguous selection')
    if operation in OPS[4:]:require(keys==['operation'],'operation-only selection required')
    # Selection validity for extension, Create and Update is owned by existing resolver.
    # No implicit validation or defaulting of any additional parameters here.
    require(set(f['operationPaths'])==set(OPS),'incomplete fallback inventory')
    p=f['operationPaths'][operation];r=f['records'][p]
    matches=[x for x in c['operations'] if x['id']==operation]
    require(len(matches)==1 and r['url']==matches[0]['guidanceUrl']==e['operationGuidanceUrls'][operation]=='https://uaix.org/'+p,'operation route mismatch')
    b=verify_record(r,guide_pin)
    require(e['operationGuidanceSha256'][operation]==guide_pin,'operation pin mismatch')
    if live_bytes is not None:require(live_bytes==b,'conflicting live guidance; no fallback')
    return {'operation':operation,'guidance':b,'guidance-source':'live' if live_bytes is not None else 'verified-fallback','live-guidance':'verified' if live_bytes is not None else 'unavailable','selection':'verified' if selection_verified is True else 'unresolved','completion':'partial','authority':'not-established'}

def verify_record(record,pin):
    require(record['encoding']=='json-string' and record['textEncoding']=='UTF-8','unsupported serialization')
    b=record['text'].encode('utf-8','strict')
    require(digest(pin) and record['sha256']==pin and sha(b)==pin and record['bytes']==len(b),'guidance identity mismatch')
    return b

def assignment_ids(count,existing=(),batch=None):
    require(type(count) is int and 1<=count<=20,'invalid requested count')
    batch=batch or str(uuid.uuid4()); require(re.fullmatch('[a-z0-9-]{8,80}',batch) is not None and batch not in set(existing),'batch conflict')
    return batch,[f'{batch}-r{i:02}' for i in range(1,count+1)]

def report_identity(data,assignment=None,*,original_available=True,strip_wrapper=False):
    require(isinstance(data,bytes),'bytes required')
    # Lossless raw identity; normalization is a separate derivative.
    text=data.decode('utf-8-sig','strict').replace('\r\n','\n').replace('\r','\n')
    if strip_wrapper:
        m=re.fullmatch(r'```(?:markdown|md|text)?\n(.*)\n```\n?',text,re.S)
        require(m is not None,'explicit wrapper not recognized');text=m.group(1)
    norm=text.encode('utf-8')
    return {'assignment':assignment,'original-sha256':sha(data) if original_available else None,'original-bytes':len(data) if original_available else None,'representation-sha256':sha(data),'normalized-sha256':sha(norm),'normalized':norm,'original-status':'available' if original_available else 'rendered-only','custody':'restricted-local-review','publication-rights':'unknown'}

def reconcile_reports(expected,received):
    require(len(expected)==len(set(expected)),'duplicate expected assignment')
    grouped={};unidentified=[]
    for r in received:
        a=r.get('assignment');h=r.get('original-sha256')
        if not a or not digest(h):unidentified.append(r.get('representation-sha256'));continue
        grouped.setdefault(a,[]).append(h)
    return {'missing':sorted(set(expected)-set(grouped)),'unexpected':sorted(set(grouped)-set(expected)),'conflicts':sorted(a for a,hs in grouped.items() if len(set(hs))>1),'duplicates':{a:len(hs)-len(set(hs)) for a,hs in sorted(grouped.items()) if len(hs)>len(set(hs))},'unidentified':sorted(x for x in unidentified if x),'complete':set(grouped)==set(expected) and not unidentified and all(len(set(hs))==1 for hs in grouped.values())}

def adjudicate_claim(claim,observed):
    """Inputs are separately reviewed observations, not report map assertions.
    This is a conservative policy gate, not a research fact checker.
    """
    if observed.get('unsafe') is True or observed.get('contradicted') is True:return 'rejected'
    if observed.get('conflict') is True:return 'blocked'
    if not all(observed.get(x) is True for x in ('source-pin','exact-locator','source-version','retrieval-date','verification-method','artifact-identity','applicability','owner-authority','independent-review')):return 'unknown'
    if claim.get('kind')!='fact':return 'proposed'
    return 'verified-fact'

def reconcile_tasks(pending,observations,current_artifact):
    """Only verified, same-revision, owner-reconciled completion can suppress a task."""
    require(digest(current_artifact),'current artifact pin required')
    remaining=[];completed=[];blocked=[]
    for task in pending:
        relevant=[x for x in observations if x.get('task')==task and x.get('artifact')==current_artifact and x.get('verified') is True and x.get('owner-reconciled') is True]
        states={x.get('state') for x in relevant}
        if states=={'completed'}:completed.append(task)
        elif len(states)>1 or 'blocked' in states:blocked.append(task)
        else:remaining.append(task)
    return {'pending':remaining,'completed':completed,'blocked':blocked}

def verification_gates(observations):
    require(set(observations)<=set(GATES),'unknown verification dimension')
    result={}
    for gate in GATES:
        x=observations.get(gate,{'status':'not-run','reason':'no observation supplied','evidence':[]})
        require(x.get('status') in STATES and isinstance(x.get('reason'),str) and bool(x['reason'].strip()) and isinstance(x.get('evidence'),list),'invalid verification observation')
        if x['status']=='verified':require(bool(x['evidence']),'verified gate requires evidence locator')
        result[gate]=dict(x)
    return {'format':'uaix.report-verification.v1','gates':result,'overall':'verified-within-declared-gates' if all(x['status'] in ('verified','not-applicable') for x in result.values()) else 'partial'}
