from pathlib import Path
import hashlib,json,zipfile,shutil
R=Path('/tmp/uaix49'); D=Path('/mnt/data'); V='2026.12.06.49'; B='2026.12.06.48'; P=R/'.uai/deployment'/V; C=R/'.uaix-runtime/content'; T=C/'runtime'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def enc(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).encode()
def info(p):return {'sha256':sha(p),'bytes':p.stat().st_size}
changes={'en-US':('Public tools, configured URLs,','Public tools are free to use. Configured URLs,'),'fr-FR':('Les outils publics, URL configurées,','Les outils publics sont gratuits à utiliser. Les URL configurées,'),'es-ES':('Las herramientas públicas, URL configuradas,','El uso de las herramientas públicas es gratuito. Las URL configuradas,'),'zh-CN':('公开工具、配置后的 URL、','公开工具可免费使用。配置后的 URL、')}
id='page:governance/policy-and-security';path=id[5:]
def change(s,loc):a,b=changes[loc];assert s.count(a)==1;return s.replace(a,b)
def write_index(p,x):x['payload_sha256']=hashlib.sha256(enc(x['payload'])).hexdigest();p.write_bytes(enc(x)+b'\n')
def replace_record(entry,content,field):
 old=T/entry['file'];x=load(old);x['record'][field]=content;data=enc(x)+b'\n';h=hashlib.sha256(data).hexdigest();new=old.with_name(h+'.json');new.write_bytes(data);old.unlink();entry.update(file=new.relative_to(T).as_posix(),**info(new))
canonical=C/'en-US/content.json';x=load(canonical);rec=next(z for z in x['records'] if z['id']==id);rec['html']=change(rec['html'],'en-US');j(canonical,x)
p=T/'content/index.json';x=load(p);x['payload']['source'].update(info(canonical));replace_record(x['payload']['records'][path],rec['html'],'html');write_index(p,x)
for loc in changes:
 p=C/'locales'/f'{loc}.json';x=load(p);r=x['content'][id];r['content']=change(r['content'],loc);j(p,x)
 ip=T/'locales'/loc/'index.json';y=load(ip);y['payload']['source'].update(info(p));replace_record(y['payload']['records'][id],r['content'],'content');write_index(ip,y)
m=T/'manifest.json';x=load(m);x['source']['content'].update(info(canonical));
for loc in changes:x['source']['locales'][loc].update(info(C/'locales'/f'{loc}.json'))
x['files']={p.relative_to(T).as_posix():info(p) for p in sorted(T.rglob('*')) if p.is_file() and p!=m};x['managed_file_count']=len(x['files']);j(m,x)
p=R/'uaix-release.json';x=load(p);x['deployment_archive']=f'UAIX.org-v{V}-root-deployment.zip';x['licensing']['licenseSha256']=sha(R/'LICENSE.txt');x['licensing']['policySha256']=sha(R/'license-policy.json');j(p,x)
# Document no independently executed sessions and all blocked required gates, explicitly distinguish observed stale public retrieval from byte-level comparison.
ops=load(R/'memory-setup-contract.json')['operations'];evidence={'baseline':B,'candidate':V,'retrievedPublicBuilder':{'url':'https://uaix.org/en-us/tools/ai-memory-setup-url-builder/','observedDeploymentLabel':'2026.12.06.39','observedOperationCount':4,'status':'FAIL','qualification':'Web text retrieval on 2026-12-07 reported older visible content; crawler/cache may differ from origin. Exact origin bytes could not be verified.'},'retrievedPublicAgentEntry':{'url':'https://uaix.org/agent-setup.txt','observedContract':'1.1.5, four operations','status':'FAIL','qualification':'Retrieved text does not match six-operation baseline; origin bytes not available.'},'productionExactBytes':{'status':'BLOCKED','reason':'Web text retrieval not byte-preserving; machine contract/direct handoff guidance not retrievable, container DNS failed. No authorized deployment access.'},'independentHosts':{'status':'BLOCKED','reason':'No independently callable AI-model execution host with fresh authorized synthetic project workspaces. No credentials or agent execution interface; no autonomous sessions performed.'},'operations':[]}
for o in ops:
 evidence['operations'].append({'id':o['id'],'localHttpGuidanceHash':'PASS','localDeterministicUrlPromptParity':'PASS','independentUrlOnlyAgent':'BLOCKED','independentFullPromptAgent':'BLOCKED','actualAutonomousFileOutcome':'BLOCKED','actualSemanticParity':'BLOCKED','protectedConfigAndSourceHashes':'BLOCKED','actualAgentLoopsOutcome':'BLOCKED' if o['id'] in ('create','update','restore-from-handoff','reinforce-and-clean-for-pre-handoff') else 'NOT APPLICABLE','actualRoleAssociationAndRepeatNoOp':'BLOCKED' if o['id']=='add-agent-type' else ('BLOCKED' if o['id']=='add-project-type' else 'NOT APPLICABLE'),'actualReportIntegration':'BLOCKED' if o['id'] in ('update','reinforce-and-clean-for-pre-handoff') else 'NOT APPLICABLE','actualPreHandoffZip':'BLOCKED' if o['id']=='reinforce-and-clean-for-pre-handoff' else 'NOT APPLICABLE','actualFreshReadOnlyRestore':'BLOCKED' if o['id'] in ('restore-from-handoff','reinforce-and-clean-for-pre-handoff') else 'NOT APPLICABLE'})
j(P/'independent-acceptance-status.json',evidence)
(P/'INDEPENDENT-AGENT-ACCEPTANCE.md').write_text((R/'.uai/deployment'/B/'INDEPENDENT-AGENT-ACCEPTANCE.md').read_text().replace('Status: BLOCKED,','Status: BLOCKED (continued in '+V+'),').replace('Use `synthetic-generated-cases.json`','Use `../2026.12.06.48/synthetic-generated-cases.json`')+'\n## Current observation\n\nPublic web retrieval showed deployment 2026.12.06.39 and four operations; agent-setup.txt also described four operations. These retrieved representations fail current six-operation expectations; cache/origin differences are possible. Raw production hash verification is blocked. Stage the current release, then run the procedure. See `independent-acceptance-status.json` for per-operation evidence and blockers.\n')
shutil.copyfile(__file__,P/'ua49_finalize.py')
