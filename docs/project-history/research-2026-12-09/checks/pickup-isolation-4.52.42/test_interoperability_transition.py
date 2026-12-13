"""Actual local reference gates, synthetic persisted resource, draft/discovery and branding checks.
No external mutation, normative adoption or independent client/receiver claim."""
from pathlib import Path
import copy, json, hashlib, subprocess, tempfile, sys, zipfile, concurrent.futures
from lxml import html
import jsonschema
R=Path(sys.argv[1]).resolve(); parent=Path(sys.argv[2]); C=Path(__file__).resolve().parent.parent
J=lambda p:json.loads((R/p).read_bytes()); H=lambda b:hashlib.sha256(b).hexdigest(); n=0
def ck(value,label):
    global n
    assert value,label;n+=1
registry=json.loads((R/'.uai/interoperability-program.uai').read_text().split('### Canonical proposed capability definitions (INT-01)')[1].split('```json\n')[1].split('```')[0]); draft=J('safe-url-interaction-draft.json')
ck(draft['version']=='0.1.0' and draft['status']=='proposed-not-normative','version boundary')
ck(J('capability-definition-draft.json')['definition']==registry and J('capability-definition-draft.json')['status']=='proposed-not-normative','derived public capability projection')
with zipfile.ZipFile(parent) as z:
    for p,d in draft['legacyRecords'].items():ck(H((R/p).read_bytes())==d==H(z.read(p)),p)
    for p in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','.uai/system-profile.uai','downloads/uaix-uai-1-agent-skill-v0.1.0.zip']:
        ck((R/p).read_bytes()==z.read(p),p)
    for p in z.namelist():
        if p.startswith(('agent-file-handoff/','.uai/deployment/')):assert (R/p).read_bytes()==z.read(p),p
    ck(True,'held originals and historical deployment bytes')
