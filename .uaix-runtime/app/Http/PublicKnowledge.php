<?php
declare(strict_types=1);
namespace Uaix\Http;

/** Fixed, reviewed public knowledge. Protocol adapters must not turn identifiers into paths. */
final class PublicKnowledge {
    private array $records;
    public readonly string $digest;
    public function __construct(string $root) {
        $bytes=file_get_contents($root.'/public-answers.json');
        if (!is_string($bytes) || strlen($bytes)>1048576) throw new \RuntimeException('Registry unavailable');
        $registry=json_decode($bytes,true,24,JSON_THROW_ON_ERROR);
        if (($registry['format']??'')!=='uaix.public-answers.v1' || !is_array($registry['answers']??null)) throw new \RuntimeException('Registry invalid');
        $ids=[];
        foreach ($registry['answers'] as $a) {
            if (!is_array($a) || !is_string($a['id']??null) || !preg_match('/\A[a-z0-9-]{1,80}\z/D',$a['id']) || isset($ids[$a['id']]) || !is_string($a['question']??null) || !is_string($a['answer']??null) || ($a['url']??null)!=='https://uaix.org/docs/project-types/authoritative-answers.html#'.$a['id'] || !is_string($a['source_url']??null) || !str_starts_with($a['source_url'],'https://uaix.org/') || !is_string($a['status']??null)) throw new \RuntimeException('Registry invalid');
            foreach ($a['evaluation']['queries']??[] as $term) if (!is_string($term)) throw new \RuntimeException('Invalid alias');
            $ids[$a['id']]=true;
        }
        $this->records=$registry['answers']; $this->digest=hash('sha256',$bytes);
    }
    public function lookup(string $question): ?array {
        if (strlen($question)>512 || trim($question)==='') throw new \InvalidArgumentException('Invalid public question');
        $normalize=static fn(string $s):string => strtolower(trim(preg_replace('/\s+/u',' ',$s) ?? ''));
        $q=$normalize($question);$matches=[];
        foreach ($this->records as $a) foreach (array_merge([$a['id'],$a['question']],$a['evaluation']['queries']??[]) as $term) if ($q===$normalize($term)) {$matches[]=$a;break;}
        return count($matches)===1?$matches[0]:null;
    }
    public function listAnswers(): array {
        return array_map(static fn($a)=>['id'=>$a['id'],'question'=>$a['question'],'url'=>$a['url'],'status'=>$a['status']],$this->records);
    }
    public function result(string $q): array {
        $a=$this->lookup($q);
        return ['status'=>$a?'matched':'no_match','answerId'=>$a['id']??null,'registrySha256'=>$this->digest,'sourceUrl'=>$a['url']??null,'supportingSourceUrl'=>$a['source_url']??null,'answer'=>$a['answer']??null,'implementationStatus'=>$a['status']??null,'execution'=>'public-read-only'];
    }
    public static function text(array $r): string {
        return $r['status']==='matched' ? $r['answer']."\n\nAuthoritative answer: ".$r['sourceUrl']."\nSupporting source: ".$r['supportingSourceUrl']."\nStatus: ".$r['implementationStatus'] : 'No unique reviewed public answer matched. Choose an exact question or answer ID from https://uaix.org/public-answers.json or browse https://uaix.org/docs/project-types/authoritative-answers.html. No private memory or external tools were accessed.';
    }
}
