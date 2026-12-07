from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');R=D/'uaix-work-activation-release';B='2026.12.06.39';V='2026.12.06.40';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
report='docs/project-types/reports/task-local-agent-activation.html';rp=f'[Task-local activation and recovery](../{report}#finding)'
p=R/'.uai/progress.uai';s=p.read_text();a=s.index('## Current priority\n');b=s.index('\n## Current Memory State',a);p.write_text(s[:a]+f'## Current priority\n\nFour operations remain Create, Add Agent Type, Add Project Type and Update/Maintenance. Individual work is not setup. Resolve one approved type/version and required member association per work prompt; missing definition or association routes to the separate Add Agent Type operation. {rp}. Next: authorized independent extension and activation acceptance, including a second task and no-op Add. Production delivery and independent execution are unverified. Preserve the approved form.\n'+s[b:])
p=R/'.uai/short-term-memory.uai';s=p.read_text();a=s.index('Current deployment candidate:');b=s.index('Historical source routing',a);end=s.index('\n\nCurrent owner-directed priority:',b) if '\n\nCurrent owner-directed priority:' in s[b:] else len(s);p.write_text(s[:a]+f'Current native publication overlay: four memory operations, agent-first guidance and task-local role activation. See [progress](progress.uai#current-priority), {rp}, [repair guidance](../assets/agent-setup-guidance/update.txt), [current release evidence](deployment/{V}/README-DEPLOYMENT.human) and [next action](next-recursive-prompt.uai). The receiving agent authors actual memory; no generic project ZIP, role auto-enrollment, role activation by setup, or global active type.\n\nProduction origin, independent host execution and external editable source workspace remain unverified. The release carries the private acceptance plans and verified portable guidance; use the actual deployed delivery gate before independent Create, Update, extension and work-prompt tests. Do not treat local assertions as independent agent execution. Preserve external workspace pointers until accessible, and exact protected anchors.\n\n'+s[b:end].rstrip()+'\n')
for n,heading,body in [
 ('architecture','Task-local role activation','Individual work guidance is not a fifth setup operation. Resolve approved definition/version and agent association separately. Active type expires with its task, never a project-global setting.'),
 ('constraints','Task scope and role recovery','Missing definition or required association stops role-dependent work; separate authorized Add only. An inaccessible, stale or denied record is not absent. Unbound advisory briefs do not bypass known binding requirements.'),
 ('handoff-pattern','Individual work retrieval','Direct public work guidance is assets/agent-setup-guidance/individual-work.txt. Load current shared memory and exact stored role guidance; revalidate before resuming. The public catalog is not authority.'),
 ('index','Individual work and recovery','Read the direct work guide and private evidence when correcting role dispatch, binding recovery or task-local selection.'),
 ('test-plan','Independent extension and activation acceptance','Verify two additive associations, repeat Add as no-op, select distinct roles in separate tasks, reject missing association despite existing definition, stale base and permission union. Check Add Project Type preserves existing configuration and adds only one evidenced domain.')]:
 p=R/f'.uai/{n}.uai';p.write_text(p.read_text().rstrip()+f'\n\n## {heading}\n\n{body} {rp}.\n')
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());nl=x['next_loop'];nl['objective']='Prove the four-operation lifecycle and individual task activation in an authorized independent receiving-agent environment.';nl['Feature/improvement focus']='Test additive associations and task-local active types against actual project evidence. Correct only demonstrated failures; preserve the approved form.';nl['Code/source changes']=['Verify public delivery against the current release, then run independent Create/Update and extension tests. Add one agent type, add a second, repeat as no-op; use two distinct individual work prompts and confirm each stored role/version and association.','Test Add Project Type with one evidenced additional domain, preserve the primary type, storage and unrelated settings, and verify exact anchors and actual files.'];nl['Automated tests/checks']=['Use current private delivery checker, actual host file diffs and approval evidence; check missing association, stale revision, disabled Multi-Agent, no permission union and no global active type.','Run fresh-session pickup and healthy repeated Update. Local prompt or fixture assertions are not independent execution.'];nl['stop_condition']='Actual independent extension/activation accepted, or host/delivery blocker documented.';x['provenance']['derived_from'].append(report);j(p,x)
# Cache cleanup, memory integrity.
for p in (R/'.uaix-runtime/var/cache').iterdir():
 if p.name!='.keep':
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
(R/'.uaix-runtime/var/cache').chmod(0o755)
for p in list(R.rglob('__pycache__')):shutil.rmtree(p)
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
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']:assert n in preserved
 assert not any(n.startswith(('.uaix-runtime/data/wizard/','downloads/','docs/project-types/reports/','.uai/deployment/')) for n in changed),changed
