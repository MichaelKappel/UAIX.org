const assert = require('node:assert/strict');
const path = require('node:path');
const root = path.resolve(__dirname,'../../..');
const theme = path.join(root,'assets','project-types');
const registry = require(path.join(theme,'project-types.json'));
const {resolve,guidance} = require(path.join(theme,'project-profile.js'));
assert.equal(registry.types.length,43);
assert.equal(new Set(registry.types.map(x=>x.id)).size,43);
for (const t of registry.types) {
  const p=resolve(registry,t.id,[],'auto',t.id==='custom'?'Experimental creative project':'');
  assert.deepEqual(p.issues,[]); assert.equal(p.effective_code_scope,t.code_expected?'required-for-code-scope':'discover');
  assert.ok(p.artifacts.length && p.verification.length); assert.ok(guidance(p).includes(t.label));
}
const book=resolve(registry,'book',['publishing','research','book'],'no','');
assert.deepEqual(book.project_types,['book','publishing','research']); assert.equal(book.effective_code_scope,'not-declared'); assert.ok(book.verification.some(x=>x.includes('gutter')));
assert.equal(resolve(registry,'book',['software'],'auto','').effective_code_scope,'required-for-code-scope');
assert.equal(resolve(registry,'art',[],'yes','').effective_code_scope,'required-for-code-scope');
assert.ok(resolve(registry,'software',[],'no','').issues.length);
assert.ok(resolve(registry,'custom',[],'auto','').issues.length);
assert.ok(resolve(registry,'unknown',[],'auto','').issues.length);
assert.ok(resolve(registry,'',['video'],'auto','').issues.length);
assert.equal(resolve(registry,'',[],'auto',''),null);
console.log('PASS: all 43 registry profiles and 8 mixed, scope, invalid, custom and legacy cases');
