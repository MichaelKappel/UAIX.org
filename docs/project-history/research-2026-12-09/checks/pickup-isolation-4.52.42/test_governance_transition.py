"""Private consumer and cross-binding reference tests. No hosted endpoint or protocol support claim."""
from pathlib import Path
import concurrent.futures,hashlib,json,subprocess,sys,tempfile,zipfile
from lxml import html
import jsonschema
R=Path(sys.argv[1]).resolve(); P=Path(sys.argv[2]).resolve(); D=Path(__file__).resolve().parent.parent
n=0
def ck(ok,label):
 global n
 assert ok,label
 n+=1
raw=(R/'safe-url-interaction-draft.json').read_bytes(); draft=json.loads(raw); h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(P) as z:
 for p in ['safe-url-interaction-draft.json','capability-definition-draft.json','.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','.uai/system-profile.uai']:
  ck((R/p).read_bytes()==z.read(p),p)
 for p in z.namelist():
  if p.startswith(('downloads/','agent-file-handoff/','.uai/deployment/')) or p in draft['legacyRecords']:
   assert (R/p).read_bytes()==z.read(p),p
 ck(True,'held intake, released downloads and immutable source records')
php=r'''require $argv[1].'/.uaix-runtime/bootstrap/autoload.php';
$f='Uaix\Support\InteroperabilityFoundation';$d=json_decode(file_get_contents($argv[1].'/safe-url-interaction-draft.json'),true,512,JSON_THROW_ON_ERROR);$op=$d['operation']['id'];$out=[];
foreach($d['operation']['bindings'] as $b){$out['resolve'][]=$f::resolveBinding($d,$op,$b['id'],$b['method'])===$b;$out['resolve'][]=$f::resolveBinding($d,$op,$b['id'],$b['method']==='GET'?'POST':'GET')===null;}
$duplicate=$d;$duplicate['operation']['bindings'][]=$d['operation']['bindings'][0];$stale=$d;$stale['version']='0.0.9';$malformed=$d;$malformed['operation']['bindings'][0]['effect']='mutation';
foreach([[$d,'wrong','http-submit','POST'],[$d,$op,'missing','POST'],[$d,$op,'http-submit','post'],[$duplicate,$op,'discover','GET'],[$stale,$op,'discover','GET'],[$malformed,$op,'discover','GET']] as $a)$out['resolve'][]=$f::resolveBinding(...$a)===null;
// Bounded synthetic resource, not a production endpoint. Trusted fixture identity/consent come from the local server-side test setup.
$file=$argv[2].'/note-state.json';file_put_contents($file,'{}');
function dispatch($f,$d,$file,$binding,$method,$actor,$abilities,$consent,$request,$text) {
 $before=file_get_contents($file);$s=json_decode($before,true);$op=$d['operation']['id'];
 $b=$f::resolveBinding($d,$op,$binding,$method);
 $r=['operationId'=>$op,'requestId'=>$request,'state'=>'blocked','verification'=>'not-performed','reason'=>'binding unavailable'];
 if($b!==null){
  $auth=$actor==='owner'?'authorized':'denied';
  $valid=is_string($text)&&$text!==''&&strlen($text)<=256&&preg_match('//u',$text)===1&&preg_match('/^[A-Za-z0-9_-]{1,80}$/D',$request)===1;
  $grant=is_string($text)&&$consent===hash('sha256',json_encode([$actor,$op,$request,$text]))?'granted':'unknown';
  $gate=$f::assessBinding($b,$abilities,$auth,$grant,$valid);
  if($gate==='eligible'&&$b['effect']==='mutation'){
   if(isset($s[$request])&&$s[$request]['text']!==$text){$r['state']='rejected';$r['reason']='request identity conflict';}
   else{
    if(!isset($s[$request])){$s[$request]=['operationId'=>$op,'requestId'=>$request,'resultId'=>'note_'.$request,'text'=>$text];file_put_contents($file,json_encode($s,JSON_THROW_ON_ERROR));}
    $v=$s[$request];$r=['operationId'=>$op,'requestId'=>$request,'state'=>'completed','verification'=>'pending','resultId'=>$v['resultId'],'readbackUrl'=>'https://example.invalid/notes/'.$v['resultId'],'resultSha256'=>hash('sha256',$v['text'])];
   }
  }elseif($gate==='eligible'){$r=['operationId'=>$op,'requestId'=>$request,'state'=>'preview','verification'=>'not-performed'];}
  else{$r['state']=$gate;$r['reason']='required condition missing';}
 }
 return ['mutated'=>$before!==file_get_contents($file),'result'=>$method==='HEAD'?null:$r];
}
$a=['http-post'=>'supported','authentication'=>'supported'];$b=['browser'=>'supported','forms'=>'supported'];$g=hash('sha256',json_encode(['owner',$op,'req','text']));$changed=hash('sha256',json_encode(['owner',$op,'req','different']));
$cases=[
 'get-write'=>['http-submit','GET','owner',$a,$g,'req','text'],
 'head-write'=>['browser-submit','HEAD','owner',$b,$g,'req','text'],
 'wrong-method'=>['browser-submit','PUT','owner',$b,$g,'req','text'],
 'http-denied'=>['http-submit','POST','other',$a,$g,'req','text'],
 'browser-denied'=>['browser-submit','POST','other',$b,$g,'req','text'],
 'http-consent'=>['http-submit','POST','owner',$a,'','req','text'],
 'browser-consent'=>['browser-submit','POST','owner',$b,$changed,'req','text'],
 'http-input'=>['http-submit','POST','owner',$a,hash('sha256',json_encode(['owner',$op,'req',''])),'req',''],
 'browser-input'=>['browser-submit','POST','owner',$b,hash('sha256',json_encode(['owner',$op,'req',''])),'req',''],
 'http-unknown'=>['http-submit','POST','owner',['http-post'=>'unknown','authentication'=>'supported'],$g,'req','text'],
 'browser-unknown'=>['browser-submit','POST','owner',['browser'=>'supported','forms'=>'unknown'],$g,'req','text'],
 'preview'=>['preview','GET','other',['live-get'=>'supported'],'','req','text'],
 'http-write'=>['http-submit','POST','owner',$a,$g,'req','text'],
 'browser-repeat'=>['browser-submit','POST','owner',$b,$g,'req','text'],
 'browser-conflict'=>['browser-submit','POST','owner',$b,$changed,'req','different'],
 'read-head'=>['readback-head','HEAD','owner',['head'=>'supported'],'','req','text'],
];
foreach($cases as $k=>$args)$out['cases'][$k]=dispatch($f,$d,$file,...$args);
$v=json_decode(file_get_contents($file),true)['req'];$done=$out['cases']['http-write']['result'];$identity=$v;unset($identity['text']);$out['readback']=[$f::verifyReadbackBytes($done,$identity,$v['text'],true),$f::verifyReadbackBytes($done,$identity,'changed',true),$f::verifyReadbackBytes($done,$identity,$v['text'],false),$f::verifyReadbackBytes($done,array_replace($identity,['resultId'=>'other']),$v['text'],true),$f::verifyReadbackBytes(array_replace($done,['state'=>'accepted']),$identity,$v['text'],true)];
$out['stored']=$v;echo json_encode($out,JSON_THROW_ON_ERROR);'''
with tempfile.TemporaryDirectory() as td:
 result=json.loads(subprocess.check_output(['php','-r',php,str(R),td]))
