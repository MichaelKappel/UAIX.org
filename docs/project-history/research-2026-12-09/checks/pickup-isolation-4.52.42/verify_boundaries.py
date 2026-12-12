from pathlib import Path
import json,sys,hashlib,subprocess,importlib.util
R=Path(sys.argv[1]);P=Path(sys.argv[2]);D=Path(__file__).parent;C=D.parent;load=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();meta=lambda p:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size};Q=R/'.uaix-runtime/content/runtime';M=load(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==1024;assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==v for p,v in M['files'].items());
for l in ['en-US','fr-FR','es-ES','zh-CN']:
 p=R/'.uaix-runtime/content/locales'/f'{l}.json';pack=load(p);ix=load(Q/'locales'/l/'index.json');a=ix['payload'];assert sha(compact(a))==ix['payload_sha256'];assert a['source']['sha256']==meta(p)['sha256']==M['source']['locales'][l]['sha256'];assert load(Q/a['pack']['file'])=={k:v for k,v in pack.items() if k!='content'}
 for rid,x in a['records'].items():
  if 'file' not in x:continue
  assert load(Q/x['file'])=={'id':rid,'record':pack['content'][rid]}
php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; $p=new \\Uaix\\Infrastructure\\Content\\ArchitecturePublication($argv[1]."/.uaix-runtime/data/api/architecture-proposals/publication.json"); $keys=json_decode(file_get_contents($argv[1]."/.uaix-runtime/content/locales/".$argv[2].".json"),true)["sourceText"]; $key=json_decode(file_get_contents($argv[1]."/.uaix-runtime/data/api/architecture-proposals/publication.json"),true)["sections"][0]["paragraphs"][0]; $full=$p->readingAid($argv[2],$keys); unset($keys[$key]); echo json_encode([$full!==null,$p->readingAid($argv[2],$keys)===null,$p->readingAid("en-US",$keys)===null]);';
for l in ['fr-FR','es-ES','zh-CN']:assert json.loads(subprocess.check_output(['php','-r',php,str(R),l]))==[True,True,True]
# Exact retained originals, report inventory, owner proof byte match.
spec=importlib.util.spec_from_file_location('review_gate',C/'review_gate.py');gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate);p=C.parent/'report-index.json';j=load(p);assert p.read_bytes()==(P/p.relative_to(R)).read_bytes();rows=j['findings_register']['rows'];assert len(rows)==236;proofs=0
for row in rows:
 pr=row.get('owner_readback') or {};q=pr.get('exact_text');h=pr.get('section_sha256')
 if q and h:
  sec=gate.section_bytes(R,row['authoritative_owner']);assert q.encode() in sec and sha(sec)==h;proofs+=1
assert proofs==197;orig=gate.scan(R);assert orig==gate.scan(P) and len(orig)==10;assert all(sha((R/k).read_bytes())==v for k,v in orig.items());assert gate.audit(R,j)==gate.audit(P,j);assert not any(v['retirement_candidate'] for v in gate.audit(R,j)['revisions']);
# Every changed file outside campaign and explicitly authorized changes must be known.
manifest=load(P/'.uai/exports/private-handoff-manifest.json');old={x['path']:x for x in manifest['entries']};changed=[];removed=[];new=[]
for k,x in old.items():
 p=R/k
 if not p.exists():removed.append(k)
 elif meta(p)!={a:x[a] for a in ['sha256','bytes']}:changed.append(k)
for p in R.rglob('*'):
 if p.is_file() and p.relative_to(R).as_posix() not in old and p.relative_to(R).as_posix()!=manifest['self_excluded']:new.append(p.relative_to(R).as_posix())
# Verify actual parent tree against its trusted private manifest before comparing.
assert all((P/k).is_file() and meta(P/k)=={a:x[a] for a in ['sha256','bytes']} for k,x in old.items())
allowed={'.uai/exports/aiwikis/uaix-launch-baseline-required-files-export.uai','.uai/exports/knowledge-graph.json','.uai/exports/llms-full.uai','.uai/exports/llms.uai','.uai/exports/manifest-overlay.json','.uai/exports/manifest.json','.uai/exports/package-model.json','.uai/identity.uai','.uai/index.uai','.uai/intake-outcome-ledger.uai','.uai/next-recursive-prompt.uai','.uai/startup-packet.uai','.uai/test-plan.uai','.uaix-runtime/config/release-identity.json','.uaix-runtime/content/en-US/content.json','.uaix-runtime/data/surfaces/manifest.json','.uaix-runtime/data/wizard/download-routes.json','agent-discovery.json','assets/agent-setup-guidance/files.txt','assets/js/ai-memory-wizard-strings.bin','assets/js/ai-memory-wizard-strings.json','assets/js/ai-memory-wizard.js','docs/project-history/research-2026-12-09/Suggested-Next-Prompt.md','docs/project-types/agent-memory-setup.html','memory-setup-contract.json','memory-setup-distribution.json','uaix-release.json','visitor-ai-digest.json'}
assert all(k in allowed or k.startswith('.uaix-runtime/content/runtime/') or k in {f'.uaix-runtime/content/locales/{l}.json' for l in ['en-US','fr-FR','es-ES','zh-CN']} or k.startswith('.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard') or k.startswith('.uaix-runtime/data/wizard/packages/ai-memory/') for k in changed),changed
assert all(k.startswith('.uaix-runtime/content/runtime/') and '/records/' in k for k in removed),removed
assert all(k.startswith(D.relative_to(R).as_posix()+'/') or k.startswith('.uaix-runtime/content/runtime/') and '/records/' in k or k in {'downloads/uaix-memory-setup-skill-v0.1.14.zip','downloads/uaix-memory-setup-skill-v0.1.14.zip.sha256'} for k in new),new
for k,x in old.items():
 if k.startswith(('schemas/','examples/','spec/','downloads/')):assert meta(R/k)=={a:x[a] for a in ['sha256','bytes']},k
for path in ['.uai/system-profile.uai','.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']:assert (R/path).read_bytes()==(P/path).read_bytes()
for x in load(R/'.uai/exports/manifest.json')['files']:assert meta(R/x['path'])=={k:x[k] for k in ['bytes','sha256']}
for x in load(R/'.uai/exports/knowledge-graph.json')['@graph']:assert sha((R/x['path']).read_bytes())==x['sha256']

for l in load(R/'.uai/exports/manifest.json')['protected_anchors']:assert meta(R/l['path'])=={k:l[k] for k in ['bytes','sha256']}
for k in manifest['historical_release_manifests']:assert (R/k).read_bytes()==(P/k).read_bytes()
print(json.dumps({'managed_files':1024,'exact_originals':orig,'dispositions':236,'owner_proofs':proofs,'gate_equal':True,'retirement_candidates':0,'architecture_fail_closed_negatives':6,'changed_existing_files':changed,'removed_superseded_shards':removed,'added_files':new},ensure_ascii=False,indent=2))
