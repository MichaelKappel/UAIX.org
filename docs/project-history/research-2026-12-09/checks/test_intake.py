"""Read-only campaign receipt audit. Does not certify semantic review or automatically retire files."""
import json,hashlib,re,unittest,tempfile
from pathlib import Path
R=Path(__file__).resolve().parents[4]; C=R/'docs/project-history/research-2026-12-09'; I=R/'agent-file-handoff'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def classify(digest,seen,known):
 if digest in seen:return 'duplicate'
 return 'revised' if known else 'new'
def can_retire(reviewed,rights,copy,owner_verified):return all((reviewed,rights,copy,owner_verified))
def audit():
 d=json.loads((C/'report-index.json').read_text()); receipts={}; actual=set()
 for e in d['expected_reports']:
  assert sha(C/e['assignment'])==e['assignment_sha256']; assert e['received_revisions'];
  for v in e['received_revisions']:
   p=R/v['intake_path']; assert p.is_file() and p.resolve().is_relative_to(I.resolve()) and not p.is_symlink(); assert p.stat().st_size==v['bytes'] and sha(p)==v['sha256']; assert p.name==v['original_filename']; assert v['sha256']!=e['assignment_sha256']; assert v['sha256'] not in receipts; actual.add(p); receipts[v['sha256']]=(e['report_id'],v,p.read_text().splitlines()); assert v['coverage']['line_count']==len(receipts[v['sha256']][2]); assert not v['coverage']['full_semantic_review']; assert v['retained_path'] is None and v['disposition']=='kept-active-with-reason'
   for h in v['coverage']['headings']:assert receipts[v['sha256']][2][h['line']-1]==h['heading']
 assert {p for p in I.rglob('*') if p.is_file() and p.name!='.gitkeep'}==actual
 seen=set()
 for row in d['findings_register']['rows']:
  k=(row['revision_sha256'],row['finding_id']);assert k not in seen;seen.add(k); rid,v,lines=receipts[k[0]];assert rid==row['report_id']; loc=row['source_locator'];assert loc['path']==v['intake_path']; assert (row.get('source_excerpt') in lines[loc['line']-1] if row.get('source_excerpt') else k[1] in lines[loc['line']-1])
  if row['authoritative_owner']:
   file,section=row['authoritative_owner'].split('#',1); p=R/file; assert p.is_file(); slug=lambda x:re.sub(r'[^\w -]','',x.lower()).replace(' ','-'); assert section in [slug(x[3:]) for x in p.read_text().splitlines() if x.startswith('## ')],row['authoritative_owner']
 assert len(seen)==236 and len(actual)==10
 assert '/agent-file-handoff/Improvement/*' in (R/'.gitignore').read_text(); assert 'RewriteRule ^agent-file-handoff' in (R/'.htaccess').read_text()
 return len(actual),len(seen)
class Tests(unittest.TestCase):
 def test_duplicate(self): self.assertEqual(classify('a',{'a'},True),'duplicate')
 def test_revised(self): self.assertEqual(classify('b',{'a'},True),'revised')
 def test_partial(self):self.assertEqual(classify('a',set(),False),'new');self.assertFalse(can_retire(False,True,True,True))
 def test_missing(self):self.assertFalse(can_retire(True,True,False,True))
 def test_restricted(self):self.assertFalse(can_retire(True,False,True,True))
 def test_owner_missing(self):self.assertFalse(can_retire(True,True,True,False))
 def test_reviewed(self):self.assertTrue(can_retire(True,True,True,True))
 def test_actual_and_repeat(self):
  paths=[C/'report-index.json',*I.rglob('*.md')]; before={p:(sha(p),p.stat().st_mtime_ns) for p in paths};self.assertEqual(audit(),(10,236));self.assertEqual(audit(),(10,236));self.assertEqual(before,{p:(sha(p),p.stat().st_mtime_ns) for p in paths})
if __name__=='__main__':unittest.main(verbosity=2)
