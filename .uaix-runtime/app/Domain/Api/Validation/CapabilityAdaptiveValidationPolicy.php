<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use Uaix\Support\Json;

final class CapabilityAdaptiveValidationPolicy implements ValidationPolicy
{
    /** @var array<string, string> */
    private const CLIENT_PROFILE_LEVELS = [
        'uai.client.limited-browser.v1' => 'L0',
        'uai.client.structured-fetch.v1' => 'L1',
        'uai.client.browser-assisted.v1' => 'L2',
        'uai.client.tool-agent.v1' => 'L3',
        'uai.client.workflow-agent.v1' => 'L4',
        'uai.client.multi-agent-runtime.v1' => 'L5',
        'uai.client.audited-agent-system.v1' => 'L6',
    ];

    /** @var array<string, int> */
    private const LEVEL_RANKS = [
        'L0' => 0,
        'L1' => 1,
        'L2' => 2,
        'L3' => 3,
        'L4' => 4,
        'L5' => 5,
        'L6' => 6,
    ];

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
        $guideUrl = $this->support->publicPageUrl(
            'capability_adaptive_web_interaction_guide',
            'https://uaix.org/en-us/guides/capability-adaptive-web-interaction/'
        );
        $body = Json::objectOrEmpty($message['body'] ?? null);
        $conversation = Json::objectOrEmpty($message['conversation'] ?? null);
        $delivery = Json::objectOrEmpty($message['delivery'] ?? null);
        $profile = $this->support->normalizeIdentifier($profile);
        $stringValues = $this->support->collectStringValues($message);
        $combinedText = strtolower(implode(' ', array_values($stringValues)));
        $fallbackText = is_string($body['fallback_behavior'] ?? null)
            ? trim($body['fallback_behavior'])
            : '';
        $safeDefaultText = is_string($body['safe_default_response'] ?? null)
            ? trim($body['safe_default_response'])
            : '';
        $knownLimits = $this->support->scalarStrings($body['known_limits'] ?? null);
        $evidence = $this->support->scalarStrings($body['evidence_requirements'] ?? null);
        $consent = $this->support->scalarStrings($body['requires_human_consent_for'] ?? null);
        $recommended = $this->support->scalarStrings($body['recommended_uaix_profiles'] ?? null);
        $consentText = strtolower(implode(' ', $consent));
        $evidenceText = strtolower(implode(' ', $evidence));
        $recommendationText = strtolower(implode(' ', $recommended));
        $fallbackLower = strtolower($fallbackText . ' ' . $safeDefaultText . ' ' . implode(' ', $knownLimits));
        $clientLevel = is_string($body['client_level'] ?? null) ? strtoupper(trim($body['client_level'])) : '';
        $levelRank = self::LEVEL_RANKS[$clientLevel] ?? -1;
        $issues = [
            ...$this->validateContentSafety($stringValues, $guideUrl),
            ...$this->validateExpiration($delivery, $guideUrl),
        ];
        if ($profile === 'uai.capability.negotiation.v1') {
            return [
                ...$issues,
                ...$this->validateNegotiation($body, $conversation, $fallbackText, $combinedText, $guideUrl),
            ];
        }

