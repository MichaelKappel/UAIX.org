"""Actual on-disk fixtures for local review gate; no external agent execution."""
import copy,json,tempfile,unittest
from pathlib import Path
from review_gate import audit, digest, section_bytes, CAMPAIGN, INTAKE

ROOT=Path(__file__).resolve().parents[4]
class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        self.rel='agent-file-handoff/Improvement/report.md';self.data=b'# Report\n## Findings\nR03-01 example\n';self.h=digest(self.data)
        (self.root/INTAKE/'Content').mkdir(parents=True);self.write(self.rel,self.data);self.write((CAMPAIGN/'assignments/a.md').as_posix(),b'Assignment')
        self.owner='.uai/file-handoff.uai#mandatory-work-contract';self.write('.uai/file-handoff.uai',b'## Mandatory Work Contract\nReview only.\n')
        self.dest=(CAMPAIGN/'reports/R03'/self.h/'report.md').as_posix();self.write(self.dest,self.data)
        self.v=dict(sha256=self.h,bytes=len(self.data),original_filename='report.md',intake_path=self.rel,retained_path=self.dest,visibility='public-compatible-reviewed',rights_decision='redistribution-cleared',rights_review_reference='fixture reviewer grant',coverage=dict(full_semantic_review=True,all_material_findings_dispositioned=True,embedded_images_reviewed=True,reviewer='fixture reviewer',headings=[dict(line=1,heading='# Report'),dict(line=2,heading='## Findings')],reviewed_heading_lines=[1,2]))
        self.row=dict(report_id='R03',revision_sha256=self.h,finding_id='R03-01',source_locator=dict(path=self.rel,line=3,heading='## Findings'),disposition='accepted direction',intake_disposition='apply-now',applicability='fixture',acceptance_test='fixture check',blocker_next_action='none',authoritative_owner=self.owner,owner_readback=dict(exact_text='Review only.',section_sha256=digest(section_bytes(self.root,self.owner))),implementation_status='implemented-local',actual_test_evidence='fixture result')
        self.doc=dict(expected_reports=[dict(report_id='R03',assignment='assignments/a.md',assignment_sha256=digest(b'Assignment'),received_revisions=[self.v])],findings_register=dict(rows=[self.row]))
    def write(self,p,b):
        f=self.root/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
    def result(self):return audit(self.root,self.doc)
    def denied(self,fragment):
        x=self.result();self.assertEqual(x['retirement_candidates'],0);self.assertTrue(any(fragment in b for b in x['revisions'][0]['blockers']),x)
    def test_verified_fixture_no_delete(self):
        self.assertEqual(self.result()['retirement_candidates'],1);self.assertTrue((self.root/self.rel).exists())
    def test_partial_review(self):
        self.v['coverage']['full_semantic_review']=False;self.denied('full review')
    def test_restricted(self):
        self.v['visibility']='restricted';self.denied('rights/visibility')
    def test_rights_missing(self):
        self.v['rights_review_reference']='';self.denied('rights/visibility')
    def test_missing_retention(self):
        (self.root/self.dest).unlink();self.denied('retained source unavailable')
    def test_bad_copy(self):
        self.write(self.dest,b'wrong');self.denied('retained bytes mismatch')
    def test_revised_original(self):
        self.write(self.rel,self.data+b'revised');self.denied('missing or revised')
    def test_missing_return(self):
        self.doc['expected_reports'][0]['received_revisions']=[];self.doc['findings_register']['rows']=[];self.assertEqual(self.result()['missing_report_ids'],['R03'])
    def test_duplicate_and_misplaced(self):
        self.write('agent-file-handoff/report-copy.md',self.data);x=self.result();self.assertEqual(len(x['duplicate_active_paths']),1);self.assertEqual(x['unexpected_active_paths'],['agent-file-handoff/report-copy.md'])
    def test_summary_only(self):
        self.write('.uai/file-handoff.uai',b'## Mandatory Work Contract\nUnrelated text.\n');self.denied('owner byte proof')
    def test_stale_proof(self):
        self.write('.uai/file-handoff.uai',b'## Mandatory Work Contract\nReview only. Extra.\n');self.denied('owner byte proof')
    def test_missing_check_evidence(self):
        self.row['actual_test_evidence']=None;self.denied('implementation/test proof')
    def test_bad_source_locator(self):
        self.row['source_locator']['line']=2;self.denied('source locator mismatch')
    def test_symlink_intake(self):
        (self.root/self.rel).unlink();(self.root/self.rel).symlink_to(self.root/self.dest);self.assertRaises(ValueError,self.result)
    def test_symlink_retention(self):
        (self.root/self.dest).unlink();(self.root/self.dest).symlink_to(self.root/self.rel);self.denied('retained source unavailable')
    def test_assignment_not_return(self):
        self.v['sha256']=digest(b'Assignment');self.assertRaises(ValueError,self.result)
    def test_actual_repeat(self):
        reg=ROOT/CAMPAIGN/'report-index.json';d=json.loads(reg.read_text());paths=[reg,*[p for p in (ROOT/INTAKE).rglob('*') if p.is_file()]]
        before={p:(digest(p.read_bytes()),p.stat().st_mtime_ns) for p in paths};a=audit(ROOT,d);b=audit(ROOT,d);self.assertEqual(a,b);self.assertEqual(a['active_count'],10);self.assertEqual(a['retirement_candidates'],0);self.assertEqual(a['missing_report_ids'],[]);self.assertEqual(a['unexpected_active_paths'],[]);self.assertEqual(before,{p:(digest(p.read_bytes()),p.stat().st_mtime_ns) for p in paths})
if __name__=='__main__':unittest.main(verbosity=2)
