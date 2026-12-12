<?php
$root=$argv[1];$uri=$argv[2];
$_SERVER['REQUEST_URI']=$uri;$_SERVER['QUERY_STRING']=(string)(parse_url($uri,PHP_URL_QUERY)??'');$_SERVER['REQUEST_METHOD']='GET';$_SERVER['HTTP_HOST']='uaix.org';$_SERVER['HTTP_ACCEPT']='text/html';parse_str($_SERVER['QUERY_STRING'],$_GET);
define('UAIX_PUBLIC_DIRECTORY',$root);
$app=require $root.'/.uaix-runtime/bootstrap/app.php';
$request=\Uaix\Http\Request::fromGlobals();$r=$app->handle($request);
echo json_encode(['status'=>$r->status(),'headers'=>$r->headers()],JSON_UNESCAPED_SLASHES),"\n",$r->body();
