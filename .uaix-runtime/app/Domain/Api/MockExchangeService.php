<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use DateInterval;
use DateTimeImmutable;
use Throwable;
use Uaix\Support\Json;

/**
 * @phpstan-type ExchangeContext array{
 *   request_hash: string,
 *   request_id: string,
 *   conversation_id: string,
 *   turn_sequence: int,
 *   turn_id: string,
 *   issued_at: string,
 *   expires_at: string,
 *   trace_id: string,
 *   traceparent: string,
 *   task_ref: string,
 *   route_url: string,
 *   catalog_url: string,
 *   validate_url: string,
 *   field_registry_url: string,
 *   well_known_uai: string
 * }
 */
final class MockExchangeService
{
    /** @var list<string> */
    public const SCENARIOS = ['accepted-task', 'completed-response', 'typed-error'];

    public function __construct(
        private readonly ArtifactRepository $artifacts,
        private readonly ValidationService $validator,
        private readonly Clock $clock,
        private readonly IdGenerator $ids
    ) {
    }

    /** @return array<string, mixed> */
    public function reference(): array
    {
        $message = $this->defaultMessage();
        $accepted = $this->run($message, 'accepted-task');
        $completed = $this->run($message, 'completed-response');
        $typedError = $this->run($message, 'typed-error', 'capability_not_supported');
        $errors = [];
        $registry = $this->artifacts->document('error-registry');
        foreach (Json::list($registry['message_error_codes'] ?? null) ?? [] as $value) {
            $entry = Json::object($value);
            if ($entry === null || !is_string($entry['code'] ?? null)) {
                continue;
            }
            $errors[] = [
                'code' => $entry['code'],
                'title' => $this->scalarString($entry['title'] ?? null, $entry['code']),
                'default_status' => $this->integer($entry['default_status'] ?? null, 400),
                'retryable' => $this->boolean($entry['retryable'] ?? null),
            ];
        }
        $catalog = $this->artifacts->document('catalog');
        $routes = Json::objectOrEmpty($catalog['routes'] ?? null);

        return [
            'kind' => 'uaix.mock.exchange.v1',
            'generated_at' => $this->clock->now()->format(DATE_ATOM),
            'route_url' => $this->scalarString($routes['mock_exchange'] ?? null),
            'default_scenario' => 'accepted-task',
            'supported_formats' => ['message', 'exchange'],
            'description' => 'Use this reference surface for one deterministic, validator-checked UAI response.',
            'starter_call' => 'curl -sS -X POST ' . $this->scalarString($routes['mock_exchange'] ?? null)
                . ' -H "Content-Type: application/json" -d @mock-exchange-request.json',
            'sample_request' => ['scenario' => 'accepted-task', 'message' => $message],
            'scenarios' => [
                [
                    'id' => 'accepted-task',
                    'summary' => 'Returns an accepted async handoff using uai.intent.response.v1.',
                    'http_status' => 202,
                    'response_profile' => 'uai.intent.response.v1',
                    'example_response' => $accepted['response_message'],
                ],
                [
                    'id' => 'completed-response',
                    'summary' => 'Returns an immediate ok result using uai.intent.response.v1.',
                    'http_status' => 200,
                    'response_profile' => 'uai.intent.response.v1',
                    'example_response' => $completed['response_message'],
                ],
                [
                    'id' => 'typed-error',
                    'summary' => 'Returns a typed uai.error.v1 envelope from the error registry.',
                    'http_status' => $this->integer($typedError['http_status'] ?? null, 501),
                    'response_profile' => 'uai.error.v1',
                    'example_response' => $typedError['response_message'],
                ],
            ],
            'supported_error_codes' => $errors,
            'supporting_urls' => [
                'catalog' => $this->scalarString($routes['catalog'] ?? null),
                'validate' => $this->scalarString($routes['validate'] ?? null),
                'examples' => $this->scalarString($routes['examples'] ?? null),
                'task_status_example' => $this->exampleUrl('uai.task.status.v1'),
            ],
        ];
    }

