"""Exact parent/candidate scope verification for local memory cleanup."""
from pathlib import Path
import sys,hashlib,json,copy
R,P=map(Path,sys.argv[1:3]); C=Path('docs/project-history/research-2026-12-09');D=C/'checks/purpose-bound-memory-4.52.40';sys.path.insert(0,str(R/C/'checks'));import review_gate as gate
sha=lambda b:hashlib.sha256(b).hexdigest(); load=lambda p:json.loads(p.read_text()); inv=lambda r:{p.relative_to(r).as_posix():sha(p.read_bytes()) for p in r.rglob('*') if p.is_file()}; a,b=inv(R),inv(P); changes={k for k in b if a.get(k)!=b[k]}; new=set(a)-set(b); assert not set(b)-set(a)
sc=load(R/D/'memory-change-scope.json');allowed={x['path'] for x in sc['changed_memory_files']}|{str(C/'report-index.json'),str(C/'Suggested-Next-Prompt.md'),'uaix-release.json','.uaix-runtime/config/release-identity.json','.uai/exports/private-handoff-manifest.json'};assert changes==allowed,(changes^allowed);assert all(k.startswith(str(D)+'/') for k in new),new
j,old=load(R/C/'report-index.json'),load(P/C/'report-index.json');rebound=copy.deepcopy(old);changed_ids={v['finding_id']:v for v in sc['owner_proof_rebindings']};assert set(changed_ids)=={'R02-08','R06-18'}
for row in rebound['findings_register']['rows']:
 if row['finding_id'] in changed_ids:
  v=changed_ids[row['finding_id']];pr=row['owner_readback'];assert pr['section_sha256']==v['previous_section_sha256'];pr['section_sha256']=v['current_section_sha256']
assert j==rebound;rows=j['findings_register']['rows'];assert len(rows)==236;proofs=0
for row in rows:
 pr=row.get('owner_readback') or {};q=pr.get('exact_text');h=pr.get('section_sha256')
 if q and h:
  sec=gate.section_bytes(R,row['authoritative_owner']);assert q.encode() in sec and sha(sec)==h;proofs+=1
  if row['finding_id'] not in changed_ids:assert sec==gate.section_bytes(P,row['authoritative_owner'])
assert proofs==197;orig=gate.scan(R);assert orig==gate.scan(P) and len(orig)==10;aud=gate.audit(R,j);assert aud==gate.audit(P,old) and not aud['retirement_candidates']
for name in ['totem','taboo','talisman']:assert a['.uai/'+name+'.uai']==b['.uai/'+name+'.uai']
assert gate.section_bytes(R,'.uai/system-profile.uai#effective-setup-configuration')==gate.section_bytes(P,'.uai/system-profile.uai#effective-setup-configuration')
m=load(P/'.uai/exports/private-handoff-manifest.json');assert all(a[k]==b[k] for k in m['historical_release_manifests']);Q=R/'.uaix-runtime/content/runtime';M=load(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==1024;assert all({'sha256':sha((Q/k).read_bytes()),'bytes':(Q/k).stat().st_size}==v for k,v in M['files'].items())
rel=load(R/'uaix-release.json');prior=load(P/'uaix-release.json');assert {k:v for k,v in rel.items() if k!='privateHandoffPackage'}=={k:v for k,v in prior.items() if k!='privateHandoffPackage'}
print(json.dumps({'changed_existing_files':sorted(changes),'new_local_evidence_files':len(new),'removed_root_files':0,'protected_originals':len(orig),'findings':len(rows),'owner_proofs':proofs,'exact_unchanged_proof_sections':195,'rebound_proof_sections':2,'proof_text_preserved':True,'effective_configuration_exact':True,'anchors_exact':True,'all_prior_evidence_except_two_current_proof_bindings_and_derived_prompt_exact':True,'historical_manifests_exact':True,'managed_runtime_files':1024,'unchanged_public_source_and_contracts':True,'retirement_candidates':0,'gate_parity':True},indent=2))
