from pathlib import Path
import hashlib,json,zipfile,urllib.request,urllib.error,re
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[3];V='2026.12.06.50';P=Path(__file__).parent;D=Path('/mnt/data');B='http://127.0.0.1:8883';sha=lambda b:hashlib.sha256(b).hexdigest()
def ck(x,s):assert x,s;print('PASS '+s,flush=True)
def get(path,method='GET'):
 with urllib.request.urlopen(urllib.request.Request(B+path,method=method),timeout=10) as r:return r.read(),r.status
policy=json.loads(get('/license-policy.json')[0]);release=json.loads(get('/uaix-release.json')[0]);ck(release['deployment_version']==V and release['licensing']['licenseSha256']==sha(get('/LICENSE.txt')[0]) and release['licensing']['policySha256']==sha(get('/license-policy.json')[0]),'current release and actual served licensing hashes')
labels={'en-us':'Source and Contributions','es-es':'Código fuente y contribuciones','fr-fr':'Code source et contributions','zh-cn':'源代码与贡献'};path='governance/source-and-contributions/'
for l,label in labels.items():
 pref='/'+l+'/';target=pref+path;s=BeautifulSoup(get(target)[0],'html.parser');article=s.select_one('article');ck(s.h1.get_text(strip=True)==label and len(article.select('h2'))>=6,l+' localized source page and six sections');ck(all(article.select_one('a[href="'+u+'"]') for u in ['/LICENSE.txt','/NOTICE.txt','/license-policy.json',pref+'about/contact-and-review/',pref+'specification/uai-1/',pref+'schemas/']),l+' localized licensing/contribution/interoperability links');ck(all(article.select_one('a[href="'+u.removeprefix('https://uaix.org')+'"]') for u in policy['publicSourceExamples']),l+' six review links');ck(s.select_one('footer a[href="'+target+'"]') is not None and s.select_one('footer a[href="'+target+'"]').get_text(strip=True)==label,l+' footer link');ck(V in s.select_one('.site-footer__meta').get_text(),l+' current footer release label');
 for p in ['governance/','governance/policy-and-security/']:
  s=BeautifulSoup(get(pref+p)[0],'html.parser');ck(s.select_one('article a[href="'+target+'"]') is not None,l+' governance article link '+p)
 for p in ['about/contact-and-review/','specification/uai-1/','schemas/']:
  ck(get(pref+p)[1]==200,l+' linked '+p)
 s=BeautifulSoup(get(pref+'tools/ai-memory-setup-url-builder/')[0],'html.parser');ck(V in s.select_one('.uaix-project-type-documentation').get_text() and len(s.select('[data-memory-prompt-mode]'))==6,l+' builder six operations and current deployment label')
ck(policy['reviewArchivePublished'] is False and policy['publicFullSourceArchivePublished'] is False,'no public candidate or full source archive claimed')
audit=json.loads((P/'source-ownership-audit.json').read_text());source=[x['path'] for x in audit['candidateFiles']];out=D/f'UAIX-source-review-candidate-v{V}.zip';
with zipfile.ZipFile(out) as z:
 ck(z.testzip() is None and set(z.namelist())==set(source+['LICENSE.txt','NOTICE.txt','README.md','SOURCE-MANIFEST.json']),'candidate exact allowlist and ZIP integrity');m=json.loads(z.read('SOURCE-MANIFEST.json'));ck(m['publicationApproval']=='BLOCKED','candidate marked pending approval');ck(all(sha(z.read(x['path']))==x['sha256']==sha(get('/'+x['path'])[0]) for x in m['files']),'candidate source bytes match current HTTP delivery');ck(not any(re.search(r'(^|/)(\.uai|\.uaix-runtime|reports|downloads)(/|$)|\.zip$',n,re.I) for n in z.namelist()),'no private memory/server runtime/reports/nested archives');ck(all(z.read(n)==(R/n).read_bytes() for n in ['LICENSE.txt','NOTICE.txt']),'candidate scope and license exact')
ck(not (R/out.name).exists(),'candidate ZIP not in deployment root')
for path in ['/'+out.name,'/'+out.name+'.sha256','/UAIX.org-v'+V+'-root-deployment.zip','/.uai/deployment/'+V+'/source-ownership-audit.json','/.uaix-runtime/config/app.php','/docs/project-types/reports/memory-repair-evidence.html']:
 for method in ['GET','HEAD']:
  try:get(path,method);code=200
  except urllib.error.HTTPError as e:code=e.code
  ck(code in (403,404),method+' denied '+path)
ck(json.loads(get('/readyz')[0])['status']=='ready','native readiness')