    /**
     * @param array<mixed> $message
     * @return array<string, mixed>
     */
    public function run(
        array $message = [],
        string $scenario = 'accepted-task',
        string $errorCode = '',
        string $normalizationMode = 'keyed-json'
    ): array {
        $scenario = strtolower(trim($scenario));
        if (!in_array($scenario, self::SCENARIOS, true)) {
            throw new ApiProblemException(
                400,
                'UAIX_MOCK_SCENARIO_NOT_FOUND',
                'validation',
                'Mock scenario not found',
                'The requested mock-exchange scenario is not published.',
                extensions: ['actual' => $scenario, 'allowedValues' => self::SCENARIOS]
            );
        }
        $request = $message === [] ? $this->defaultMessage() : $message;
        $requestValidation = $this->validator->validate($request, $normalizationMode);
        if (is_array($requestValidation['normalized_message'] ?? null)) {
            $request = $requestValidation['normalized_message'];
        }
        $context = $this->context($request, $scenario);
        if (($requestValidation['valid'] ?? false) !== true) {
            $response = $this->errorMessage(
                $request,
                $context,
                'conformance_failed',
                $this->objectList($requestValidation['errors'] ?? null),
                'The submitted message did not pass the published validator.'
            );
            $responseBody = Json::objectOrEmpty($response['body'] ?? null);
            $status = $this->integer($responseBody['status'] ?? null, 422);
            $summary = 'The request failed validation, so the reference surface returned a typed UAI error.';
        } elseif ($scenario === 'typed-error') {
            $response = $this->errorMessage($request, $context, $errorCode);
            $responseBody = Json::objectOrEmpty($response['body'] ?? null);
            $status = $this->integer($responseBody['status'] ?? null, 501);
            $summary = 'The reference surface returned a deterministic typed uai.error.v1 envelope.';
        } else {
            $response = $this->intentResponse($request, $context, $scenario);
            $status = $scenario === 'accepted-task' ? 202 : 200;
            $summary = $scenario === 'accepted-task'
                ? 'The reference surface accepted the request and returned an async handoff.'
                : 'The reference surface returned an immediate uai.intent.response.v1 result.';
        }

        return [
            'kind' => 'uaix.mock.exchange.result.v1',
            'generated_at' => $this->clock->now()->format(DATE_ATOM),
            'route_url' => $context['route_url'],
            'scenario' => $scenario,
            'http_status' => $status,
            'summary' => $summary,
            'request' => ['message' => $request, 'validation' => $requestValidation],
            'response_profile' => $this->scalarString($response['profile'] ?? null),
            'response_message' => $response,
            'response_validation' => $this->validator->validate($response),
            'links' => [
                'catalog_url' => $context['catalog_url'],
                'validate_url' => $context['validate_url'],
                'field_registry_url' => $context['field_registry_url'],
                'response_example_url' => $this->exampleUrl($this->scalarString($response['profile'] ?? null)),
                'task_status_example_url' => $this->exampleUrl('uai.task.status.v1'),
            ],
        ];
    }

    /** @return array<mixed> */
    private function defaultMessage(): array
    {
        $record = $this->artifacts->example('uai.intent.request.v1');
        $message = is_array($record) ? ($record['message'] ?? null) : null;

        return is_array($message) ? $message : [];
    }

    /**
     * @param array<mixed> $request
     * @return ExchangeContext
     */
    private function context(array $request, string $scenario): array
    {
        $catalog = $this->artifacts->document('catalog');
        $routes = Json::objectOrEmpty($catalog['routes'] ?? null);
        $wellKnown = Json::objectOrEmpty($catalog['well_known'] ?? null);
        $conversation = Json::objectOrEmpty($request['conversation'] ?? null);
        $delivery = Json::objectOrEmpty($request['delivery'] ?? null);
        $provenance = Json::objectOrEmpty($request['provenance'] ?? null);
        $seed = Json::encode(['message' => $request, 'scenario' => $scenario]);
        $requestHash = substr(hash('sha256', $seed), 0, 12);
        $requestId = is_scalar($request['message_id'] ?? null) && trim((string) $request['message_id']) !== ''
            ? trim((string) $request['message_id'])
            : $this->ids->generate('mock-request', $seed);
        $issued = $this->clock->now();
        if (is_string($provenance['issued_at'] ?? null)) {
            try {
                $issued = new DateTimeImmutable($provenance['issued_at']);
            } catch (Throwable) {
                $issued = $this->clock->now();
            }
        }
        $expires = $issued->add(new DateInterval('PT5M'));
        if (is_string($delivery['expires_at'] ?? null)) {
            try {
                $expires = new DateTimeImmutable($delivery['expires_at']);
            } catch (Throwable) {
                $expires = $issued->add(new DateInterval('PT5M'));
            }
        }
        $upstreamTrace = is_string($conversation['traceparent'] ?? null)
            ? $conversation['traceparent']
            : '';

        return [
            'request_hash' => $requestHash,
            'request_id' => $requestId,
            'conversation_id' => is_scalar($conversation['conversation_id'] ?? null)
                ? (string) $conversation['conversation_id']
                : $this->ids->generate('conv-mock', $seed),
            'turn_sequence' => is_int($conversation['sequence'] ?? null)
                ? $conversation['sequence'] + 1
                : 1,
            'turn_id' => $this->ids->generate('turn-mock', $seed),
            'issued_at' => $issued->add(new DateInterval('PT3S'))->format(DATE_ATOM),
            'expires_at' => $expires->format(DATE_ATOM),
            'trace_id' => is_scalar($provenance['trace_id'] ?? null)
                ? (string) $provenance['trace_id']
                : $this->ids->generate('trace-mock', $seed),
            'traceparent' => $this->traceparent($upstreamTrace, $seed),
            'task_ref' => $this->ids->generate('task-mock', $seed),
            'route_url' => $this->scalarString($routes['mock_exchange'] ?? null),
            'catalog_url' => $this->scalarString($routes['catalog'] ?? null),
            'validate_url' => $this->scalarString($routes['validate'] ?? null),
            'field_registry_url' => $this->scalarString($routes['field_registry'] ?? null),
            'well_known_uai' => $this->scalarString(
                $wellKnown['uai'] ?? null,
                'https://uaix.org/.well-known/uai.json'
            ),
        ];
    }

