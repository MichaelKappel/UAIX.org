<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use DateTimeImmutable;
use Uaix\Domain\Api\ArtifactRepository;
use Uaix\Domain\Api\Clock;
use Uaix\Support\Json;

final class PolicySupport
{
    public const SUPPORT_BOUNDARY = 'Agent runtimes execute. UAIX records the reviewed communication, '
        . 'memory, trust, evidence, and handoff boundary.';

    /** @var list<string> */
    private const FORBIDDEN_CLAIM_PATTERNS = [
        '/\bUAIX\s+is\s+a\s+hosted\s+messaging\s+system\b/i',
        '/\bUAIX\s+provides\s+hosted\s+messaging\b/i',
        '/\bUAIX\s+is\s+an?\s+automatic\s+sync(?:hronization)?\s+service\b/i',
        '/\bUAIX\s+provides\s+automatic\s+sync(?:hronization)?\b/i',
        '/\bUAIX\s+is\s+a\s+runtime\s+orchestrator\b/i',
        '/\bUAIX\s+provides\s+runtime\s+orchestration\b/i',
        '/\bUAIX\s+is\s+an?\s+official\s+adapter\s+layer\b/i',
        '/\bUAIX\s+writes\s+repositories\b/i',
        '/\bUAIX\s+executes\s+agent\s+work\b/i',
        '/\bUAIX\s+certifies\s+implementations\b/i',
        '/\bUAIX\s+hosts\s+imports\b/i',
    ];

    /** @var list<string> */
    private const SECRET_PATTERNS = [
        '/(?<![A-Za-z0-9])sk-(?:fake|test|live|proj)?[A-Za-z0-9_-]{4,}/i',
        '/ghp_[A-Za-z0-9_]{8,}/',
        '/AKIA[0-9A-Z]{12,}/',
        '/xox[baprs]-[A-Za-z0-9-]{8,}/i',
        '/-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----/i',
        '/\bBearer\s+[A-Za-z0-9._~+\/-]{12,}=*/i',
        '/\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b/',
        '/(password|passwd|pwd)\s*[:=]\s*[^,\s;]{6,}/i',
        '/(api[_-]?key|access[_-]?token|session[_-]?token|write[_-]?token)'
        . '\s*[:=]\s*[A-Za-z0-9._-]{6,}/i',
        '/(mongodb|postgres|mysql|sqlserver|redis):\/\/[^"\s]+:[^"\s]+@/i',
        '/\b(?=[A-Za-z0-9+\/_-]{32,}=*\b)(?=[A-Za-z0-9+\/_-]*[A-Z])'
        . '(?=[A-Za-z0-9+\/_-]*[a-z])(?=[A-Za-z0-9+\/_-]*[0-9])[A-Za-z0-9+\/_-]{32,}={0,2}\b/',
        '/fake[_-]?token/i',
    ];

    public function __construct(
        private readonly ArtifactRepository $artifacts,
        private readonly Clock $clock
    ) {
    }

    public function now(): DateTimeImmutable
    {
        return $this->clock->now();
    }

    /** @return array<string, string> */
    public function issue(
        string $path,
        string $code,
        string $severity,
        string $message,
        string $helpUrl = ''
    ): array {
        $issue = [
            'path' => $path,
            'code' => $code,
            'severity' => $severity,
            'message' => $message,
        ];
        if ($helpUrl !== '') {
            $issue['help_url'] = $helpUrl;
        }

        return $issue;
    }

