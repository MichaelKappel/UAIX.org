<?php
declare(strict_types=1);
namespace Uaix\Http;
/** Reject duplicate decoded object keys before accepting public request JSON. */
final class StrictPublicJson {
    public static function decode(string $raw): mixed {
        $value=json_decode($raw,false,24,JSON_THROW_ON_ERROR);
        preg_match_all('/"(?:[^"\\\\\x00-\x1f]|\\\\.)*"|[{}\[\]:,]|[^\s{}\[\]:,"]+/s',$raw,$m);
        $tokens=$m[0];$i=0;self::walk($tokens,$i,0);
        if($i!==count($tokens))throw new \JsonException('Invalid JSON structure');return $value;
    }
    private static function walk(array &$t,int &$i,int $depth): void {
        if($depth>24)throw new \JsonException('Depth');$x=$t[$i++]??null;
        if($x==='{'||$x==='['){$end=$x==='{'?'}':']';$seen=[];
            if(($t[$i]??null)===$end){$i++;return;}
            while(true){if($x==='{'){$k=json_decode($t[$i++]??'',true,2,JSON_THROW_ON_ERROR);if(!is_string($k)||isset($seen['k:'.$k])||($t[$i++]??null)!==':')throw new \JsonException('Duplicate or invalid key');$seen['k:'.$k]=true;}
                self::walk($t,$i,$depth+1);$next=$t[$i++]??null;if($next===$end)return;if($next!==',')throw new \JsonException('Invalid JSON structure');}
        }
        if($x===null||in_array($x,['}',']',',',':'],true))throw new \JsonException('Invalid JSON structure');
    }
}
