const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const R=path.resolve(__dirname,'../../..'),{compose}=require(R+'/assets/project-types/role-work.js'),roles=require(R+'/assets/project-types/member-role-seeds.json').roles;
const contract=require(R+'/public-operations.json'),setup=require(R+'/memory-setup-contract.json');
const direct='https://uaix.org/assets/agent-setup-guidance/individual-work.txt',add='https://uaix.org/en-us/tools/ai-memory-setup-url-builder/?operation=add-agent-type',text='https://uaix.org/assets/agent-setup-guidance/add-agent-type.txt';
let n=0;function ok(name,fn){fn();console.log('PASS '+name);n++}
const data={mode:'work',role:'book.author',project:'PRIVATE_PROJECT',member:'PRIVATE_MEMBER',assignment:'PRIVATE_ASSIGNMENT',version:'2',base:'PRIVATE_BASE',task:'PRIVATE_TASK',scope:'PRIVATE_SCOPE'};
for(const r of roles){ok('exact role and recovery '+r.id,()=>{const p=compose({...data,role:r.id}),v=JSON.parse(p.split('\n\n')[2]);assert.equal(v.role_id,r.id);assert.equal(v.role_version,'2');assert.equal(v.member_id,data.member);assert.equal(v.assignment_id,data.assignment);for(const s of [direct,add,text,'approved role definition and version separately','pause role-dependent work','Reuse an approved definition if only the association is missing','Add only on separate authorization','task-local and expires','Do not union permissions','not duplicate creation']) assert(p.includes(s),s);for(const u of p.match(/https:\/\/[^\s]+/g)) assert(!u.includes('PRIVATE_'));});}
ok('successive prompts select different single types',()=>{const a=JSON.parse(compose(data).split('\n\n')[2]),b=JSON.parse(compose({...data,role:'book.copyeditor',task:'Copyedit'}).split('\n\n')[2]);assert.equal(a.role_id,'book.author');assert.equal(b.role_id,'book.copyeditor');assert(!('active_role' in b));});
ok('custom type',()=>assert(compose({...data,role:'custom.specialist'}).includes('"role_id": "custom.specialist"')));
ok('no implicit bound task without member',()=>assert.throws(()=>compose({...data,member:''})));
ok('explicit unbound limitation',()=>{const s=compose({...data,member:'',assignment:''});assert(s.includes('explicitly unbound advisory brief')&&s.includes('never bypass a known binding requirement'));});
ok('invalid role and version refused',()=>{for(const d of [{role:'book.author,book.editor'},{role:'../../taboo'},{version:'0'}])assert.throws(()=>compose({...data,...d}));});
ok('attachment does not activate',()=>{const s=compose({...data,mode:'attach'});assert(s.includes('do not activate a type during setup')&&!s.includes('task-local and expires'));});
ok('four setup operations remain',()=>assert.deepEqual(setup.operations.map(o=>o.id),['create','add-agent-type','add-project-type','update']));
ok('shared work template route and guidance',()=>{assert.equal(contract.setupUrl,add);assert.equal(setup.agentEntry.individualWorkGuidanceUrl,direct);for(const s of [direct,text,add,'required agent association','task-local and expires'])assert(contract.workTemplate.join('\n').includes(s));});
ok('no browser network or persistence',()=>assert(!/\b(fetch|XMLHttpRequest|localStorage|sessionStorage|sendBeacon)\b/.test(fs.readFileSync(R+'/assets/project-types/role-work.js','utf8'))));
ok('task instructions not setup operation',()=>assert(fs.readFileSync(R+'/assets/agent-setup-guidance/individual-work.txt','utf8').includes('not a fifth setup operation')));
console.log('TOTAL '+n);