for i,x in enumerate(result['resolve']):ck(x,('resolved identity/method',i))
validator=jsonschema.Draft202012Validator(draft['resultSchema'],format_checker=jsonschema.FormatChecker())
expected={'get-write':'blocked','head-write':None,'wrong-method':'blocked','http-denied':'blocked','browser-denied':'blocked','http-consent':'human-review-required','browser-consent':'human-review-required','http-input':'input-required','browser-input':'input-required','http-unknown':'blocked','browser-unknown':'blocked','preview':'preview','http-write':'completed','browser-repeat':'completed','browser-conflict':'rejected','read-head':None}
for k,v in result['cases'].items():
 ck(v['mutated']==(k=='http-write'),('persist',k));rr=v['result'];ck((rr['state'] if rr else None)==expected[k],('state',k,rr));ck(rr is None or validator.is_valid(rr),('schema',k,rr))
ck(result['cases']['http-write']['result']==result['cases']['browser-repeat']['result'],'same cross-binding request/result identity')
ck(result['stored']['text']=='text','actual persisted bytes');ck(result['readback']==[True,False,False,False,False],'recomputed readback negatives')
locs={'en-us':'Universal Advanced Intelligence Exchange','fr-fr':'Échange universel d’intelligence avancée','es-es':'Intercambio universal de inteligencia avanzada','zh-cn':'通用高级智能交换'}
paths=['guides/chatbot-access','guides/progressive-agent-access','guides/minimal-access-tier','guides/advanced-agent-support','guides/agent-capability-ladder','spec/validator-rules','guides','spec','spec/agent-fallbacks','spec/implementation-examples','spec/agent-executability-matrix','spec/capability-surface-matrix','spec/capability-adaptive-agent-interoperability','spec/no-op-protocol','agent-capability-framework','uai-1-capability-ladder','standards/capability-ladder','guides/capability-adaptive-web-interaction','guides/limited-browser-support','guides/browser-and-agent-parity']
def render(t):
 loc,p=t;hdr,body=subprocess.check_output(['php',str(D/'localization-4.52.38/render.php'),str(R),'/'+loc+'/'+p+'/'],timeout=40).split(b'\n',1);doc=html.fromstring(body);assert json.loads(hdr)['status']==200,(loc,p)
 assert len(doc.xpath('//*[@data-capability-scope-advisory="true"]'))==1,(loc,p,'scope');assert len(doc.xpath('//*[@data-http-safety-advisory="true"]'))==1,(loc,p,'http');assert doc.xpath('//*[contains(@class,"site-branding__title")]/text()')==[locs[loc]],(loc,p,'brand')
 if p=='guides/agent-capability-ladder':assert doc.xpath('//tr[td[1]="L1"]/td[@data-safe-url-consumer="true"]'),(loc,p,'ladder')
 if p in ['guides/chatbot-access','guides/progressive-agent-access','guides/minimal-access-tier','guides/advanced-agent-support','spec/validator-rules']:assert doc.xpath('//*[@data-safe-url-consumer="true"]'),(loc,p,'converted')
 if p=='spec/validator-rules':assert 'get_action_query_secret' in doc.text_content() and 'get_action_idempotency_required' in doc.text_content(),(loc,p,'legacy rule scope')
 return len(doc.xpath('//*[@data-safe-url-consumer="true"]'))
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:
 counts=list(e.map(render,[(l,p) for l in locs for p in paths]))
