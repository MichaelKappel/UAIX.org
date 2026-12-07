from pathlib import Path
import json,hashlib,zipfile,shutil,re
D=Path('/mnt/data');R=D/'uaix-four-operation-release';V='2026.12.06.38';B='2026.12.06.37';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sub(p,a,b):s=p.read_text();p.write_text(s.replace(a,b))
# Resolve remaining ambiguous passages in the common entry. Separate configuration resolver from operation dispatch.
p=R/'agent-setup.txt';s=p.read_text();s=s.replace('If MCP is available, call uaix_get_memory_configuration ({}), then uaix_resolve_memory_setup with mode=create or update,','If MCP is available, call uaix_get_memory_configuration ({}), and uaix_get_setup_guidance with the requested operation ID. Only Create or an authorized configuration change needs uaix_resolve_memory_setup with mode=create or update,');s=s.replace('If present, use Update, not Create.','If present, do not Create; use the explicitly requested extension or Update / Maintenance.');s=s.replace('Keep the exact setup URL unchanged between Create and Update prompts.','Keep the exact setup URL unchanged unless a configuration change is explicitly authorized (including an additive project-type operation).');s=s.replace('For Update, supply all five recovered booleans and explicit memory.','For an authorized existing configuration change, use resolver mode=update with all five recovered booleans and explicit memory. Routine Update and Add agent type do not need a resolver call.');s=s.replace('For Update, preserve any previously approved multi-type selection and its exact URL;','For existing projects, preserve any previously approved multi-type selection and its exact URL except when an authorized configuration change requires updating it;');p.write_text(s)
p=R/'memory-setup-contract.json';c=json.loads(p.read_text());c['agentEntry']['instructionSha256']=sha(R/'agent-setup.txt');c['agentEntry']['version']='1.1.0';c['version']='1.1.0';c['agentEntry']['operationGuidanceSha256']['create']=sha(R/'agent-setup.txt');j(p,c)
sub(R/'agent-setup.txt','uaix.agent-setup-entry.v1 / 1.0.0','uaix.agent-setup-entry.v1 / 1.1.0');c['agentEntry']['instructionSha256']=sha(R/'agent-setup.txt');c['agentEntry']['operationGuidanceSha256']['create']=c['agentEntry']['instructionSha256'];j(p,c)
p=R/'public-operations.json';x=json.loads(p.read_text());x['version']='1.2.0';j(p,x)
# Portable skill refresh exact snapshots.
S=Path('/tmp/uaix38-plugin');S.mkdir(exist_ok=True)
with zipfile.ZipFile(D/'UAIX-Memory-Setup-plugin-v0.1.6.zip') as z:z.extractall(S)
K=S/'skills/uaix-memory-setup';G=K/'references/public-guidance';paths=['agent-setup.txt','memory-setup-contract.json','assets/project-types/project-types.json','assets/project-types/role-options.json']+[p.relative_to(R).as_posix() for p in sorted((R/'assets/agent-setup-guidance').glob('*.txt'))];entries=[]
for n in paths:
 q=G/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/n,q);entries.append({'path':n,'url':'https://uaix.org/'+n,'sha256':sha(q),'bytes':q.stat().st_size})
j(G/'snapshot.json',{'format':'uaix.public-guidance-snapshot.v1','deployment':V,'scope':'Public operation guidance only; verify current selected profile and actual project.','files':entries})
p=K/'SKILL.md';s=p.read_text();s=s.replace('Detect Create or Update','Detect the requested operation (Create, add agent type, add project type, or Update / Maintenance)');s=s.replace('For **Add Agent Type**, **activate an approved role**, or **perform an existing-project assignment**, use the [project member workflow](references/project-member-work.md) instead of rerunning Create or Update.','For **Add agent type to agent**, follow [the exact operation guidance](references/public-guidance/assets/agent-setup-guidance/add-agent-type.txt): verify existing Multi-Agent is enabled, identify the existing agent, reuse or author an approved role and verify its association. No automatic enrollment, grants or task activation. For **Add project type to project**, follow [the additive operation guidance](references/public-guidance/assets/agent-setup-guidance/add-project-type.txt): recover existing settings, preserve the primary, add only one requested type and verify anchors. For individual work activation, use the [project member workflow](references/project-member-work.md). Do not rerun Create or generic Update for either extension.');p.write_text(s)
for n in ['contract.md','execution.md']:
 p=K/'references'/n;s=p.read_text();p.write_text(s+'\n\n## Four operation dispatch\nRead [agent entry](public-guidance/agent-setup.txt). Use [add agent type](public-guidance/assets/agent-setup-guidance/add-agent-type.txt) or [add project type](public-guidance/assets/agent-setup-guidance/add-project-type.txt) for explicit extension requests; guidance tool accepts all four operation IDs. The canonical configuration resolver retains Create/Update modes for URL composition only. Do not send local target or role assignment to UAIX.\n')
