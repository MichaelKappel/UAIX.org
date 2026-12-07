from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');R=D/'uaix-four-operation-release';B='2026.12.06.37';V='2026.12.06.38';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
for p in (R/'.uaix-runtime/var/cache').iterdir():
 if p.name!='.keep':
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
(R/'.uaix-runtime/var/cache').chmod(0o755)
for p in list(R.rglob('__pycache__')):shutil.rmtree(p)
# Reconcile the active continuation summary with current owner direction.
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['objective']='Verify public delivery and actual receiving-agent execution for all four owner-requested memory operations.';x['next_loop']['Feature/improvement focus']='Four-operation agent-first setup: Create, add agent type to agent, add project type to project, and Update / Maintenance. Improve only demonstrated workflow defects.';j(p,x)
p=R/'.uai/exports/manifest.json';x=json.loads(p.read_text());h={}
for a in x['files']:
 q=R/a['path'];a['bytes']=q.stat().st_size;a['sha256']=sha(q);h[a['path']]=a['sha256']
assert len(h)==43;j(p,x)
for n in ['knowledge-graph.json','manifest-overlay.json','package-model.json']:
 p=R/'.uai/exports'/n;x=json.loads(p.read_text())
 def sync(o):
  if isinstance(o,dict):
   if o.get('path') in h:
    if 'sha256' in o:o['sha256']=h[o['path']]
    if 'bytes' in o:o['bytes']=(R/o['path']).stat().st_size
   for v in o.values():sync(v)
  elif isinstance(o,list):
   for v in o:sync(v)
 sync(x);j(p,x)
assert all(sha(R/n)==v for n,v in h.items())
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  assert (R/n).is_file(),n
  if (R/n).read_bytes()==z.read(n):preserved.append(n)
  else:changed.append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']:
  assert n in preserved,n
 assert not any(n.startswith('.uaix-runtime/data/api/prebuilt/') or n.startswith('.uaix-runtime/data/wizard/') or n.startswith('downloads/') or n.startswith('docs/project-types/reports/') or n.startswith('.uai/deployment/') for n in changed),changed
checks=lambda n:sum(s.startswith('PASS ') for s in (P/n).read_text().splitlines())
browser=checks('browser-checks.txt');layout=checks('final-layout-checks.txt');manual=checks('manual-http-tests.txt');mcp=checks('setup-http-tests.txt');delivery=json.loads((P/'staged-public-entry.json').read_text());assert delivery['readyForHostAcceptance'];d=len(delivery['results']);assert browser==208 and layout==6 and manual==16 and mcp==90 and d==30
# Snapshot integrity, including current operation contracts.
with zipfile.ZipFile(R/'downloads/uaix-memory-setup-skill-v0.1.7.zip') as z:
 assert z.testzip() is None
 pref='uaix-memory-setup/references/public-guidance/'
 snap=json.loads(z.read(pref+'snapshot.json'))
 for f in snap['files']:assert z.read(pref+f['path'])==(R/f['path']).read_bytes()
 assert len(snap['files'])==20
readme=f'''# UAIX.org root deployment — {V}

Four memory operations: Create; Add agent type to agent; Add project type to project; Update / Maintenance. Builder has four intent choices; existing operations recover configuration instead of exposing Create defaults. Advanced Wizard uses one initial type and links to the same Builder with operation preselection; no book-only detour. Direct text, JSON and MCP guidance cover all four. Existing public resolver retains Create/Update configuration modes for legacy URL composition; workflow intent is not a canonical configuration parameter. Add agent type requires verified existing Multi-Agent and an identified authorized existing agent; no auto-enrollment/grants. Add project type preserves primary and approved domains. Update remains repair-first. All actual project work belongs to receiving agents. Skill and plugin candidate v0.1.7 carry 20 exact public guidance resources. No user-project ZIP generation.

Verification: {browser} browser assertions passed before the longer run timed out at tail navigation; {layout} targeted final layout checks passed, including field contrast and mobile overflow; {manual} staged manual-route/private-denial checks passed (including all 4 direct operation preselection responses); {mcp} MCP checks passed; {d} staged public delivery checks passed. Total {browser+layout+manual+mcp+d} passed checks, not independent agent performance. All 43 typed memory hashes verified; {len(preserved)} prior files byte-identical before manifest rebuild. Canonical generated profile payloads, previous public bundles, protected anchors and prior evidence unchanged. Newly added wording may be English in non-English locales. Full advanced Wizard browser regression, final tail navigation browser assertions, production deployment, independent receiving-agent execution, upstream editable generator and plugin approval remain unverified. No claim of independent role activation or actual project-type migration.

Deploy only with authorization. Back up live root and configuration. Stage and extract all hidden files; preserve live-only credentials, SSL, data and minimally writable protected cache. Never expose this root ZIP or private .uai/reports/reviewer evidence. Verify public delivery and actual private denial. Run the fixed private delivery gate from extracted root:

    python .uai/deployment/{V}/verify-public-entry.py

Zero establishes retrieval parity, not agent execution. Run existing Create/Update acceptance cases and independently test both new extension operations against a controlled existing project with real local evidence. No automatic push, publish or deploy. Prior production retrieval blocker remains unverified in this session.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
shutil.copyfile('/tmp/uaix38_pack.py',P/'uaix38_pack.py')
j(P/'verification.json',{'browserPassedBeforeTailTimeout':browser,'finalLayoutChecks':layout,'manualHttpChecks':manual,'setupMcpChecks':mcp,'stagedPublicDeliveryChecks':d,'totalPassed':browser+layout+manual+mcp+d,'typedMemoryHashes':43,'publicGuidanceSnapshotFiles':20,'priorFilesUnchangedBeforeManifest':len(preserved),'priorChangedFilesBeforeManifest':changed,'browserTailComplete':False,'advancedWizardFullBrowserTested':False,'productionDeployed':False,'independentAgentExecuted':False})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay implements owner-directed four-operation interface, guidance and distribution; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n')
for n in ['add-agent-type','add-project-type','mobile-add-project']:
 shutil.copyfile(P/(n+'-final.png'),D/f'UAIX-{n}-v{V}.png')
print(out,out.stat().st_size,len(entries)+1,sha(out),'checks',browser+layout+manual+mcp+d,'preserved',len(preserved))
