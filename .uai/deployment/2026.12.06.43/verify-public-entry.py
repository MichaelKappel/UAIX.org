#!/usr/bin/env python3
"""Private release-review gate. GET only, fixed public resources, no project data.
A passing result establishes retrieval parity, NOT receiving-agent execution.
"""
import argparse, hashlib, json, sys, urllib.request, urllib.error
from html.parser import HTMLParser
from pathlib import Path

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.hrefs=set(); self.entry=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'data-agent-setup-entry' in a: self.entry=True
        if tag=='a' and 'href' in a:self.hrefs.add(a['href'])

def fetch(base,path,limit):
    req=urllib.request.Request(base+path,headers={'User-Agent':'UAIX-Public-Entry-Review/1','Cache-Control':'no-cache','Accept-Encoding':'identity'})
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=12) as response:
        if response.status!=200: raise ValueError('non-200 response')
        if response.geturl()!=base+path: raise ValueError('unexpected final URL')
        body=response.read(limit+1)
        if len(body)>limit: raise ValueError('response exceeds expected limit')
        return body,response.headers.get_content_type()

def unique_object(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError('duplicate JSON key')
        result[k]=v
    return result

def invalid_constant(value):
    raise ValueError('non-finite JSON number')

def json_digest(body):
    value=json.loads(body.decode('utf-8'),object_pairs_hook=unique_object,parse_constant=invalid_constant)
    if not isinstance(value,dict): raise ValueError('expected JSON object')
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf-8')).hexdigest()

def check(expected,base,reader=fetch):
    results=[]
    for path,meta in expected['static'].items():
        try:
            body,ct=reader(base,path,meta['bytes'])
            observed=hashlib.sha256(body).hexdigest()
            valid=len(body)==meta['bytes'] and observed==meta['sha256']
            if path.endswith('.txt'):valid=valid and ct=='text/plain'
            if path.endswith('.json'):valid=valid and ct=='application/json'
            results.append({'path':path,'status':'PASS' if valid else 'FAIL','sha256':observed,'bytes':len(body),'contentType':ct})
        except Exception as ex:
            results.append({'path':path,'status':'BLOCKED','reason':type(ex).__name__,'httpStatus':getattr(ex,'code',None)})
    # Required profile endpoints are live JSON responses, not static file bytes.
    # Pin the entire decoded object, including nested requirements, against the release source.
    for path,meta in expected['canonicalJson'].items():
        try:
            body,ct=reader(base,path,meta['maxResponseBytes'])
        except Exception as ex:
            results.append({'path':path,'status':'BLOCKED','reason':type(ex).__name__,'httpStatus':getattr(ex,'code',None)})
            continue
        try:
            observed=json_digest(body)
            valid=ct=='application/json' and len(body)<=meta['maxResponseBytes'] and observed==meta['canonicalSha256']
            results.append({'path':path,'status':'PASS' if valid else 'FAIL','canonicalSha256':observed,'bytes':len(body),'contentType':ct})
        except (ValueError,UnicodeError,RecursionError,OverflowError) as ex:
            results.append({'path':path,'status':'FAIL','reason':str(ex),'contentType':ct})
    for path in expected['builderPaths']:
        try:
            body,ct=reader(base,path,2_000_000);parser=Links();parser.feed(body.decode('utf-8'))
            valid=ct=='text/html' and parser.entry and {'/agent-setup.txt','/memory-setup-contract.json','/docs/project-types/session-handoff-prompts.html#finish-project','/docs/project-types/session-handoff-prompts.html#open-project'}<=parser.hrefs
            results.append({'path':path,'status':'PASS' if valid else 'FAIL','sha256':hashlib.sha256(body).hexdigest(),'entryLinks':valid})
        except Exception as ex:
            results.append({'path':path,'status':'BLOCKED','reason':type(ex).__name__,'httpStatus':getattr(ex,'code',None)})
    return {'expectedDeployment':expected['deployment'],'testedOrigin':base,'scope':'public retrieval only','readyForHostAcceptance':all(r['status']=='PASS' for r in results),'independentAgentExecuted':False,'results':results}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--local-port',type=int,help='optional loopback staging server; never a production result');a=p.parse_args()
    if a.local_port is not None and not 1<=a.local_port<=65535:p.error('invalid local port')
    expected=json.loads(Path(__file__).with_name('public-entry-expected.json').read_text())
    base=expected['origin'] if a.local_port is None else f'http://127.0.0.1:{a.local_port}'
    result=check(expected,base);print(json.dumps(result,indent=2));sys.exit(0 if result['readyForHostAcceptance'] else 1)