    /**
     * @param array<mixed> $request
     * @param ExchangeContext $context
     * @return array<string, mixed>
     */
    private function intentResponse(array $request, array $context, string $scenario): array
    {
        $accepted = $scenario === 'accepted-task';
        $subject = $this->subject($request);
        $result = $accepted
            ? [
                'task_id' => $context['task_ref'],
                'status_profile' => 'uai.task.status.v1',
                'status_example_url' => $this->exampleUrl('uai.task.status.v1'),
                'response_profile' => 'uai.intent.response.v1',
                'follow_up_scenarios' => ['completed-response', 'typed-error'],
                'field_registry_url' => $context['field_registry_url'],
                'mock_exchange_url' => $context['route_url'],
            ]
            : [
                'requested_profile' => $subject,
                'schema_url' => $this->recordRoute($this->artifacts->schema($subject)),
                'registry_url' => $this->recordRoute($this->artifacts->registryEntry($subject)),
                'example_url' => $this->exampleUrl($subject),
                'field_registry_url' => $context['field_registry_url'],
                'mock_exchange_url' => $context['route_url'],
            ];
        $message = [
            'uai_version' => '1.0',
            'profile' => 'uai.intent.response.v1',
            'message_id' => $this->ids->generate(
                $accepted ? 'msg-mock-accepted' : 'msg-mock-completed',
                Json::encode($context)
            ),
            'source' => $this->source($context),
            'target' => $this->target($request),
            'conversation' => $this->conversation($context),
            'delivery' => [
                'mode' => $accepted ? 'async' : 'sync',
                'priority' => $this->priority($request),
                'expires_at' => $context['expires_at'],
                'reply_requested' => false,
                'ack_required' => $accepted,
                ...($accepted ? ['task_ref' => $context['task_ref']] : []),
            ],
            'trust' => $this->trust($context),
            'body' => [
                'status' => $accepted ? 'accepted' : 'ok',
                'subject' => $subject,
                'request_message_id' => $context['request_id'],
                ...($accepted ? ['task_ref' => $context['task_ref']] : []),
                'result' => $result,
                'notices' => $accepted
                    ? [
                        'accepted-task-started',
                        'use-task-status-example-for-shape-checks',
                        'reference-surface-response',
                    ]
                    : ['immediate-response-generated', 'response-is-deterministic-mock'],
            ],
            'provenance' => $this->provenance(
                $context,
                $accepted ? 'mock-acceptance' : 'mock-completion',
                'Generated a deterministic reference response without executing the request.'
            ),
            'integrity' => [],
            'extensions' => $this->extensions($scenario),
        ];

        return $this->integrity($message);
    }

