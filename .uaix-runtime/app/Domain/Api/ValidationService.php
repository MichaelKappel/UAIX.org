<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use Uaix\Domain\Api\Validation\AgentCommunicationValidationPolicy;
use Uaix\Domain\Api\Validation\CapabilityAdaptiveValidationPolicy;
use Uaix\Domain\Api\Validation\ConformanceRecordFactory;
use Uaix\Domain\Api\Validation\GeneralValidationPolicy;
use Uaix\Domain\Api\Validation\MessageNormalizer;
use Uaix\Domain\Api\Validation\PolicySupport;
use Uaix\Domain\Api\Validation\PolicyValidationPipeline;
use Uaix\Domain\Api\Validation\SchemaValueValidator;
use Uaix\Domain\Api\Validation\Spec04FileHandoffValidationPolicy;
use Uaix\Support\Json;

final class ValidationService
{
    private readonly PolicySupport $policySupport;

    private readonly PolicyValidationPipeline $policyValidator;

    private readonly MessageNormalizer $normalizer;

    private readonly SchemaValueValidator $schemaValidator;

    private readonly ConformanceRecordFactory $conformanceRecords;

    public function __construct(
        private readonly ArtifactRepository $artifacts,
        private readonly Clock $clock,
        private readonly IdGenerator $ids
    ) {
        $this->policySupport = new PolicySupport($this->artifacts, $this->clock);
        $this->normalizer = new MessageNormalizer($this->artifacts, $this->policySupport);
        $this->schemaValidator = new SchemaValueValidator($this->policySupport);
        $this->conformanceRecords = new ConformanceRecordFactory($this->artifacts, $this->clock, $this->ids);
        $this->policyValidator = new PolicyValidationPipeline(
            $this->policySupport,
            new AgentCommunicationValidationPolicy($this->policySupport),
            new CapabilityAdaptiveValidationPolicy($this->policySupport),
            new Spec04FileHandoffValidationPolicy($this->policySupport),
            new GeneralValidationPolicy($this->policySupport)
        );
    }