    public function parseRfc3339(string $value): ?DateTimeImmutable
    {
        $matched = preg_match(
            '/^(?<year>\d{4})-(?<month>\d{2})-(?<day>\d{2})[Tt]'
            . '(?<hour>\d{2}):(?<minute>\d{2}):(?<second>\d{2})'
            . '(?<fraction>\.\d+)?(?<zone>[Zz]|(?<sign>[+-])(?<offsetHour>\d{2}):(?<offsetMinute>\d{2}))$/D',
            $value,
            $parts
        );
        if ($matched !== 1) {
            return null;
        }

        $year = (int) $parts['year'];
        $month = (int) $parts['month'];
        $day = (int) $parts['day'];
        $hour = (int) $parts['hour'];
        $minute = (int) $parts['minute'];
        $second = (int) $parts['second'];
        $zone = strtoupper($parts['zone']);
        if (
            $year < 1
            || !checkdate($month, $day, $year)
            || $hour > 23
            || $minute > 59
            || $second > 59
        ) {
            return null;
        }
        if ($zone !== 'Z') {
            $offsetHour = (int) substr($zone, 1, 2);
            $offsetMinute = (int) substr($zone, 4, 2);
            if ($offsetHour > 23 || $offsetMinute > 59) {
                return null;
            }
        }

        $fraction = ltrim($parts['fraction'], '.');
        $normalizedFraction = $fraction === ''
            ? ''
            : '.' . str_pad(substr($fraction, 0, 6), 6, '0');
        $normalizedZone = $zone === 'Z' ? '+00:00' : $parts['zone'];
        $normalized = sprintf(
            '%04d-%02d-%02dT%02d:%02d:%02d%s%s',
            $year,
            $month,
            $day,
            $hour,
            $minute,
            $second,
            $normalizedFraction,
            $normalizedZone
        );
        $format = $fraction === '' ? '!Y-m-d\TH:i:sP' : '!Y-m-d\TH:i:s.uP';
        $dateTime = DateTimeImmutable::createFromFormat($format, $normalized);
        $errors = DateTimeImmutable::getLastErrors();
        if (
            $dateTime === false
            || (
                is_array($errors)
                && ($errors['warning_count'] > 0 || $errors['error_count'] > 0)
            )
        ) {
            return null;
        }

        return $dateTime;
    }

    public function normalizeIdentifier(mixed $identifier): string
    {
        $identifier = is_scalar($identifier) ? strtolower(trim((string) $identifier)) : '';

        return (string) preg_replace('/[^a-z0-9._:-]+/', '', $identifier);
    }

    public function publicPageUrl(string $key, string $default = ''): string
    {
        $catalog = $this->artifacts->document('catalog');
        $publicPages = Json::objectOrEmpty($catalog['public_pages'] ?? null);

        return $this->scalarString($publicPages[$key] ?? null, $default);
    }

    public function documentRoute(string $document): string
    {
        $record = $this->artifacts->document($document);

        return $this->scalarString($record['route_url'] ?? null);
    }

    public function validUri(string $value): bool
    {
        return preg_match('/^[A-Za-z][A-Za-z0-9+.-]*:[^\s]+$/D', $value) === 1;
    }

    public function isKnownTransportBinding(string $identifier): bool
    {
        $identifier = strtolower(trim($identifier));
        $transportBindings = $this->artifacts->document('transport-bindings');
        foreach (Json::list($transportBindings['bindings'] ?? null) ?? [] as $bindingValue) {
            $binding = Json::object($bindingValue);
            if (
                $binding !== null
                && is_string($binding['id'] ?? null)
                && strtolower($binding['id']) === $identifier
            ) {
                return true;
            }
        }

        return false;
    }

    public function isKnownConformanceLevel(string $identifier): bool
    {
        $identifier = strtolower(trim($identifier));
        $conformanceLevels = $this->artifacts->document('conformance-levels');
        foreach (Json::list($conformanceLevels['levels'] ?? null) ?? [] as $levelValue) {
            $level = Json::object($levelValue);
            if (
                $level !== null
                && is_string($level['id'] ?? null)
                && strtolower($level['id']) === $identifier
            ) {
                return true;
            }
        }

        return false;
    }

    /** @return array<string, mixed>|null */
    public function messageError(string $code): ?array
    {
        $registry = $this->artifacts->document('error-registry');
        foreach (Json::list($registry['message_error_codes'] ?? null) ?? [] as $value) {
            $entry = Json::object($value);
            if ($entry !== null && ($entry['code'] ?? null) === $code) {
                return $entry;
            }
        }

        return null;
    }

    public function scalarString(mixed $value, string $default = ''): string
    {
        return is_scalar($value) ? (string) $value : $default;
    }

    /** @return list<string> */
    public function scalarStrings(mixed $value): array
    {
        if (!is_array($value)) {
            return [];
        }
        $strings = [];
        foreach ($value as $item) {
            if (is_scalar($item)) {
                $strings[] = (string) $item;
            }
        }

        return $strings;
    }

