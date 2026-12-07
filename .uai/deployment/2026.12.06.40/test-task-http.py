from pathlib import Path
from urllib.request import urlopen,Request
from urllib.error import HTTPError
from html.parser import HTMLParser
import os,json
B=os.environ['UAIX_TEST_BASE']; R=Path(__file__).resolve().parents[3]; count=0
class Inputs(HTMLParser):
 def __init__(self):super().__init__();self.checked=[];self.links=[]
 def handle_starttag(self,t,a):
  d=dict(a)
  if t=='input' and 'checked' in d:self.checked.append(d.get('value'))
  if t=='a' and 'href' in d:self.links.append(d['href'])
def ok(n,c):
 global count
 assert c,n;count+=1;print('PASS',n)
def get(path):
 with urlopen(B+path,timeout=10) as res:return res.read()
for locale in ['en-us','zh-cn','fr-fr','es-es']:
 for op in ['create','add-agent-type','add-project-type','update']:
  p=Inputs();p.feed(get(f'/{locale}/tools/ai-memory-setup-url-builder/?operation={op}').decode());ok(locale+' '+op,op in p.checked and all(x not in p.checked for x in ['create','add-agent-type','add-project-type','update'] if x!=op))
p=Inputs();p.feed(get('/docs/project-types/existing-project-work-prompt.html').decode());ok('direct work link','/assets/agent-setup-guidance/individual-work.txt' in p.links);ok('manual Add recovery link','/en-us/tools/ai-memory-setup-url-builder/?operation=add-agent-type' in p.links)
for path in ['/.uai/deployment/2026.12.06.40/test-task-http.py','/.uai/totem.uai']:
 for method in ['GET','HEAD']:
  try:
   with urlopen(Request(B+path,method=method)) as res:code=res.status
  except HTTPError as e:code=e.code
  ok(method+' deny '+path,code==403)
print('TOTAL',count)