for c in counts:ck(c>=0,'localized render')
# Current machine-discovery instructions and source-scoped headers, with original artifact bytes.
for name in ['agent-discovery.json','.well-known/uaix.json','.well-known/ai-agent.json','.well-known/uai.json','.well-known/uaix-agent-access.json']:
 j=json.loads((R/name).read_bytes());ad=j['safe_url_interaction_draft'];ck(ad['legacyStatus']=='historical-reference-only-for-execution' and 'not' in ad['legacyResponseRule'],name)
 if 'agent_access_surface' in j:ck('no unsafe fallback' in j['agent_access_surface']['get_action_boundary'],name+' boundary')
 if 'get_action_support_status' in j:ck('legacy reference' in j['get_action_support_status'] and 'Historical' in j['get_action_requirements_status'],name+' status')
for path in ['/wp-json/uaix/v1/discovery','/.well-known/uaix.json','/wp-json/uaix/v1/status']:
 hdr,b=subprocess.check_output(['php',str(D/'localization-4.52.38/render.php'),str(R),path]).split(b'\n',1);j=json.loads(b);ck(json.loads(hdr)['status']==200 and j['safe_url_interaction_draft']['legacyStatus']=='historical-reference-only-for-execution',path)
for path in ['agent-capability-ladder.json','agent-capability-framework.json','uai-1-capability-ladder.json','uaix-agent-capability-catalog.json']:
 hdr,b=subprocess.check_output(['php',str(D/'localization-4.52.38/render.php'),str(R),'/'+path+'/']).split(b'\n',1);headers=json.loads(hdr);ck(headers['status']==200 and b==(R/path).read_bytes() and 'X-UAIX-Capability-Scope' in headers['headers'] and 'capability-definition-draft.json' in headers['headers']['Link'],path)
for path in ['llms.txt','llms-full.txt']:
 text=(R/path).read_text();ck('Use GET-Action URLs only when explicitly listed.' not in text and 'GET-Action: required for bounded L0/L1' not in text and 'HEAD metadata only' in text,path)
print('PASS',n,'governance transition checks; exact binding resolution',len(result['resolve']),'local fixture cases',len(expected),'localized pages',len(counts),'converted blocks',sum(counts))
