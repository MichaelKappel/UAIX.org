<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use Uaix\Support\Json;

final class AgentCommunicationValidationPolicy implements ValidationPolicy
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
        $guideUrl = $this->support->publicPageUrl(
            'agent_communication_operating_model_guide',
            'https://uaix.org/en-us/guides/agent-communication-operating-model/'
        );
        $body = Json::objectOrEmpty($message['body'] ?? null);
        $source = Json::objectOrEmpty($message['source'] ?? null);
        $target = Json::objectOrEmpty($message['target'] ?? null);
        $conversation = Json::objectOrEmpty($message['conversation'] ?? null);
        $delivery = Json::objectOrEmpty($message['delivery'] ?? null);
        return [
            ...$this->validateUtcTimestamps($message, $delivery, $guideUrl),
            ...$this->validateIdentities($source, $target, $guideUrl),
            ...$this->validateDeliveryContract($conversation, $delivery, $guideUrl),
            ...$this->validateRuntimeBoundary($message, $body, $guideUrl),
            ...$this->validateProfile($message, $body, $delivery, $profile, $guideUrl),
        ];
    }

    /**
     * @param array<mixed> $message
     * @param array<string, mixed> $delivery
     * @return list<array<string, string>>
     */
    private function validateUtcTimestamps(array $message, array $delivery, string $guideUrl): array
    {
        $issues = [];
        foreach ($this->support->collectUtcDateTimeFields($message) as $path => $value) {
            if (
                !is_string($value)
                || preg_match('/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/D', $value) !== 1
                || $this->support->parseRfc3339($value) === null
            ) {
                $issues[] = $this->support->issue(
                    $path,
                    'utc_timestamp_required',
                    'error',
                    'Agent communication date/time fields must use UTC with a trailing Z.',
                    $guideUrl
                );
            }
        }
        if (is_string($delivery['expires_at'] ?? null)) {
            $expiresAt = $this->support->parseRfc3339($delivery['expires_at']);
            if ($expiresAt !== null && $expiresAt <= $this->support->now()) {
                $issues[] = $this->support->issue(
                    '$.delivery.expires_at',
                    'expired_message',
                    'error',
                    'Expired agent communication packets are rejected.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $source
     * @param array<string, mixed> $target
     * @return list<array<string, string>>
     */
    private function validateIdentities(array $source, array $target, string $guideUrl): array
    {
        $issues = [];
        if (empty($source['id']) || empty($source['type']) || empty($source['role']) || empty($source['project'])) {
            $issues[] = $this->support->issue(
                '$.source',
                'missing_source_identity',
                'error',
                'Agent communication packets must declare a complete source identity block.',
                $guideUrl
            );
        }
        if (empty($target['id']) || empty($target['type']) || empty($target['role']) || empty($target['project'])) {
            $issues[] = $this->support->issue(
                '$.target',
                'missing_target_identity',
                'error',
                'Agent communication packets must declare a complete target identity block.',
                $guideUrl
            );
        }
        foreach (['$.source.id' => $source['id'] ?? null, '$.target.id' => $target['id'] ?? null] as $path => $id) {
            if (
                $id !== null
                && (
                    !is_string($id)
                    || preg_match('/^(agt|runtime|human|svc|project)_[a-z0-9][a-z0-9._-]{2,95}$/D', $id) !== 1
                )
            ) {
                $issues[] = $this->support->issue(
                    $path,
                    'malformed_identity_field',
                    'error',
                    'Agent identity fields must use the published identifier shape.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $conversation
     * @param array<string, mixed> $delivery
     * @return list<array<string, string>>
     */
    private function validateDeliveryContract(array $conversation, array $delivery, string $guideUrl): array
    {
        $issues = [];
        if (!$this->support->validCorrelationId($conversation['correlation_id'] ?? null)) {
            $issues[] = $this->support->issue(
                '$.conversation.correlation_id',
                'invalid_correlation_id',
                'error',
                'Agent communication packets must preserve a valid corr_ correlation identifier.',
                $guideUrl
            );
        }
        if (!$this->support->validIdempotencyKey($delivery['idempotency_key'] ?? null)) {
            $issues[] = $this->support->issue(
                '$.delivery.idempotency_key',
                'idempotency_required',
                'error',
                'Agent communication packets must carry a stable idempotency key for reliable retries.',
                $guideUrl
            );
        }
        if (empty($delivery['fallback_directive']) || !is_string($delivery['fallback_directive'])) {
            $issues[] = $this->support->issue(
                '$.delivery.fallback_directive',
                'fallback_required',
                'error',
                'Agent communication packets must declare a fallback directive.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<mixed> $message
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateRuntimeBoundary(array $message, array $body, string $guideUrl): array
    {
        $issues = [];
        $bodyBoundary = is_string($body['support_boundary'] ?? null) ? $body['support_boundary'] : '';
        if (!str_contains($bodyBoundary, PolicySupport::SUPPORT_BOUNDARY)) {
            $issues[] = $this->support->issue(
                '$.body.support_boundary',
                'missing_uaix_support_boundary',
                'error',
                'Agent communication packets must carry the explicit UAIX runtime boundary.',
                $guideUrl
            );
        }
        foreach ($this->support->collectStringValues($message) as $path => $value) {
            if ($this->support->hasForbiddenRuntimeClaim($value)) {
                $issues[] = $this->support->issue(
                    $path,
                    'unsupported_runtime_claim',
                    'error',
                    'UAIX packets must not claim hosted messaging, automatic sync, runtime orchestration, '
                    . 'repository write execution, official adapters, certification authority, or hosted '
                    . 'import mechanisms.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<mixed> $message
     * @param array<string, mixed> $body
     * @param array<string, mixed> $delivery
     * @return list<array<string, string>>
     */
    private function validateProfile(
        array $message,
        array $body,
        array $delivery,
        string $profile,
        string $guideUrl
    ): array {
        return match ($profile) {
            'uai.agent.message.v1' => $this->validateAgentMessage($body, $delivery, $guideUrl),
            'uai.agent.ack.v1' => $this->validateAcknowledgement($body, $guideUrl),
            'uai.agent.memory-proposal.v1' => $this->validateMemoryProposal($message, $body, $guideUrl),
            'uai.agent.handoff.v1' => $this->validateHandoff($body, $guideUrl),
            'uai.agent.final-report.v1' => $this->validateFinalReport($body, $guideUrl),
            'uai.agent.blocker.v1' => $this->validateBlocker($body, $guideUrl),
            'uai.agent.correction.v1' => $this->validateCorrection($body, $guideUrl),
            default => [],
        };
    }

    /**
     * @param array<string, mixed> $body
     * @param array<string, mixed> $delivery
     * @return list<array<string, string>>
     */
    private function validateAgentMessage(array $body, array $delivery, string $guideUrl): array
    {
        $issues = [];
        $requiresAcknowledgement = isset($body['requires_acknowledgement'])
            ? (bool) $body['requires_acknowledgement']
            : false;
        $ackRequired = isset($delivery['ack_required']) ? (bool) $delivery['ack_required'] : false;
        $intentSemantics = is_string($body['intent_semantics'] ?? null) ? $body['intent_semantics'] : '';
        $actionType = is_string($body['action_type'] ?? null) ? $body['action_type'] : '';
        $executionConstraints = Json::objectOrEmpty($body['execution_constraints'] ?? null);
        if ($requiresAcknowledgement || $ackRequired) {
            $issues[] = $this->support->issue(
                '$.body.requires_acknowledgement',
                'acknowledgement_required',
                'warning',
                'A matching uai.agent.ack.v1 should close this acknowledgement loop before work status '
                . 'is treated as accepted.',
                $guideUrl
            );
        }
        if (
            in_array(
                $actionType,
                [
                    'destructive_action',
                    'publishing_action',
                    'deployment_action',
                    'payment_like_action',
                    'memory_promotion',
                ],
                true
            )
            && empty($delivery['idempotency_key'])
        ) {
            $issues[] = $this->support->issue(
                '$.delivery.idempotency_key',
                'idempotency_required',
                'error',
                'Destructive, publishing, deployment, payment-like, and memory-promotion intents '
                . 'require idempotency.',
                $guideUrl
            );
        }
        if ($intentSemantics === 'delegation') {
            $deliveryTimeout = is_int($delivery['timeout_ms'] ?? null) ? $delivery['timeout_ms'] : 0;
            $bodyTimeout = is_int($executionConstraints['timeout_ms'] ?? null)
                ? $executionConstraints['timeout_ms']
                : 0;
            $hasOutputRule = !empty($delivery['expected_output_schema'])
                || !empty($executionConstraints['expected_output_schema']);
            if ($deliveryTimeout <= 0 && $bodyTimeout <= 0) {
                $issues[] = $this->support->issue(
                    '$.delivery.timeout_ms',
                    'delegation_timeout_or_output_required',
                    'error',
                    'Delegated intents must declare a timeout expectation.',
                    $guideUrl
                );
            }
            if (!$hasOutputRule) {
                $issues[] = $this->support->issue(
                    '$.delivery.expected_output_schema',
                    'delegation_timeout_or_output_required',
                    'error',
                    'Delegated intents must declare an expected output schema.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateAcknowledgement(array $body, string $guideUrl): array
    {
        if (($body['status'] ?? null) !== 'rejected' || !empty($body['rejection_reason'])) {
            return [];
        }

        return [
            $this->support->issue(
                '$.body.rejection_reason',
                'rejected_ack_reason_required',
                'error',
                'Rejected acknowledgements must explain the rejection reason.',
                $guideUrl
            ),
        ];
    }

    /**
     * @param array<mixed> $message
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateMemoryProposal(array $message, array $body, string $guideUrl): array
    {
        $issues = [];
        foreach ($this->support->collectStringValues($message) as $path => $value) {
            if ($this->support->looksLikeSecretOrToken($value)) {
                $issues[] = $this->support->issue(
                    $path,
                    'memory_secret_detected',
                    'error',
                    'Memory proposals must not contain secrets, credentials, private keys, session tokens, '
                    . 'write tokens, bearer tokens, JWTs, passwords, connection strings, or token-like strings.',
                    $guideUrl
                );
            }
        }
        $sourceType = is_string($body['source_type'] ?? null) ? $body['source_type'] : '';
        $proposedStatus = is_string($body['proposed_status'] ?? null) ? $body['proposed_status'] : '';
        if ($sourceType === 'cold_memory' && in_array($proposedStatus, ['approved', 'current_truth'], true)) {
            $issues[] = $this->support->issue(
                '$.body.proposed_status',
                'cold_memory_promotion_blocked',
                'error',
                'Cold-memory proposals must pass through pending_review before approval or current_truth.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateHandoff(array $body, string $guideUrl): array
    {
        $issues = [];
        $delegatedAuthorization = Json::object($body['delegated_authorization'] ?? null);
        if ($delegatedAuthorization !== null && !empty($delegatedAuthorization['secret_values_included'])) {
            $issues[] = $this->support->issue(
                '$.body.delegated_authorization.secret_values_included',
                'unsafe_delegated_authorization',
                'error',
                'Delegated authorization may reference authority but must not include raw secret values.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateFinalReport(array $body, string $guideUrl): array
    {
        $issues = [];
        foreach (['summary', 'exact_next_action'] as $field) {
            $value = is_string($body[$field] ?? null) ? trim($body[$field]) : '';
            if (strlen($value) < 12 || strtolower($value) === 'done') {
                $issues[] = $this->support->issue(
                    '$.body.' . $field,
                    'final_report_incomplete',
                    'error',
                    'Final reports must be complete evidence records, not empty done messages.',
                    $guideUrl
                );
            }
        }
        foreach (
            [
                'files_changed',
                'new_files',
                'tests_run',
                'skipped_checks',
                'blockers',
                'risks',
                'validation_evidence',
                'memory_updates_proposed',
                'memory_updates_skipped',
            ] as $field
        ) {
            if (!array_key_exists($field, $body) || !is_array($body[$field])) {
                $issues[] = $this->support->issue(
                    '$.body.' . $field,
                    'final_report_incomplete',
                    'error',
                    'Final reports must include every required evidence array, even when the array is empty.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateBlocker(array $body, string $guideUrl): array
    {
        $issues = [];
        $blockerType = is_string($body['blocker_type'] ?? null) ? $body['blocker_type'] : '';
        if (
            in_array(
                $blockerType,
                ['authorization', 'secret', 'destructive_action', 'boundary_conflict'],
                true
            )
            && empty($body['human_review_required'])
        ) {
            $issues[] = $this->support->issue(
                '$.body.human_review_required',
                'blocker_requires_human_review',
                'error',
                'Authorization, secret, destructive-action, and boundary-conflict blockers must set '
                . 'human_review_required to true.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateCorrection(array $body, string $guideUrl): array
    {
        if (!empty($body['corrected_fields']) || !empty($body['revised_payload'])) {
            return [];
        }

        return [
            $this->support->issue(
                '$.body.corrected_fields',
                'correction_target_required',
                'error',
                'Corrections must include corrected_fields or revised_payload so immutable history is qualified '
                . 'instead of erased.',
                $guideUrl
            ),
        ];
    }
}