validator=jsonschema.Draft202012Validator(draft['resultSchema'],format_checker=jsonschema.FormatChecker());validator.check_schema(draft['resultSchema'])
for e in draft['examples']:ck(validator.is_valid(e),e)
for e in [dict(draft['examples'][0],state='ok'),dict(draft['examples'][1],verification='matched'),dict(draft['examples'][2],readbackUrl='http://example.invalid/secret'),dict(draft['examples'][2],readbackUrl='https://user:secret@example.invalid/path'),dict(draft['examples'][2],readbackUrl='https://example.invalid/path?token=secret'),dict(draft['examples'][3],verification='pending'),dict(draft['examples'][1],resultId='premature'),dict(draft['examples'][2],resultSha256='bad')]:ck(not validator.is_valid(e),e)
# Execute the reference PHP method/authority gate; persist synthetic notes only in an isolated test directory.
php=r'''require $argv[1].'/.uaix-runtime/bootstrap/autoload.php';
$f='Uaix\Support\InteroperabilityFoundation';$in=json_decode(stream_get_contents(STDIN),true,512,JSON_THROW_ON_ERROR);$out=[];
foreach($in['lookups'] as $a)$out['lookups'][]=$f::legacyDefinition($in['registry'],...$a);
foreach($in['bindings'] as $a)$out['bindings'][]=$f::assessBinding(...$a);
$file=$argv[2].'/state.json';file_put_contents($file,'{}');$fixture=[];
function fixture($f,$file,$binding,$method,$authority,$consent,$input,$request) {
  $binding['method']=$method;$abilities=array_fill_keys($binding['requiredAbilities'],'supported');
  $before=file_get_contents($file);$state=json_decode($before,true);$gate=$f::assessBinding($binding,$abilities,$authority,$consent,is_string($input)&&$input!=='');
  $result=['operationId'=>'example.note.create','requestId'=>$request,'state'=>$gate,'verification'=>'not-performed'];
  if($gate==='eligible'){
    if($binding['effect']==='mutation'){
      if(!isset($state[$request])){$state[$request]=['operationId'=>'example.note.create','requestId'=>$request,'resultId'=>'note_'.$request,'text'=>$input];file_put_contents($file,json_encode($state));}
      elseif($state[$request]['text']!==$input){$result['state']='rejected';$result['reason']='request identity conflict';return [$before,file_get_contents($file),$result];}
      $actual=$state[$request];$result['state']='completed';$result['verification']='pending';$result['resultId']=$actual['resultId'];$result['resultSha256']=hash('sha256',$actual['text']);$result['readbackUrl']='https://example.invalid/notes/'.$actual['resultId'];
    }else{$result['state']='preview';}
  }elseif(in_array($gate,['blocked','human-review-required','input-required'])){$result['reason']='fixture gate';}
  return [$before,file_get_contents($file),$method==='HEAD'?null:$result];
}
$bs=array_column($in['draft']['operation']['bindings'],null,'id');$w=$bs['http-submit'];$r=$bs['readback'];$p=$bs['preview'];
foreach(['GET','HEAD'] as $m)$fixture['unsafe-'.$m]=fixture($f,$file,$w,$m,'authorized','granted','hello','req');
$fixture['preview']=fixture($f,$file,$p,'GET','unknown','unknown','hello','req');
$fixture['denied']=fixture($f,$file,$w,'POST','denied','granted','hello','req');
$fixture['consent']=fixture($f,$file,$w,'POST','authorized','unknown','hello','req');
$fixture['input']=fixture($f,$file,$w,'POST','authorized','granted','','req');
$fixture['write']=fixture($f,$file,$w,'POST','authorized','granted','hello','req');
$fixture['repeat']=fixture($f,$file,$w,'POST','authorized','granted','hello','req');
$fixture['conflict']=fixture($f,$file,$w,'POST','authorized','granted','changed','req');
$fixture['read']=fixture($f,$file,$r,'GET','authorized','unknown','hello','req');
$fixture['head']=fixture($f,$file,$bs['readback-head'],'HEAD','authorized','unknown','hello','req');
$state=json_decode(file_get_contents($file),true);$actual=$state['req'];$actual['resultSha256']=hash('sha256',$actual['text']);$done=$fixture['write'][2];
$wrong=$actual;$wrong['resultSha256']=hash('sha256','changed');$other=$actual;$other['resultId']='wrong';
$out['readback']=[$f::matchesReadback($done,$actual,true),$f::matchesReadback($done,$actual,false),$f::matchesReadback($done,$wrong,true),$f::matchesReadback($done,$other,true)];
$out['fixture']=$fixture;$out['state']=$state;echo json_encode($out);'''
lookups=[];expected=[]
for path,r in registry['legacySources'].items():
    ck(H((R/path).read_bytes())==r['sha256'],path)
    for k,v in r['levels'].items():lookups.append([path,r['sha256'],k]);expected.append(v)
    for a in [[path,'0'*64,'L2'],[path,r['sha256'],'L9'],['',r['sha256'],'L2']]:lookups.append(a);expected.append(None)
checks=[];states=[]
for b in draft['operation']['bindings']:
    supported={a:'supported' for a in b['requiredAbilities']}
    checks.append([b,supported,'authorized','granted',True]);states.append('eligible')
    for state in ['unknown','unsupported','unavailable','unauthorized','prerequisites-required']:
        checks.append([b,{**supported,b['requiredAbilities'][0]:state},'authorized','granted',True]);states.append('blocked')
    if b['authority']=='authenticated-owned':
        for auth in ['denied','unknown','consent-required']:checks.append([b,supported,auth,'granted',True]);states.append('blocked')
    if b['effect']=='mutation':
        checks.extend([[b,supported,'authorized','unknown',True],[b,supported,'authorized','granted',False],[dict(b,method='GET'),supported,'authorized','granted',True],[dict(b,authority='public-read'),supported,'authorized','granted',True],[dict(b,consentRequired=False),supported,'authorized','granted',True]])
        states.extend(['human-review-required','input-required','blocked','blocked','blocked'])
with tempfile.TemporaryDirectory() as t:
    v=json.loads(subprocess.check_output(['php','-r',php,str(R),t],input=json.dumps({'registry':registry,'draft':draft,'lookups':lookups,'bindings':checks}).encode()))