    /**
     * @param array<mixed> $message
     * @return array<string, mixed>
     */
    public function validate(
        array $message,
        string $normalizationMode = 'keyed-json',
        string $validationScope = 'current-contract'
    ): array {
        if (!in_array($validationScope, ['current-contract', 'syntax-schema'], true)) {
            throw new ApiProblemException(
                400,
                'UAIX_UNSUPPORTED_VALIDATION_SCOPE',
                'validation',
                'Unsupported validation scope',
                'Use current-contract or syntax-schema.'
            );
        }
        $normalization = $this->normalizer->normalize($message, $normalizationMode);
        $working = $normalization['message'];
        $issues = $normalization['issues'];
        $policyIssues = [];
        $profile = $this->artifacts->profileIdentifier($working);
        $schemaRecord = $profile === '' ? null : $this->artifacts->schema($profile);
        $schema = $schemaRecord === null ? null : Json::object($schemaRecord['schema'] ?? null);
        $registryEntry = $profile === '' ? null : $this->artifacts->registryEntry($profile);

        if (!$normalization['blocking']) {
            if ($profile === '') {
                $issues[] = $this->policySupport->issue(
                    '$.profile',
                    'missing_profile',
                    'error',
                    'Every message must declare a profile.'
                );
            } elseif ($schema === null) {
                $issues[] = $this->policySupport->issue(
                    '$.profile',
                    'unknown_profile',
                    'error',
                    'The declared profile is not published in the current UAI-1 registry.'
                );
            } else {
                $issues = [
                    ...$issues,
                    ...$this->schemaValidator->validate($working, $schema, '$'),
                ];
                $policyIssues = $this->validatePolicy($working, $profile);
            }
        }

        $schemaIssues = $issues;
        if ($validationScope === 'current-contract') {
            $issues = [...$issues, ...$policyIssues];
        }
        $errors = array_values(array_filter(
            $issues,
            static fn (array $issue): bool => ($issue['severity'] ?? '') === 'error'
        ));
        $warnings = array_values(array_filter(
            $issues,
            static fn (array $issue): bool => ($issue['severity'] ?? '') === 'warning'
        ));
        $valid = $errors === [];
        $registry = $this->artifacts->document('registry');
        $result = [
            'valid' => $valid,
            'checked_at' => $this->clock->now()->format(DATE_ATOM),
            'profile' => $profile,
            'current_release' => $this->policySupport->scalarString($registry['current_release'] ?? null, 'UAI-1'),
            'uai_version' => $this->policySupport->scalarString($registry['uai_version'] ?? null, '1.0'),
            'schema_route_url' => $this->recordRoute($schemaRecord),
            'registry_route_url' => $this->recordRoute($registryEntry),
            'issue_count' => count($issues),
            'error_count' => count($errors),
            'warning_count' => count($warnings),
            'errors' => $errors,
            'warnings' => $warnings,
            'status' => $valid ? ($warnings === [] ? 'pass' : 'warn') : 'fail',
            'normalization' => $normalization['normalization'],
            'validation_scope' => $validationScope,
            'validation_layers' => $this->validationLayers(
                $schemaIssues,
                $policyIssues,
                $schema === null || $normalization['blocking']
            ),
        ];
        if (($normalization['normalization']['normalized'] ?? false) === true) {
            $result['normalized_message'] = $working;
        }
        if ($validationScope === 'syntax-schema') {
            $result['support_boundary'] = 'Schema inspection only; not current-contract conformance, authorization, '
                . 'truth, cryptographic verification or runtime evidence.';

            return $result;
        }
        $result['conformance_record'] = $this->conformanceRecords->create($working, $result);
        $conformanceRecord = $result['conformance_record'];
        $messageId = $this->policySupport->scalarString(
            $conformanceRecord['message_id'] ?? null,
            'uai-conformance-record'
        );
        $result['download_filename'] = trim(
            (string) preg_replace('/[^A-Za-z0-9._-]+/', '-', $messageId),
            '-.'
        ) . '.json';

        return $result;
    }

    /**
     * @param list<array<string, string>> $schemaIssues
     * @param list<array<string, string>> $policyIssues
     * @return array<string, mixed>
     */
    private function validationLayers(array $schemaIssues, array $policyIssues, bool $policyUntested): array
    {
        $layers = [];
        foreach (['syntax_schema' => $schemaIssues, 'current_contract_policy' => $policyIssues] as $name => $issues) {
            $errors = array_filter($issues, static fn (array $issue): bool => ($issue['severity'] ?? '') === 'error');
            $layers[$name] = ['status' => $name === 'current_contract_policy' && $policyUntested
                ? 'NOT TESTED' : ($errors === [] ? 'PASS' : 'FAIL'), 'issues' => $issues];
        }
        $unperformed = [
            'transport_binding', 'cryptographic_verification', 'runtime_authorization', 'reference_profiles',
        ];
        foreach ($unperformed as $name) {
            $layers[$name] = ['status' => 'NOT TESTED',
                'reason' => 'Outside this native message validation operation.'];
        }

        return $layers;
    }

    /**
     * @param array<mixed> $message
     * @return array<mixed>
     */
    public function toKeyless(array $message): array
    {
        return $this->normalizer->toKeyless($message);
    }

    /**
     * @param array<mixed> $message
     * @return list<array<string, string>>
     */
    private function validatePolicy(array $message, string $profile): array
    {
        return $this->policyValidator->validate($message, $profile);
    }

    /** @return array<string, mixed>|null */
    public function messageError(string $code): ?array
    {
        return $this->policySupport->messageError($code);
    }

    /** @param array<string, mixed>|null $record */
    private function recordRoute(?array $record): string
    {
        return $this->policySupport->scalarString($record['route_url'] ?? null);
    }
}
