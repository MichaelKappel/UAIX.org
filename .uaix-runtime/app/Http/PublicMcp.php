<?php
declare(strict_types=1);
namespace Uaix\Http;
use Uaix\Domain\Api\SystemClock;
use Uaix\Http\RateLimit\FileRateLimiter;

/** Public-only, stateless MCP 2026-07-28 reference profile, not a general MCP runtime. */
final class PublicMcp {
    private const VERSION='2026-07-28';
    private const RESOURCE='https://uaix.org/public-answers.json';
    private const CONTRACT='https://uaix.org/public-operations.json';
    private const MAX_BYTES=16384;
    private static bool $setupOnly=false;
    private static bool $legacy=false;
    private static function tools(string $root):array { $all=(new PublicOperations($root))->tools();return self::$setupOnly?array_values(array_filter($all,fn($t)=>in_array($t->name,PublicSetup::NAMES,true))):$all; }
    private static function resources():array {return self::$setupOnly?[['uri'=>PublicSetup::URI,'name'=>'memory-setup-contract.json','title'=>'Canonical public setup option projection','mimeType'=>'application/json']]:[['uri'=>self::RESOURCE,'name'=>'public-answers.json','title'=>'Reviewed UAIX public answers','mimeType'=>'application/json'],['uri'=>self::CONTRACT,'name'=>'public-operations.json','title'=>'Public operation contracts','mimeType'=>'application/json']];}
    private static function resource(string $root,string $uri):array {if(!in_array($uri,array_column(self::resources(),'uri'),true))throw new \InvalidArgumentException('Resource not found');$file=match($uri){self::RESOURCE=>'/public-answers.json',self::CONTRACT=>'/public-operations.json',PublicSetup::URI=>'/memory-setup-contract.json'};if($uri===PublicSetup::URI)new PublicSetup($root);$bytes=file_get_contents($root.$file);if(!is_string($bytes))throw new \RuntimeException('Resource unavailable');if($uri===self::RESOURCE&&hash('sha256',$bytes)!==(new PublicKnowledge($root))->digest||$uri===self::CONTRACT&&hash('sha256',$bytes)!==(new PublicOperations($root))->digest)throw new \RuntimeException('Resource changed');return ['contents'=>[['uri'=>$uri,'mimeType'=>'application/json','text'=>$bytes]]];}
    private static function execute(string $root,string $name,mixed $args):array {if(self::$setupOnly&&!in_array($name,PublicSetup::NAMES,true))throw new \OutOfBoundsException('Unknown setup tool');if(!$args instanceof \stdClass)throw new \InvalidArgumentException('Arguments must be an object');try{$o=(new PublicOperations($root))->call($name,$args);return ['content'=>[['type'=>'text','text'=>$o['text']]],'structuredContent'=>$o['result'],'isError'=>false];}catch(\InvalidArgumentException $e){return ['content'=>[['type'=>'text','text'=>$e->getMessage()]],'isError'=>true];}}
    private static function respond(int $status, array $data): never {
        http_response_code($status); header('Content-Type: application/json; charset=utf-8');
        echo json_encode($data,JSON_THROW_ON_ERROR|JSON_UNESCAPED_SLASHES|JSON_UNESCAPED_UNICODE);exit;
    }
    private static function error(int $status,int $code,string $message,mixed $id=null,?array $data=null): never {
        $e=['code'=>$code,'message'=>$message];if ($data!==null) $e['data']=$data;
        self::respond($status,['jsonrpc'=>'2.0','id'=>$id,'error'=>$e]);
    }
    private static function success(mixed $id,array $r): never {
        self::respond(200,['jsonrpc'=>'2.0','id'=>$id,'result'=>self::$legacy?$r:(['resultType'=>'complete']+$r+['_meta'=>['io.modelcontextprotocol/serverInfo'=>['name'=>'UAIX public knowledge','version'=>'1.0.0']]])]);
    }
    private static function accepts(string $raw,string $mime): bool {
        foreach(explode(',',$raw) as $part){$p=array_map('trim',explode(';',$part));if(strtolower($p[0])!==$mime)continue; $q=1.0;foreach(array_slice($p,1) as $v)if(preg_match('/^q\s*=\s*(.*)$/i',$v,$m))$q=is_numeric($m[1])?(float)$m[1]:0; if($q>0 && $q<=1)return true;}return false;
    }
    private static function headerName(): ?string {
        $h=$_SERVER['HTTP_MCP_NAME']??null;if(!is_string($h))return null;
        if(preg_match('/\A=\?base64\?([A-Za-z0-9+\/=]+)\?=\z/D',$h,$m)){ $v=base64_decode($m[1],true);return is_string($v)?$v:null; }
        return $h;
    }
    public static function serve(string $root,bool $setupOnly=false): never {
        self::$setupOnly=$setupOnly;self::$legacy=false;
        ini_set('display_errors','0');header('Cache-Control: private, no-store, no-transform');header('X-Robots-Tag: noindex, nofollow, noarchive');header('X-Content-Type-Options: nosniff');header('Referrer-Policy: no-referrer');
        $origin=$_SERVER['HTTP_ORIGIN']??'';
        if(($origin!=='' && $origin!=='https://uaix.org')||($_SERVER['HTTP_SEC_FETCH_SITE']??'')==='cross-site')self::error(403,-32600,'Origin not allowed');
        if(($_SERVER['REQUEST_METHOD']??'')!=='POST'){header('Allow: POST');self::error(405,-32600,'POST required');}
        if(($_SERVER['QUERY_STRING']??'')!=='')self::error(400,-32600,'Query string not supported');
        if(strtolower(trim(explode(';',$_SERVER['CONTENT_TYPE']??'')[0]))!=='application/json')self::error(415,-32600,'JSON required');
        $accept=$_SERVER['HTTP_ACCEPT']??'';if(!self::accepts($accept,'application/json')||!self::accepts($accept,'text/event-stream'))self::error(406,-32600,'Both JSON and SSE must be accepted');
        if((int)($_SERVER['CONTENT_LENGTH']??0)>self::MAX_BYTES)self::error(413,-32600,'Input too large');
        try{$d=(new FileRateLimiter($root.'/.uaix-runtime/var/cache/'.($setupOnly?'mcp-setup-rate-limit.json':'mcp-rate-limit.json'),new SystemClock()))->consume('mcp:'.($_SERVER['REMOTE_ADDR']??'unknown'),120,60);}catch(\Throwable){self::error(503,-32603,'Rate limiter unavailable');}
        if(!$d->allowed){header('Retry-After: '.$d->retryAfter);self::error(429,-32603,'Rate limited');}
        $raw=file_get_contents('php://input',false,null,0,self::MAX_BYTES+1);if(!is_string($raw)||strlen($raw)>self::MAX_BYTES)self::error(413,-32600,'Input too large');
        try{$q=StrictPublicJson::decode($raw);}catch(\Throwable){self::error(400,-32700,'Parse error');}
        if($setupOnly&&$q instanceof \stdClass&&(($q->method??null)==='initialize'||($_SERVER['HTTP_MCP_PROTOCOL_VERSION']??'')==='2025-11-25'))self::legacyServe($root,$q);
        if(!$q instanceof \stdClass || ($q->jsonrpc??null)!=='2.0'|| !is_string($q->method??null)|| (!is_int($q->id??null)&&!is_string($q->id??null))|| (is_string($q->id)&&strlen($q->id)>128) || array_diff(array_keys(get_object_vars($q)),['jsonrpc','id','method','params']))self::error(400,-32600,'Invalid request');
        $id=$q->id;$method=$q->method;$p=$q->params??null;
        if($method==='initialize')self::error(400,-32022,'Unsupported protocol version',$id,['supported'=>[self::VERSION],'requested'=>'unsupported']);
        if(!$p instanceof \stdClass || !($p->_meta??null) instanceof \stdClass)self::error(400,-32020,'Required request metadata missing',$id);
        $meta=$p->_meta;$ver=$meta->{'io.modelcontextprotocol/protocolVersion'}??null;
        if(!is_string($ver)||($_SERVER['HTTP_MCP_PROTOCOL_VERSION']??null)!==$ver||($_SERVER['HTTP_MCP_METHOD']??null)!==$method)self::error(400,-32020,'Header or metadata mismatch',$id);
        if($ver!==self::VERSION)self::error(400,-32022,'Unsupported protocol version',$id,['supported'=>[self::VERSION],'requested'=>'unsupported']);
        $info=$meta->{'io.modelcontextprotocol/clientInfo'}??null;$caps=$meta->{'io.modelcontextprotocol/clientCapabilities'}??null;
        if(($info!==null&&(!$info instanceof \stdClass||!is_string($info->name??null)||!is_string($info->version??null)))||!$caps instanceof \stdClass)self::error(400,-32602,'Invalid client metadata or missing capabilities',$id);
        $field=match($method){'tools/call','prompts/get'=>'name','resources/read'=>'uri',default=>null};
        if($field!==null && (!is_string($p->$field??null)||self::headerName()!==$p->$field))self::error(400,-32020,'Mcp-Name mismatch',$id);
        $allowed=match($method){'server/discover'=>['_meta'],'tools/list','resources/list','resources/templates/list'=>['_meta','cursor'],'tools/call'=>['_meta','name','arguments'],'resources/read'=>['_meta','uri'],default=>null};
        if($allowed===null)self::error(404,-32601,'Method not found',$id);
        if(array_diff(array_keys(get_object_vars($p)),$allowed)||property_exists($p,'cursor'))self::error(400,-32602,'Unsupported parameters or cursor',$id);
        $cache=['ttlMs'=>0,'cacheScope'=>'public'];
        if($method==='server/discover')self::success($id,['supportedVersions'=>[self::VERSION],'capabilities'=>['tools'=>(object)[],'resources'=>(object)[]],'_meta'=>['io.modelcontextprotocol/serverInfo'=>['name'=>'UAIX public knowledge','version'=>'1.0.0']],'instructions'=>$setupOnly?'Public setup vocabulary and guidance only. Never transmit project content.':'Read-only public knowledge, project and role catalogs, generic work templates and setup configuration. No private project context, agent launch, project writes or credentials.']+$cache);
        if($method==='tools/list'){try{self::success($id,['tools'=>self::tools($root)]+$cache);}catch(\Throwable){self::error(503,-32603,'Public operation contract unavailable',$id);}}
        if($method==='resources/list')self::success($id,['resources'=>self::resources()]+$cache);
        if($method==='resources/templates/list')self::success($id,['resourceTemplates'=>[]]+$cache);
        try{
            if($method==='resources/read'){try{self::success($id,self::resource($root,$p->uri)+$cache);}catch(\InvalidArgumentException){self::error(400,-32602,'Resource not found',$id);}}
            $args=property_exists($p,'arguments')?$p->arguments:(object)[];if(!$args instanceof \stdClass)self::error(400,-32602,'Arguments must be an object',$id);
            try{self::success($id,self::execute($root,$p->name,$args));}catch(\OutOfBoundsException){self::error(400,-32602,'Unknown tool',$id);}
        }catch(\Throwable){self::error(503,-32603,'Public registry unavailable',$id);}
    }
    private static function legacyServe(string $root,\stdClass $q): never {
        self::$legacy=true;$method=$q->method??null;$id=$q->id??null;$p=$q->params??(object)[];
        if(($q->jsonrpc??null)!=='2.0'||!is_string($method)||!$p instanceof \stdClass||array_diff(array_keys(get_object_vars($q)),['jsonrpc','id','method','params'])||($id!==null&&!is_int($id)&&!is_string($id))||(is_string($id)&&strlen($id)>128))self::error(400,-32600,'Invalid request');
        if($method==='initialize'){
            if(isset($_SERVER['HTTP_MCP_PROTOCOL_VERSION'])&&$_SERVER['HTTP_MCP_PROTOCOL_VERSION']!=='2025-11-25')self::error(400,-32602,'Protocol header mismatch',$id);
            if($id===null||($p->protocolVersion??null)!=='2025-11-25'||!($p->capabilities??null) instanceof \stdClass||!($p->clientInfo??null) instanceof \stdClass||!is_string($p->clientInfo->name??null)||!is_string($p->clientInfo->version??null))self::error(400,-32602,'Supported legacy profile requires 2025-11-25',$id);
            self::success($id,['protocolVersion'=>'2025-11-25','capabilities'=>['tools'=>(object)[],'resources'=>(object)[]],'serverInfo'=>['name'=>'uaix-memory-setup','version'=>'1.0.0'],'instructions'=>'Public configuration only. Private project content and file operations stay in the authorized client.']);
        }
        if($id===null){if(in_array($method,['notifications/initialized','notifications/cancelled'],true)){http_response_code(202);exit;}self::error(400,-32600,'Unsupported notification');}
        $fields=match($method){'ping','tools/list','resources/list','resources/templates/list'=>['_meta'],'tools/call'=>['_meta','name','arguments'],'resources/read'=>['_meta','uri'],default=>null};
        if($fields===null)self::error(200,-32601,'Method not found',$id);if(array_diff(array_keys(get_object_vars($p)),$fields))self::error(200,-32602,'Unsupported parameters',$id);
        try{
            if($method==='ping')self::respond(200,['jsonrpc'=>'2.0','id'=>$id,'result'=>(object)[]]);
            if($method==='tools/list')self::success($id,['tools'=>self::tools($root)]);
            if($method==='resources/list')self::success($id,['resources'=>self::resources()]);
            if($method==='resources/templates/list')self::success($id,['resourceTemplates'=>[]]);
            if($method==='resources/read'){if(!is_string($p->uri??null))throw new \InvalidArgumentException('URI required');self::success($id,self::resource($root,$p->uri));}
            if(!is_string($p->name??null))throw new \InvalidArgumentException('Tool name required');self::success($id,self::execute($root,$p->name,property_exists($p,'arguments')?$p->arguments:(object)[]));
        }catch(\OutOfBoundsException|\InvalidArgumentException){self::error(200,-32602,'Unknown or invalid public operation',$id);}catch(\Throwable){self::error(503,-32603,'Public setup unavailable',$id);}
    }
}
