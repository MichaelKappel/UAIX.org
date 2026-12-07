const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const R=path.resolve(__dirname,'../../../..');
const options=JSON.parse(fs.readFileSync(R+'/.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.setup-options.json'));
const src=fs.readFileSync(R+'/assets/js/ai-memory-setup-url-builder.js','utf8');
const context={URL,document:{baseURI:'https://uaix.org/'},window:{}};vm.createContext(context);
vm.runInContext(src.slice(src.indexOf('  function selectedMemoryValue'),src.indexOf('  function writeClipboard'))+'\nthis.compose=buildAgentPrompt;this.url=buildWizardUrl;',context);
let count=0;
for(const memory of options.long_term_memory_options)for(const mode of ['create','update'])for(const code of [true,false])for(let mask=0;mask<32;mask++){
 const features={}; options.feature_options.forEach((f,i)=>features[f.id]=!!(mask&(1<<i)));
 if(features['persona-safety-overlay']&&!features['advanced-persona'])continue;
 const root={getAttribute:()=>'/en-us/tools/ai-memory-package-wizard/',querySelector:q=>{
  if(q==='[data-memory-url-memory]:checked')return {value:memory.query_value,getAttribute:()=>memory.id};
  if(q==='[data-memory-prompt-mode]:checked')return {value:mode};
  const m=q.match(/data-memory-url-feature="([^"]+)"/);if(m)return {checked:features[m[1]]};return null;
 }};
 context.window.UAIXNativeProject={selection:()=>({effective_code_scope:code?'required-for-code-scope':'not-required'}),writeUrl:()=>{},planningPrompt:(_r,p)=>p};
 const url=context.url(root,options);const prompt=context.compose(root,options,url);
 assert(prompt.includes(url));assert(prompt.includes('receiving agent authors and maintains the actual project-specific memory'));
 assert(prompt.includes('Do not download or generate a UAIX project ZIP as a prerequisite.'));
 assert(prompt.includes('receiving agent prepares it locally from the reviewed project-specific files'));
 assert(prompt.includes('Initial Create remains role-neutral'));
 assert(prompt.includes('no automatic archives'));
 assert(!prompt.includes('- .uai/archives/:'));
 count++;
}
console.log('PASS '+count+' actual setup prompt compositions across all valid feature combinations, six memory selections, Create/Update and code/non-code scopes');
