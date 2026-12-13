"""Local source and SSR foundation checks; no claim of hosted or normative acceptance."""
from pathlib import Path
import sys, subprocess, json, re, hashlib, concurrent.futures
from lxml import html
R=Path(sys.argv[1]).resolve(); D=Path(__file__).resolve().parent.parent
p=R/'.uai/interoperability-program.uai'; registry=json.loads(p.read_text().split('### Canonical proposed capability definitions (INT-01)')[1].split('```json\n')[1].split('```')[0]); assert registry['status']=='proposed-not-normative'
for path, rec in registry['legacySources'].items():
 assert hashlib.sha256((R/path).read_bytes()).hexdigest()==rec['sha256']
 assert rec['levels']
assert len(registry['proposedProfiles'])==8 and len(set(registry['independentAbilities']))==len(registry['independentAbilities'])
code='''require $argv[1].'/.uaix-runtime/bootstrap/autoload.php'; $f='Uaix\\Support\\InteroperabilityFoundation'; $cases=[]; foreach(['GET','HEAD','POST','PUT','PATCH','DELETE','BOGUS'] as $m)foreach(['read','preview','existing-status','existing-result','mutation','unknown'] as $e)$cases[]=[$m,$e,$f::permitsMethod($m,$e)]; $assess=[]; foreach(['supported','unsupported','unknown','prerequisites-required','unavailable','unauthorized'] as $s)foreach(['authorized','denied','unknown','consent-required'] as $a)$assess[]=[$s,$a,$f::assess(['mcp'],['mcp'=>$s,'browser'=>'unsupported'],$a)]; echo json_encode([$cases,$assess,$f::assess(['mcp'],[],'authorized')]);'''
cases,assess,absent=json.loads(subprocess.check_output(['php','-r',code,str(R)]));
for m,e,v in cases:assert v==((m in ('GET','HEAD') and e in ('read','preview','existing-status','existing-result')) or (m in ('POST','PUT','PATCH','DELETE') and e=='mutation'))
for s,a,v in assess:assert v['eligibleForFurtherChecks']==(s=='supported' and a=='authorized') and v['missingCapabilities']==([] if s=='supported' else ['mcp'])
assert absent['missingCapabilities']==['mcp'] and not absent['eligibleForFurtherChecks']
locales={'en-us':'Universal Advanced Intelligence Exchange','fr-fr':'Échange universel d’intelligence avancée','es-es':'Intercambio universal de inteligencia avanzada','zh-cn':'通用高级智能交换'}
paths=['','guides/get-action-pattern/','guides/get-action-security/','spec/get-action-pattern/','spec/get-action-security-boundaries/']
def check(pair):
 l,path=pair; raw=subprocess.check_output(['php',str(D/'localization-4.52.38/render.php'),str(R),'/'+l+'/'+path],timeout=40); h,b=raw.split(b'\n',1);assert json.loads(h)['status']==200; t=html.fromstring(b.decode());assert t.xpath('//*[contains(@class,"site-branding__title")]/text()')==[locales[l]],(l,path)
 if path:assert len(t.xpath('//*[@data-http-safety-advisory="true"]'))==1 and not t.xpath('//pre[contains(.,"openThisUrlToStartAMeeting")]'),(l,path)
 else:assert locales[l] in t.text_content()
 return (l,path)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e: results=list(e.map(check,[(l,p) for l in locales for p in paths]))
print(f'PASS: {len(registry["legacySources"])} source identities, 8 draft profiles, {len(cases)} method/effect and {len(assess)+1} capability/authority cases, {len(results)} local rendered pages. No live or independent acceptance.')