with zipfile.ZipFile(R/'downloads/uaix-memory-setup-skill-v0.1.9.zip') as z:
 pref='uaix-memory-setup/references/public-guidance/';snap=json.loads(z.read(pref+'snapshot.json'));assert len(snap['files'])==21
 for f in snap['files']:assert z.read(pref+f['path'])==(R/f['path']).read_bytes() and sha(R/f['path'])==f['sha256']
for n,num in [('setup-http-tests.txt',90),('work-mcp-tests.txt',45),('task-activation-tests.txt',46),('task-http-tests.txt',22)]:assert len([l for l in (P/n).read_text().splitlines() if l.startswith('PASS ')])==num
staged=json.loads((P/'staged-public-entry.json').read_text());assert staged['readyForHostAcceptance'] and len(staged['results'])==31
assert (P/'report-privacy.txt').read_text().splitlines()==['GET 403','HEAD 403']
# Check every available asset output fingerprint after reconciliation; absent upstream outputs not invented.
count=0
for e in json.loads((R/'assets/asset-manifest.json').read_text())['entries']:
 for o in e.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):assert sha(q)==o['sha256'];count+=1
readme=f'''# UAIX.org root deployment — {V}

Individual work guidance is not a fifth setup operation. Work prompts now verify the approved role definition/version separately from the current agent's required association and assignment. Missing definition or association routes to the actual Add Agent Type operation or direct guidance, with separate authorization. Active type is assignment-local and expires; never persist a project-global active type or union permissions. The existing setup form is unchanged; only the standalone work page text and links changed. Public direct guide, MCP templates and portable skill v0.1.9 are aligned. Seven inherited stale public asset-output fingerprints were reconciled against unchanged prior asset bytes; upstream generator metadata retained. No user project packages are generated.

Local verification: 46 Node composer assertions, 45 general MCP template checks, 90 setup MCP checks, 31 staged delivery checks, 22 HTTP locale/route/privacy checks, 2 private report denial checks = 236. 43 typed memory hashes, 21 skill snapshot files, {count} present asset output fingerprints verified separately. {len(preserved)} prior files unchanged before manifest rebuild. Full browser regression and actual independent agent behavior were not tested. Production delivery, source generator integration and plugin approval remain unverified.

Deploy with authorization only. Back up live root, stage and extract every file including hidden files, preserve live-only credentials/SSL/data, grant only necessary protected cache permissions. Keep root deployment archive, .uai, private reports and runtime inaccessible. Run python .uai/deployment/{V}/verify-public-entry.py after deployment. Check the current independent extension acceptance in {report}#acceptance. No automatic deployment, commit/push or agent activation.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'composerChecks':46,'workMcpChecks':45,'setupMcpChecks':90,'stagedDeliveryChecks':31,'routePrivacyChecks':22,'reportDenialChecks':2,'totalLocalChecks':236,'typedMemoryHashes':43,'snapshotFiles':21,'presentAssetOutputFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'productionDeployed':False,'independentAgentExecuted':False,'fullBrowserTested':False})
shutil.copyfile('/tmp/uaix40.py',P/'uaix40.py');shutil.copyfile('/tmp/uaix40_finalize.py',P/'uaix40_finalize.py')
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay implements task-local activation and missing agent type association recovery; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');shutil.copyfile(R/'assets/agent-setup-guidance/individual-work.txt',D/f'UAIX-individual-work-instructions-v{V}.txt');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count)
