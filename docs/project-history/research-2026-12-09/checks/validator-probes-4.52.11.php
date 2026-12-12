<?php
require getcwd().'/.uaix-runtime/bootstrap/autoload.php';
use Uaix\Domain\Api\{JsonArtifactRepository,ValidationService,FrozenClock,HashIdGenerator};
$r=new JsonArtifactRepository(getcwd().'/.uaix-runtime/data/api');
$v=new ValidationService($r,new FrozenClock(new DateTimeImmutable('2026-12-09T22:38:00Z')),new HashIdGenerator());
$m=json_decode(file_get_contents('examples/uai.agent.memory-proposal.v1.example.json'),true,512,JSON_THROW_ON_ERROR);
$cases=['baseline'=>$m, 'reordered_root_keys'=>array_reverse($m,true)];
$x=$m;$x['delivery']['sequence']=6;$cases['sequence_mismatch']=$x;
$x=$m;$x['extensions'][]=$x['extensions'][0];$x['extensions'][1]['purpose']='different purpose';$cases['duplicate_namespace']=$x;
$x=$m;$x['extensions'][]=['namespace'=>'urn:example:unknown-critical','purpose'=>'Synthetic unsupported extension','critical'=>true];$cases['unknown_critical']=$x;
$x=$m;$x['extensions'][]=['namespace'=>'urn:example:unknown-noncritical','purpose'=>'Synthetic optional extension','critical'=>false,'data'=>['key'=>'value']];$cases['optional_data']=$x;
$x=$m;$x['delivery']['expires_at']='2026-12-01T00:00:00Z';$cases['expired']=$x;
$x=$m;$x['body']['proposed_facts'][0]['fact']='Harmless synthetic different claim';$cases['changed_same_checksum_and_idempotency']=$x;
$x=$m;$x['body']['source_type']='cold_memory';$x['body']['proposed_status']='approved';$cases['cold_approved']=$x;
$out=['clock'=>'2026-12-09T22:38:00Z','scope'=>'actual local PHP ValidationService with frozen clock, in-memory synthetic modifications, no execution or publication','cases'=>[]];
foreach($cases as $name=>$packet)foreach(['current-contract','syntax-schema'] as $scope){$result=$v->validate($packet,'keyed-json',$scope);$out['cases'][$name][$scope]=['valid'=>$result['valid'],'status'=>$result['status'],'errors'=>$result['errors'],'warnings'=>$result['warnings'],'layers'=>array_map(fn($a)=>$a['status'],$result['validation_layers']),'output_integrity'=>$result['conformance_record']['integrity']??null];}
foreach(['uai.task.status.v1','uai.agent.task-status.v1','uai.capability.profile.v1','uaix.capability-profile.v1','uaix.spec-01.envelope.v1'] as $p){$s=$r->schema($p);$e=$r->registryEntry($p);$out['profile_lookup'][$p]=['schema_found'=>$s!==null,'registry_found'=>$e!==null,'route'=>$s['route_url']??null];}
try{$v->validate($m,'keyed-json','audit-replay');$out['audit_replay']='accepted';}catch(Throwable $e){$out['audit_replay']=['exception'=>get_class($e),'message'=>$e->getMessage()];}
echo json_encode($out,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES|JSON_THROW_ON_ERROR),"\n";
