"""Executable local adapter controls; no independent receiver or live origin claim."""
import sys, tempfile, unittest, json, zipfile
from pathlib import Path
from restore_check import *

class Restore(unittest.TestCase):
    def test_delivery(self):
        a={'records':[{'path':'a','bytes':3,'sha256':sha(b'abc')},{'path':'b','bytes':3,'sha256':sha(b'def')}]}
        for received,status in [([], 'partial'),([('a',b'abc')],'partial'),([('a',b'ab')],'mismatch'),([('a',b'abc'),('b',b'def')],'byte-complete'),([('a',b'abc'),('a',b'abc')],'mismatch'),([('report',b'x')],'mismatch')]:
            self.assertEqual(delivery_status(a,received)['status'],status)
    def test_guidance(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);p=root/GUIDE;p.parent.mkdir(parents=True);p.write_bytes(b'guide')
            self.assertEqual(guidance_status(root),'not-checked')
            self.assertEqual(guidance_status(root,lambda url:b'guide'),'byte-match')
            self.assertEqual(guidance_status(root,lambda url:b'old'),'mismatch')
            def unavailable(url):raise OSError('offline')
            self.assertEqual(guidance_status(root,unavailable),'unavailable')

def actual(root, archive, a_sha, p_sha):
    for a,p in [(None,p_sha),(a_sha,None),('0'*64,p_sha),(a_sha,'0'*64)]:
        try:archive_gate(archive,a,p)
        except Blocked:pass
        else:raise AssertionError('missing/stale digest accepted')
    r=archive_gate(archive,a_sha,p_sha)
    with tempfile.TemporaryDirectory() as d:
        extracted=Path(d);extract_verified(archive,r,extracted)
        p=Pickup(extracted,p_sha);a=p.assemble([],600000);full=[(x['path'],x['text'].encode()) for x in a['records']]
        assert diagnose(extracted,p_sha,600000)['delivery']['status']=='not-assessed'
        for payload,expected in [((), 'partial'),(full[:-1],'partial'),(full,'byte-complete')]:
            out=diagnose(extracted,p_sha,600000,received=payload)
            assert out['assembly']=='verified' and out['delivery']['status']==expected and out['readiness']=='partial' and out['semantic_reconciliation']==out['receiver_acceptance']=='not-assessed'
        assert diagnose(extracted,p_sha,a['bytes']-1)['readiness']=='blocked'
        assert diagnose(extracted,p_sha,600000,focus=[REGISTER])['readiness']=='blocked'
        intake=intake_status(extracted);assert intake['registered_exact']==10 and not intake['unregistered_or_changed'] and not intake['missing_registered']
        for rel in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','.uai/system-profile.uai']+intake['active_paths']:
            assert (extracted/rel).read_bytes()==(root/rel).read_bytes(),rel
    print('PASS actual archive: missing/wrong digests, extraction, partial and full byte delivery, no automatic acceptance, capacity, evidence exclusion, intake and protected/settings parity')
def anchor_reconciliation(root, parent):
    """Exact owner-authorized 4.52.53 changes; obsolete source comes only from verified parent."""
    root=Path(root); parent=Path(parent)
    assert sha(parent.read_bytes())=='fd65f69c553ea47b23bf3e2a57b51976f6e503c1316fef25a6ba08864776fd77'
    from pickup import detect, normalized_tokens, FP
    with zipfile.ZipFile(parent) as z:
        changes=[('.uai/taboo.uai',110,b'All eight memory setup, maintenance and handoff intents'),('.uai/talisman.uai',35,b'- Use "Required for ..." and name the exact profile, mode, package type, capability, or boundary.')]
        fps=json.loads((root/FP).read_bytes())['fingerprints']
        for path,line,expected in changes:
            old=z.read(path).splitlines(keepends=True); new=(root/path).read_bytes().splitlines(keepends=True)
            assert len(old)==len(new) and all(a==b for i,(a,b) in enumerate(zip(old,new),1) if i!=line)
            assert old[line-1]!=new[line-1]
            if path.endswith('taboo.uai'):
                assert new[line-1]==old[line-1].replace(b'All '+old[line-1].split(b'All ',1)[1].split(b' ',1)[0]+b' memory setup, maintenance and handoff intents',expected,1)
            else:assert new[line-1].rstrip(b'\r\n')==expected
            assert 'anchor-reconciliation-'+str(changes.index((path,line,expected))+1) in detect(old[line-1].decode(),fps)
            assert not detect(new[line-1].decode(),fps)
        for path in ['.uai/totem.uai','.uai/system-profile.uai']+intake_status(root)['active_paths']:
            assert z.read(path)==(root/path).read_bytes(),path
        # All immutable deployment receipts remain exact.
        for path in z.namelist():
            if path.startswith('.uai/deployment/') or path=='.uaix-runtime/DEPLOYMENT-MANIFEST.json':assert z.read(path)==(root/path).read_bytes(),path
        contract=json.loads((root/'memory-setup-contract.json').read_bytes()); ops=contract['operations']
        assert len(ops)==len({x['id'] for x in ops})==8 and all(x['builderUrl'].endswith('?operation='+x['id']) for x in ops)
        release=json.loads((root/'uaix-release.json').read_bytes()); assert release['unifiedPromptBuilder']['allEightOperations'] is True
        projection_sha=sha((root/M).read_bytes()); gate=Pickup(root,projection_sha)
        assert gate.assemble([],600000,['agent-setup.txt'])['records']
    print('PASS exact two-line anchor authorization, retired fingerprint controls, protected/config/intake and immutable receipt parity, eight-operation guidance')

if __name__=='__main__':
    if len(sys.argv)==5:actual(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],sys.argv[4]);sys.argv=[sys.argv[0]]
    unittest.main()
