<?php
declare(strict_types=1);
$root=dirname(__DIR__,3);require $root.'/.uaix-runtime/app/Http/PublicSetup.php';
$s=new Uaix\Http\PublicSetup($root);$c=json_decode(file_get_contents($root.'/memory-setup-contract.json'),true,64,JSON_THROW_ON_ERROR);$ids=$c['projectTypeIds'];$n=0;
function check(bool $b,string $name):void{global $n;if(!$b)throw new RuntimeException($name);++$n;echo "PASS $name\n";}
foreach($ids as $i=>$primary){foreach($ids as $j=>$added){if($primary===$added)continue;
 $flags=(object)['file-handoff'=>($i%2===0),'multi-agent'=>($j%2===0),'advanced-persona'=>($i%3===0),'persona-safety-overlay'=>($i%3===0&&$j%2===0),'loops'=>($j%3!==0)];
 $args=(object)['mode'=>'update','memory'=>$c['memoryOptions'][($i+$j)%6]['id'],'features'=>$flags,'projectTypes'=>[$primary],'codeScope'=>['no','auto','yes'][($i+$j)%3],'locale'=>$c['locales'][($i+$j)%4]];
 $before=$s->call('uaix_resolve_memory_setup',$args);$args->projectTypes=[$primary,$added];$after=$s->call('uaix_resolve_memory_setup',$args);
 $q=[];parse_str(parse_url($after['canonicalSetupUrl'],PHP_URL_QUERY),$q);
 check($before['projectTypes']===[$primary]&&$after['projectTypes']===[$primary,$added]&&$after['memory']===$before['memory']&&$after['features']===$before['features']&&$after['locale']===$before['locale']&&$after['codeScope']===$before['codeScope']&&$q['project']===$primary.','.$added&&$q['code']===$args->codeScope&&!isset($q['mode'])&&!isset($q['operation'])&&$after['executionPerformedByUAIX']===false,"add $added to $primary");
}}
$a=(object)['mode'=>'update','memory'=>'docs-folder','features'=>(object)['file-handoff'=>false,'multi-agent'=>true,'advanced-persona'=>false,'persona-safety-overlay'=>false,'loops'=>false],'projectTypes'=>['software','website','book'],'codeScope'=>'yes','locale'=>'fr-fr'];$v=$s->call('uaix_resolve_memory_setup',$a);check($v['projectTypes']===['software','book','website'],'primary first, secondaries canonical');$a->projectTypes[]='custom';$v=$s->call('uaix_resolve_memory_setup',$a);check($v['projectTypes']===['software','book','website','custom'],'existing three types preserved');
$a->projectTypes[]='custom';try{$s->call('uaix_resolve_memory_setup',$a);throw new RuntimeException('duplicate accepted');}catch(InvalidArgumentException){check(true,'duplicate public custom ID rejected');}
$steps=$s->call('uaix_get_setup_guidance',(object)['mode'=>'add-project-type'])['steps'];check($steps===$c['workflows']['add-project-type'],'native guidance parity');
echo "TOTAL $n\n";
