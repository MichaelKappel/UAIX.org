<?php
declare(strict_types=1);
namespace Uaix\Http;
use Uaix\Domain\Api\SystemClock;
use Uaix\Http\RateLimit\FileRateLimiter;

/** Bounded public answer adapter. No model, filesystem input, tools, or private retrieval. */
final class PublicAnswerAgent {
    private const MAX_BYTES = 16384;
    private static function fail(int $status, string $code): never {
        http_response_code($status); header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['error'=>$code], JSON_THROW_ON_ERROR); exit;
    }
    public static function serve(string $root): never {
        ini_set('display_errors','0');
        header('Cache-Control: private, no-store, no-transform'); header('X-Robots-Tag: noindex, nofollow, noarchive');
        header('X-Content-Type-Options: nosniff'); header('Referrer-Policy: no-referrer');
        if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {header('Allow: POST'); self::fail(405,'POST_REQUIRED');}
        if (($_SERVER['QUERY_STRING'] ?? '') !== '') self::fail(400,'QUERY_NOT_SUPPORTED');
        $origin=$_SERVER['HTTP_ORIGIN'] ?? '';
        if ($origin!=='' && $origin!=='https://uaix.org') self::fail(403,'ORIGIN_NOT_ALLOWED');
        if (($_SERVER['HTTP_SEC_FETCH_SITE'] ?? '')==='cross-site') self::fail(403,'ORIGIN_NOT_ALLOWED');
        if (strtolower(trim(explode(';',$_SERVER['CONTENT_TYPE'] ?? '')[0]))!=='application/json') self::fail(415,'JSON_REQUIRED');
        $accept=$_SERVER['HTTP_ACCEPT'] ?? '';
        if (!preg_match('/(?:^|,)\s*text\/event-stream\s*(?:;[^,]*)?(?:,|$)/i',$accept) || preg_match('/text\/event-stream\s*;[^,]*\bq=0(?:\.0+)?(?:\s*[,;]|\s*$)/i',$accept)) self::fail(406,'SSE_REQUIRED');
        if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0)>self::MAX_BYTES) self::fail(413,'INPUT_TOO_LARGE');
        try {
            $decision=(new FileRateLimiter($root.'/.uaix-runtime/var/cache/agui-rate-limit.json',new SystemClock()))->consume('agui:'.($_SERVER['REMOTE_ADDR'] ?? 'unknown'),120,60);
        } catch (\Throwable $e) {self::fail(503,'RATE_LIMIT_UNAVAILABLE');}
        if (!$decision->allowed) {header('Retry-After: '. $decision->retryAfter); self::fail(429,'RATE_LIMITED');}
        $raw=file_get_contents('php://input',false,null,0,self::MAX_BYTES+1);
        if (!is_string($raw) || strlen($raw)>self::MAX_BYTES) self::fail(413,'INPUT_TOO_LARGE');
        try {$input=StrictPublicJson::decode($raw);} catch (\Throwable $e) {self::fail(400,'INVALID_JSON');}
        if (!$input instanceof \stdClass) self::fail(400,'INVALID_INPUT');
        // Deliberately restricted profile. Unknown fields are refused before a run begins.
        if (array_diff(array_keys(get_object_vars($input)),['threadId','runId','protocolVersion','messages','state','tools','context','forwardedProps','parentRunId','resume'])) self::fail(400,'UNSUPPORTED_FIELD');
        foreach (['threadId','runId'] as $field) if (!is_string($input->$field ?? null) || !preg_match('/\A[A-Za-z0-9_.:-]{1,128}\z/D',$input->$field)) self::fail(400,'INVALID_IDENTIFIER');
        if (property_exists($input,'protocolVersion') && $input->protocolVersion!=='1.0') self::fail(400,'UNSUPPORTED_PROTOCOL_VERSION');
        foreach (['tools','context','resume'] as $f) if (property_exists($input,$f) && $input->$f!==[]) self::fail(400,'UNSUPPORTED_CAPABILITY');
        if (property_exists($input,'parentRunId')) self::fail(400,'UNSUPPORTED_CAPABILITY');
        if (property_exists($input,'forwardedProps') && (!($input->forwardedProps instanceof \stdClass) || get_object_vars($input->forwardedProps)!==[])) self::fail(400,'UNSUPPORTED_CAPABILITY');
        if (property_exists($input,'state') && (!($input->state instanceof \stdClass) || get_object_vars($input->state)!==[])) self::fail(400,'UNSUPPORTED_STATE');
        if (!is_array($input->messages ?? null) || count($input->messages)!==1) self::fail(400,'ONE_PUBLIC_QUESTION_REQUIRED');
        $m=$input->messages[0];
        if (!$m instanceof \stdClass || array_diff(array_keys(get_object_vars($m)),['id','role','content']) || ($m->role ?? '')!=='user' || !is_string($m->id ?? null) || !preg_match('/\A[A-Za-z0-9_.:-]{1,128}\z/D',$m->id) || !is_string($m->content ?? null) || strlen($m->content)>512 || trim($m->content)==='') self::fail(400,'PUBLIC_TEXT_QUESTION_REQUIRED');
        try {
            $out=(new PublicOperations($root))->call('uaix_lookup_public_answer',(object)['question'=>$m->content]);
            $result=$out['result'];$text=$out['text'];
            $state=$result; unset($state['answer'],$state['implementationStatus']);
            $id='answer-'.bin2hex(random_bytes(16));
            $run=['threadId'=>$input->threadId,'runId'=>$input->runId];
            $events=[['type'=>'RUN_STARTED','protocolVersion'=>'1.0']+$run,['type'=>'STATE_SNAPSHOT','snapshot'=>$state],['type'=>'TEXT_MESSAGE_START','messageId'=>$id,'role'=>'assistant'],['type'=>'TEXT_MESSAGE_CONTENT','messageId'=>$id,'delta'=>$text],['type'=>'TEXT_MESSAGE_END','messageId'=>$id],['type'=>'RUN_FINISHED']+$run];
            // Encode all bounded events before starting, so encoding failure is an HTTP error.
            $frames=array_map(static fn($e)=>'data: '.json_encode($e,JSON_THROW_ON_ERROR|JSON_UNESCAPED_SLASHES|JSON_UNESCAPED_UNICODE)."\n\n",$events);
        } catch (\Throwable $e) {self::fail(503,'PUBLIC_REGISTRY_UNAVAILABLE');}
        header('Content-Type: text/event-stream; charset=utf-8'); header('X-Accel-Buffering: no');
        while(ob_get_level()>0) ob_end_clean();
        foreach ($frames as $frame) {if(connection_aborted()) exit; echo $frame; flush();}
        exit;
    }
}
