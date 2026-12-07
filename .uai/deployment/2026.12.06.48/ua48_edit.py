from pathlib import Path
import json,hashlib,re
R=Path('/tmp/ua48'); V='2026.12.06.48'
def read(n):return (R/n).read_text()
def write(n,s):(R/n).write_text(s)
def j(n,x):write(n,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(n):return hashlib.sha256((R/n).read_bytes()).hexdigest()
c=json.loads(read('memory-setup-contract.json'));e=c['agentEntry'];old=json.loads(json.dumps(e))
# Visible no-JS summary, plus fail-closed ambiguous public parameters. Unknown values never echoed.
n='.uaix-runtime/resources/views/tools/wizard.php';s=read(n)
needle="$publicSelection['agentInstruction']='If the user supplies"
pos=s.index(needle)
s=s[:pos]+'''// PHP collapses repeated keys and normalizes some names; detect ambiguity before interpreting defaults.
$publicKeys = array_merge(['memory','project','code'],array_column($operationContract['features'],'queryParameter'));
$seen = [];
foreach (explode('&', (string)($_SERVER['QUERY_STRING'] ?? '')) as $pair) {
    if ($pair === '') continue;
    $key = urldecode(explode('=', $pair, 2)[0]);
    if (in_array($key,$publicKeys,true)) {
        if (isset($seen[$key])) $publicSelection['invalidParameters'][]=$key;
        $seen[$key]=true;
    } elseif (in_array(preg_replace('/[ .].*$/','',$key),$publicKeys,true) || in_array(explode('[',$key,2)[0],$publicKeys,true)) {
        $publicSelection['invalidParameters'][]='ambiguous-public-key';
    }
}
$publicSelection['invalidParameters']=array_values(array_unique($publicSelection['invalidParameters']));
$publicSelection['selectionValid']=!$publicSelection['invalidParameters'];
''' +s[pos:]
s=s.replace("$agentGuidance .= '<script type=\"application/json\" data-agent-url-only-entry>'",'''$escAgent = static fn(string $value): string => htmlspecialchars($value, ENT_QUOTES, 'UTF-8');
// Keep the exact same selection visible to text-only readers that omit script contents.
$agentGuidance .= '<section data-agent-url-only-readable aria-label="Configured agent entry"><h2>Configured agent entry — Create</h2><p>' . $escAgent($publicSelection['agentInstruction']) . '</p><p><a href="'.$escAgent($publicSelection['guidanceUrl']).'">Read the complete receiving-agent instructions</a> · <a href="'.$escAgent($publicSelection['configurationUrl']).'">Public configuration contract</a></p><pre>'.$escAgent(json_encode($publicSelection,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES|JSON_THROW_ON_ERROR)).'</pre></section>';
$agentGuidance .= '<script type="application/json" data-agent-url-only-entry>' ''')
s=s.replace('deployment 2026.12.06.47','deployment '+V);write(n,s)
# Preserve the explicitly chosen custom role without putting a private label in the URL.
n='assets/js/ai-memory-setup-url-builder.js';s=read(n).replace('if(id&&id!=="__custom__")url.searchParams.set("role",id);','if(id)url.searchParams.set("role",id);')
s=s.replace('Create or normalize the selected project memory from actual work artifacts, not a presumed codebase.','Create project memory only after verifying setup is absent; if it already exists, preserve it and use authorized Update instead. Inspect actual work artifacts, not a presumed codebase.')
s=s.replace('Follow its selected configuration. Use https://uaix.org/agent-setup.txt','Follow its selected configuration. Read the exact supplied URL and its receiving-agent guidance; public selections are identical in both paths. Use https://uaix.org/agent-setup.txt')
s=s.replace('Use the selected operation and scope in this generated prompt, existing project context and authorized tools;','Honor the original URL public selections and any additional local task context in this optional prompt. Use existing project context and authorized tools;')
write(n,s)
n='.uaix-runtime/resources/views/tools/setup-builder.php';s=read(n).replace('deployment 2026.12.06.47','deployment '+V).replace('ai-memory-setup-url-builder.js?v=2026.12.06.47','ai-memory-setup-url-builder.js?v='+V);write(n,s)
# Clarify that explicit custom is a public sentinel; unsupported/duplicate values never delegate.
extra={
'add-agent-type':'Accept exactly one role query value: an ID in the public role catalog or the literal __custom__ (an explicitly requested custom type, not a role ID). For __custom__, obtain its actual definition from authorized local context; if absent, ask only for that missing definition. No role parameter delegates discovery. Invalid, duplicate or unknown values are a blocker, not permission to infer another role. Never transmit private role names or member IDs.',
'add-project-type':'Accept exactly one project query value from the public project catalog, including custom. For custom, recover the actual description from authorized local context; if absent, ask only for the missing description. No project parameter delegates discovery. Invalid, duplicate or unknown values are a blocker, not permission to infer another type.',
'update':'This URL requests repair of the existing memory only. It takes no public configuration overrides. Do not use query parameters to change existing settings; use the authorized local request and actual configuration.'}
for op,txt in extra.items():
 n='assets/agent-setup-guidance/'+op+'.txt';s=read(n);s=s.replace('\nOperation:', '\n'+txt+'\nOperation:',1) if '\nOperation:' in s else s.replace('\n\nApply only','\n\n'+txt+'\n\nApply only',1);write(n,s);c['workflows'][op].insert(0,txt)
n='agent-setup.txt';s=read(n);s=s.replace('OPERATION DISPATCH — six builder operations, no questionnaire','OPERATION DISPATCH — six builder operations, no questionnaire\nThe original configured URL is authoritative for public selections; read its visible or machine-readable selection digest without JavaScript. Invalid or repeated public parameters are a blocker; do not guess a default. A URL-only request can use authorized local context for private inputs. The optional prompt adds convenience and local context, not a new authority or different public configuration.');s=s.replace('role=<public role ID> or project=<public project type ID>','role=<public role ID or __custom__> or project=<public project type ID>');s=s.replace('Explicit extension requests take precedence','- Restore from Handoff: read-only startup from actual existing memory; read https://uaix.org/assets/agent-setup-guidance/open-project.txt.\n- Reinforce and Clean for Pre-Handoff: finish authorized work, integrate reports and verify handoff; read https://uaix.org/assets/agent-setup-guidance/finish-project.txt.\nExplicit extension requests take precedence');write(n,s)
policy='The exact original URL controls public selections in both paths. Read its visible or machine-readable digest without JavaScript. Reject invalid or repeated public parameters. The optional prompt can add local context but cannot override public selections. The public __custom__ role sentinel selects a custom type; private definition stays local. A material missing local input is a blocker, not a requirement to use the form or full prompt.'
e['policy'].insert(2,policy);c['workflows']['create'].insert(1,policy);c['urlOnlyEntry']['create']='Canonical configured Wizard URL; visible and machine-readable server-rendered selection and guidance digest.';c['urlOnlyEntry']['existing']='Operation-specific guidance URL; optional public role or project ID, including explicit __custom__ role sentinel.'
for op,u in e['operationGuidanceUrls'].items():e['operationGuidanceSha256'][op]=sha(u.removeprefix('https://uaix.org/'))
e['instructionSha256']=sha('agent-setup.txt');e['updateGuidanceSha256']=sha('assets/agent-setup-guidance/update.txt');j('memory-setup-contract.json',c)
# Synchronize mirrored discovery objects and any direct public hashes, without touching historical evidence.
for n in ['agent-discovery.json','visitor-ai-digest.json','uaix-release.json',*[p.relative_to(R).as_posix() for p in (R/'.well-known').glob('*.json')]]:
 x=json.loads(read(n)); changed=[False]
 def sync(o):
  if isinstance(o,dict):
   for k,v in list(o.items()):
    if k=='agent_setup_entry' and isinstance(v,dict) and v.get('format')==e['format']:o[k]=e;changed[0]=True
    elif k=='deployment_version' and v=='2026.12.06.47':o[k]=V;changed[0]=True
    elif isinstance(v,str) and v in [old['instructionSha256'],*old['operationGuidanceSha256'].values()]:
     for op,h in old['operationGuidanceSha256'].items():
      if v==h:o[k]=e['operationGuidanceSha256'][op];changed[0]=True;break
    else:sync(v)
  elif isinstance(o,list):
   for v in o:sync(v)
 sync(x)
 if changed[0]:j(n,x)
# Update actual asset fingerprints; do not alter upstream provenance.
n='assets/asset-manifest.json';x=json.loads(read(n));x['deployment_patch']=V
for en in x['entries']:
 for o in en.get('outputs',[]):
  u=o.get('public_url');p=R/u.lstrip('/') if u else None
  if p and p.is_file() and o.get('sha256') and sha(u.lstrip('/'))!=o['sha256']:
   assert u=='/assets/js/ai-memory-setup-url-builder.js',u;o.update(bytes=p.stat().st_size,sha256=sha(u.lstrip('/')),transformation='URL-only public selection parity overlay; upstream provenance retained')
j(n,x)
# Update existing private project memory, preserve protected records unchanged.
for n,line in [('.uai/progress.uai','URL-only parity audit: six operations retained; visible server-rendered Create digest, duplicate-public-key rejection, and explicit custom-role sentinel added. Independent agent acceptance remains blocked until actual external agents can execute the fixtures.'),('.uai/test-plan.uai','URL-only acceptance: compare exact original URL public selections and optional prompt, verify visible/JSON parity, reject ambiguous selectors, test local report/Loops/restore fixtures, and require independent receiving-agent runs before claiming end-to-end execution.')]:
 s=read(n);write(n,s.rstrip()+'\n\n- '+line+'\n')
