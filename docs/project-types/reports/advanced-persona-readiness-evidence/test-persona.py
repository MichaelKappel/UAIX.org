from pathlib import Path
import sys,json,zipfile,hashlib,subprocess,tempfile,copy,base64
R=Path(__file__).resolve().parents[4]; E=Path(__file__).resolve().parent; S=Path(sys.argv[1])/'skills/uaix-memory-setup/scripts';sys.path.insert(0,str(S));import validate_local as local
C=R/'.uaix-runtime/data/api/uai-1/advanced-persona-contract.json';c=json.loads(C.read_text());N=R/'downloads/uaix-advanced-persona-review-scaffold-v1.zip';O=R/'.uaix-runtime/data/wizard/packages/advanced-persona/uaix-advanced-persona-profile-package.zip';route='https://uaix.org/en-us/tools/ai-memory-package-wizard/?advanced-persona=1&loops=1';sha=lambda b:hashlib.sha256(b).hexdigest();count=0
def ok(n,v):
 global count
 assert v,n;count+=1;print('PASS',n)
with zipfile.ZipFile(N) as z,zipfile.ZipFile(O) as old:
 m=json.loads(z.read('review-scaffold-manifest.json')); data={n:z.read(n) for n in z.namelist()};paths=set(c['sourcePersonaFiles']+c['evidenceFiles']);ok('exact 36 canonical paths and two review-only files',set(data)==paths|{'README-REVIEW.md','review-scaffold-manifest.json'} and len(m['records'])==36)
 ok('no protected anchors or receiver/install bindings included',not any(n in data for n in ('.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','.uai/manifest.uaix.json','.uai/exports/persona-receiver-binding.json')))
 ok('exact source archive pin and no activation claim',m['sourceArchiveSha256']==sha(O.read_bytes()) and m['activationClaim'] is False and m['sourceAuthorityVerified'] is False)
 for x in m['records']:
  n=x['path'];b=old.read(n);a=data[n];cl='source_persona' if n in c['sourcePersonaFiles'] else 'persona_evidence';h=('\nrecord_class: '+cl+'\ncanonical_advanced_persona_source_record: '+('true' if cl=='source_persona' else 'false')).encode();derived=a.replace(h,b'',1);ok('source preservation and inventory '+n,sha(b)==x['sourceSha256'] and sha(a)==x['sha256'] and len(a)==x['bytes'] and (derived.startswith(b+b'\n## Source review status\n') if n=='.uai/evidence/provenance.uai' else derived==b))
 ok('content-set digest',m['contentSetSha256']==sha(''.join(n+'\0'+str(len(data[n]))+'\0'+sha(data[n])+'\n' for n in sorted(paths)).encode()))
 ok('archive SHA256 sidecar',N.with_name(N.name+'.sha256').read_text().split()[0]==sha(N.read_bytes()))
a=local.persona_zip(O,route);b=local.persona_zip(N,route);ok('legacy has exactly 73 structural errors',a['blockingDiagnosticCount']==73 and a['readinessState']=='activation_blocked' and a['activationReady'] is False);ok('new archive structurally passes only',b['valid'] and b['readinessState']=='structurally_valid_scaffold' and b['activationReady'] is False and b['blockingDiagnosticCount']==0);ok('unchanged pending source count and markers',b['pendingSourceRecordCount']==31 and b['unresolvedTemplateMarkerCount']==158 and b['incompleteProvenanceFieldCount']>0);ok('useful blocker IDs without source text',{x['id'] for x in b['blockers']}=={'source_review_complete','operative_values_resolved','source_authority_complete','source_integrity_verified'} and 'PRESERVE_AS_SOURCE' not in json.dumps(b));ok('canonical paths only',all(x['path'] is None or x['path'] in paths for x in a['diagnostics']) and all(p in paths for x in b['blockers'] for p in x['paths']))
with tempfile.TemporaryDirectory() as t:
 q=Path(t)/'rebuilt.zip';subprocess.run(['python',str(E/'build-review-scaffold.py'),str(q)],check=True);ok('deterministic regeneration',q.read_bytes()==N.read_bytes())
 def fixture(name,changes):
  p=Path(t)/(name+'.zip');v=dict(data);changes(v)
  with zipfile.ZipFile(p,'w') as z:
   for n,b in v.items():z.writestr(n,b)
  return local.persona_zip(p,route)
 r=fixture('missing',lambda d:d.pop('.uai/persona.uai'));ok('missing canonical record blocked',r['readinessState']=='activation_blocked' and r['presentCanonicalFileCount']==35)
 r=fixture('classification',lambda d:d.update({'.uai/persona.uai':d['.uai/persona.uai'].replace(b'record_class: source_persona',b'record_class: persona_evidence')}));ok('wrong classification blocked',r['readinessState']=='activation_blocked')
 r=fixture('route',lambda d:d.update({'.uai/persona.uai':d['.uai/persona.uai'].replace(b'loops=1',b'loops=0')}));ok('mixed route blocked',r['readinessState']=='activation_blocked')
 r=fixture('extra',lambda d:d.update({'.uai/personality/PRIVATE_SENTINEL.uai':b'unapproved alias'}));ok('extra personality blocked and private path not echoed',r['readinessState']=='activation_blocked' and 'PRIVATE_SENTINEL' not in json.dumps(r))
 r=subprocess.run(['python',str(S/'validate_local.py'),'persona-zip',str(N),'--expected-route',route],capture_output=True,text=True);ok('scaffold CLI exit is not activation success',r.returncode==1 and json.loads(r.stdout)['readinessState']=='structurally_valid_scaffold')
ok('native validator unchanged in distribution',(S/'vendor/advanced-persona-validator.cjs').read_bytes()==(R/'assets/js/advanced-persona-validator.js').read_bytes());ok('canonical contract unchanged in distribution',(S/'vendor/advanced-persona-contract.json').read_bytes()==C.read_bytes())
with zipfile.ZipFile(R/'downloads/uaix-memory-setup-skill-v0.1.2.zip') as s,zipfile.ZipFile(Path(sys.argv[2])) as p:
 ok('plugin and standalone skill byte parity',all(p.read('skills/'+n)==s.read(n) for n in s.namelist()))
print('TOTAL',count)
