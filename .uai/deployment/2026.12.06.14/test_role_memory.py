import copy,json,subprocess,tempfile,unittest
from pathlib import Path
from role_memory import *
class Pilot(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.root=Path(self.t.name);self.u=self.root/'.uai';self.u.mkdir()
  for n in ROOT_FILES:(self.u/n).write_text('---\nproject: "Synthetic Library"\n---\n'+n+'\n')
  self.p={'format':FMT,'project':'Synthetic Library','role_id':'book.author','version':1,'purpose':'Draft chapter','scope':'Chapter 3 only','seed':{'label':'Author','responsibilities':'Draft assigned manuscript','intended_work':'Chapter draft','verification_and_limits':'Check canon; no publish','compatible_types':'Books'},'source_write_default':[],'grants_access':False,'expected_revision':None}
  self.before={n:(self.u/n).read_bytes() for n in ROOT_FILES}
 def tearDown(self):self.t.cleanup()
 def plan(self,p=None):return preview(self.root,p or self.p,True)
 def install(self,p=None):p=p or self.p;return apply(self.root,p,True,self.plan(p)['review_token'])
 def test_preview_no_write(self):self.assertEqual(self.plan()['operation'],'add role');self.assertFalse((self.u/'membership').exists())
 def test_attach_resolve_preserve(self):
  self.assertEqual(self.install()['status'],'applied');self.assertEqual(resolve(self.root,self.p['project'],self.p['role_id'],True)['role'],validate_proposal(self.p));self.assertEqual(self.before,{n:(self.u/n).read_bytes() for n in ROOT_FILES});self.assertEqual(self.install()['status'],'no-op')
 def test_two_roles(self):
  self.install();p=copy.deepcopy(self.p);p['role_id']='book.publication_qa';p['purpose']='Inspect proof';self.install(p);self.assertEqual(len(self.plan()['candidate']['roles']),2)
 def test_missing_setup(self):self.assertEqual(resolve(self.root,self.p['project'],'book.publication_qa',True)['setup_url'],SETUP)
 def test_wrong_project(self):
  p={**self.p,'project':'Wrong'};self.assertRaises(Invalid,self.plan,p)
 def test_missing_confirmation(self):self.assertRaises(Invalid,preview,self.root,self.p,False)
 def test_stale(self):
  token=self.plan()['review_token'];(self.u/'index.uai').write_text('changed');self.assertRaises(Invalid,apply,self.root,self.p,True,token)
 def test_stale_registry(self):
  token=self.plan()['review_token'];self.install({**self.p,'role_id':'book.publication_qa'});self.assertRaises(Invalid,apply,self.root,self.p,True,token)
 def test_conflict(self):self.install();self.assertRaises(Invalid,self.plan,{**self.p,'version':2});self.assertRaises(Invalid,resolve,self.root,self.p['project'],self.p['role_id'],True,2)
 def test_path_and_grant(self):
  for p in [{**self.p,'role_id':'../escape'},{**self.p,'grants_access':True},{**self.p,'source_write_default':['*']},{**self.p,'version':True},{**self.p,'extra':'x'}]:self.assertRaises(Invalid,self.plan,p)
 def test_duplicate_json(self):self.assertRaises(Invalid,parse,b'{"project":"a","project":"b"}')
 def test_existing_owner(self):
  m=self.u/'membership';m.mkdir();(m/'roster.uai').write_text('existing');self.assertRaises(Invalid,self.plan)
 def test_existing_nonpilot(self):
  m=self.u/'membership';m.mkdir();(m/'roles.uai').write_text('existing');self.assertRaises(ValueError,self.plan)
 def test_symlink(self):
  (self.u/'membership').symlink_to(self.root,target_is_directory=True);self.assertRaises(Invalid,self.plan)
 def test_git_share(self):
  def git(*a):return subprocess.run(['git','-C',str(self.root),*a],check=True,capture_output=True,text=True).stdout.strip()
  git('init','-q');git('config','user.email','synthetic@example.invalid');git('config','user.name','Synthetic');git('add','.uai');git('commit','-qm','root');self.p['expected_revision']=git('rev-parse','HEAD');self.install();git('add','.uai/membership/roles.uai');git('commit','-qm','reviewed role');
  with tempfile.TemporaryDirectory() as clone:
   subprocess.run(['git','clone','-q',str(self.root),clone],check=True,capture_output=True);self.assertEqual(resolve(clone,self.p['project'],self.p['role_id'],True)['status'],'configured')
  self.assertRaises(Invalid,self.plan)
if __name__=='__main__':unittest.main(verbosity=2)
