<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use DateInterval;
use DateTimeImmutable;
use Throwable;
use Uaix\Domain\Api\ArtifactRepository;
use Uaix\Domain\Api\Clock;
use Uaix\Domain\Api\IdGenerator;
use Uaix\Support\Json;

final class ConformanceRecordFactory
{
    public function __construct(
        private readonly ArtifactRepository $artifacts,
        private readonly Clock $clock,
        private readonly IdGenerator $ids
    ) {
    }

    /**
     * @param array<mixed> $message
     * @param array<string, mixed> $result
     * @return array<string, mixed>
     */
    public function create(array $message, array $result): array
    {
        $issues = [
            ...$this->objectList($result['errors'] ?? null),
            ...$this->objectList($result['warnings'] ?? null),
        ];
        $checkedAt = $this->scalarString($result['checked_at'] ?? null, $this->clock->now()->format(DATE_ATOM));
        $resultProfile = $this->scalarString($result['profile'] ?? null);
        $targetId = is_scalar($message['message_id'] ?? null) && trim((string) $message['message_id']) !== ''
            ? trim((string) $message['message_id'])
            : ($resultProfile !== '' ? 'candidate:' . $resultProfile : 'candidate-message');
        $errorCount = $this->integer($result['error_count'] ?? null);
        $warningCount = $this->integer($result['warning_count'] ?? null);
        $evidence = [
            'message' => $message,
            'result' => [
                'status' => $this->scalarString($result['status'] ?? null, 'fail'),
                'profile' => $resultProfile,
                'error_count' => $errorCount,
                'warning_count' => $warningCount,
                'issues' => $issues,
            ],
        ];
        $checksum = 'sha256:' . hash('sha256', Json::encode($evidence));
        $seed = $checksum . '|' . $targetId . '|' . $checkedAt;
        $messageId = $this->ids->generate('msg-validator', $seed);
        $provenance = Json::objectOrEmpty($message['provenance'] ?? null);
        $conversation = Json::objectOrEmpty($message['conversation'] ?? null);
        $traceId = is_scalar($provenance['trace_id'] ?? null)
            ? trim((string) $provenance['trace_id'])
            : $this->ids->generate('trace-validator', $seed);
        $conversationId = is_scalar($conversation['conversation_id'] ?? null)
            ? trim((string) $conversation['conversation_id'])
            : $this->ids->generate('conv-validator', $seed);
        $example = $this->artifacts->example($resultProfile);
        $catalog = $this->artifacts->document('catalog');
        $routes = Json::objectOrEmpty($catalog['routes'] ?? null);
        $wellKnown = Json::objectOrEmpty($catalog['well_known'] ?? null);
        $examplesRoute = $this->scalarString($routes['examples'] ?? null);
        $exampleRoute = $example === null
            ? $examplesRoute
            : $this->scalarString($example['route_url'] ?? null, $examplesRoute);
        $schemaRoute = $this->scalarString($result['schema_route_url'] ?? null);
        if ($schemaRoute === '') {
            $schemaRoute = $this->scalarString($routes['schemas'] ?? null);
        }
        $registryRoute = $this->scalarString($result['registry_route_url'] ?? null);
        if ($registryRoute === '') {
            $registryRoute = $this->scalarString($routes['registry'] ?? null);
        }
        try {
            $expires = (new DateTimeImmutable($checkedAt))->add(new DateInterval('P7D'))->format(DATE_ATOM);
        } catch (Throwable) {
            $expires = $this->clock->now()->add(new DateInterval('P7D'))->format(DATE_ATOM);
        }

        return [
            'uai_version' => $this->scalarString($result['uai_version'] ?? null, '1.0'),
            'profile' => 'uai.conformance.result.v1',
            'message_id' => $messageId,
            'source' => [
                'type' => 'service',
                'id' => 'uaix.validator',
                'label' => 'UAIX Validator',
                'uri' => 'https://uaix.org/en-us/tools/validator/',
                'did' => 'did:web:uaix.org',
                'role' => 'conformance-checker',
                'implementation' => 'uaix-native-api',
            ],
            'target' => [
                'type' => 'message',
                'id' => $targetId,
                'label' => is_scalar($message['profile'] ?? null) ? (string) $message['profile'] : 'Candidate message',
                'uri' => $exampleRoute,
                'role' => 'checked-record',
                'implementation' => $resultProfile !== '' ? $resultProfile : 'candidate-message',
            ],
            'conversation' => [
                'conversation_id' => $conversationId,
                'turn_id' => $this->ids->generate('turn-validator', $seed),
                'parent_message_id' => $targetId,
                'sequence' => is_int($conversation['sequence'] ?? null)
                    ? $conversation['sequence'] + 1
                    : 1,
            ],
            'delivery' => [
                'mode' => 'sync',
                'priority' => 'routine',
                'expires_at' => $expires,
                'reply_requested' => false,
                'ack_required' => false,
            ],
            'trust' => [
                'channel' => 'signed-envelope',
                'auth_scheme' => 'validator-record',
                'principal' => 'did:web:uaix.org',
                'credential_ref' => $this->scalarString(
                    $wellKnown['uai'] ?? null,
                    'https://uaix.org/.well-known/uai.json'
                ),
                'signature_ref' => 'https://uaix.org/en-us/tools/validator/',
                'replay_window_id' => $this->ids->generate('rw-conformance', $seed),
            ],
            'body' => [
                'status' => $this->scalarString($result['status'] ?? null, 'fail'),
                'checked_profile' => $resultProfile !== '' ? $resultProfile : 'unknown',
                'issues' => $issues,
                'summary' => [
                    'error_count' => $errorCount,
                    'warning_count' => $warningCount,
                    'checked_at' => $checkedAt,
                ],
                'artifacts' => [
                    'catalog_url' => $this->scalarString($routes['catalog'] ?? null),
                    'schema_url' => $schemaRoute,
                    'registry_url' => $registryRoute,
                    'example_url' => $exampleRoute,
                    'field_registry_url' => $this->scalarString($routes['field_registry'] ?? null),
                    'validate_url' => $this->scalarString($routes['validate'] ?? null),
                ],
                'target_message_ref' => $targetId,
            ],
            'provenance' => [
                'trace_id' => $traceId,
                'issued_at' => $checkedAt,
                'log_ref' => 'urn:uaix:log:conformance:' . $this->ids->generate('record', $seed),
                'agent_id' => 'uaix.validator',
                'model_id' => 'model.uaix.validator-1',
                'confidence' => 1,
                'lineage' => [[
                    'stage' => 'conformance-export',
                    'actor_id' => 'uaix.validator',
                    'model_id' => 'model.uaix.validator-1',
                    'note' => 'Generated a validator-backed evidence record.',
                ]],
            ],
            'integrity' => [
                'version' => 2,
                'algorithm' => 'sha256',
                'canonicalization' => 'jcs',
                'checksum' => $checksum,
            ],
            'extensions' => [[
                'namespace' => 'urn:uaix:ext:evidence',
                'purpose' => 'Links conformance output to the exact public artifacts used during validation.',
                'critical' => false,
            ]],
        ];
    }

    /** @return list<array<string, mixed>> */
    private function objectList(mixed $value): array
    {
        $objects = [];
        foreach (Json::list($value) ?? [] as $item) {
            $object = Json::object($item);
            if ($object !== null) {
                $objects[] = $object;
            }
        }

        return $objects;
    }

    private function scalarString(mixed $value, string $default = ''): string
    {
        return is_scalar($value) ? (string) $value : $default;
    }

    private function integer(mixed $value, int $default = 0): int
    {
        return is_int($value) ? $value : $default;
    }
}
