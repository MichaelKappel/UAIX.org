"""Actual ZIP negative/positive fixtures; no trusted project bytes are modified."""
import contextlib
import hashlib
import io
from pathlib import Path
import stat
import struct
import tempfile
import unittest
import warnings
import zipfile
from archive_preflight import inspect, inventory, Limits, verify_manifest


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.p = Path(self.temp.name) / 'fixture.zip'

    def make(self, entries, compression=zipfile.ZIP_DEFLATED):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', UserWarning)
            with zipfile.ZipFile(self.p, 'w', compression) as z:
                for entry in entries:
                    z.writestr(*entry)
        return self.p

    def check(self, limits=Limits(), require_root=False):
        return inspect(self.p, limits, require_root)

    def reject(self, entries, message):
        self.make(entries)
        with self.assertRaisesRegex(ValueError, message):
            self.check()

    def test_permission_only_mode_and_unicode_dotfiles(self):
        item = zipfile.ZipInfo('.uai/café.uai'); item.create_system=3; item.external_attr=0o600<<16
        self.make([(item,b'original'),('.gitignore',b'keep'),('docs/',b'')]); r=self.check()
        self.assertEqual(r['file_count'],2)
        self.assertEqual(r['members'][0]['sha256'],hashlib.sha256(b'original').hexdigest())
        self.assertEqual(r['members'][0]['path'],'.uai/café.uai')

    def test_traversal_absolute_drive_and_backslash(self):
        for n in ['../x','a/../x','/root','C:/file','x\\y','a//b','a/./b','a:stream','a/']:
            with self.subTest(n=n):
                if n=='a/': self.reject([(n,b'x')],'directory has data')
                else: self.reject([(n,b'x')],'path')

    def test_portable_ambiguous_names(self):
        for n in ['CON.txt','a.','b ','dir/LPT1','x\nname','a?']:
            with self.subTest(n=n):self.reject([(n,b'x')],'path')

    def test_duplicate(self): self.reject([('x',b'a'),('x',b'b')],'collision')
    def test_case_collision(self): self.reject([('a/X',b'a'),('a/x',b'b')],'collision')
    def test_nfc_collision(self): self.reject([('café',b'a'),('cafe\u0301',b'b')],'collision')
    def test_directory_prefix_collision(self): self.reject([('D/a',b'a'),('d/b',b'b')],'prefix')
    def test_file_parent_collision_both_orders(self):
        for files in [[('a',b'x'),('a/b',b'y')],[('a/b',b'y'),('a',b'x')]]:
            self.reject(files,'parent')

    def test_symlink_and_special_file(self):
        for mode in [stat.S_IFLNK,stat.S_IFIFO,stat.S_IFCHR,stat.S_IFSOCK]:
            i=zipfile.ZipInfo('x');i.create_system=3;i.external_attr=(mode|0o600)<<16
            self.reject([(i,b'x')],'special file')

    def test_type_mismatch(self):
        i=zipfile.ZipInfo('not-dir');i.create_system=3;i.external_attr=(stat.S_IFDIR|0o700)<<16
        self.reject([(i,b'')],'type mismatch')

    def test_encrypted_flag(self):
        self.make([('x',b'test')]); data=bytearray(self.p.read_bytes()); c=data.index(b'PK\x01\x02'); data[c+8]|=1; data[6]|=1; self.p.write_bytes(data)
        with self.assertRaisesRegex(ValueError,'encrypted'):self.check()

    def test_truncated_name(self):
        self.make([('xyz',b'a')]); data=bytearray(self.p.read_bytes()); c=data.index(b'PK\x01\x02'); data[c+46+1]=0;data[30+1]=0;self.p.write_bytes(data)
        with self.assertRaisesRegex(ValueError,'filename'):self.check()

    def test_unsupported_compression(self):
        self.make([('x',b'test')],zipfile.ZIP_BZIP2)
        with self.assertRaisesRegex(ValueError,'unsupported'):self.check()

    def test_member_count_and_container_ceiling(self):
        self.make([('x',b'x'),('y',b'y')]);
        with self.assertRaisesRegex(ValueError,'member-count'):self.check(Limits(members=1))
        with self.assertRaisesRegex(ValueError,'container byte'):self.check(Limits(archive_bytes=1))

    def test_expansion_ceiling(self):
        self.make([('x',b'123456'),('y',b'123456')]);
        with self.assertRaisesRegex(ValueError,'member size'):self.check(Limits(member_bytes=5))
        with self.assertRaisesRegex(ValueError,'total expansion'):self.check(Limits(total_bytes=10))

    def test_ratio_ceiling(self):
        self.make([('x',bytes(600000))]);
        with self.assertRaisesRegex(ValueError,'compression ratio'):self.check()

    def test_crc_corrupt(self):
        self.make([('x',b'abc')],zipfile.ZIP_STORED); data=bytearray(self.p.read_bytes()); data[31]^=1;self.p.write_bytes(data)
        with self.assertRaises(zipfile.BadZipFile):self.check()

    def test_missing_root(self):
        self.make([('x',b'a')]);
        with self.assertRaisesRegex(ValueError,'startup files'):self.check(require_root=True)

    def root_entries(self):
        return [(n,b'x') for n in ['AGENTS.md','.uai/readme.human','.uai/startup-packet.uai','.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']]

    def test_nested_root(self):
        self.make(self.root_entries()+[('copy/.uai/readme.human',b'x')]);
        with self.assertRaisesRegex(ValueError,'nested active-root'):self.check(require_root=True)

    def test_manifest_parity_and_tamper(self):
        name='.uai/exports/private-handoff-manifest.json';self.make(self.root_entries()+[(name,b'{}')]);r=self.check(require_root=True)
        m={'self_excluded':name,'entries':[x.copy() for x in r['members'] if x['path']!=name]};verify_manifest(r,m)
        m['entries'][0]['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'mismatch'):verify_manifest(r,m)

    def test_repeat_read_only(self):
        self.make(self.root_entries()); before=(self.p.read_bytes(),self.p.stat().st_mtime_ns);self.assertEqual(self.check(require_root=True),self.check(require_root=True));self.assertEqual(before,(self.p.read_bytes(),self.p.stat().st_mtime_ns))

if __name__=='__main__':unittest.main(verbosity=2)
