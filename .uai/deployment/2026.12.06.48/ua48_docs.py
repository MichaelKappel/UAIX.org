from pathlib import Path
import json,hashlib
R=Path('/tmp/ua48');c=json.loads((R/'memory-setup-contract.json').read_text());e=c['agentEntry']
for n in ['llms.txt','llms-full.txt']:
 p=R/n;s=p.read_text().replace('## Four memory operations','## Six memory operations').replace('This is not a fifth setup operation.','Individual work is not a setup operation.').replace('— copy either prompt.','— opens the corresponding operation in the unified builder; copy its URL alone or optional full prompt.');nxt='- Update / Maintenance: https://uaix.org/en-us/tools/ai-memory-setup-url-builder/?operation=update';s=s.replace(nxt,nxt+'\n- Restore from Handoff: https://uaix.org/en-us/tools/ai-memory-setup-url-builder/?operation=restore-from-handoff\n- Reinforce and Clean for Pre-Handoff: https://uaix.org/en-us/tools/ai-memory-setup-url-builder/?operation=reinforce-and-clean-for-pre-handoff');s=s.replace('Technical reference for generated prompts:', 'Technical reference for both URL-only and full-prompt paths:');p.write_text(s)
p=R/'docs/project-types/agent-memory-setup.html';s=p.read_text().replace('<h2 id="connect">Connect an agent</h2><p>Use the public MCP setup-only endpoint','<h2 id="connect">Optional MCP connection</h2><p>No connection or installation is required for the URL-only or full-prompt path. For clients that choose MCP, use the public MCP setup-only endpoint').replace('Create and Update share a URL; no mode query parameter.','The canonical stored configuration URL has no operation parameter. Create uses the configured Wizard URL; existing-project operations use their own guidance URLs and preserve stored configuration.').replace('Return Create or Update receiving-agent procedure','Return any of the six receiving-agent procedures').replace('Four memory operations','Six memory operations').replace('Repair and refresh existing memory.</li></ul>','Repair and refresh existing memory.</li><li><a href="/en-us/tools/ai-memory-setup-url-builder/?operation=restore-from-handoff">Restore from Handoff</a> — Read-only recovery of existing project memory.</li><li><a href="/en-us/tools/ai-memory-setup-url-builder/?operation=reinforce-and-clean-for-pre-handoff">Reinforce and Clean for Pre-Handoff</a> — Integrate reports, clean and verify the existing project.</li></ul>').replace('Keep or change defaults and copy the generated prompt; reference instructions are included automatically.','Keep or change defaults and copy the configured URL alone or the optional full prompt; both resolve the same public selections. Private text remains local and may be supplied directly in the agent conversation.');p.write_text(s)
p=R/'agent-setup.txt';s=p.read_text().replace('not a fifth setup operation','not a setup operation');p.write_text(s)
# Explicit entry statement on each handoff guide; preserve all operational rules.
for op,stem in [('restore-from-handoff','open-project'),('reinforce-and-clean-for-pre-handoff','finish-project')]:
 p=R/f'assets/agent-setup-guidance/{stem}.txt';s=p.read_text();a,b=s.split('\n',1);s=a+'\n\nURL-only entry: this operation URL is sufficient when supplied as the authorized task. The full prompt is optional. No additional form, JavaScript, MCP or configuration override is needed. Recover the actual existing project and settings locally. Reading or explaining this URL alone does not authorize file changes.\n'+b;p.write_text(s);c['workflows'][op]=[s.strip()]
e['policy']=[p.replace('not a fifth setup operation','not a setup operation') for p in e['policy']]
for op,u in e['operationGuidanceUrls'].items():e['operationGuidanceSha256'][op]=hashlib.sha256((R/u.removeprefix('https://uaix.org/')).read_bytes()).hexdigest()
e['instructionSha256']=e['operationGuidanceSha256']['create'];e['updateGuidanceSha256']=e['operationGuidanceSha256']['update']
# Handoff index carries its own hashes; update wherever the exact old digest occurs.
old=json.loads((R/'memory-setup-contract.json').read_text())['agentEntry'];hashmap={v:e['operationGuidanceSha256'][k] for k,v in old['operationGuidanceSha256'].items()};
def sync(o):
 if isinstance(o,dict):return {k:sync(v) for k,v in o.items()}
 if isinstance(o,list):return [sync(v) for v in o]
 return hashmap.get(o,o) if isinstance(o,str) else o
c=sync(c);e=c['agentEntry'];(R/'memory-setup-contract.json').write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n')
for n in ['session-handoff-prompts.json','agent-discovery.json','visitor-ai-digest.json','uaix-release.json',*[p.relative_to(R).as_posix() for p in (R/'.well-known').glob('*.json')]]:
 p=R/n;x=json.loads(p.read_text());y=sync(x)
 if 'agent_setup_entry' in y:y['agent_setup_entry']=e
 if x!=y:p.write_text(json.dumps(y,ensure_ascii=False,indent=2)+'\n')