    /** @return array<string, string> */
    public function collectStringValues(mixed $value, string $path = '$'): array
    {
        if (is_string($value)) {
            return [$path => $value];
        }
        if (!is_array($value)) {
            return [];
        }

        $values = [];
        foreach ($value as $key => $child) {
            $childPath = is_int($key) ? $path . '[' . $key . ']' : $path . '.' . $key;
            $values = [...$values, ...$this->collectStringValues($child, $childPath)];
        }

        return $values;
    }

    /**
     * @param array<mixed> $message
     * @return array<string, mixed>
     */
    public function collectUtcDateTimeFields(array $message): array
    {
        return $this->collectUtcDateTimeFieldsRecursive($message);
    }

    /** @return array<string, mixed> */
    private function collectUtcDateTimeFieldsRecursive(mixed $value, string $path = '$'): array
    {
        if (!is_array($value)) {
            return [];
        }

        $fields = [];
        foreach ($value as $key => $child) {
            $childPath = is_int($key) ? $path . '[' . $key . ']' : $path . '.' . $key;
            if (
                is_string($key)
                && (
                    str_ends_with($key, '_at_utc')
                    || in_array($key, ['expires_at', 'issued_at', 'estimated_completion_utc'], true)
                )
            ) {
                $fields[$childPath] = $child;
            }
            if (is_array($child)) {
                $fields = [
                    ...$fields,
                    ...$this->collectUtcDateTimeFieldsRecursive($child, $childPath),
                ];
            }
        }

        return $fields;
    }

    public function hasForbiddenRuntimeClaim(string $value): bool
    {
        foreach (self::FORBIDDEN_CLAIM_PATTERNS as $pattern) {
            if (preg_match($pattern, $value) === 1) {
                return true;
            }
        }

        return false;
    }

    public function looksLikeSecretOrToken(string $value): bool
    {
        foreach (self::SECRET_PATTERNS as $pattern) {
            if (preg_match($pattern, $value) === 1) {
                return true;
            }
        }

        return false;
    }

    public function validCorrelationId(mixed $value): bool
    {
        return is_string($value)
            && preg_match('/^corr_[a-z0-9][a-z0-9._-]{8,95}$/D', $value) === 1;
    }

    public function validIdempotencyKey(mixed $value): bool
    {
        return is_string($value)
            && preg_match('/^idem_[a-z0-9][a-z0-9._-]{8,127}$/D', $value) === 1;
    }

    public function missingCapabilityFallback(string $value): bool
    {
        $value = strtolower($value);

        return $value === '' || str_contains($value, 'ignore fallback') || str_contains($value, 'no fallback');
    }

    /** @return list<array<string, string>> */
    public function validateExternalRuntimeBoundaries(
        string $combinedText,
        string $guideUrl,
        bool $negotiation
    ): array {
        $issues = [];
        if (
            str_contains($combinedText, 'carcinus')
            && (
                str_contains($combinedText, 'uaix executes carcinus')
                || str_contains($combinedText, 'uaix implements carcinus')
                || !str_contains($combinedText, 'separate runtime')
            )
        ) {
            $issues[] = $this->issue(
                '$.body.carcinus_boundary',
                'trust_boundary_ambiguous',
                'error',
                $negotiation
                    ? 'Carcinus.org must be described as a separate runtime/orchestrator example that may '
                        . 'consume UAIX records, not as UAIX runtime behavior.'
                    : 'Carcinus.org must stay separate from UAIX runtime behavior.',
                $guideUrl
            );
        }
        if (str_contains($combinedText, 'localendpoint') && !str_contains($combinedText, 'external consumer')) {
            $issues[] = $this->issue(
                '$.body.localendpoint_boundary',
                'trust_boundary_ambiguous',
                'error',
                $negotiation
                    ? 'LocalEndPoint must remain an external consumer boundary, not a UAIX runtime feature.'
                    : 'LocalEndPoint must remain an external consumer boundary.',
                $guideUrl
            );
        }

        return $issues;
    }

    public function validTraceparent(string $value): bool
    {
        $value = strtolower(trim($value));
        if (preg_match('/^[0-9a-f]{2}-[0-9a-f]{32}-[0-9a-f]{16}-[0-9a-f]{2}$/D', $value) !== 1) {
            return false;
        }
        $parts = explode('-', $value);

        return $parts[1] !== str_repeat('0', 32) && $parts[2] !== str_repeat('0', 16);
    }
}
