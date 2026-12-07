from pathlib import Path
import hashlib,json,zipfile,sys
R=Path(__file__).resolve().parents[4]
c=json.loads((R/'.uaix-runtime/data/api/uai-1/advanced-persona-contract.json').read_text())
old=R/'.uaix-runtime/data/wizard/packages/advanced-persona/uaix-advanced-persona-profile-package.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(old.read_bytes())=='724c50f16cb6db98fd11a9901d2c76188b1d49d3561e8989828eb81c7ea819bb', 'Unexpected source archive; review before regeneration'
route='https://uaix.org/en-us/tools/ai-memory-package-wizard/?advanced-persona=1&loops=1'
files={};records=[]
with zipfile.ZipFile(old) as z:
 for n in c['sourcePersonaFiles']+c['evidenceFiles']:
  b=z.read(n);cls='source_persona' if n in c['sourcePersonaFiles'] else 'persona_evidence';assert b.startswith(b'---\n') and b'\nrecord_class:' not in b and b'\ncanonical_advanced_persona_source_record:' not in b
  i=b.index(b'\n---\n',4);h=('\nrecord_class: '+cls+'\ncanonical_advanced_persona_source_record: '+('true' if cls=='source_persona' else 'false')).encode();a=b[:i]+h+b[i:]
  if n=='.uai/evidence/provenance.uai':
   a+=b'\n## Source review status\n\nNo reviewed source artifact was supplied for this unpopulated starter. No source authority, consent, or integrity verification is asserted. SHA-256 verification must be performed locally on the exact reviewed source artifact before activation.\n\n- source_authority_state: pending_source_review\n- source_authority_identity: pending\n- source_integrity_state: not_verified\n- source_integrity_subject: pending\n- source_integrity_method: not_verified\n- source_integrity_sha256: unavailable\n'
  files[n]=a;records.append({'path':n,'sourceSha256':sha(b),'sha256':sha(a),'bytes':len(a)})
manifest={'format':'uaix.advanced-persona-review-scaffold.v1','scope':'36 canonical review records only; not a complete UAIX setup or .uaix container','sourceArchiveSha256':sha(old.read_bytes()),'contractId':c['contractId'],'expectedRoute':route,'records':records,'activationClaim':False,'sourceAuthorityVerified':False,'contentSetSha256':sha(''.join(n+'\0'+str(len(files[n]))+'\0'+sha(files[n])+'\n' for n in sorted(files)).encode())}
files['review-scaffold-manifest.json']=(json.dumps(manifest,indent=2)+'\n').encode()
files['README-REVIEW.md']=b"# Advanced Persona review scaffold\n\nOnly 36 canonical persona and evidence records, with classification metadata repaired from the public generic starter. This is NOT a complete .uaix container or project setup. No real persona source was supplied or reviewed. All 31 source records remain pending. Do not activate, overwrite existing records or install this as a standalone project. Use the canonical Wizard and a reviewed local plan; preserve existing sources and protected anchors. Use the exact resolved record update route, which is bound to the generic default Advanced Persona configuration in this fragment. Other configurations require a separately reviewed regeneration. Run the pinned native validator locally and verify exact source artifact bytes, consent, and receiver evidence. Never upload private memory. The manifest is a byte inventory, not an authority grant.\n"
with zipfile.ZipFile(sys.argv[1],'w',compression=zipfile.ZIP_STORED) as z:
 for n,b in sorted(files.items()):
  info=zipfile.ZipInfo(n,(2026,12,6,0,0,0));info.external_attr=0o100644<<16;z.writestr(info,b)
