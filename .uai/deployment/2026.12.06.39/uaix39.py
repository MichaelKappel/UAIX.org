from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');B='2026.12.06.38';V='2026.12.06.39';R=D/'uaix-additive-agent-types-release';S=D/'uaix-four-operation-release';shutil.copytree(S,R);P=R/'.uai/deployment'/V;P.mkdir(parents=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sub(p,a,b):s=p.read_text();assert a in s,(p,a);p.write_text(s.replace(a,b))
C=R/'memory-setup-contract.json';c=json.loads(C.read_text());w=c['workflows']['add-agent-type'];w[1]+=' Resolve exactly one requested type per Add operation. If several types are requested, handle one explicitly selected type at a time; do not batch-create or assign the others.'
w[2]='Extend, never replace, the existing agent’s approved type set by at most one type. Reuse an existing approved role definition if it fits; otherwise author a scoped reusable definition based on real project evidence and obtain any required review before binding it. Preserve protected anchors and every other approved type, role definition, membership and assignment. Many agents may share one type; one agent may have multiple types. Record only the additive association to the approved role/version in the authoritative existing shared memory, not a second root. An already correct association is a no-op, not a new entry. Adding a type does not select or switch an active type. Never overwrite other associations, auto-enroll unknown agents, elevate grants, self-approve independent review, or assume runtime activation.'
w[3]+=' Keep the existing canonical setup URL unchanged. Only an individual work prompt selects the active agent type for that assignment, using its exact approved role ID/version and current authorization. Do not inherit an active type from setup, a prior task, or another session. Load that type’s stored guidance and shared project memory; never combine permissions from other available types. If the requested type is missing, pause role-dependent work and direct the user to the Add Agent Type operation, then revalidate the current assignment before resuming.'
for o in c['operations']:
 if o['id']=='add-agent-type':o['description']='Extend an existing agent with one additional approved type; work prompts select the active type.'
entry=c['agentEntry'];entry['policy'][0]+=' Add agent type is additive, one type per operation; an agent may have multiple approved types. The individual work prompt selects the active type, never the Add operation.'
entry['version']='1.1.1';c['version']='1.1.1'
p=R/'assets/agent-setup-guidance/add-agent-type.txt';p.write_text('UAIX — ADD AGENT TYPE TO AGENT\nOperation: add-agent-type\nRead https://uaix.org/agent-setup.txt for shared boundaries. Execute only the operation requested by the user in their authorized environment. No human form or UAIX-generated project ZIP is required.\n\n'+'\n\n'.join(f'{i}. {s}' for i,s in enumerate(w,1))+'\n');entry['operationGuidanceSha256']['add-agent-type']=sha(p)
p=R/'agent-setup.txt';sub(p,'uaix.agent-setup-entry.v1 / 1.1.0','uaix.agent-setup-entry.v1 / 1.1.1');sub(p,'reuse or author approved role and bind only within authority.','extend the agent’s approved type set by one type without replacing other types or activating it. The individual work prompt determines the single active type for its task; never combine other types’ permissions.');entry['instructionSha256']=sha(p);entry['operationGuidanceSha256']['create']=sha(p);j(C,c)
p=R/'.uaix-runtime/resources/views/tools/setup-builder.php';sub(p,'Requires an existing Multi-Agent setup. Your agent checks the current project and role.','Requires Multi-Agent. Add one type at a time; existing types stay available. The work prompt selects the active type.')
p=R/'assets/project-types/role-work.js';sub(p,'Perform only the selected assignment using the stored role instructions;','The individual work prompt selects exactly one active approved type for this assignment. Adding a type never activates it. Do not inherit an active type from a prior task or session. Perform only the selected assignment using the stored role instructions;');sub(p,'Do not recreate initial setup or register/assign a member.','Do not recreate initial setup or register/assign a member. Author one reusable type at a time; preserve all existing approved types and do not activate a type during setup. Use the Add agent type to agent operation for an authorized additive association to an existing agent.')
for n in ['project-member-setup','existing-project-work-prompt']:
 p=R/f'docs/project-types/{n}.html';sub(p,'role-work.js?v=2026.12.06.25','role-work.js?v='+V)
# Cache bust changed asset references, preserve existing view layout.
for n in ['setup-builder','wizard']:
 p=R/f'.uaix-runtime/resources/views/tools/{n}.php';sub(p,B,V)
