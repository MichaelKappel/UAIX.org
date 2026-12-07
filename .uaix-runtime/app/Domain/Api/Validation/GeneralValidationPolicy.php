<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use Uaix\Support\Json;

final class GeneralValidationPolicy implements ValidationPolicy
{
    public function __construct(private readonly PolicySupport $support)
    {
    }

    /**
     * @param array<mixed> $message
     * @return list<array<string, string>>
     */
    public function validate(array $message, string $profile): array
    {
        $issues = [];
        $delivery = Json::objectOrEmpty($message['delivery'] ?? null);
        $trust = Json::objectOrEmpty($message['trust'] ?? null);
        $conversation = Json::objectOrEmpty($message['conversation'] ?? null);
        $provenance = Json::objectOrEmpty($message['provenance'] ?? null);
        $body = Json::objectOrEmpty($message['body'] ?? null);
        $specUrl = $this->support->publicPageUrl('specification', 'https://uaix.org/en-us/specification/uai-1/');
        $validatorUrl = $this->support->publicPageUrl('validator', 'https://uaix.org/en-us/tools/validator/');
        $transportUrl = $this->support->documentRoute('transport-bindings');
        $conformanceUrl = $this->support->documentRoute('conformance-levels');
        $errorRegistryUrl = $this->support->documentRoute('error-registry');
        $trustChannelsUrl = $this->support->documentRoute('trust-channels');
        $issues = [
            ...$issues,
            ...$this->validateExpiry($delivery, $provenance, $specUrl),
            ...$this->validateTrust($trust, $specUrl, $trustChannelsUrl),
            ...$this->validateTraceContext($conversation, $specUrl),
            ...$this->validateExtensions($message, $specUrl),
        ];
        if ($profile === 'uai.intent.response.v1') {
            $issues = [...$issues, ...$this->validateIntentResponse($body, $delivery, $specUrl, $transportUrl)];
        }
        if ($profile === 'uai.task.status.v1') {
            $issues = [...$issues, ...$this->validateTaskStatus($body, $specUrl)];
        }
        if ($profile === 'uai.error.v1') {
            $issues = [...$issues, ...$this->validateErrorMessage($body, $errorRegistryUrl)];
        }
        if ($profile === 'uai.capability.statement.v1') {
            $issues = [
                ...$issues,
                ...$this->validateCapabilityStatement(
                    $body,
                    $transportUrl,
                    $conformanceUrl,
                    $errorRegistryUrl
                ),
            ];
        }
        if ($profile === 'uai.conformance.result.v1') {
            $issues = [...$issues, ...$this->validateConformanceResult($body, $validatorUrl)];
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $delivery
     * @param array<string, mixed> $provenance
     * @return list<array<string, string>>
     */
    private function validateExpiry(array $delivery, array $provenance, string $specUrl): array
    {
        $issues = [];
        if (is_string($delivery['expires_at'] ?? null) && is_string($provenance['issued_at'] ?? null)) {
            $expires = $this->support->parseRfc3339($delivery['expires_at']);
            $issued = $this->support->parseRfc3339($provenance['issued_at']);
            if ($expires !== null && $issued !== null && $expires < $issued) {
                $issues[] = $this->support->issue(
                    '$.delivery.expires_at',
                    'expiry_before_issue',
                    'error',
                    'Delivery expiry must not be earlier than provenance.issued_at.',
                    $specUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $trust
     * @return list<array<string, string>>
     */
    private function validateTrust(array $trust, string $specUrl, string $trustChannelsUrl): array
    {
        $issues = [];
        $channel = is_string($trust['channel'] ?? null) ? trim($trust['channel']) : '';
        $auth = is_string($trust['auth_scheme'] ?? null) ? strtolower(trim($trust['auth_scheme'])) : '';
        if ($channel === 'signed-envelope' && empty($trust['signature_ref'])) {
            $issues[] = $this->support->issue(
                '$.trust.signature_ref',
                'missing_signature_ref',
                'warning',
                'Signed-envelope messages should publish a signature reference.',
                $specUrl
            );
        }
        if ($channel === 'credentialed' && empty($trust['credential_ref']) && $auth !== 'did+vc') {
            $issues[] = $this->support->issue(
                '$.trust.credential_ref',
                'missing_credential_ref',
                'warning',
                'Credentialed messages should publish a credential reference.',
                $specUrl
            );
        }
        if (in_array($channel, ['signed-envelope', 'credentialed'], true) && empty($trust['replay_window_id'])) {
            $issues[] = $this->support->issue(
                '$.trust.replay_window_id',
                'missing_replay_window',
                'warning',
                'Signed or credentialed exchanges should publish a replay-window identifier.',
                $trustChannelsUrl
            );
        }
        if ($auth === 'did+vc') {
            $principal = is_string($trust['principal'] ?? null) ? $trust['principal'] : '';
            if (!str_starts_with($principal, 'did:')) {
                $issues[] = $this->support->issue(
                    '$.trust.principal',
                    'did_vc_principal_required',
                    'error',
                    'did+vc trust assertions must use a DID principal.',
                    $trustChannelsUrl
                );
            }
            if (empty($trust['credential_ref'])) {
                $issues[] = $this->support->issue(
                    '$.trust.credential_ref',
                    'did_vc_credential_ref_required',
                    'error',
                    'did+vc trust assertions must publish a credential_ref that resolves the verifiable '
                    . 'credential or trust evidence.',
                    $trustChannelsUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $conversation
     * @return list<array<string, string>>
     */
    private function validateTraceContext(array $conversation, string $specUrl): array
    {
        $issues = [];
        $traceparent = is_string($conversation['traceparent'] ?? null) ? trim($conversation['traceparent']) : '';
        if ($traceparent !== '' && !$this->support->validTraceparent($traceparent)) {
            $issues[] = $this->support->issue(
                '$.conversation.traceparent',
                'invalid_traceparent',
                'error',
                'conversation.traceparent must be a valid W3C Trace Context value when it is present.',
                $specUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<mixed> $message
     * @return list<array<string, string>>
     */
    private function validateExtensions(array $message, string $specUrl): array
    {
        $issues = [];
        if (is_array($message['extensions'] ?? null)) {
            foreach ($message['extensions'] as $index => $extensionValue) {
                $extension = Json::object($extensionValue);
                $namespace = $extension === null || !is_string($extension['namespace'] ?? null)
                    ? ''
                    : $extension['namespace'];
                if ($namespace === '') {
                    continue;
                }
                if (!str_starts_with($namespace, 'urn:') && !$this->support->validUri($namespace)) {
                    $issues[] = $this->support->issue(
                        '$.extensions[' . $index . '].namespace',
                        'invalid_extension_namespace',
                        'warning',
                        'Extension namespaces should be URNs or valid URIs.',
                        $specUrl
                    );
                }
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @param array<string, mixed> $delivery
     * @return list<array<string, string>>
     */
    private function validateIntentResponse(
        array $body,
        array $delivery,
        string $specUrl,
        string $transportUrl
    ): array {
        if (($body['status'] ?? null) !== 'accepted') {
            return [];
        }

        $issues = [];
        if (empty($body['task_ref']) && empty($delivery['task_ref'])) {
            $issues[] = $this->support->issue(
                '$.body.task_ref',
                'accepted_without_task_ref',
                'error',
                'Accepted responses must publish a task reference in the body or delivery block.',
                $specUrl
            );
        }
        if (isset($delivery['mode']) && $delivery['mode'] !== 'async') {
            $issues[] = $this->support->issue(
                '$.delivery.mode',
                'accepted_without_async_mode',
                'warning',
                'Accepted responses should normally advertise async delivery mode.',
                $transportUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateTaskStatus(array $body, string $specUrl): array
    {
        $issues = [];
        $state = is_string($body['state'] ?? null) ? $body['state'] : '';
        $progress = is_int($body['progress'] ?? null) ? $body['progress'] : null;
        if ($state === 'blocked' && empty($body['blocking_reasons'])) {
            $issues[] = $this->support->issue(
                '$.body.blocking_reasons',
                'blocked_without_reason',
                'warning',
                'Blocked task states should normally explain why work cannot continue.',
                $specUrl
            );
        }
        if (in_array($state, ['completed', 'failed'], true) && $progress !== null && $progress < 100) {
            $issues[] = $this->support->issue(
                '$.body.progress',
                'terminal_progress_low',
                'warning',
                'Completed or failed task states should normally report 100 progress to close the public '
                . 'record cleanly.',
                $specUrl
            );
        }
        if ($state === 'queued' && $progress !== null && $progress > 0) {
            $issues[] = $this->support->issue(
                '$.body.progress',
                'queued_progress_nonzero',
                'warning',
                'Queued tasks should normally report zero progress before work starts.',
                $specUrl
            );
        }
        if ($state === 'completed' && !empty($body['result_profile']) && empty($body['result_ref'])) {
            $issues[] = $this->support->issue(
                '$.body.result_ref',
                'terminal_without_result_ref',
                'warning',
                'Completed task states that publish a result_profile should normally include a result_ref.',
                $specUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateErrorMessage(array $body, string $errorRegistryUrl): array
    {
        if (!is_string($body['code'] ?? null)) {
            return [];
        }

        $issues = [];
        $entry = $this->support->messageError($body['code']);
        if ($entry === null) {
            $issues[] = $this->support->issue(
                '$.body.code',
                'unknown_error_code',
                'error',
                'The declared UAI error code is not published in the current error registry.',
                $errorRegistryUrl
            );
        } else {
            if (
                is_int($body['status'] ?? null)
                && is_int($entry['default_status'] ?? null)
                && $entry['default_status'] !== $body['status']
            ) {
                $issues[] = $this->support->issue(
                    '$.body.status',
                    'error_status_mismatch',
                    'error',
                    'The error status does not match the published default for this code.',
                    $errorRegistryUrl
                );
            }
            if (
                is_bool($body['retryable'] ?? null)
                && is_bool($entry['retryable'] ?? null)
                && $entry['retryable'] !== $body['retryable']
            ) {
                $issues[] = $this->support->issue(
                    '$.body.retryable',
                    'error_retryable_mismatch',
                    'error',
                    'The retryable flag does not match the published default for this code.',
                    $errorRegistryUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateCapabilityStatement(
        array $body,
        string $transportUrl,
        string $conformanceUrl,
        string $errorRegistryUrl
    ): array {
        $issues = [];
        $transportBindings = is_array($body['transport_bindings'] ?? null)
            ? $body['transport_bindings']
            : [];
        $conformanceLevels = is_array($body['conformance_levels'] ?? null)
            ? $body['conformance_levels']
            : [];
        $errorCodes = is_array($body['error_codes'] ?? null) ? $body['error_codes'] : [];
        if ($transportBindings === []) {
            $issues[] = $this->support->issue(
                '$.body.transport_bindings',
                'missing_transport_bindings',
                'warning',
                'Capability statements should advertise their supported transport bindings.',
                $transportUrl
            );
        } else {
            foreach ($transportBindings as $index => $bindingId) {
                if (
                    is_string($bindingId)
                    && trim($bindingId) !== ''
                    && !$this->support->isKnownTransportBinding($bindingId)
                ) {
                    $issues[] = $this->support->issue(
                        '$.body.transport_bindings[' . $index . ']',
                        'unknown_transport_binding',
                        'error',
                        'Capability statements must reference published transport-binding identifiers.',
                        $transportUrl
                    );
                }
            }
        }
        if ($conformanceLevels === []) {
            $issues[] = $this->support->issue(
                '$.body.conformance_levels',
                'missing_conformance_levels',
                'warning',
                'Capability statements should advertise the highest published conformance levels they achieve.',
                $conformanceUrl
            );
        } else {
            foreach ($conformanceLevels as $index => $levelId) {
                if (
                    is_string($levelId)
                    && trim($levelId) !== ''
                    && !$this->support->isKnownConformanceLevel($levelId)
                ) {
                    $issues[] = $this->support->issue(
                        '$.body.conformance_levels[' . $index . ']',
                        'unknown_conformance_level',
                        'error',
                        'Capability statements must reference published conformance-level identifiers.',
                        $conformanceUrl
                    );
                }
            }
        }
        foreach ($errorCodes as $index => $errorCode) {
            if (
                is_string($errorCode)
                && trim($errorCode) !== ''
                && $this->support->messageError($errorCode) === null
            ) {
                $issues[] = $this->support->issue(
                    '$.body.error_codes[' . $index . ']',
                    'unknown_capability_error_code',
                    'error',
                    'Capability statements must reference published message error codes.',
                    $errorRegistryUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateConformanceResult(array $body, string $validatorUrl): array
    {
        $issues = [];
        $bodyIssues = is_array($body['issues'] ?? null) ? $body['issues'] : [];
        $summary = Json::objectOrEmpty($body['summary'] ?? null);
        $errorCount = 0;
        $warningCount = 0;
        foreach ($bodyIssues as $bodyIssueValue) {
            $bodyIssue = Json::object($bodyIssueValue);
            if ($bodyIssue !== null && ($bodyIssue['severity'] ?? null) === 'error') {
                ++$errorCount;
            }
            if ($bodyIssue !== null && ($bodyIssue['severity'] ?? null) === 'warning') {
                ++$warningCount;
            }
        }
        if (is_int($summary['error_count'] ?? null) && $summary['error_count'] !== $errorCount) {
            $issues[] = $this->support->issue(
                '$.body.summary.error_count',
                'summary_mismatch',
                'error',
                'Conformance summary error_count must match the number of issue entries with error severity.',
                $validatorUrl
            );
        }
        if (is_int($summary['warning_count'] ?? null) && $summary['warning_count'] !== $warningCount) {
            $issues[] = $this->support->issue(
                '$.body.summary.warning_count',
                'summary_mismatch',
                'error',
                'Conformance summary warning_count must match the number of issue entries with warning severity.',
                $validatorUrl
            );
        }

        return $issues;
    }
}