p=S/'plugin.json';x=json.loads(p.read_text());x['version']='0.1.7';x['description']='Guide receiving agents through four project-owned UAIX memory operations with local evidence and authorization.';j(p,x)
sub(S/'README.md','0.1.6','0.1.7')
for kind,base in [('plugin',S),('skill',K.parent)]:
 out=D/f'UAIX-Memory-Setup-{kind}-v0.1.7.zip'
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(base.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(base).as_posix())
 with zipfile.ZipFile(out) as z:assert z.testzip() is None
 (D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n')
 if kind=='skill':
  target=R/'downloads/uaix-memory-setup-skill-v0.1.7.zip';shutil.copyfile(out,target);target.with_suffix('.zip.sha256').write_text(sha(target)+'  '+target.name+'\n')
p=R/'memory-setup-distribution.json';x=json.loads(p.read_text());x['skill'].update(url='https://uaix.org/downloads/'+target.name,sha256=sha(target),bytes=target.stat().st_size,version='0.1.7');x['plugin']['candidateVersion']='0.1.7';x['agentOwnedSetup']['skillVersion']='0.1.7';x['publicGuidanceSnapshot'].update(release=V,files=len(entries),snapshotSha256=sha(G/'snapshot.json'));j(p,x)
for n in ['agent-discovery.json','uaix-release.json','visitor-ai-digest.json','.well-known/uaix.json','docs/project-types/agent-memory-setup.html']:
 p=R/n;sub(p,'0.1.6','0.1.7')
p=R/'agent-discovery.json';x=json.loads(p.read_text());x['agent_setup_entry'].update(version='1.1.0',operationGuidanceUrls=c['agentEntry']['operationGuidanceUrls']);j(p,x)
# Add operation links to direct server-visible entry. Existing compact line unchanged except four short links via accessible details.
p=R/'.uaix-runtime/resources/views/tools/setup-builder.php';s=p.read_text();marker='    <div class="uaix-memory-wizard__setup-url-composer" data-memory-setup-url-controls>';s=s.replace(marker,'''    <details class="uaix-memory-wizard__hint"><summary><?= $text('Direct agent operation links') ?></summary><?php foreach ($agentContract['operations'] as $op): ?><a href="<?= $attribute($op['guidanceUrl']) ?>"><?= $text($op['label']) ?></a> · <?php endforeach; ?></details>
'''+marker);p.write_text(s)
# Update current memory; stale stop condition superseded by owner request; preserve protected records and prior evidence.
report='docs/project-types/reports/four-memory-operations.html';(R/report).write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow,noarchive"><title>Four memory operations</title></head><body><h1>Four memory operations — '+V+'</h1><h2 id="intent">Owner direction</h2><p>Four distinct operations: Create, add agent type to agent, add project type to project, Update / Maintenance. Create uses one initial project type; existing operations recover the configuration. Multi-Agent must be enabled for a role association. Add project type preserves primary and approved additional types. No separate root, no grants, no UAIX-generated user package.</p><h2 id="implementation">Implementation</h2><p>Four choices in builder, short existing-project forms, manual advanced Wizard navigation, direct text instructions and contract, optional MCP guidance and portable snapshot. Canonical configuration URL resolver remains compatible with legacy Create/Update modes. Independent receiving-agent execution and production remain unverified.</p><h2 id="verification">Evidence</h2><p>See protected deployment evidence for actual test results.</p></body></html>\n')
for n in ['architecture','constraints','handoff-pattern','public-surface','index','report-synthesis','test-plan']:
 p=R/f'.uai/{n}.uai';s=p.read_text().rstrip()+f'\n\n## Four memory operations ({V})\n\nOwner direction: Create, add agent type to agent, add project type to project, Update / Maintenance. One primary on Create; additive domain change is a separate existing-project operation. Roles require actual existing enabled Multi-Agent and authorized association to an existing identified agent; no auto-enrollment or grants. All operations agent-authored, single root, private input local. [Implementation and evidence](../{report}#implementation).\n';p.write_text(s)
p=R/'.uai/progress.uai';s=p.read_text();s=re.sub(r'(?s)(## Current priority\n\n).*?(\n\n## Current Memory State)',lambda m:m[1]+f'{V}: owner-directed four-operation workflow replaces the previous two-operation framing. [Implementation](../{report}#intent). Verify staged delivery, actual independent Create/Update plus extension execution when an authorized host is available. Do not infer production deployment.'+m[2],s,count=1);p.write_text(s)
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace(B,V);s+='\n\nCurrent owner-directed priority: four operation dispatch and independent acceptance, including additive project type and agent type association. See [implementation](../'+report+'#implementation).\n';p.write_text(s)
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['Code/source changes']=['Verify all four operation guidance paths and actual receiving-agent behavior in an authorized host; preserve approved UI and original canonical rules.','Use the existing private acceptance cases for Create and Update and evaluate the two extension operations against existing project evidence; do not claim runtime activation or deployment.'];x['next_loop']['stop_condition']='Four-operation acceptance verified, or actual host/delivery blockers documented.';x['provenance']['derived_from'] += [report];j(p,x)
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
# release delivery gate checks latest snapshot plus both extension resources.
old=R/'.uai/deployment'/B;shutil.copyfile(old/'verify-public-entry.py',P/'verify-public-entry.py');e=json.loads((old/'public-entry-expected.json').read_text());e['deployment']=V;del e['static']['/downloads/uaix-memory-setup-skill-v0.1.6.zip'];
for n in paths+['public-operations.json','uaix-release.json','memory-setup-distribution.json','downloads/uaix-memory-setup-skill-v0.1.7.zip']:
 p=R/n;e['static']['/'+n]={'bytes':p.stat().st_size,'sha256':sha(p)}
j(P/'public-entry-expected.json',e)
print('skill snapshot',len(entries),'files; metadata/memory updated')