sub(R/'.uaix-runtime/config/app.php',B,V)
p=R/'public-operations.json';x=json.loads(p.read_text());print('workTemplate',len(x['workTemplate']));x['workTemplate'].append('The individual work prompt selects exactly one active approved type for this task. An agent may hold multiple approved types; Add Agent Type extends the set one at a time and does not activate a type. Never inherit a previous task’s active type or combine permissions from other available types.');x['version']='1.2.1';j(p,x)
# Exact public snapshots, no user data or package generation.
K=Path('/tmp/uaix39-plugin');K.mkdir();
with zipfile.ZipFile(D/'UAIX-Memory-Setup-plugin-v0.1.7.zip') as z:z.extractall(K)
T=K/'skills/uaix-memory-setup';G=T/'references/public-guidance';snap=json.loads((G/'snapshot.json').read_text());snap['deployment']=V
for f in snap['files']:
 q=G/f['path'];shutil.copyfile(R/f['path'],q);f['sha256']=sha(q);f['bytes']=q.stat().st_size
j(G/'snapshot.json',snap)
for p in [T/'SKILL.md',T/'references/project-member-work.md',T/'references/execution.md',T/'references/contract.md']:
 p.write_text(p.read_text()+'\n\nAdd Agent Type extends an existing agent’s approved type set by exactly one requested type (or no change if already present). Preserve all others; adding does not activate a type. The individual work prompt selects one active approved type for its task, resolves actual assignment and revision, and never inherits another task’s active type or combines permissions.\n')
p=K/'plugin.json';x=json.loads(p.read_text());x['version']='0.1.8';j(p,x);sub(K/'README.md','0.1.7','0.1.8')
for kind,base in [('plugin',K),('skill',T.parent)]:
 out=D/f'UAIX-Memory-Setup-{kind}-v0.1.8.zip'
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(base.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(base).as_posix())
 with zipfile.ZipFile(out) as z:assert z.testzip() is None
 (D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n')
 if kind=='skill':
  target=R/'downloads/uaix-memory-setup-skill-v0.1.8.zip';shutil.copyfile(out,target);target.with_suffix('.zip.sha256').write_text(sha(target)+'  '+target.name+'\n')
p=R/'memory-setup-distribution.json';x=json.loads(p.read_text());x['skill'].update(url='https://uaix.org/downloads/'+target.name,sha256=sha(target),bytes=target.stat().st_size,version='0.1.8');x['plugin']['candidateVersion']='0.1.8';x['agentOwnedSetup']['skillVersion']='0.1.8';x['publicGuidanceSnapshot'].update(release=V,snapshotSha256=sha(G/'snapshot.json'));j(p,x)
for n in ['agent-discovery.json','uaix-release.json','visitor-ai-digest.json','.well-known/uaix.json','docs/project-types/agent-memory-setup.html']:
 p=R/n;s=p.read_text().replace('0.1.7','0.1.8');p.write_text(s)
for n in ['agent-discovery.json','uaix-release.json']:
 p=R/n;x=json.loads(p.read_text());x['deployment_version']=V;x['memory_operations']['operations']=c['operations'];
 if n=='agent-discovery.json':x['agent_setup_entry']['version']='1.1.1'
 j(p,x)
report='docs/project-types/reports/additive-agent-types.html';(R/report).write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow,noarchive"><title>Additive agent types</title><h1>Additive agent types — {V}</h1><h2 id="lifecycle">Owner direction</h2><p>Add Agent Type extends one existing agent by one approved type, or no change if already present. Multiple types may coexist. Adding does not activate any type. Each individual work prompt selects exactly one active type for that assignment. Preserve other associations, actual permissions, protected records and configuration. Multi-Agent remains required. Create remains role-neutral. No new root or UAIX-generated project ZIP.</p><h2 id="verification">Verification</h2><p>See protected deployment evidence. No actual receiving-agent execution claimed.</p></html>\n')
for n in ['architecture','constraints','handoff-pattern','progress','index','test-plan']:
 p=R/f'.uai/{n}.uai';p.write_text(p.read_text().rstrip()+f'\n\n## Additive agent-type lifecycle ({V})\n\nAdd Agent Type extends the approved set one type per operation (existing identical association is a no-op). Multiple types coexist. No setup-time activation or permission union. Individual work prompt selects one active type per assignment, resolves approved revision and actual scope. Multi-Agent required; Create role-neutral. [Owner direction and evidence](../{report}#lifecycle).\n')
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['objective']='Verify additive one-at-a-time agent type extension and prompt-selected task activation alongside the four memory operations.';x['next_loop']['Feature/improvement focus']='Preserve existing type associations; verify one active approved type per individual work prompt, never a permission union.';x['provenance']['derived_from'].append(report);j(p,x)
# refresh release gate expected hashes for changed static files
old=R/'.uai/deployment'/B;shutil.copyfile(old/'verify-public-entry.py',P/'verify-public-entry.py');e=json.loads((old/'public-entry-expected.json').read_text());e['deployment']=V;del e['static']['/downloads/uaix-memory-setup-skill-v0.1.7.zip'];e['static']['/downloads/'+target.name]={}
for n in e['static']:
 p=R/n.lstrip('/');e['static'][n]={'bytes':p.stat().st_size,'sha256':sha(p)}
j(P/'public-entry-expected.json',e)
print(R)
