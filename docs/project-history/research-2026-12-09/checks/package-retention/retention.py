"""Read-only private retention gate and exact evidence resolver. Never an instruction loader.
Verify trusted outer archive first. Use --resolve only for a specific authorized engineering-evidence request;
returns bytes to stdout, does not restore paths, follow arbitrary links, execute scripts or create an archive.
"""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, sys, collections
HERE='docs/project-history/research-2026-12-09/checks/package-retention/'
INDEX=HERE+'evidence-index.json'; POLICY=HERE+'policy.json'; RECEIPT=HERE+'current-result.json'; MANIFEST='.uai/exports/private-handoff-manifest.json'
HISTORY=('.uai/deployment/','docs/project-history/')
EXCLUDED={POLICY,RECEIPT,MANIFEST}
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).encode()
def pretty(x,nl=False):return json.dumps(x,ensure_ascii=False,indent=2).encode()+(b'\n' if nl else b'')
def safe(root,name):
    p=PurePosixPath(name)
    if not name or p.is_absolute() or p.as_posix()!=name or '..' in p.parts or '\\' in name or ':' in name:raise ValueError('unsafe evidence path')
    q=root
    for part in p.parts:
        q=q/part
        if q.is_symlink():raise ValueError('symlink evidence')
    return q
class Resolver:
    def __init__(self,root):
        self.root=Path(root).resolve();self.index=json.loads(safe(self.root,INDEX).read_bytes());self.cache={};self.active=set()
        self.maps={}
        for kind in ('aliases','route_deltas','draft_projections'):
            for path,entry in self.index[kind].items():
                if path in self.maps or not path.startswith(HISTORY):raise ValueError('invalid evidence map')
                safe(self.root,path);self.maps[path]=(kind,entry)
    def resolve(self,name,purpose):
        if purpose!='engineering-evidence' or name not in self.maps:raise ValueError('specific indexed engineering evidence only')
        return self._read(name)
    def _read(self,name):
        if name in self.cache:return self.cache[name]
        if name in self.active:raise ValueError('cyclic evidence locator')
        self.active.add(name)
        try:
            q=safe(self.root,name)
            if name not in self.maps:
                if not name.startswith(HISTORY) or not q.is_file():raise ValueError('unavailable private canonical evidence')
                b=q.read_bytes()
            else:
                kind,row=self.maps[name]
                if kind=='aliases':b=self._read(row['target'])
                elif kind=='route_deltas':
                    a=json.loads(self._read(row['base']))
                    for i,d in row['changes'].items():
                        r=a[int(i)]
                        for k in d.get('remove',[]):del r[k]
                        r.update(d['set'])
                        if 'order' in d:a[int(i)]={k:r[k] for k in d['order']}
                    b=pretty(a)
                else:
                    src=json.loads(self._read(row['source'])); keys=row['record_keys']; fields=[keys]*len(src['records']) if row['uniform_keys'] else keys
                    obj={k:([{f:r[f] for f in fields_i} for fields_i,r in zip(fields,src['records'],strict=True)] if k=='records' else src[k]) for k in row['top_keys']}
                    b=pretty(obj,row['newline'])
                if len(b)!=row['bytes'] or sha(b)!=row['sha256']:raise ValueError('evidence reconstruction mismatch: '+name)
            self.cache[name]=b;return b
        finally:self.active.remove(name)
    def verify(self):
        for name in self.maps:
            if safe(self.root,name).exists():raise ValueError('redundant evidence rematerialized: '+name)
            self.resolve(name,'engineering-evidence')
        return len(self.maps)
def inventory(root):
    """No copies or receipts. Bind retained history to exact paths and bytes; classify conservatively."""
    r=Path(root).resolve(); rows=[]; historical=[]; sizes=collections.Counter();counts=collections.Counter();groups=collections.Counter();histgroups=collections.Counter(); dupbytes=0
    for p in sorted(r.rglob('*')):
        if p.is_symlink():raise ValueError('symlink in handoff')
        if not p.is_file():continue
        n=p.relative_to(r).as_posix()
        if '__pycache__' in p.parts or p.suffix=='.pyc':raise ValueError('generated cache in handoff')
        if n in EXCLUDED:continue
        b=p.read_bytes();h=sha(b);size=len(b);rows.append((n,size,h));groups[(h,size)]+=1
        if n.startswith(HISTORY):
            historical.append((n,size,h));histgroups[(h,size)]+=1
            if p.name in ('checksums.json','SHA256SUMS.txt','DEPLOYMENT-MANIFEST.json'):kind='historical_manifest'
            elif '/research-originals/' in n or p.name=='report-index.json' or any(x in n for x in ('rights-review','source-register','semantic-review')):kind='held_source'
            elif any('/'+d+'/' in n for d in ('package-retention','localization-4.52.38','release-identity-4.52.39','purpose-bound-memory-4.52.40','purpose-bound-guidance-4.52.41','pickup-isolation-4.52.42','site-corrections-4.52.43')) or p.name in ('archive_preflight.py','review_gate.py','test_archive_preflight.py','test_review_gate.py','test_intake.py','Suggested-Next-Prompt.md'):kind='current_dependency'
            else:kind='historical_unique_or_dependency_review_pending'
            counts[kind]+=1;sizes[kind]+=size
    return {'file_count':len(rows),'payload_bytes':sum(x[1] for x in rows),'historical_files':len(historical),'historical_bytes':sum(x[1] for x in historical),'historical_sha256':sha(compact(historical)),'historical_classes':{k:{'files':counts[k],'bytes':sizes[k]} for k in sorted(counts)},'duplicate_groups':sum(n>1 for n in groups.values()),'duplicate_extra_copies':sum(n-1 for n in groups.values()),'duplicate_extra_bytes':sum(size*(n-1) for (h,size),n in groups.items()),'historical_duplicate_extra_bytes':sum(size*(n-1) for (h,size),n in histgroups.items())}
def check(root):
    root=Path(root); pol=json.loads(safe(root,POLICY).read_bytes());now=inventory(root);expected=pol['approved_baseline']
    if now['historical_sha256']!=expected['historical_sha256']:raise ValueError('historical inventory changed: review continuing purpose and authorize new baseline')
    for key in ('file_count','payload_bytes','duplicate_extra_bytes','historical_bytes','historical_files'):
        if now[key]>expected[key]:raise ValueError('unapproved package growth: '+key)
    for f in (POLICY,RECEIPT):
        p=safe(root,f)
        if p.exists() and p.stat().st_size>pol['metadata_limits_bytes'][f]:raise ValueError('retention metadata budget exceeded')
    return {**now,'resolved_retired_paths':Resolver(root).verify()}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('root',type=Path);p.add_argument('--resolve');p.add_argument('--purpose');p.add_argument('--inventory',action='store_true');a=p.parse_args()
    try:
        if a.resolve:sys.stdout.buffer.write(Resolver(a.root).resolve(a.resolve,a.purpose))
        elif a.inventory:print(json.dumps(inventory(a.root),indent=2))
        else:print(json.dumps(check(a.root),indent=2))
    except (ValueError,OSError,KeyError,TypeError,IndexError) as e:p.exit(2,'BLOCKED: '+str(e)+'\n')