        return [
            ...$issues,
            ...$this->validateClientLevel($body, $profile, $clientLevel, $fallbackLower, $guideUrl),
            ...$this->validateConsentAndWrites(
                $body,
                $delivery,
                $clientLevel,
                $consent,
                $consentText,
                $recommendationText,
                $guideUrl
            ),
            ...$this->validateWorkflowAssurance(
                $conversation,
                $clientLevel,
                $levelRank,
                $fallbackText,
                $evidenceText,
                $guideUrl
            ),
            ...$this->validateRuntimeBoundary($body, $combinedText, $guideUrl),
        ];
    }

    /**
     * @param array<string, string> $stringValues
     * @return list<array<string, string>>
     */
    private function validateContentSafety(array $stringValues, string $guideUrl): array
    {
        $issues = [];
        foreach ($stringValues as $path => $value) {
            if ($this->support->hasForbiddenRuntimeClaim($value)) {
                $issues[] = $this->support->issue(
                    $path,
                    'unsupported_runtime_claim',
                    'error',
                    'UAIX capability records must not claim hosted messaging, automatic sync, runtime '
                    . 'orchestration, repository write execution, official adapters, certification authority, '
                    . 'hosted imports, or runtime execution.',
                    $guideUrl
                );
            }
            if ($this->support->looksLikeSecretOrToken($value)) {
                $issues[] = $this->support->issue(
                    $path,
                    'unsafe_credentials',
                    'error',
                    'Capability-adaptive records must not carry raw credentials, tokens, passwords, connection '
                    . 'strings, private keys, or other secret-like values.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $delivery
     * @return list<array<string, string>>
     */
    private function validateExpiration(array $delivery, string $guideUrl): array
    {
        $issues = [];
        if (empty($delivery['expires_at'])) {
            $issues[] = $this->support->issue(
                '$.delivery.expires_at',
                'capability_expiration_required',
                'error',
                'Capability negotiation, handoff, and workflow records must publish an expiration window.',
                $guideUrl
            );
        } elseif (is_string($delivery['expires_at'])) {
            $expiresAt = $this->support->parseRfc3339($delivery['expires_at']);
            if ($expiresAt !== null && $expiresAt <= $this->support->now()) {
                $issues[] = $this->support->issue(
                    '$.delivery.expires_at',
                    'expired_message',
                    'error',
                    'Expired capability-adaptive packets are rejected.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @param array<string, mixed> $conversation
     * @return list<array<string, string>>
     */
    private function validateNegotiation(
        array $body,
        array $conversation,
        string $fallbackText,
        string $combinedText,
        string $guideUrl
    ): array {
        $issues = [];
        $selectedProfile = is_string($body['selected_profile'] ?? null)
            ? $this->support->normalizeIdentifier($body['selected_profile'])
            : '';
        $selectedLevel = is_string($body['selected_client_level'] ?? null)
            ? strtoupper(trim($body['selected_client_level']))
            : '';
        if (!$this->support->validCorrelationId($conversation['correlation_id'] ?? null)) {
            $issues[] = $this->support->issue(
                '$.conversation.correlation_id',
                'invalid_correlation_id',
                'error',
                'Capability negotiation must preserve a valid corr_ correlation identifier.',
                $guideUrl
            );
        }
        if ($this->support->missingCapabilityFallback($fallbackText)) {
            $issues[] = $this->support->issue(
                '$.body.fallback_behavior',
                'missing_capability_fallback',
                'error',
                'Capability negotiation must name a safe fallback or downgrade path for unsupported features.',
                $guideUrl
            );
        }
        if (
            isset(self::CLIENT_PROFILE_LEVELS[$selectedProfile])
            && self::CLIENT_PROFILE_LEVELS[$selectedProfile] !== $selectedLevel
        ) {
            $issues[] = $this->support->issue(
                '$.body.selected_client_level',
                'capability_profile_mismatch',
                'error',
                'selected_profile must match the selected_client_level in the published capability ladder.',
                $guideUrl
            );
        }
        $requestedOperation = $this->support->scalarString($body['requested_operation'] ?? null);
        if (
            empty($body['consent_boundaries'])
            && preg_match(
                '/\b(post|publish|auth|memory|coordinate|tool|write)\b/i',
                $requestedOperation
            ) === 1
        ) {
            $issues[] = $this->support->issue(
                '$.body.consent_boundaries',
                'capability_consent_required',
                'error',
                'Write-capable or authentication-capable negotiations must name human consent boundaries.',
                $guideUrl
            );
        }
        $negotiationBoundary = is_string($body['support_boundary'] ?? null)
            ? $body['support_boundary']
            : '';
        if (!str_contains($negotiationBoundary, PolicySupport::SUPPORT_BOUNDARY)) {
            $issues[] = $this->support->issue(
                '$.body.support_boundary',
                'missing_uaix_support_boundary',
                'error',
                'Capability negotiation must carry the explicit UAIX runtime boundary.',
                $guideUrl
            );
        }
        $issues = [
            ...$issues,
            ...$this->support->validateExternalRuntimeBoundaries($combinedText, $guideUrl, true),
        ];

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateClientLevel(
        array $body,
        string $profile,
        string $clientLevel,
        string $fallbackLower,
        string $guideUrl
    ): array {
        $issues = [];
        if (
            isset(self::CLIENT_PROFILE_LEVELS[$profile])
            && self::CLIENT_PROFILE_LEVELS[$profile] !== $clientLevel
        ) {
            $issues[] = $this->support->issue(
                '$.body.client_level',
                'capability_profile_mismatch',
                'error',
                'The declared client_level must match the published client profile ID.',
                $guideUrl
            );
        }
        if (in_array($clientLevel, ['L0', 'L1'], true) && !empty($body['can_execute_javascript'])) {
            $issues[] = $this->support->issue(
                '$.body.can_execute_javascript',
                'javascript_capability_not_available',
                'error',
                'L0 and L1 clients cannot claim JavaScript execution.',
                $guideUrl
            );
        }
        if (in_array($clientLevel, ['L0', 'L1'], true)) {
            $hasStaticFallback = preg_match(
                '/\b(static|json|markdown|sitemap|llms\.txt|no-javascript|without javascript)\b/i',
                $fallbackLower
            ) === 1;
            $jsOnlyClaim = str_contains($fallbackLower, 'javascript-only')
                || str_contains($fallbackLower, 'js-only');
            if (!$hasStaticFallback || $jsOnlyClaim) {
                $issues[] = $this->support->issue(
                    '$.body.fallback_behavior',
                    'static_fallback_required',
                    'error',
                    'L0 and L1 clients require static, JSON, sitemap, llms.txt, Markdown, or no-JavaScript '
                    . 'fallback behavior.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @param array<string, mixed> $delivery
     * @param list<string> $consent
     * @return list<array<string, string>>
     */
    private function validateConsentAndWrites(
        array $body,
        array $delivery,
        string $clientLevel,
        array $consent,
        string $consentText,
        string $recommendationText,
        string $guideUrl
    ): array {
        $issues = [];
        $writeCapable = !empty($body['can_post_data'])
            || !empty($body['can_authenticate'])
            || !empty($body['can_call_tools'])
            || !empty($body['can_store_memory'])
            || !empty($body['can_coordinate_agents'])
            || $clientLevel === 'L6';
        if ($writeCapable && $consent === []) {
            $issues[] = $this->support->issue(
                '$.body.requires_human_consent_for',
                'capability_consent_required',
                'error',
                'Write-capable, authentication-capable, memory-capable, coordination-capable, and '
                . 'high-assurance clients require explicit human consent boundaries.',
                $guideUrl
            );
        }
        if (
            !empty($body['can_post_data'])
            && preg_match(
                '/\b(public_posting|posting|publish|form_submission|data_submission|write)\b/i',
                $consentText
            ) !== 1
        ) {
            $issues[] = $this->support->issue(
                '$.body.requires_human_consent_for',
                'public_posting_consent_required',
                'error',
                'Public posting or submission capability requires explicit human consent.',
                $guideUrl
            );
        }
        if (
            !empty($body['can_post_data'])
            && (empty($delivery['idempotency_key']) || !is_string($delivery['idempotency_key']))
        ) {
            $issues[] = $this->support->issue(
                '$.delivery.idempotency_key',
                'idempotency_required',
                'error',
                'POST-like capability records require a stable idempotency key.',
                $guideUrl
            );
        }
        if (
            !empty($body['can_store_memory'])
            && (
                preg_match(
                    '/\b(memory_write|memory_promotion|memory review|memory proposal)\b/i',
                    $consentText . ' ' . $recommendationText
                ) !== 1
                || !str_contains($recommendationText, 'uai.agent.memory-proposal.v1')
            )
        ) {
            $issues[] = $this->support->issue(
                '$.body.requires_human_consent_for',
                'memory_review_required',
                'error',
                'Memory-capable clients must require review and recommend uai.agent.memory-proposal.v1 '
                . 'before durable memory writes.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $conversation
     * @return list<array<string, string>>
     */
    private function validateWorkflowAssurance(
        array $conversation,
        string $clientLevel,
        int $levelRank,
        string $fallbackText,
        string $evidenceText,
        string $guideUrl
    ): array {
        $issues = [];
        if ($levelRank >= 4 && !$this->support->validCorrelationId($conversation['correlation_id'] ?? null)) {
            $issues[] = $this->support->issue(
                '$.conversation.correlation_id',
                'invalid_correlation_id',
                'error',
                'Workflow, multi-agent, and audited clients must preserve a valid corr_ correlation identifier.',
                $guideUrl
            );
        }
        if ($levelRank >= 3 && $this->support->missingCapabilityFallback($fallbackText)) {
            $issues[] = $this->support->issue(
                '$.body.fallback_behavior',
                'missing_capability_fallback',
                'error',
                'Advanced client profiles must name fallback or downgrade behavior for unsupported features.',
                $guideUrl
            );
        }
        if ($clientLevel === 'L6') {
            foreach (['provenance', 'audit', 'validator', 'consent', 'final report'] as $requiredEvidence) {
                if (!str_contains($evidenceText, $requiredEvidence)) {
                    $issues[] = $this->support->issue(
                        '$.body.evidence_requirements',
                        'high_assurance_evidence_required',
                        'error',
                        'L6 audited-agent-system claims require provenance, audit, validator, consent, '
                        . 'and final-report evidence.',
                        $guideUrl
                    );
                    break;
                }
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $body
     * @return list<array<string, string>>
     */
    private function validateRuntimeBoundary(array $body, string $combinedText, string $guideUrl): array
    {
        $issues = [];
        $bodyBoundary = is_string($body['support_boundary'] ?? null) ? $body['support_boundary'] : '';
        if (!str_contains($bodyBoundary, PolicySupport::SUPPORT_BOUNDARY)) {
            $issues[] = $this->support->issue(
                '$.body.support_boundary',
                'missing_uaix_support_boundary',
                'error',
                'Capability profiles must carry the explicit UAIX runtime boundary.',
                $guideUrl
            );
        }
        $issues = [
            ...$issues,
            ...$this->support->validateExternalRuntimeBoundaries($combinedText, $guideUrl, false),
        ];

        return $issues;
    }
}