for i,(a,b) in enumerate(zip(v['lookups'],expected,strict=True)):ck(a==b,('lookup',lookups[i]))
for i,(a,b) in enumerate(zip(v['bindings'],states,strict=True)):ck(a==b,('binding',checks[i],a,b))
for k,(before,after,out) in v['fixture'].items():
    ck((before!=after)==(k=='write'),('persist',k));ck(out is None if 'HEAD' in k or k=='head' else validator.is_valid(out),('result',k,out))
ck(v['fixture']['write'][2]['state']=='completed' and v['fixture']['repeat'][2]==v['fixture']['write'][2],'same request result');ck(v['fixture']['conflict'][2]['state']=='rejected','changed request rejected');ck(v['state']['req']['text']=='hello' and len(v['state'])==1,'actual final bytes');ck(v['readback']==[True,False,False,False],'authorized readback and mismatch controls')
# Check served native pages and actual machine advisories; Apache header declaration is source-inspected only.
def render(path):
    h,b=subprocess.check_output(['php',str(C/'localization-4.52.38/render.php'),str(R),path],timeout=40).split(b'\n',1);return json.loads(h),b
locs={'en-us':'Universal Advanced Intelligence Exchange','fr-fr':'Échange universel d’intelligence avancée','es-es':'Intercambio universal de inteligencia avanzada','zh-cn':'通用高级智能交换'}
paths=['','about/','about/mission/','specification/uai-1/','press/','guides/uaix-uai-1-agent-skill/','get-action-compatibility/']
def page(args):
    loc,path=args;h,b=render('/'+loc+'/'+path);t=html.fromstring(b.decode());assert h['status']==200 and t.xpath('//*[contains(@class,"site-branding__title")]/text()')==[locs[loc]],(loc,path)
    if path=='get-action-compatibility/':assert t.xpath('//*[@data-http-safety-advisory="true"]') and t.xpath('//a[@href="/safe-url-interaction-draft.json"]'),loc
    if path=='guides/uaix-uai-1-agent-skill/' and loc=='en-us':assert '/downloads/uaix-uai-1-agent-skill-v0.1.1.zip' in b.decode() and H((R/'downloads/uaix-uai-1-agent-skill-v0.1.1.zip').read_bytes()).upper() in b.decode(),loc
    if loc=='en-us' and path in ('about/','about/mission/','specification/uai-1/','press/'):assert 'Universal Artificial Intelligence' not in t.text_content(),path
    return True
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:
    for val in e.map(page,[(l,p) for l in locs for p in paths]):ck(val,'localized render')
for p in ['agent-discovery.json','.well-known/uaix.json','.well-known/uai.json','.well-known/ai-agent.json','.well-known/uaix-agent-access.json']:
    j=J(p);ck(j['current_terminology']['UAIX']==locs['en-us'] and j['safe_url_interaction_draft']['status']=='proposed-not-normative',p)
for p in ['/wp-json/uaix/v1/status','/wp-json/uaix/v1/discovery','/.well-known/uaix.json']:
    h,b=render(p);j=json.loads(b);ck(h['status']==200 and j['current_terminology']['AI']=='Advanced Intelligence' and j['safe_url_interaction_draft']['status']=='proposed-not-normative',p)
h,b=render('/safe-url-interaction-draft.json/');ck(h['status']==200 and json.loads(b)==draft,'native draft retrieval')
h,b=render('/capability-definition-draft.json/');ck(h['status']==200 and json.loads(b)['definition']==registry,'native capability draft retrieval')
for p,d in draft['legacyRecords'].items():
    h,b=render('/'+p+'/');ck(h['status']==200 and H(b)==d and 'safe-url-interaction-draft.json' in h['headers']['Link'] and 'X-UAIX-Safety-Advisory' in h['headers'],p)
with zipfile.ZipFile(R/'downloads/uaix-uai-1-agent-skill-v0.1.1.zip') as z:
    ck(z.testzip() is None,'skill CRC')
    for p in z.namelist():ck(z.read(p)==(R/'assets/agent-skills'/p).read_bytes(),p)
print('PASS',n,'draft transition checks; scoped legacy labels:',len(expected),'binding cases:',len(states),'fixture cases:',len(v['fixture']),'localized pages:',len(locs)*len(paths))
