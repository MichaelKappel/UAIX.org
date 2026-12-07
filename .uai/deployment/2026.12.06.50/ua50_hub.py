from pathlib import Path
import json,hashlib,shutil
R=Path('/tmp/uaix50');C=R/'.uaix-runtime/content';T=C/'runtime';P=R/'.uai/deployment/2026.12.06.50'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def enc(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).encode()
def info(p):return {'sha256':sha(p),'bytes':p.stat().st_size}
def idx(p,x):x['payload_sha256']=hashlib.sha256(enc(x['payload'])).hexdigest();p.write_bytes(enc(x)+b'\n')
def replace(e,field,html):
 old=T/e['file'];x=load(old);x['record'][field]+=html;data=enc(x)+b'\n';new=old.with_name(hashlib.sha256(data).hexdigest()+'.json');new.write_bytes(data);old.unlink();e.update(file=new.relative_to(T).as_posix(),**info(new))
labels={'en-US':'Source and Contributions','fr-FR':'Code source et contributions','es-ES':'Código fuente y contribuciones','zh-CN':'源代码与贡献'}
link=lambda loc:f'<p><a href="/{loc.lower()}/governance/source-and-contributions/">{labels[loc]}</a></p>'
p=C/'en-US/content.json';x=load(p);r=next(r for r in x['records'] if r['id']=='page:governance');r['html']+=link('en-US');j(p,x);ip=T/'content/index.json';y=load(ip);y['payload']['source'].update(info(p));replace(y['payload']['records']['governance'],'html',link('en-US'));idx(ip,y)
for loc in labels:
 p=C/'locales'/f'{loc}.json';x=load(p);x['content']['page:governance']['content']+=link(loc);j(p,x);ip=T/'locales'/loc/'index.json';y=load(ip);y['payload']['source'].update(info(p));replace(y['payload']['records']['page:governance'],'content',link(loc));idx(ip,y)
p=T/'manifest.json';x=load(p);x['source']['content'].update(info(C/'en-US/content.json'))
for loc in labels:x['source']['locales'][loc].update(info(C/'locales'/f'{loc}.json'))
x['files']={q.relative_to(T).as_posix():info(q) for q in sorted(T.rglob('*')) if q.is_file() and q!=p};x['managed_file_count']=len(x['files']);j(p,x)
p=R/'.htaccess';s=p.read_text();needle='    RewriteRule (^|/)UAIX\\.org-.*\\.zip(?:\\.sha256)?(?:/|$) - [F,L,NC]';assert needle in s;s=s.replace(needle,needle+'\n    RewriteRule (^|/)UAIX-source-review-candidate-.*\\.zip(?:\\.sha256)?(?:/|$) - [F,L,NC]');p.write_text(s)
# Clarify candidate archive metadata and actual inventory limitations.
p=P/'source-ownership-audit.json';x=load(p);x['archiveReviewFinding']='19 existing download ZIPs inspected by entry names; none had a standalone notice or dependency manifest matching the searched names. This is not evidence of absence of obligations. No prior archive bytes were changed.';x['sourceOriginEvidence']=['Canonical records and navigation identify earlier WordPress theme/source import; legacy theme GPL v2 or later documented by baseline license.','Controller and renderer headers identify generated modules; original upstream source and generation history not included.','No original VCS history, signed copyright grants, contributor agreements or full dependency lockfiles supplied.'];j(p,x)
shutil.copyfile(__file__,P/'ua50_hub.py')
