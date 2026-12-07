const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const R=path.resolve(__dirname,'../../..'),{compose}=require(R+'/assets/project-types/role-work.js'),roles=require(R+'/assets/project-types/member-role-seeds.json').roles;
const c=require(R+'/public-operations.json'),s=require(R+'/memory-setup-contract.json'),g=fs.readFileSync(R+'/assets/agent-setup-guidance/individual-work.txt','utf8');let n=0;
function ok(name,fn){fn();console.log('PASS '+name);n++}
const steps=c.workTemplate.slice(-3);for(const r of roles)ok('domain + boundary + pickup parity '+r.id,()=>{let p=compose({mode:'work',role:r.id,project:'local-project',member:'local-member',assignment:'local-assignment',version:'3',base:'local-base',task:'Check the artifact',scope:'Review only'});for(const t of steps){assert(g.includes(t));assert(p.includes(t));}});
ok('single-agent bypass',()=>assert(g.includes('For ordinary single-agent work, skip all role definition, association and activation checks')));
ok('domain and role are distinct',()=>{for(const x of ['not just the primary type or role ID prefix','cross-domain constraints','separate authorized Add Project Type operation','Do not silently expand configuration'])assert(steps[0].includes(x));});
ok('work end does not broaden scope',()=>{for(const x of ['read-only assignment','recheck actual current revision','content identities','existing authoritative owners','verified source-section links','same truthful stop condition','When disabled, no new continuation'])assert(steps[1].includes(x));});
ok('cold pickup revalidates not inherits',()=>{for(const x of ['without the previous chat','not authority or an active role','independently','partial or blocked completion'])assert((steps[2]+g).includes(x));});
ok('four operations only',()=>assert.deepEqual(s.operations.map(x=>x.id),['create','add-agent-type','add-project-type','update']));
ok('update and create share guidance',()=>{for(const id of ['create','update'])assert(s.workflows[id].join('\n').includes(s.agentEntry.individualWorkGuidanceUrl));});
ok('attach prompt does not activate or run work',()=>{let p=compose({mode:'attach',role:'book.author',project:'p',task:'author',scope:'memory only'});assert(!p.includes(steps[1])&&p.includes('do not activate a type during setup'));});
console.log('TOTAL '+n);
