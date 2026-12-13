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
    /** Fixed public resource: verify bytes and executable workflow against the same contract. */
    public static function verifiedUpdateGuidance(string $root,array $config): ?string {
        $raw=@file_get_contents($root.'/assets/agent-setup-guidance/update.txt');
        $entry=$config['agentEntry']??[];$sha=$entry['updateGuidanceSha256']??null;
        if(!is_string($raw)||!is_string($sha)||!preg_match('/^[a-f0-9]{64}$/D',$sha)||!hash_equals($sha,hash('sha256',$raw))||($entry['operationGuidanceSha256']['update']??null)!==$sha||($config['workflows']['update']??null)!==[trim($raw)]||!str_contains($raw,"Contract: uaix.agent-setup-entry.v1 / ".($entry['version']??'')))return null;
        if(self::verifiedReportGuidance($root,$config,'ingest-report-results')===null)return null;
        return trim($raw);
    }
    /** Native handoff resources must match the current entry contract and its workflow.
     * The Loops digest is the exact 0.1.16 public-guidance snapshot pin; that
     * already distributed snapshot is unchanged. Do not infer a Loops selection.
     */
    public static function verifiedHandoffGuidance(string $root,array $config,string $mode): ?string {
        $names=['restore-from-handoff'=>'open-project','reinforce-and-clean-for-pre-handoff'=>'finish-project'];
        if(!isset($names[$mode]))return null;
        $entry=$config['agentEntry']??[];$name=$names[$mode];$path='/assets/agent-setup-guidance/'.$name.'.txt';$url='https://uaix.org'.$path;
        if(($entry['format']??null)!=='uaix.agent-setup-entry.v1'||!is_string($entry['version']??null)||($entry['operationGuidanceUrls'][$mode]??null)!==$url)return null;
        $rows=array_values(array_filter($entry['sessionHandoff']['prompts']??[],static fn($r)=>($r['builderOperation']??null)===$mode));
        $sha=$entry['operationGuidanceSha256'][$mode]??null;
        if(count($rows)!==1||($rows[0]['id']??null)!==$name||($rows[0]['guidanceUrl']??null)!==$url||($rows[0]['sha256']??null)!==$sha)return null;
        $ops=array_values(array_filter($config['operations']??[],static fn($r)=>($r['id']??null)===$mode));
        if(count($ops)!==1||($ops[0]['guidanceUrl']??null)!==$url||($ops[0]['operationKind']??null)!=='session-handoff')return null;
        $read=static function(string $path,mixed $sha) use($root): ?string {
            $raw=@file_get_contents($root.$path);
            return is_string($raw)&&is_string($sha)&&preg_match('/^[a-f0-9]{64}$/D',$sha)&&hash_equals($sha,hash('sha256',$raw))?$raw:null;
        };
        $raw=$read($path,$sha);
        if($raw===null||($config['workflows'][$mode]??null)!==[trim($raw)])return null;
        if(($entry['repairVerificationUrl']??null)!=='https://uaix.org/assets/agent-setup-guidance/repair-verification.txt'||$read('/assets/agent-setup-guidance/repair-verification.txt',$entry['repairVerificationSha256']??null)===null)return null;
        if(($entry['selectedGuidanceUrls']['loops']??null)!=='https://uaix.org/assets/agent-setup-guidance/loops.txt'||$read('/assets/agent-setup-guidance/loops.txt','794d1e2a94df10174c672f6df51b92c3003979ddd57bf3a4c6b2e74c77d1e25c')===null)return null;
        if(($entry['visibilityGuidanceUrl']??null)!=='https://uaix.org/assets/agent-setup-guidance/visibility.txt'||$read('/assets/agent-setup-guidance/visibility.txt',$entry['visibilityGuidanceSha256']??null)===null)return null;
        if(self::verifiedUpdateGuidance($root,$config)===null)return null;
        return trim($raw);
    }
    public static function verifiedReportGuidance(string $root,array $config,string $mode): ?string {
        if(!in_array($mode,['create-report-request','ingest-report-results'],true))return null;
        $entry=$config['agentEntry']??[];$path='/assets/agent-setup-guidance/'.$mode.'.txt';$url='https://uaix.org'.$path;
        $rows=array_values(array_filter($config['operations']??[],static fn($r)=>($r['id']??null)===$mode));
        $raw=@file_get_contents($root.$path);$sha=$entry['operationGuidanceSha256'][$mode]??null;
        if(count($rows)!==1||($rows[0]['operationKind']??null)!=='report-workflow'||($rows[0]['guidanceUrl']??null)!==$url||($entry['operationGuidanceUrls'][$mode]??null)!==$url||($entry['format']??null)!=='uaix.agent-setup-entry.v1'||!is_string($raw)||!is_string($sha)||!hash_equals($sha,hash('sha256',$raw))||($config['workflows'][$mode]??null)!==[trim($raw)]||!str_contains($raw,'Contract: uaix.agent-setup-entry.v1 / '.($entry['version']??'')))return null;
        foreach(['repairVerification','visibility'] as $key){$name=$key==='visibility'?'visibility':'repair-verification';$p='/assets/agent-setup-guidance/'.$name.'.txt';if(($entry[$key.'GuidanceUrl']??$entry[$key.'Url']??null)!=='https://uaix.org'.$p)return null;$b=@file_get_contents($root.$p);if(!is_string($b)||hash('sha256',$b)!==($entry[$key.'GuidanceSha256']??$entry[$key.'Sha256']??null))return null;}
        return trim($raw);
    }
    public static function reportSelection(array $config,string $mode,string $locale,bool $available):array {
        $e=$config['agentEntry'];$url='https://uaix.org/'.$locale.'/tools/ai-memory-setup-url-builder/?operation='.$mode;
        return ['operation'=>$mode,'locale'=>$locale,'urlOnlySupported'=>$available,'fullPromptOptional'=>true,'guidanceUrl'=>$e['operationGuidanceUrls'][$mode],'invalidParameters'=>[],'selectionValid'=>true,'url'=>$available?$url:null,'privateInputs'=>'Private names, descriptions and repair notes are not encoded. Supply them separately in the agent conversation if needed.','guidanceStatus'=>$available?'verified':'blocked','guidanceSha256'=>$e['operationGuidanceSha256'][$mode],'contractVersion'=>$e['version'],'guidanceLanguage'=>'en'];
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
        if($name===self::NAMES[3]){$this->check($a,['mode','locale'],['mode']);$mode=$this->enum($a['mode'],array_keys($this->config['workflows']));if($mode==='update'&&self::verifiedUpdateGuidance($this->root,$this->config)===null)throw new \RuntimeException('Update guidance integrity unavailable');if(in_array($mode,['restore-from-handoff','reinforce-and-clean-for-pre-handoff'],true)&&self::verifiedHandoffGuidance($this->root,$this->config,$mode)===null)throw new \RuntimeException('Handoff guidance integrity unavailable');if(in_array($mode,['create-report-request','ingest-report-results'],true)){if(self::verifiedReportGuidance($this->root,$this->config,$mode)===null)throw new \RuntimeException('Report guidance integrity unavailable');$locale=$this->enum($a['locale']??'en-us',$this->config['locales']);return $base+['mode'=>$mode,'selection'=>self::reportSelection($this->config,$mode,$locale,true),'steps'=>$this->config['workflows'][$mode],'guidanceUrl'=>$this->config['agentEntry']['operationGuidanceUrls'][$mode],'validation'=>$this->config['validation'],'requiredAgentCapabilities'=>$this->config['requiredAgentCapabilities']];}if(isset($a['locale']))throw new \InvalidArgumentException('Locale only supported for report guidance');return $base+['mode'=>$mode,'guidanceUrl'=>$this->config['agentEntry']['operationGuidanceUrls'][$mode],'steps'=>$this->config['workflows'][$mode],'validation'=>$this->config['validation'],'requiredAgentCapabilities'=>$this->config['requiredAgentCapabilities']];}
        if($name!==self::NAMES[1])throw new \OutOfBoundsException('Unknown setup tool');
        $mode=$this->enum($a['mode']??null,['create','update','create-report-request','ingest-report-results']);if(in_array($mode,['create-report-request','ingest-report-results'],true)){$this->check($a,['mode','locale'],['mode']);if(self::verifiedReportGuidance($this->root,$this->config,$mode)===null)throw new \RuntimeException('Report guidance integrity unavailable');$locale=$this->enum($a['locale']??'en-us',$this->config['locales']);return $base+['mode'=>$mode,'selection'=>self::reportSelection($this->config,$mode,$locale,true),'steps'=>$this->config['workflows'][$mode],'guidanceUrl'=>$this->config['agentEntry']['operationGuidanceUrls'][$mode],'validation'=>$this->config['validation'],'requiredAgentCapabilities'=>$this->config['requiredAgentCapabilities']];}$this->check($a,array_merge(['mode','memory','visibility','features','projectTypes','codeScope','locale'],$mode==='update'?['projectTypesAdd','projectTypesRemove','primaryProjectType']:[]),['mode']);
        if($mode==='update') return $base+$this->resolveUpdate($a);
        $mems=array_column($this->config['memoryOptions'],null,'id');$memory=$this->enum(array_key_exists('memory',$a)?$a['memory']:'none',array_keys($mems));$m=$mems[$memory];
        $fs=array_column($this->config['features'],null,'id');if(array_key_exists('features',$a)&&!$a['features'] instanceof \stdClass)throw new \InvalidArgumentException('Features must be an object.');$f=get_object_vars($a['features']??(object)[]);$this->check($f,array_keys($fs),[]);
        $selection=[];foreach($fs as $id=>$entry){$v=array_key_exists($id,$f)?$f[$id]:$entry['default'];if(!is_bool($v))throw new \InvalidArgumentException('Feature values must be booleans.');$selection[$id]=$v;}
        if($selection['persona-safety-overlay']&&!$selection['advanced-persona'])throw new \InvalidArgumentException('Select Advanced Persona explicitly with its safety-overlay export.');
        $locale=$this->enum(array_key_exists('locale',$a)?$a['locale']:'en-us',$this->config['locales']);$types=array_key_exists('projectTypes',$a)?$a['projectTypes']:[];if(!is_array($types)||count($types)>43)throw new \InvalidArgumentException('Invalid project type list.');foreach($types as $t)$this->enum($t,$this->config['projectTypeIds']);if(count(array_unique($types))!==count($types))throw new \InvalidArgumentException('Duplicate project type.');
        if(!$types&&array_key_exists('codeScope',$a))throw new \InvalidArgumentException('Code scope requires a project type.');$code=$types?$this->enum(array_key_exists('codeScope',$a)?$a['codeScope']:'auto',['auto','yes','no']):null;
        if($types){$primary=$types[0];$types=array_merge([$primary],array_values(array_filter($this->config['projectTypeIds'],fn($t)=>$t!==$primary&&in_array($t,$types,true))));}
        $visibility=array_key_exists('visibility',$a)?$this->enum($a['visibility'],['private','public','mixed']):null;
        $query=[];if($visibility!==null)$query['visibility']=$visibility;if($m['queryValue']!=='')$query[$this->config['memoryParameter']]=$m['queryValue'];foreach($fs as $id=>$entry){if($selection[$id])$query[$entry['queryParameter']]=$this->config['booleanTrueValue'];elseif($entry['default'])$query[$entry['queryParameter']]=$this->config['booleanFalseValue'];}
        if($types){$query['project']=implode(',',$types);$query['code']=$code;}
        $query=['operation'=>'create']+$query;
        $url='https://uaix.org/'.$locale.'/tools/ai-memory-setup-url-builder/'.($query?'?'.http_build_query($query,'','&',PHP_QUERY_RFC1738):'');
        $setup=$m['setupModeId'];if($selection['file-handoff'])foreach($m['legacySetupModeIds'] as $x){if(str_starts_with($x,'file-handoff')&&isset($this->modes[$x])){$setup=$x;break;}}
        if($selection['multi-agent']&&$memory==='none'&&!$selection['file-handoff'])$setup='multi-agent-communication';
        $bundle=$this->modes[$setup]['bundle'];if(!isset($this->bundles[$bundle]))throw new \RuntimeException('Bundle resolution failed');
        return $base+($visibility!==null?['visibility'=>$visibility]:[])+['contractVersion'=>$this->config['version'],'mode'=>$mode,'canonicalSetupUrl'=>$url,'operationUrl'=>$url,'memory'=>$memory,'features'=>$selection,'projectTypes'=>$types,'codeScope'=>$code,'locale'=>$locale,'startingSetupMode'=>$setup,'startingBundle'=>$bundle,'bundleShardUrl'=>self::API.'/bundles/'.$bundle,'wizardClientUrl'=>self::API.'/client','guidanceUrl'=>$this->config['guidanceUrl'],'requiredAgentCapabilities'=>$this->config['requiredAgentCapabilities'],'boundary'=>'Human setup URL and optional full prompt: https://uaix.org/en-us/tools/ai-memory-setup-url-builder/ . Technical reference: https://uaix.org/agent-setup.txt . Follow reviewed selections; no additional form needed by the receiving agent. Advisory recipe only; receiving agent authors actual project-specific files locally and creates its own ZIP only if requested. No UAIX-generated project ZIP required. Preserve existing exact update URL and choices unless a reviewed change is authorized. No role selection during Create.'];
    }
    /** Update is a requested delta, not recovered project state. */
    private function resolveUpdate(array $a):array {
        if(self::verifiedUpdateGuidance($this->root,$this->config)===null)throw new \RuntimeException('Update guidance integrity unavailable');
        $locale=$this->enum(array_key_exists('locale',$a)?$a['locale']:'en-us',$this->config['locales']);
        $query=['operation'=>'update'];$changes=[];
        if(array_key_exists('visibility',$a))$changes['visibility']=$query['visibility']=$this->enum($a['visibility'],['private','public','mixed']);
        if(array_key_exists('memory',$a)){$changes['memory']=$query['memory']=$this->enum($a['memory'],array_column($this->config['memoryOptions'],'id'));}
        if(array_key_exists('features',$a)){
            if(!$a['features'] instanceof \stdClass)throw new \InvalidArgumentException('Features must be an object.');
            $f=get_object_vars($a['features']);$fs=array_column($this->config['features'],null,'id');$this->check($f,array_keys($fs));
            foreach($fs as $id=>$entry)if(array_key_exists($id,$f)){
                if(!is_bool($f[$id]))throw new \InvalidArgumentException('Feature values must be booleans.');
                $changes['features'][$id]=$f[$id];$query[$entry['queryParameter']]=$f[$id]?'1':'0';
            }
            if(($f['persona-safety-overlay']??null)===true&&($f['advanced-persona']??null)===false)throw new \InvalidArgumentException('Conflicting persona targets.');
        }
        if(array_key_exists('projectTypes',$a)){
            $types=$a['projectTypes'];if(!is_array($types)||!array_is_list($types)||!count($types)||count($types)>count($this->config['projectTypeIds']))throw new \InvalidArgumentException('Select a nonempty complete desired project type set or omit it.');
            foreach($types as $t)$this->enum($t,$this->config['projectTypeIds']);if(count(array_unique($types))!==count($types))throw new \InvalidArgumentException('Duplicate project type.');
            $changes['projectTypes']=$types;$query['project']=implode(',',$types);
        }
        // Partial structural intent can be supplied without knowing the prior type set.
        foreach(['projectTypesAdd'=>'project-add','projectTypesRemove'=>'project-remove'] as $key=>$param){
            if(!array_key_exists($key,$a))continue;
            $ids=$a[$key];if(!is_array($ids)||!array_is_list($ids)||!count($ids)||count($ids)>count($this->config['projectTypeIds']))throw new \InvalidArgumentException('Invalid project type change list.');
            foreach($ids as $t)$this->enum($t,$this->config['projectTypeIds']);if(count(array_unique($ids))!==count($ids))throw new \InvalidArgumentException('Duplicate project type.');
            $changes[$key]=$ids;$query[$param]=implode(',',$ids);
        }
        if(array_key_exists('primaryProjectType',$a))$changes['primaryProjectType']=$query['primary']=$this->enum($a['primaryProjectType'],$this->config['projectTypeIds']);
        if(isset($changes['projectTypes'])&&array_intersect(array_keys($changes),['projectTypesAdd','projectTypesRemove','primaryProjectType']))throw new \InvalidArgumentException('Choose full replacement or incremental project type changes, not both.');
        if(array_intersect($changes['projectTypesAdd']??[],$changes['projectTypesRemove']??[])||in_array($changes['primaryProjectType']??null,$changes['projectTypesRemove']??[],true))throw new \InvalidArgumentException('Conflicting project type changes.');
        if(array_key_exists('codeScope',$a))$changes['codeScope']=$query['code']=$this->enum($a['codeScope'],['auto','yes','no']);
        return ['contractVersion'=>$this->config['version'],'mode'=>'update','locale'=>$locale,'operationUrl'=>'https://uaix.org/'.$locale.'/tools/ai-memory-setup-url-builder/?'.http_build_query($query,'','&',PHP_QUERY_RFC3986),'requestedChanges'=>(object)$changes,'configurationPolicy'=>'Omitted fields are unspecified; recover and preserve actual choices. Explicit targets require local dependency, authority and migration checks. This response is not recovered state.','guidanceUrl'=>$this->config['agentEntry']['updateGuidanceUrl'],'requiredAgentCapabilities'=>$this->config['requiredAgentCapabilities'],'boundary'=>'Public advisory only; no project inspection, writes, access grants or canonical configuration reconstruction.'];
    }

}
