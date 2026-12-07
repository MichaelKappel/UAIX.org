<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

final class PolicyValidationPipeline
{
    public function __construct(
        private readonly PolicySupport $support,
        private readonly AgentCommunicationValidationPolicy $agentCommunication,
        private readonly CapabilityAdaptiveValidationPolicy $capabilityAdaptive,
        private readonly Spec04FileHandoffValidationPolicy $spec04FileHandoff,
        private readonly GeneralValidationPolicy $general
    ) {
    }

    /**
     * Specialized policy issues intentionally precede general cross-profile issues.
     *
     * @param array<mixed> $message
     * @return list<array<string, string>>
     */
    public function validate(array $message, string $profile): array
    {
        $issues = [];
        $normalizedProfile = $this->support->normalizeIdentifier($profile);
        if (str_starts_with($normalizedProfile, 'uai.agent.')) {
            $issues = [...$issues, ...$this->agentCommunication->validate($message, $profile)];
        }
        if ($this->isCapabilityAdaptiveProfile($normalizedProfile)) {
            $issues = [...$issues, ...$this->capabilityAdaptive->validate($message, $profile)];
        }
        if ($profile === 'uaix.spec-04.file-handoff.v1') {
            $issues = [...$issues, ...$this->spec04FileHandoff->validate($message, $profile)];
        }

        return [...$issues, ...$this->general->validate($message, $profile)];
    }

    private function isCapabilityAdaptiveProfile(string $profile): bool
    {
        return $profile === 'uai.capability.profile.v1'
            || $profile === 'uai.capability.negotiation.v1'
            || str_starts_with($profile, 'uai.client.');
    }
}
