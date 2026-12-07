from pathlib import Path
import json,re
R=Path('/tmp/uaix46'); V='2026.12.06.46'
def edit(p, f):
 p=R/p;s=p.read_text();n=f(s);assert s!=n,p;p.write_text(n)
def replace(p,a,b):
 def f(s): assert a in s,(p,a);return s.replace(a,b)
 edit(p,f)
p='.uaix-runtime/resources/views/tools/setup-builder.php'
def form(s):
 a=s.index('    <?php\n    $agentEntryLabels');b=s.index('    <div class="uaix-memory-wizard__setup-url-composer"',a)
 s=s[:a]+'''    <?php
    $flowLabels = [
        'en-us' => ['Review the form, keep or change the defaults, then copy the generated prompt into your AI agent. The prompt includes the correct UAIX links and instructions for your selections.', 'Create defaults: let the agent identify the project, active memory only, Loops on, other behaviors off. Loops completes each reviewed cycle and proposes one bounded next action and a standalone next prompt for your approval; it does not run in the background. Turn Loops off for deliberately one-shot work.', 'The configured URL is a reference included in the generated prompt. Copy the prompt to give your agent the complete instructions.'],
        'fr-fr' => ['Vérifiez le formulaire, conservez ou modifiez les valeurs par défaut, puis copiez le prompt généré dans votre agent IA. Il contient les liens et instructions adaptés.', 'Par défaut : identification du projet par l’agent, mémoire active uniquement, boucles activées, autres options désactivées. Les boucles proposent une prochaine action limitée et un prompt à approuver, sans exécution en arrière-plan. Désactivez-les pour une tâche unique.', 'Cette URL de configuration est incluse dans le prompt généré. Copiez le prompt complet pour votre agent.'],
        'es-es' => ['Revisa el formulario, conserva o cambia los valores predeterminados y copia el prompt generado en tu agente de IA. Incluye los enlaces e instrucciones correspondientes.', 'Por defecto: el agente identifica el proyecto, solo memoria activa, bucles activados y las demás opciones desactivadas. Los bucles proponen una acción limitada y un siguiente prompt para tu aprobación, sin ejecución en segundo plano. Desactívalos para una tarea única.', 'La URL de configuración está incluida en el prompt generado. Copia el prompt completo para tu agente.'],
        'zh-cn' => ['请查看表单，保留或修改默认选项，然后将生成的提示词复制到 AI 代理。提示词包含与所选选项对应的链接和说明。', '默认：由代理识别项目、仅活动记忆、启用循环、其他选项关闭。循环在每个审核周期后提出一个有限的下一步操作和待批准的独立提示词，不会在后台运行。单次任务可关闭循环。', '配置网址已包含在生成的提示词中。请将完整提示词复制给代理。'],
    ];
    $flow = $flowLabels[strtolower((string) ($locale->tag ?? 'en-us'))] ?? $flowLabels['en-us'];
    ?>
    <p class="uaix-memory-wizard__hint" data-setup-form-flow><?= Escaper::html($flow[0]) ?></p>
'''+s[b:]
 s=s.replace('<div data-create-only>','<div data-create-only>\n        <p class="uaix-memory-wizard__hint" data-setup-defaults><?= Escaper::html($flow[1]) ?></p>')
 s=s.replace('<option value=""><?= $slabel(34) ?></option><option value="__discover__">','<option value="__discover__" selected>')
 # move URL to secondary details, hide for existing operations; no copy-link action competing
 a=s.index('        <label class="uaix-memory-wizard__setup-url-output">');b=s.index('        <label class="uaix-memory-setup-url-builder__prompt-output">',a)
 url='''        <details class="uaix-memory-wizard__hint" data-setup-url-reference>
            <summary><?= $text('Setup URL and advanced wizard') ?></summary>
            <label class="uaix-memory-wizard__setup-url-output">
                <span><?= $text('Agent setup URL') ?></span>
                <input type="url" readonly data-memory-setup-url value="">
                <small><?= Escaper::html($flow[2]) ?></small>
            </label>
            <a class="uaix-memory-setup-url-builder__open" data-memory-open-wizard aria-disabled="true"><?= $text('Open configured wizard') ?></a>
        </details>
'''
 s=s[:a]+s[b:];a=s.index('            <a\n                class="uaix-memory-setup-url-builder__open"');b=s.index('            <button type="button"',a);s=s[:a]+s[b:]
 s=s.replace('        </div>\n        </div>\n    </div>\n<p><a href="/docs/project-types/agent-memory-setup.html">UAIX Memory Setup for compatible AI agents</a></p></section>','        </div>\n'+url+'        </div>\n    </div>\n</section>')
 s=s.replace('deployment 2026.12.06.39','deployment '+V).replace('native-interface.js?v=2026.12.06.39','native-interface.js?v='+V).replace('ai-memory-setup-url-builder.js?v=2026.12.06.39','ai-memory-setup-url-builder.js?v='+V)
 return s
