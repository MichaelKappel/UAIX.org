<?php
declare(strict_types=1);
namespace Uaix\Http;

/** Fixed public operation catalog; no project input, dynamic dispatch, or path resolution. */
final class PublicOperations {
    private array $contract;
    private array $wireTools;
    public readonly string $digest;
    private string $root;
    public const NAMES=['uaix_list_public_answers','uaix_lookup_public_answer','uaix_list_project_types','uaix_describe_project_type','uaix_list_member_types','uaix_describe_member_type','uaix_get_work_prompt_template',...PublicSetup::NAMES];
    public function __construct(string $root) {
        $this->root=$root;
        $bytes=$this->read('public-operations.json');
        $this->contract=json_decode($bytes,true,32,JSON_THROW_ON_ERROR);
        $this->wireTools=json_decode($bytes,false,32,JSON_THROW_ON_ERROR)->tools;
        if(($this->contract['format']??null)!=='uaix.public-operations.v1'||array_column($this->contract['tools']??[],'name')!==self::NAMES)throw new \RuntimeException('Invalid contract');
        $this->digest=hash('sha256',$bytes);
    }
    private function read(string $fixed): string {
        $b=file_get_contents($this->root.'/'.$fixed);
        if(!is_string($b)||strlen($b)>1048576)throw new \RuntimeException('Public data unavailable');return $b;
    }
    public function tools(): array {return $this->wireTools;}
    public function call(string $name,\stdClass $args): array {
        if(in_array($name,PublicSetup::NAMES,true)){$r=(new PublicSetup($this->root))->call($name,$args);return ['result'=>$r,'text'=>self::json($r)];}
        $index=array_search($name,self::NAMES,true);if($index===false)throw new \OutOfBoundsException('Unknown tool');
        $schema=$this->contract['tools'][$index]['inputSchema'];$fields=get_object_vars($args);
        if(array_diff(array_keys($fields),$schema['required'])||array_diff($schema['required'],array_keys($fields)))throw new \InvalidArgumentException('Only declared public arguments are accepted.');
        foreach($fields as $key=>$value){$p=$schema['properties'][$key];if(!is_string($value)||trim($value)===''||strlen($value)>($p['maxLength']??145)||isset($p['enum'])&&!in_array($value,$p['enum'],true))throw new \InvalidArgumentException('Invalid public identifier or question.');}
        if($index<2){$k=new PublicKnowledge($this->root);$r=$index===0?['registrySha256'=>$k->digest,'answers'=>$k->listAnswers()]:$k->result($args->question);return ['result'=>$r,'text'=>$index===1?PublicKnowledge::text($r):self::json($r)];}
        $pb=$this->read('assets/project-types/project-types.json');$rb=$this->read('assets/project-types/member-role-seeds.json');$gb=$this->read('assets/project-types/role-guidance-seeds.json');
        $projects=json_decode($pb,true,24,JSON_THROW_ON_ERROR)['types'];$roles=json_decode($rb,true,24,JSON_THROW_ON_ERROR)['roles'];$guidance=json_decode($gb,true,24,JSON_THROW_ON_ERROR)['roles'];
        $projectIds=array_column($projects,'id');$roleIds=array_column($roles,'id');
        if($projectIds!==$this->contract['tools'][3]['inputSchema']['properties']['projectTypeId']['enum']||$roleIds!==$this->contract['tools'][5]['inputSchema']['properties']['roleId']['enum']||count($guidance)!==count($roles))throw new \RuntimeException('Catalog mismatch');
        $r=['catalogSha256'=>hash('sha256',hash('sha256',$pb).hash('sha256',$rb).hash('sha256',$gb).$this->digest),'execution'=>'public-advisory-only'];
        if($index===2)$r['projectTypes']=$projects;
        if($index===3)$r['projectType']=$projects[array_search($args->projectTypeId,$projectIds,true)];
        if($index===4)$r['memberTypes']=$roles;
        if($index===5){$g=$guidance[$args->roleId];$r['memberType']=['id'=>$args->roleId]+$g;}
        if($index===6){$r+=['roleId'=>$args->roleId,'template'=>str_replace('{roleId}',$args->roleId,implode("\n\n",$this->contract['workTemplate'])),'setupUrl'=>$this->contract['setupUrl'],'workBuilderUrl'=>$this->contract['workBuilderUrl']];}
        return ['result'=>$r,'text'=>self::json($r)];
    }
    private static function json(array $r):string {return json_encode($r,JSON_THROW_ON_ERROR|JSON_UNESCAPED_SLASHES|JSON_UNESCAPED_UNICODE);}
}
