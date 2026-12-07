from pathlib import Path
import json,hashlib,re
R=Path('/tmp/ua47'); V='2026.12.06.47'; B='https://uaix.org/en-us/tools/ai-memory-setup-url-builder/'
def read(n):return (R/n).read_text()
def write(n,s):(R/n).write_text(s)
def j(n,x):write(n,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(n):return hashlib.sha256((R/n).read_bytes()).hexdigest()
contract=json.loads(read('memory-setup-contract.json')); entry=contract['agentEntry']; oldhash={n:sha(n) for n in ['agent-setup.txt','assets/agent-setup-guidance/update.txt','assets/agent-setup-guidance/add-agent-type.txt','assets/agent-setup-guidance/add-project-type.txt']}
ops=[('restore-from-handoff','Restore from Handoff','Recover existing project memory in a fresh chat or agent; read-only pickup until further work is authorized.','open-project'),('reinforce-and-clean-for-pre-handoff','Reinforce and Clean for Pre-Handoff','Integrate reports, clean and verify existing project memory before handoff.','finish-project')]
for id,label,desc,stem in ops:
 url='https://uaix.org/assets/agent-setup-guidance/'+stem+'.txt';contract['operations'].append(dict(id=id,label=label,description=desc,guidanceUrl=url,requiresExistingProject=True,requiresEnabledMultiAgent=False,operationKind='session-handoff'));contract['workflows'][id]=[read('assets/agent-setup-guidance/'+stem+'.txt').strip()];entry['operationGuidanceUrls'][id]=url;entry['operationGuidanceSha256'][id]=sha('assets/agent-setup-guidance/'+stem+'.txt')
policy='The configured URL alone is a complete agent entry for its operation; the full prompt is optional. Read the exact supplied URL and honor its public configuration values; resolve only delegated choices from local evidence. No extra prompt, form, JavaScript or MCP is required by the receiving agent. A request to read or explain a URL is not authorization to modify files. Private names, custom descriptions and task notes must stay in local context or the optional full prompt, never in a URL.'
s=read('agent-setup.txt');s=re.sub(r'REFERENCE ONLY\..*?actual file work\.', 'ENTRY CONTRACT. Review the form at '+B+' and copy either the configured URL alone or the optional full prompt. '+policy,s,count=1);s=s.replace('SESSION HANDOFF (not setup operations):','SESSION HANDOFF (available in the same builder; not configuration changes):').replace('Copyable prompts: https://uaix.org/docs/project-types/session-handoff-prompts.html.','Choose Restore from Handoff or Reinforce and Clean for Pre-Handoff in the same builder.').replace('four operations, no questionnaire','six builder operations, no questionnaire').replace('1. If the user has supplied a generated setup prompt, execute that selected operation and scope using existing project context and authorized tools. Do not ask for known information or require a starter ZIP. If sent only this reference for new setup prompt generation, direct the user to the setup prompt form; do not substitute this reference for a generated prompt. Reading this reference alone does not authorize file changes.','1. '+policy).replace('These are the visible form defaults; respect the states in the generated prompt.','These are the visible form defaults; respect the states encoded in the supplied URL or generated prompt.').replace('Create, add-agent-type, add-project-type and Update are workflow intent, never parameters of the persisted canonical Wizard URL.','All six builder operations are workflow intent, never parameters of the persisted canonical Wizard URL.').replace('A manual builder operation parameter selects the interface only.','A manual builder operation parameter selects the interface only. For Add agent type and Add project type, the generated operation guidance URL may contain role=<public role ID> or project=<public project type ID>; absent values delegate discovery. Never persist these operation URLs as the canonical configuration.');write('agent-setup.txt',s)
for n,param in [('update',''),('add-agent-type','role'),('add-project-type','project')]:
 p='assets/agent-setup-guidance/'+n+'.txt';s=read(p);s=s.replace('This is technical reference guidance for the corresponding generated setup prompt, not an alternative prompt.','This operation URL is sufficient by itself; the full generated prompt is optional.').replace('This is technical reference guidance for the generated Update / Maintenance prompt;','This operation URL is sufficient by itself; the full generated prompt is optional;');s=s.split('\n',1)[0]+'\n\nURL-only entry: '+policy+((' Read the '+param+' query parameter on the original supplied URL as the requested public catalog ID; if absent, identify the requested type from authorized local context. Never infer approval for an ambiguous addition.') if param else ' No private repair notes are encoded in the URL; absent a more specific local request, perform the normal full health check.')+'\n'+s.split('\n',1)[1];write(p,s)
entry['policy'][0]=entry['policy'][0].replace('Explicit session close or fresh pickup uses sessionHandoff prompts, not setup; opening alone is read-only.','Explicit session close or fresh pickup uses the two handoff operations in this builder; opening alone is read-only.')
entry['policy'][1]=policy;entry['policy'][5]=entry['policy'][5].replace('in the generated prompt','in the supplied URL or generated prompt');entry.update(referenceOnly=False,requiresHumanFormSelection=False,urlOnlySupported=True,fullPromptOptional=True,requiresAdditionalHumanFormAfterGeneratedPrompt=False)
contract['workflows']['create'][0]=policy+' Identify authorized destination and actual project purpose, artifact and code scope. Inspect existing instructions and root .uai locally. If present, use Update, not Create.'
contract['workflows']['create'][1]=contract['workflows']['create'][1].replace('generated prompt selections','URL or generated prompt selections')
entry['instructionSha256']=sha('agent-setup.txt');entry['updateGuidanceSha256']=sha('assets/agent-setup-guidance/update.txt')
for id in ['create','update','add-agent-type','add-project-type']:entry['operationGuidanceSha256'][id]=sha('agent-setup.txt' if id=='create' else 'assets/agent-setup-guidance/'+id+'.txt')
contract['urlOnlyEntry']={'supported':True,'fullPromptOptional':True,'create':'Canonical configured Wizard URL; server-rendered selection and guidance digest.','existing':'Operation-specific guidance URL; optional public role or project ID.','privateInputs':'Only local conversation or optional full prompt; never URL.','handoff':'Use existing approved configuration. No new configuration or upload.'}
sh=json.loads(read('session-handoff-prompts.json'));sh['builderUrl']=B;sh['notSetupOperations']=True
for p,(id,label,desc,stem) in zip(sh['prompts'],reversed(ops)):
 p['builderOperation']=id;p['builderUrl']=B+'?operation='+id;p['label']=label
entry['sessionHandoff']=sh;j('session-handoff-prompts.json',sh);j('memory-setup-contract.json',contract)
# Form: visible standalone URL and prompt for all operations, no separate competing prompt.
p='.uaix-runtime/resources/views/tools/setup-builder.php';s=read(p)
translations={
'en-us':('Review the form and keep or change its defaults. Give your AI agent the generated URL alone, or copy the optional full prompt with the same URL and detailed instructions.','Only the URL is required. Private notes, custom descriptions or agent names are included only in the optional prompt; give those separately in your agent conversation if needed.'),
'fr-fr':('Vérifiez le formulaire et ses valeurs par défaut. Donnez uniquement l’URL générée à votre agent IA, ou copiez le prompt complet facultatif avec la même URL et les instructions.','Seule l’URL est nécessaire. Les notes privées, descriptions et noms restent dans le prompt facultatif ou votre conversation.'),
'es-es':('Revisa el formulario y sus valores predeterminados. Envía solo la URL generada a tu agente de IA, o copia el prompt completo opcional con la misma URL e instrucciones.','Solo se requiere la URL. Las notas privadas, descripciones y nombres van únicamente en el prompt opcional o tu conversación.'),
'zh-cn':('请查看表单并保留或修改默认选项。只需将生成的网址交给 AI 代理，也可复制包含同一网址和详细说明的可选完整提示词。','只需网址。私密备注、自定义描述和代理名称仅在可选提示词或您的代理对话中提供。')}
for loc,(a,b) in translations.items():
 pattern=r"('"+loc+r"' => \[)'[^']*', ('[^']*'), '[^']*'\]"
 # existing French uses curly apostrophe only
 s,n=re.subn(pattern,lambda m:m[1]+"'"+a+"', "+m[2]+", '"+b+"']",s,count=1);assert n,loc
start=s.index('        <div data-project-gated-controls hidden inert>');end=s.index('        </div>\n    </div>\n</section>',start)
s=s[:start]+'''        <p data-handoff-only hidden class="uaix-memory-wizard__hint"><?= $text('Use the attached project handoff or authorized workspace. Recover its existing settings; no new project configuration is needed.') ?></p>
        <div data-project-gated-controls hidden inert>
        <label class="uaix-memory-wizard__setup-url-output">
            <span><?= $text('Agent setup URL') ?></span>
            <input type="url" readonly data-memory-setup-url value="">
            <small><?= Escaper::html($flow[2]) ?></small>
        </label>
        <div class="uaix-memory-setup-url-builder__actions">
            <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-url disabled><?= $slabel(31) ?></button>
            <span aria-live="polite" data-memory-setup-url-status></span>
        </div>
        <label class="uaix-memory-setup-url-builder__prompt-output">
            <span><?= $text('Tailored agent prompt') ?> (<?= $text('optional') ?>)</span>
            <textarea readonly rows="24" wrap="soft" spellcheck="false" data-memory-setup-prompt></textarea>
        </label>
        <div class="uaix-memory-setup-url-builder__actions">
            <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-prompt disabled><?= $text('Copy prompt') ?></button>
            <span aria-live="polite" data-memory-setup-prompt-status></span>
        </div>
        <details class="uaix-memory-wizard__hint" data-setup-url-reference>
            <summary><?= $text('Advanced wizard') ?></summary>
            <a class="uaix-memory-setup-url-builder__open" data-memory-open-wizard aria-disabled="true"><?= $text('Open configured wizard') ?></a>
        </details>
'''+s[end:];s=s.replace('2026.12.06.46',V);write(p,s)
p='assets/js/ai-memory-setup-url-builder.js';s=read(p);s=s.replace('as technical references, not alternative prompts or permission to override selections','as technical references for both the URL-only and optional full-prompt paths, not permission to override selections');s=s.replace('    const currentUrl = () => existing() ? (isUpdate()?updateEntryUrl(options):operation().guidanceUrl) : buildWizardUrl(root, options);\n    const currentPrompt = url => existing() ? (isUpdate()?buildExistingUpdatePrompt(root, options, url):extensionPrompt(url)) : buildAgentPrompt(root, options, url);','''    const isHandoff = () => !!(operation() && operation().operationKind === "session-handoff");
    function currentUrl() {
      if (!existing()) return buildWizardUrl(root, options);
      const url = new URL(operation().guidanceUrl);
      if (mode()==="add-agent-type") {const id=addAgent.querySelector("[data-add-agent-role]").value;if(id&&id!=="__custom__")url.searchParams.set("role",id);}
      if (mode()==="add-project-type") {const id=addProject.querySelector("[data-add-project-type]").value;if(id)url.searchParams.set("project",id);}
      return url.toString();
    }
    function currentPrompt(url) {
      if (!existing()) return buildAgentPrompt(root, options, url);
      if (isHandoff()) return [operation().label+". Read "+url+". Use the existing authorized project or supplied handoff; preserve its approved configuration.", ...options.agent_operations.workflows[mode()]].join("\\n\\n");
      return isUpdate()?buildExistingUpdatePrompt(root, options, url):extensionPrompt(url);
    }''');s=s.replace('        if (openLink) openLink.hidden=updating;','        const handoff = root.querySelector("[data-handoff-only]"); if(handoff)handoff.hidden=!isHandoff();\n        if (openLink) openLink.hidden=updating;');s=s.replace('if (["create","update","add-agent-type","add-project-type"].includes(requestedOperation))','if ((options.agent_operations.entries || []).some(op=>op.id===requestedOperation))');s=s.replace('status.textContent = root.getAttribute("data-copy-failed") || "Copy unavailable";','status.textContent = root.getAttribute("data-copy-failed") || "Copy unavailable";\n            if(output){output.focus();output.select();}');write(p,s)
# Server-rendered Create URL contract, readable without client-side JS. Only whitelisted selections.
p='.uaix-runtime/resources/views/tools/wizard.php';s=read(p);s=s.replace('Review the configuration in the setup prompt form and copy its generated prompt for your agent.','A configured Wizard URL alone is sufficient for an AI agent. Review the form before copying its URL or optional full prompt.');needle='$draftPreviewMarkup =';idx=s.index(needle);s=s[:idx]+'''$publicSelection = ['operation'=>'create','urlOnlySupported'=>true,'fullPromptOptional'=>true,'guidanceUrl'=>$operationContract['agentEntry']['instructionsUrl'],'configurationUrl'=>'https://uaix.org/memory-setup-contract.json','memory'=>'none','features'=>[],'projectTypes'=>[],'codeScope'=>null,'locale'=>$tag,'invalidParameters'=>[]];
foreach ($operationContract['memoryOptions'] as $m) { if (isset($_GET['memory']) && $_GET['memory']===$m['queryValue']) $publicSelection['memory']=$m['id']; }
if (isset($_GET['memory']) && !in_array($_GET['memory'],array_column($operationContract['memoryOptions'],'queryValue'),true)) $publicSelection['invalidParameters'][]='memory';
foreach ($operationContract['features'] as $f) { $key=$f['queryParameter']; $val=$_GET[$key]??($f['default']?'1':'0'); if (!in_array($val,['0','1'],true)) $publicSelection['invalidParameters'][]=$key; $publicSelection['features'][$f['id']]=$val==='1'; }
if ($publicSelection['features']['persona-safety-overlay']&&!$publicSelection['features']['advanced-persona']) $publicSelection['invalidParameters'][]='persona-safety-overlay';
if (isset($_GET['project'])) { $ids=is_string($_GET['project'])?explode(',',$_GET['project']):[]; if (!$ids||array_diff($ids,$operationContract['projectTypeIds'])||count(array_unique($ids))!==count($ids)) $publicSelection['invalidParameters'][]='project'; else $publicSelection['projectTypes']=$ids; }
if ($publicSelection['projectTypes']) { $code=$_GET['code']??'auto'; if(in_array($code,['auto','yes','no'],true)) $publicSelection['codeScope']=$code; else $publicSelection['invalidParameters'][]='code'; } elseif(isset($_GET['code'])) $publicSelection['invalidParameters'][]='code';
$publicSelection['agentInstruction']='If the user supplies this URL for memory setup, read the guidance and honor these public selections. Stop or reconcile invalid parameters and conflicting existing configuration; do not silently reset existing settings. Resolve delegated choices from local evidence. No full prompt, browser form, JavaScript, MCP or UAIX-generated ZIP is required. The URL is not permission to exceed the authorized scope.';
$agentGuidance .= '<script type="application/json" data-agent-url-only-entry>'.json_encode($publicSelection,JSON_HEX_TAG|JSON_HEX_AMP|JSON_HEX_APOS|JSON_HEX_QUOT|JSON_THROW_ON_ERROR).'</script>';
'''+s[idx:];s=s.replace('2026.12.06.46',V);write(p,s)
# public discovery and legacy handoff navigation
for n in ['agent-discovery.json','visitor-ai-digest.json','.well-known/uaix.json']:
 x=json.loads(read(n));x['agent_setup_entry']=entry;x['memory_operations']['operations']=contract['operations'];x['memory_operations']['urlOnlySupported']=True;x['memory_operations']['fullPromptOptional']=True;x['session_handoff']=sh
 if 'setup_builder_ux' in x:x['setup_builder_ux'].update(urlOnlySupported=True,fullPromptOptional=True,referenceOnlyGuidance=False,status='One form; six intents; visible URL and optional full prompt.')
 if 'deployment_version' in x:x['deployment_version']=V
 j(n,x)
for n in ['llms.txt','llms-full.txt']:
 s=read(n).replace('review the form and copy the generated prompt, including its selected configuration and instructions.','review the form and copy the configured URL alone or optional full prompt with selected configuration and instructions.').replace('## Project handoff prompts (not setup operations)','## Project handoff operations (same builder; not configuration changes)').replace('https://uaix.org/docs/project-types/session-handoff-prompts.html#finish-project',B+'?operation=reinforce-and-clean-for-pre-handoff').replace('https://uaix.org/docs/project-types/session-handoff-prompts.html#open-project',B+'?operation=restore-from-handoff');write(n,s)
p='docs/project-types/agent-memory-setup.html';s=read(p).replace('For all four setup operations','For all six builder operations').replace('then copy the generated prompt','then copy the configured URL alone or optional full prompt').replace('copy the generated repair prompt','copy the repair URL alone or optional full prompt');write(p,s)
p='docs/project-types/session-handoff-prompts.html';write(p,'<!doctype html><html lang="en"><meta charset="utf-8"><title>Project handoff — UAIX</title><meta name="viewport" content="width=device-width,initial-scale=1"><main><h1>Project handoff</h1><p>Both handoff operations are now in the <a href="'+B+'">AI Memory Setup URL Builder</a>. Review the operation and copy its URL alone or optional full prompt.</p><p id="open-project"><a href="'+B+'?operation=restore-from-handoff">Restore from Handoff</a></p><p id="finish-project"><a href="'+B+'?operation=reinforce-and-clean-for-pre-handoff">Reinforce and Clean for Pre-Handoff</a></p></main></html>\n')
p='.uaix-runtime/resources/views/pages/home.php';s=read(p).replace('/docs/project-types/session-handoff-prompts.html#finish-project','/en-us/tools/ai-memory-setup-url-builder/?operation=reinforce-and-clean-for-pre-handoff').replace('/docs/project-types/session-handoff-prompts.html#open-project','/en-us/tools/ai-memory-setup-url-builder/?operation=restore-from-handoff').replace('>Finish and verify project<','>Reinforce and Clean for Pre-Handoff<').replace('>Open and resume project<','>Restore from Handoff<');write(p,s)
p='.uaix-runtime/app/Http/PublicSetup.php';s=read(p).replace('Human setup prompts:', 'Human setup URL and optional full prompt:');write(p,s)
# Exact owner-authorized Totem addition, leave other anchors untouched.
p='.uai/totem.uai';s=read(p);needle='- File Handoff is reviewed chat pickup';i=s.index(needle);s=s[:i]+'''- The homepage promise is a protected product requirement: the user must be able to give an AI agent only the configured URL. Every intent in the AI Memory Setup URL Builder must always expose its own visible, independently copyable, functional agent URL field and an optional full prompt containing that same URL and detailed instructions. Review or keep the form defaults (Loops on for new setup); do not require the full prompt, a second form, JavaScript or MCP from the receiving agent. Never hide the URL behind a prompt or present competing generic prompts. Keep private context out of URLs; it may be supplied separately in the agent conversation or optional full prompt.
- Agent prompt intent must contain Create, Add agent type to agent, Add project type to project, Update / Maintenance, Restore from Handoff, and Reinforce and Clean for Pre-Handoff in one form. Show only relevant configuration controls for each intent while keeping both outputs available. Restore and pre-handoff preserve the existing reviewed configuration and protected anchors; restore is read-only until further work is authorized.
'''+s[i:];write(p,s)
# Align active memory, replace last release's contradictory policy block.
rule='The setup form is the single human prompt generator for six intents. Each always exposes an independently copyable configured URL (sufficient by itself) and an optional full prompt containing the same URL. No competing generic prompts. New Create defaults to project discovery, active memory only, Loops on; existing operations preserve reviewed configuration. Handoff uses existing project evidence, not Create settings. Private free text stays local or in the optional prompt, never in URLs.'
for n in ['architecture','constraints','test-plan','index','report-synthesis']:
 p='.uai/'+n+'.uai';s=read(p);s=re.sub(r'## Setup form authority\n\n[^\n]+', '## Setup form authority\n\n'+rule+' [Setup form authority](../docs/project-types/reports/setup-form-authority.html#implementation).',s);write(p,s)
p='.uai/progress.uai';s=read(p);s=re.sub(r'## Current priority\n\n.*?(?=\n## Current Memory State)','## Current priority\n\n'+rule+' Verify staged delivery and independent receiving-agent execution.\n',s,flags=re.S);write(p,s)
p='.uai/short-term-memory.uai';s=read(p).replace('deployment/2026.12.06.46/README-DEPLOYMENT.human','deployment/'+V+'/README-DEPLOYMENT.human');s=re.sub(r'Current change: single form-generated setup prompt.*','Current change: '+rule,s);write(p,s)
p='.uai/next-recursive-prompt.uai';x=json.loads(read(p));x['next_loop']['Code/source changes'][0]='Verify six builder operations in staged delivery, both copy actions and URL-only execution versus optional full prompt, including privacy of local text and preserved existing settings.';j(p,x)
# Update release and report.
p='uaix-release.json';x=json.loads(read(p));x.update(deployment_version=V,deployment_archive=f'UAIX.org-v{V}-root-deployment.zip');x['setup_builder_ux'].update(status=rule,urlOnlySupported=True,fullPromptOptional=True,referenceOnlyGuidance=False);j(p,x)
write('docs/project-types/reports/setup-form-authority.html','<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>Setup form authority</title><h1>Setup form authority</h1><h2 id="implementation">Implementation</h2><p>'+rule+'</p><h2 id="verification">Verification</h2><p>See private deployment '+V+' verification records. Independent receiving-agent and production acceptance remain pending.</p></html>\n')