edit(p,form)
replace('assets/project-types/native-interface.js','primary.value=valid.has(ids[0])?ids[0]:"";','primary.value=valid.has(ids[0])?ids[0]:(box.hasAttribute("data-simple-project-selector")?"__discover__":"");')
p='assets/js/ai-memory-setup-url-builder.js'
def js(s):
 s=s.replace('No human form, generated ZIP, upload or MCP connection is required.','Follow the operation and scope selected in this generated prompt. No generated ZIP, upload or MCP connection is required.')
 s=s.replace('Use existing project context and authorized tools; no form or ZIP required.','Use the selected operation and scope in this generated prompt, existing project context and authorized tools; no generated ZIP required.')
 s=s.replace('lines.push(String(setupUrl || ""));','''lines.push(String(setupUrl || ""));
    lines.push("This is the complete setup prompt generated from the user's reviewed form. Follow its selected configuration. Use https://uaix.org/agent-setup.txt and https://uaix.org/memory-setup-contract.json as technical references, not alternative prompts or permission to override selections. Resolve only choices delegated by the form; preserve existing settings if a conflict is found and report it before changing them.");
    lines.push("Selected behavior states: " + (options.feature_options || []).map(f => f.id + "=" + (featureSelected(root,f) ? "1" : "0")).join(", ") + ".");''')
 s=s.replace('if (openLink) openLink.hidden=updating;','if (openLink) openLink.hidden=updating;\n        const reference = root.querySelector("[data-setup-url-reference]");\n        if (reference) { reference.hidden=updating; reference.inert=updating; }')
 return s
edit(p,js)
p='.uaix-runtime/app/Http/Controller/PageController.php'
replace(p,'Send your agent to this page to configure AI memory from existing project context.','Review the setup form and copy its generated prompt into your AI agent.')
replace(p,'The form is optional: agents can follow the direct setup instructions without human selections.','Keep or change the defaults; the generated prompt includes the appropriate configuration and instructions.')
p='.uaix-runtime/resources/views/tools/wizard.php'
edit(p,lambda s:s.replace(' · \' : \'<a href=',' · \' : \'<a href=').replace('$agentGuidance .= \'<a href="/agent-setup.txt" data-agent-setup-entry>Agent instructions</a></nav><p class="uaix-memory-wizard__hint">Your agent creates and verifies project-specific memory. No upload or generated project ZIP required.</p><p class="uaix-memory-wizard__hint" data-session-handoff-links><a href="/docs/project-types/session-handoff-prompts.html#finish-project">Finish and verify project</a> · <a href="/docs/project-types/session-handoff-prompts.html#open-project">Open and resume project</a></p>\';', '$agentGuidance .= \'<a href="\'.$builder.\'">Setup prompt form</a></nav><p class="uaix-memory-wizard__hint">Review the configuration in the setup prompt form and copy its generated prompt for your agent. Your agent creates and verifies project-specific memory; no upload or generated project ZIP is required.</p>\';').replace('deployment 2026.12.06.45','deployment '+V))
# Keep documentation endpoints for existing technical references, remove alternative human prompt entry points.
p='docs/project-types/agent-memory-setup.html'
def doc(s):
 s=s.replace('<h2 id="connect">','<p><strong>For all four setup operations, use the <a href="/en-us/tools/ai-memory-setup-url-builder/">setup prompt form</a>.</strong> Review the defaults and available options, then copy the generated prompt. This page is technical integration documentation, not a competing setup prompt.</p><h2 id="connect">',1)
 s=s.replace('Send the agent the <a href="/assets/agent-setup-guidance/update.txt">direct repair instructions</a>','Choose Update / Maintenance in the <a href="/en-us/tools/ai-memory-setup-url-builder/?operation=update">setup prompt form</a> and copy the generated repair prompt')
 s=s.replace('<p><a href="/agent-setup.txt">Agent-first setup instructions (plain text)</a> — use existing project context; no form or MCP required.</p>','')
 for id,path in [('create','agent-setup.txt'),('add-agent-type','assets/agent-setup-guidance/add-agent-type.txt'),('add-project-type','assets/agent-setup-guidance/add-project-type.txt'),('update','assets/agent-setup-guidance/update.txt')]:s=s.replace('href="https://uaix.org/'+path+'"','href="/en-us/tools/ai-memory-setup-url-builder/?operation='+id+'"')
 s=s.replace('For manual selection use the','For all setup prompt generation use the').replace('Agents can use the direct instructions without human involvement.','Keep or change defaults and copy the generated prompt; reference instructions are included automatically.')
 return s
edit(p,doc)