    /**
     * @param array<mixed> $request
     * @param ExchangeContext $context
     * @param list<array<string, mixed>> $errors
     * @return array<string, mixed>
     */
    private function errorMessage(
        array $request,
        array $context,
        string $errorCode = '',
        array $errors = [],
        string $detail = ''
    ): array {
        $entry = $this->validator->messageError($errorCode)
            ?? $this->validator->messageError('capability_not_supported')
            ?? [];
        $code = $this->scalarString($entry['code'] ?? null, 'capability_not_supported');
        $errorItems = $errors === [] ? [[
            'path' => '$.body.subject',
            'code' => $code,
            'message' => 'The mock scenario forced a typed error response for this request.',
        ]] : array_map(static fn (array $issue): array => [
            'path' => self::scalarStringValue($issue['path'] ?? null, '$'),
            'code' => self::scalarStringValue($issue['code'] ?? null, 'conformance_failed'),
            'message' => self::scalarStringValue($issue['message'] ?? null, 'The request failed validation.'),
        ], $errors);
        $message = [
            'uai_version' => '1.0',
            'profile' => 'uai.error.v1',
            'message_id' => $this->ids->generate('msg-mock-error', Json::encode($context)),
            'source' => $this->source($context),
            'target' => $this->target($request),
            'conversation' => $this->conversation($context),
            'delivery' => [
                'mode' => 'sync',
                'priority' => $this->priority($request),
                'expires_at' => $context['expires_at'],
                'reply_requested' => false,
                'ack_required' => false,
            ],
            'trust' => $this->trust($context),
            'body' => [
                'type' => $this->scalarString(
                    $entry['problem_type'] ?? null,
                    'https://uaix.org/problems/capability-not-supported'
                ),
                'title' => $this->scalarString($entry['title'] ?? null, 'Capability not supported'),
                'detail' => $detail !== '' ? $detail : 'The UAIX mock exchange returned a deterministic typed error.',
                'status' => $this->integer($entry['default_status'] ?? null, 501),
                'code' => $code,
                'uaixCode' => 'UAIX_' . strtoupper((string) preg_replace('/[^A-Za-z0-9]+/', '_', $code)),
                'uaixCategory' => $this->scalarString(
                    $entry['uaix_category'] ?? $entry['category'] ?? null,
                    'unknown'
                ),
                'uaixSeverity' => 'error',
                'retryable' => $this->boolean($entry['retryable'] ?? null),
                'instance' => $context['route_url'] . '#error-' . $context['request_hash'],
                'documentationUrl' => 'https://uaix.org/en-us/tools/api-reference/',
                'safeHarborUrl' => 'https://uaix.org/en-us/about/contact-and-review/',
                'supportReference' => 'UAIX mock exchange typed-error scenario',
                'traceId' => $context['traceparent'],
                'correlationId' => $context['conversation_id'],
                'evidenceRecommended' => true,
                'suspensionRecommended' => $this->boolean($entry['suspension_recommended'] ?? null),
                'redactionApplied' => false,
                'errors' => $errorItems,
                'next_step' => $this->scalarString(
                    $entry['next_step'] ?? null,
                    'Resolve published records before retrying.'
                ),
            ],
            'provenance' => $this->provenance(
                $context,
                'mock-error',
                'Generated a deterministic reference error without executing the request.'
            ),
            'integrity' => [],
            'extensions' => $this->extensions('typed-error'),
        ];

        return $this->integrity($message);
    }

    /**
     * @param ExchangeContext $context
     * @return array<string, mixed>
     */
    private function source(array $context): array
    {
        return [
            'type' => 'service',
            'id' => 'uaix.mock.exchange',
            'label' => 'UAIX Mock Exchange',
            'uri' => $context['route_url'],
            'did' => 'did:web:uaix.org',
            'role' => 'reference-server',
            'implementation' => 'uaix-native-api',
        ];
    }

    /**
     * @param array<mixed> $request
     * @return array<string, mixed>
     */
    private function target(array $request): array
    {
        $source = Json::objectOrEmpty($request['source'] ?? null);
        $target = [
            'type' => is_scalar($source['type'] ?? null) ? trim((string) $source['type']) : 'agent',
            'id' => is_scalar($source['id'] ?? null) ? trim((string) $source['id']) : 'requesting-agent',
        ];
        foreach (['label', 'uri', 'did', 'role', 'implementation'] as $field) {
            if (is_scalar($source[$field] ?? null) && trim((string) $source[$field]) !== '') {
                $target[$field] = trim((string) $source[$field]);
            }
        }

        return $target;
    }

    /**
     * @param ExchangeContext $context
     * @return array<string, mixed>
     */
    private function conversation(array $context): array
    {
        return [
            'conversation_id' => $context['conversation_id'],
            'turn_id' => $context['turn_id'],
            'parent_message_id' => $context['request_id'],
            'traceparent' => $context['traceparent'],
            'sequence' => $context['turn_sequence'],
        ];
    }

