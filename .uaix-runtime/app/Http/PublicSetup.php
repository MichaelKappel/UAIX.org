<?php
declare(strict_types=1);
namespace Uaix\Http;
/** Public setup facade over the existing verified Wizard data, not a project executor. */
final class PublicSetup {
    public const NAMES=['uaix_get_memory_configuration','uaix_resolve_memory_setup','uaix_get_memory_bundle','uaix_get_setup_guidance'];
    public const URI='https://uaix.org/memory-setup-contract.json';
    private const API='https://uaix.org/wp-json/uaix/v1/ai-memory-package-wizard';
    private array $config; private array $source; private array $modes; private array $bundles;
    public function __construct(private string $root){
        $base=$root.'/.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard';
        $this->source=json_decode(file_get_contents($base.'.source-manifest.json'),true,32,JSON_THROW_ON_ERROR);
        $o=file_get_contents($base.'.setup-options.json');$c=file_get_contents($base.'.client.json');
        if(hash('sha256',$o)!==$this->source['setup_options']['sha256']||hash('sha256',$c)!==$this->source['client_payload']['sha256'])throw new \RuntimeException('Wizard source mismatch');
        $p=json_decode($c,true,64,JSON_THROW_ON_ERROR)['payload'];$this->modes=array_column($p['setup_modes'],null,'id');$this->bundles=array_column($p['bundles'],null,'id');
        $this->config=json_decode(file_get_contents($root.'/memory-setup-contract.json'),true,64,JSON_THROW_ON_ERROR);
        if($this->config['source']['optionsSha256']!==hash('sha256',$o)||$this->config['source']['clientSha256']!==hash('sha256',$c)||$this->config['source']['projectCatalogSha256']!==hash_file('sha256',$root.'/assets/project-types/project-types.json')||$this->config['source']['localeCatalogSha256']!==hash_file('sha256',$root.'/.uaix-runtime/config/locales.json'))throw new \RuntimeException('Projection stale');
    }
    private function check(array $fields,array $allowed,array $required=[]):void{if(array_diff(array_keys($fields),$allowed)||array_diff($required,array_keys($fields)))throw new \InvalidArgumentException('Only declared public configuration fields are accepted.');}
    private function enum(mixed $value,array $values): string {if(!is_string($value)||!in_array($value,$values,true))throw new \InvalidArgumentException('Invalid public selection.');return $value;}
    public function call(string $name,\stdClass $args):array {
        $a=get_object_vars($args);$base=['executionPerformedByUAIX'=>false,'acceptsPrivateFiles'=>false];
        if($name===self::NAMES[0]){$this->check($a,[]);return $base+['configuration'=>$this->config];}
        if($name===self::NAMES[2]){
            $this->check($a,['bundleId'],['bundleId']);$id=$this->enum($a['bundleId'],array_keys($this->bundles));$b=$this->bundles[$id];
            $raw=file_get_contents($this->root.'/.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.bundle.'.$id.'.json');$s=json_decode($raw,true,64,JSON_THROW_ON_ERROR);
            if($s['bundle_id']!==$id||$s['fingerprint']!==$b['fingerprint']||$s['source_payload_sha256']!==$this->config['source']['wizardSha256']||count($s['files'])!==$b['canonical_file_count'])throw new \RuntimeException('Bundle mismatch');
            $source=array_column($this->source['bundle_payloads']['bundles'],null,'bundle_id')[$id];if(hash('sha256',$raw)!==$source['sha256'])throw new \RuntimeException('Shard integrity mismatch');
            $manifest=[];foreach($s['files'] as $f){if(strlen($f['content'])!==$f['bytes']||hash('sha256',$f['content'])!==$f['sha256'])throw new \RuntimeException('Bundle file mismatch');$manifest[]=['path'=>$f['path'],'bytes'=>$f['bytes'],'sha256'=>$f['sha256']];}
            return $base+['bundle'=>$b,'shardUrl'=>self::API.'/bundles/'.$id,'shardSha256'=>hash('sha256',$raw),'httpResponseSha256'=>$source['response_sha256'],'files'=>$manifest,'boundary'=>'Optional public reference only; the receiving agent authors project-specific files from selected rules and inspected local evidence. No UAIX-generated project ZIP required. Validate actual local files.'];
        }
        if($name===self::NAMES[3]){$this->check($a,['mode'],['mode']);$mode=$this->enum($a['mode'],array_keys($this->config['workflows']));return $base+['mode'=>$mode,'guidanceUrl'=>$this->config['agentEntry']['operationGuidanceUrls'][$mode],'steps'=>$this->config['workflows'][$mode],'validation'=>$this->config['validation'],'requiredAgentCapabilities'=>$this->config['requiredAgentCapabilities']];}
        if($name!==self::NAMES[1])throw new \OutOfBoundsException('Unknown setup tool');
        $this->check($a,['mode','memory','features','projectTypes','codeScope','locale'],['mode']);$mode=$this->enum($a['mode'],['create','update']);
        $mems=array_column($this->config['memoryOptions'],null,'id');$memory=$this->enum(array_key_exists('memory',$a)?$a['memory']:($mode==='create'?'none':null),array_keys($mems));$m=$mems[$memory];
        $fs=array_column($this->config['features'],null,'id');if(array_key_exists('features',$a)&&!$a['features'] instanceof \stdClass)throw new \InvalidArgumentException('Features must be an object.');$f=get_object_vars($a['features']??(object)[]);$this->check($f,array_keys($fs),$mode==='update'?array_keys($fs):[]);
        $selection=[];foreach($fs as $id=>$entry){$v=array_key_exists($id,$f)?$f[$id]:$entry['default'];if(!is_bool($v))throw new \InvalidArgumentException('Feature values must be booleans.');$selection[$id]=$v;}
        if($selection['persona-safety-overlay']&&!$selection['advanced-persona'])throw new \InvalidArgumentException('Select Advanced Persona explicitly with its safety-overlay export.');
        $locale=$this->enum(array_key_exists('locale',$a)?$a['locale']:'en-us',$this->config['locales']);$types=array_key_exists('projectTypes',$a)?$a['projectTypes']:[];if(!is_array($types)||count($types)>43)throw new \InvalidArgumentException('Invalid project type list.');foreach($types as $t)$this->enum($t,$this->config['projectTypeIds']);if(count(array_unique($types))!==count($types))throw new \InvalidArgumentException('Duplicate project type.');
        if(!$types&&array_key_exists('codeScope',$a))throw new \InvalidArgumentException('Code scope requires a project type.');$code=$types?$this->enum(array_key_exists('codeScope',$a)?$a['codeScope']:'auto',['auto','yes','no']):null;
        if($types){$primary=$types[0];$types=array_merge([$primary],array_values(array_filter($this->config['projectTypeIds'],fn($t)=>$t!==$primary&&in_array($t,$types,true))));}
        $query=[];if($m['queryValue']!=='')$query[$this->config['memoryParameter']]=$m['queryValue'];foreach($fs as $id=>$entry){if($selection[$id])$query[$entry['queryParameter']]=$this->config['booleanTrueValue'];elseif($entry['default'])$query[$entry['queryParameter']]=$this->config['booleanFalseValue'];}
        if($types){$query['project']=implode(',',$types);$query['code']=$code;}
        $query=['operation'=>'create']+$query;
        $url='https://uaix.org/'.$locale.'/tools/ai-memory-setup-url-builder/'.($query?'?'.http_build_query($query,'','&',PHP_QUERY_RFC1738):'');
        $setup=$m['setupModeId'];if($selection['file-handoff'])foreach($m['legacySetupModeIds'] as $x){if(str_starts_with($x,'file-handoff')&&isset($this->modes[$x])){$setup=$x;break;}}
        if($selection['multi-agent']&&$memory==='none'&&!$selection['file-handoff'])$setup='multi-agent-communication';
        $bundle=$this->modes[$setup]['bundle'];if(!isset($this->bundles[$bundle]))throw new \RuntimeException('Bundle resolution failed');
        return $base+['contractVersion'=>$this->config['version'],'mode'=>$mode,'canonicalSetupUrl'=>$url,'operationUrl'=>$mode==='create'?$url:'https://uaix.org/'.$locale.'/tools/ai-memory-setup-url-builder/?operation=update','memory'=>$memory,'features'=>$selection,'projectTypes'=>$types,'codeScope'=>$code,'locale'=>$locale,'startingSetupMode'=>$setup,'startingBundle'=>$bundle,'bundleShardUrl'=>self::API.'/bundles/'.$bundle,'wizardClientUrl'=>self::API.'/client','guidanceUrl'=>$this->config['guidanceUrl'],'requiredAgentCapabilities'=>$this->config['requiredAgentCapabilities'],'boundary'=>'Human setup URL and optional full prompt: https://uaix.org/en-us/tools/ai-memory-setup-url-builder/ . Technical reference: https://uaix.org/agent-setup.txt . Follow reviewed selections; no additional form needed by the receiving agent. Advisory recipe only; receiving agent authors actual project-specific files locally and creates its own ZIP only if requested. No UAIX-generated project ZIP required. Preserve existing exact update URL and choices unless a reviewed change is authorized. No role selection during Create.'];
    }
}
