#!/usr/bin/env python3
"""Review-only IndexNow candidates. No HTTP, key generation, or submission."""
import argparse,hashlib,json,re,zipfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
ORIGIN='https://uaix.org'
class Text(HTMLParser):
 def __init__(self):super().__init__();self.ignore=0;self.parts=[]
 def handle_starttag(self,tag,attrs):
  if tag in ('script','style'):self.ignore+=1
 def handle_endtag(self,tag):
  if tag in ('script','style') and self.ignore:self.ignore-=1
 def handle_data(self,text):
  if not self.ignore:self.parts.append(text)

def snapshot(read):
 cat=json.loads(read('agent-discovery.json'));out={}
 for r in cat['resources']:
  u=urlsplit(r['url']);p=u.path
  if u.scheme!='https' or u.netloc!='uaix.org' or u.query or u.fragment or not re.fullmatch(r'/(?:uaix-project-types\.html|docs/project-types/(?:[a-z0-9-]+/)?[a-z0-9-]+\.html)',p) or '/reports/' in p:raise ValueError('unsafe or nonpublic candidate')
  if r['url'] in out:raise ValueError('duplicate URL')
  t=Text();t.feed(read(p[1:]).decode('utf-8'));text=' '.join(' '.join(t.parts).split())
  # Do not notify engines merely because the deployment number changed.
  text=re.sub(r'2026\.12\.06\.\d+','DEPLOYMENT_REVISION',text)
  out[r['url']]=hashlib.sha256(text.encode()).hexdigest()
 return out

def plan(old,new):
 return {'format':'uaix.indexnow-review-plan.v1','host':'uaix.org','status':'not_submitted','added':[u for u in sorted(new) if u not in old],'changed':[u for u in sorted(new) if u in old and new[u]!=old[u]],'removed_review_only':[u for u in sorted(old) if u not in new],'unchanged_count':sum(old.get(u)==h for u,h in new.items()),'scope':'supplemental public catalog HTML only; manually verify live canonical URLs, actual removal and content significance before optional submission. No key or external submission.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('old_zip');p.add_argument('new_root');a=p.parse_args()
 with zipfile.ZipFile(a.old_zip) as z:old=snapshot(z.read)
 new=snapshot(lambda n:(Path(a.new_root)/n).read_bytes());print(json.dumps(plan(old,new),indent=2))