    /**
     * @param ExchangeContext $context
     * @return array<string, mixed>
     */
    private function trust(array $context): array
    {
        return [
            'channel' => 'signed-envelope',
            'auth_scheme' => 'jws',
            'principal' => 'did:web:uaix.org',
            'credential_ref' => $context['well_known_uai'],
            'signature_ref' => $context['route_url'] . '#reference-' . $context['request_hash'],
            'replay_window_id' => 'rw-mock-' . $context['request_hash'],
        ];
    }

    /**
     * @param ExchangeContext $context
     * @return array<string, mixed>
     */
    private function provenance(array $context, string $stage, string $note): array
    {
        return [
            'trace_id' => $context['trace_id'],
            'issued_at' => $context['issued_at'],
            'log_ref' => 'urn:uaix:log:mock:' . $context['request_hash'],
            'agent_id' => 'uaix.mock.exchange',
            'model_id' => 'model.uaix.mock.exchange-1',
            'confidence' => 1,
            'lineage' => [[
                'stage' => $stage,
                'actor_id' => 'uaix.mock.exchange',
                'model_id' => 'model.uaix.mock.exchange-1',
                'note' => $note,
            ]],
        ];
    }

    /** @return list<array<string, mixed>> */
    private function extensions(string $scenario): array
    {
        return [[
            'namespace' => 'urn:uaix:ext:mock-exchange',
            'purpose' => sprintf(
                'Marks this envelope as a deterministic, non-executing reference response for %s.',
                $scenario
            ),
            'critical' => false,
        ]];
    }

    /**
     * @param array<string, mixed> $message
     * @return array<string, mixed>
     */
    private function integrity(array $message): array
    {
        $payload = $message;
        unset($payload['integrity']);
        $message['integrity'] = [
            'version' => 2,
            'algorithm' => 'sha256',
            'canonicalization' => 'jcs',
            'checksum' => 'sha256:' . hash('sha256', Json::encode($payload)),
        ];

        return $message;
    }

    /** @param array<mixed> $request */
    private function subject(array $request): string
    {
        $body = Json::objectOrEmpty($request['body'] ?? null);
        foreach (['requested_profile', 'subject', 'response_profile'] as $field) {
            if (is_scalar($body[$field] ?? null)) {
                $value = strtolower(trim((string) $body[$field]));
                if ($value !== '' && $this->artifacts->registryEntry($value) !== null) {
                    return $value;
                }
            }
        }

        return 'uai.task.status.v1';
    }

    /** @param array<mixed> $request */
    private function priority(array $request): string
    {
        $delivery = Json::objectOrEmpty($request['delivery'] ?? null);
        $priority = is_scalar($delivery['priority'] ?? null)
            ? trim((string) $delivery['priority'])
            : '';

        return in_array($priority, ['routine', 'interactive', 'urgent'], true) ? $priority : 'interactive';
    }

    private function exampleUrl(string $profile): string
    {
        $example = $this->artifacts->example($profile);

        return is_array($example)
            ? $this->scalarString($example['route_url'] ?? null)
            : 'https://uaix.org/wp-json/uaix/v1/examples/' . rawurlencode($profile);
    }

    /** @param array<string, mixed>|null $record */
    private function recordRoute(?array $record): string
    {
        return $this->scalarString($record['route_url'] ?? null);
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
        return self::scalarStringValue($value, $default);
    }

    private static function scalarStringValue(mixed $value, string $default = ''): string
    {
        return is_scalar($value) ? (string) $value : $default;
    }

    private function integer(mixed $value, int $default): int
    {
        return is_int($value) ? $value : $default;
    }

    private function boolean(mixed $value, bool $default = false): bool
    {
        return is_bool($value) ? $value : $default;
    }

    private function traceparent(string $upstream, string $seed): string
    {
        $upstream = strtolower(trim($upstream));
        if (preg_match('/^[0-9a-f]{2}-[0-9a-f]{32}-[0-9a-f]{16}-[0-9a-f]{2}$/D', $upstream) === 1) {
            $parts = explode('-', $upstream);
            if ($parts[1] !== str_repeat('0', 32) && $parts[2] !== str_repeat('0', 16)) {
                return $parts[0] . '-' . $parts[1] . '-' . substr(hash('sha256', $seed . '|span'), 0, 16)
                    . '-' . $parts[3];
            }
        }

        return '00-' . substr(hash('sha256', $seed . '|trace'), 0, 32)
            . '-' . substr(hash('sha256', $seed . '|span'), 0, 16) . '-01';
    }
}
