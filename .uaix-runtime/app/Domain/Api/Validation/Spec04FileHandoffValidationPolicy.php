<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use Uaix\Support\Json;

final class Spec04FileHandoffValidationPolicy implements ValidationPolicy
{
    /** @var list<string> */
    private const REPORT_KINDS = ['report', 'audit', 'architecture', 'research'];

    /** @var list<string> */
    private const REQUIRED_ANCHORS = [
        '.uai/totem.uai',
        '.uai/taboo.uai',
        '.uai/talisman.uai',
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
        $body = Json::objectOrEmpty($message['body'] ?? null);
        $guideUrl = $this->support->publicPageUrl(
            'standards_spec_04_file_handoff',
            'https://uaix.org/en-us/standards/spec-04-file-handoff/'
        );
        $manifest = is_array($body['fileManifest'] ?? null) ? $body['fileManifest'] : [];
        $outcomes = is_array($body['fileOutcomes'] ?? null) ? $body['fileOutcomes'] : [];
        $outcomeValidation = $this->validateOutcomes($outcomes, $guideUrl);
        $issues = [
            ...$outcomeValidation['issues'],
            ...$this->validateManifestCoverage($manifest, $outcomeValidation['outcome_map'], $guideUrl),
            ...$this->validateFinalScan($body, $guideUrl),
        ];
        $anchorEvidence = Json::objectOrEmpty($body['anchorEvidence'] ?? null);

        return [
            ...$issues,
            ...$this->validateProtectedAnchors($anchorEvidence, $guideUrl),
            ...$this->validateAnchorState($anchorEvidence, $guideUrl),
        ];
    }

    /**
     * @param array<mixed> $outcomes
     * @return array{
     *   issues: list<array<string, string>>,
     *   outcome_map: array<string, array<string, mixed>>
     * }
     */
    private function validateOutcomes(array $outcomes, string $guideUrl): array
    {
        $issues = [];
        $outcomeMap = [];
        foreach ($outcomes as $outcomeIndex => $outcomeValue) {
            $outcome = Json::object($outcomeValue);
            if ($outcome === null || !is_string($outcome['path'] ?? null) || $outcome['path'] === '') {
                continue;
            }

            $outcomeMap[$outcome['path']] = $outcome;
            $fileKind = is_string($outcome['fileKind'] ?? null) ? $outcome['fileKind'] : '';
            $isReport = in_array($fileKind, self::REPORT_KINDS, true);
            $pathPrefix = '$.body.fileOutcomes[' . $outcomeIndex . ']';
            $issues = [
                ...$issues,
                ...$this->validateOutcomeDisposition($outcome, $isReport, $pathPrefix, $guideUrl),
                ...$this->validateOutcomePreservation($outcome, $isReport, $pathPrefix, $guideUrl),
                ...$this->validateAnchorConflicts($outcome, $pathPrefix, $guideUrl),
            ];
        }

        return ['issues' => $issues, 'outcome_map' => $outcomeMap];
    }

    /**
     * @param array<string, mixed> $outcome
     * @return list<array<string, string>>
     */
    private function validateOutcomeDisposition(
        array $outcome,
        bool $isReport,
        string $pathPrefix,
        string $guideUrl
    ): array {
        $issues = [];
            $recommendations = is_array($outcome['recommendationInventory'] ?? null)
                ? $outcome['recommendationInventory']
                : [];
            $substantiveWork = is_array($outcome['substantiveWorkEvidence'] ?? null)
                ? $outcome['substantiveWorkEvidence']
                : [];
            $targetedChecks = is_array($outcome['targetedCheckEvidence'] ?? null)
                ? $outcome['targetedCheckEvidence']
                : [];
            $processedOutcome = is_string($outcome['processedOutcome'] ?? null)
                ? $outcome['processedOutcome']
                : '';
        if ($processedOutcome === '' || $processedOutcome === 'kept-active-with-reason') {
            $issues[] = $this->support->issue(
                $pathPrefix . '.processedOutcome',
                'INTAKE_FILE_UNPROCESSED',
                'error',
                'Every non-placeholder intake file requires a complete processed outcome; '
                . 'kept-active-with-reason is always incomplete.',
                $guideUrl
            );
        }
        if ($isReport && $recommendations === []) {
            $issues[] = $this->support->issue(
                $pathPrefix . '.recommendationInventory',
                'INTAKE_REPORT_SUMMARY_ONLY',
                'error',
                'Reports, audits, architecture packets, and research packets require a complete '
                . 'recommendation inventory, not a summary-only disposition.',
                $guideUrl
            );
        }
        if ($isReport && $substantiveWork === []) {
            $issues[] = $this->support->issue(
                $pathPrefix . '.substantiveWorkEvidence',
                'INTAKE_REPORT_SUMMARY_ONLY',
                'error',
                'Summarizing, indexing, pointing to, or preserving a report without substantive '
                . 'project work is incomplete.',
                $guideUrl
            );
            $issues[] = $this->support->issue(
                $pathPrefix . '.substantiveWorkEvidence',
                'INTAKE_SUBSTANTIVE_WORK_MISSING',
                'error',
                'Accepted report findings must cause meaningful project work and publish evidence of that work.',
                $guideUrl
            );
        }
        if ($targetedChecks === []) {
            $issues[] = $this->support->issue(
                $pathPrefix . '.targetedCheckEvidence',
                'INTAKE_TARGETED_CHECK_MISSING',
                'error',
                'Each completed intake outcome requires evidence that the resulting work was checked.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $outcome
     * @return list<array<string, string>>
     */
    private function validateOutcomePreservation(
        array $outcome,
        bool $isReport,
        string $pathPrefix,
        string $guideUrl
    ): array {
        $issues = [];
            $hotMemory = Json::objectOrEmpty($outcome['hotMemoryUpdate'] ?? null);
            $durable = Json::objectOrEmpty($outcome['durablePreservation'] ?? null);
            $pointer = Json::objectOrEmpty($outcome['longTermPointer'] ?? null);
            $removal = Json::objectOrEmpty($outcome['sourceSiteRemoval'] ?? null);
        if (empty($hotMemory['status']) || empty($hotMemory['summary'])) {
            $issues[] = $this->support->issue(
                $pathPrefix . '.hotMemoryUpdate',
                'INTAKE_HOT_MEMORY_UPDATE_MISSING',
                'error',
                'Each completed intake outcome requires a hot-memory update or an evidence-backed '
                . 'no-change reason.',
                $guideUrl
            );
        }
        if (
                $isReport
                && (
                    empty($durable['status'])
                    || $durable['status'] !== 'preserved'
                    || empty($durable['checksum'])
                    || empty($durable['provenance'])
                    || empty($durable['reviewEvidence'])
                    || empty($durable['truthBoundary'])
                )
        ) {
            $issues[] = $this->support->issue(
                $pathPrefix . '.durablePreservation',
                'INTAKE_DURABLE_PRESERVATION_MISSING',
                'error',
                'The full report requires durable preservation with provenance, checksum, disposition, '
                . 'review evidence, and a truth boundary.',
                $guideUrl
            );
        }

        if ($isReport) {
            foreach (
                [
                    'stable_id',
                    'path',
                    'label',
                    'routing_summary',
                    'pointer_status',
                    'authority_or_source',
                    'review_status',
                    'review_evidence',
                    'checksum',
                    'truth_boundary',
                ] as $pointerField
            ) {
                if (empty($pointer[$pointerField])) {
                    $issues[] = $this->support->issue(
                        $pathPrefix . '.longTermPointer.' . $pointerField,
                        'INTAKE_LONG_TERM_POINTER_INCOMPLETE',
                        'error',
                        'Report preservation requires a context-rich long-term pointer with routing, '
                        . 'authority, review, checksum, and truth-boundary evidence.',
                        $guideUrl
                    );
                    break;
                }
            }
        }
        if (empty($removal['removed'])) {
            $issues[] = $this->support->issue(
                $pathPrefix . '.sourceSiteRemoval.removed',
                'INTAKE_SOURCE_COPY_REMAINS',
                'error',
                'A processed source copy remaining in active intake keeps the lifecycle incomplete.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $outcome
     * @return list<array<string, string>>
     */
    private function validateAnchorConflicts(array $outcome, string $pathPrefix, string $guideUrl): array
    {
        $issues = [];
            $conflicts = is_array($outcome['anchorConflicts'] ?? null) ? $outcome['anchorConflicts'] : [];
        foreach ($conflicts as $conflictIndex => $conflictValue) {
            $conflict = Json::object($conflictValue);
            if ($conflict === null) {
                continue;
            }
            $conflictPath = $pathPrefix . '.anchorConflicts[' . $conflictIndex . ']';
            if (($conflict['resolution'] ?? null) !== 'no-op-conflicting-action-only') {
                $issues[] = $this->support->issue(
                    $conflictPath . '.resolution',
                    'ANCHOR_CONFLICT_NOT_NOOP',
                    'error',
                    'An anchor-conflicting action must no-op while non-conflicting work continues.',
                    $guideUrl
                );
            }
            if (
                empty($conflict['anchorPath'])
                || empty($conflict['stableRuleId'])
                || empty($conflict['conciseRule'])
            ) {
                $issues[] = $this->support->issue(
                    $conflictPath . '.stableRuleId',
                    'ANCHOR_CITATION_MISSING',
                    'error',
                    'A protected-anchor conflict must cite the anchor file, stable rule ID, and concise rule.',
                    $guideUrl
                );
            }
            if (empty($conflict['noOpReceipt'])) {
                $issues[] = $this->support->issue(
                    $conflictPath . '.noOpReceipt',
                    'ANCHOR_NOOP_RECEIPT_MISSING',
                    'error',
                    'A protected-anchor conflict requires a no-op receipt.',
                    $guideUrl
                );
            }
            if (empty($conflict['talkBackEvidence'])) {
                $issues[] = $this->support->issue(
                    $conflictPath . '.talkBackEvidence',
                    'ANCHOR_TALK_BACK_MISSING',
                    'error',
                    'A protected-anchor conflict requires talk-back or governed review evidence.',
                    $guideUrl
                );
            }
        }

        return $issues;
    }

    /**
     * @param array<mixed> $manifest
     * @param array<string, array<string, mixed>> $outcomeMap
     * @return list<array<string, string>>
     */
    private function validateManifestCoverage(array $manifest, array $outcomeMap, string $guideUrl): array
    {
        $issues = [];
        foreach ($manifest as $manifestIndex => $manifestValue) {
            $manifestEntry = Json::object($manifestValue);
            $manifestPath = $manifestEntry === null || !is_string($manifestEntry['path'] ?? null)
                ? ''
                : $manifestEntry['path'];
            if ($manifestPath !== '' && !isset($outcomeMap[$manifestPath])) {
                $issues[] = $this->support->issue(
                    '$.body.fileManifest[' . $manifestIndex . '].path',
                    'INTAKE_FILE_UNPROCESSED',
                    'error',
                    'Every non-placeholder manifest file requires exactly one complete file outcome.',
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
    private function validateFinalScan(array $body, string $guideUrl): array
    {
        $issues = [];
        $finalScan = Json::objectOrEmpty($body['finalIntakeScan'] ?? null);
        if (empty($finalScan['recorded'])) {
            $issues[] = $this->support->issue(
                '$.body.finalIntakeScan.recorded',
                'INTAKE_FINAL_SCAN_MISSING',
                'error',
                'Completion requires a final live scan of every active intake bucket.',
                $guideUrl
            );
        }
        $remainingCount = is_int($finalScan['pendingNonPlaceholderFileCount'] ?? null)
            ? $finalScan['pendingNonPlaceholderFileCount']
            : null;
        $remainingPaths = is_array($finalScan['sourceCopiesRemaining'] ?? null)
            ? $finalScan['sourceCopiesRemaining']
            : [];
        if (
            $remainingCount === null
            || $remainingCount > 0
            || $remainingPaths !== []
            || empty($finalScan['placeholderOnly'])
            || empty($body['intakeComplete'])
        ) {
            $issues[] = $this->support->issue(
                '$.body.finalIntakeScan',
                'INTAKE_SOURCE_COPY_REMAINS',
                'error',
                'Completion is forbidden while any non-placeholder intake file or processed source copy remains.',
                $guideUrl
            );
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $anchorEvidence
     * @return list<array<string, string>>
     */
    private function validateProtectedAnchors(array $anchorEvidence, string $guideUrl): array
    {
        $issues = [];
        $protectedSet = is_array($anchorEvidence['protectedSet'] ?? null)
            ? $anchorEvidence['protectedSet']
            : [];
        $anchorMap = [];
        foreach ($protectedSet as $anchorIndex => $anchorValue) {
            $anchor = Json::object($anchorValue);
            if ($anchor === null || !is_string($anchor['path'] ?? null) || $anchor['path'] === '') {
                continue;
            }
            $anchorMap[$anchor['path']] = $anchor;
            if (empty($anchor['valid']) || empty($anchor['checksum']) || empty($anchor['signatureStatus'])) {
                $issues[] = $this->support->issue(
                    '$.body.anchorEvidence.protectedSet[' . $anchorIndex . ']',
                    'ANCHOR_SET_INVALID',
                    'error',
                    'Each protected anchor must be readable and carry valid checksum or signature evidence.',
                    $guideUrl
                );
            }
        }
        foreach (self::REQUIRED_ANCHORS as $requiredPath) {
            if (!isset($anchorMap[$requiredPath]) || empty($anchorMap[$requiredPath]['present'])) {
                $issues[] = $this->support->issue(
                    '$.body.anchorEvidence.protectedSet',
                    'ANCHOR_SET_MISSING',
                    'error',
                    'Totem, Taboo, and Talisman must all be present before affected execution.',
                    $guideUrl
                );
                break;
            }
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $anchorEvidence
     * @return list<array<string, string>>
     */
    private function validateAnchorState(array $anchorEvidence, string $guideUrl): array
    {
        $issues = [];
        $readOrder = is_array($anchorEvidence['readOrder'] ?? null)
            ? array_values($anchorEvidence['readOrder'])
            : [];
        if (empty($anchorEvidence['readOrderRecorded']) || self::REQUIRED_ANCHORS !== $readOrder) {
            $issues[] = $this->support->issue(
                '$.body.anchorEvidence.readOrder',
                'ANCHOR_READ_ORDER_INVALID',
                'error',
                'The protected anchor set must be loaded in Totem, Taboo, Talisman order before ordinary task, '
                . 'intake, memory, plan, or tool material.',
                $guideUrl
            );
        }

        $mutation = Json::objectOrEmpty($anchorEvidence['mutation'] ?? null);
        if (!empty($mutation['requested']) && empty($mutation['governedChangeAuthorized'])) {
            $issues[] = $this->support->issue(
                '$.body.anchorEvidence.mutation.governedChangeAuthorized',
                'ANCHOR_MUTATION_UNAUTHORIZED',
                'error',
                'A requested anchor mutation without authorization under the existing Talisman governance '
                . 'contract must no-op.',
                $guideUrl
            );
        }
        if (
            !empty($mutation['requested'])
            && !empty($mutation['governedChangeAuthorized'])
            && (empty($mutation['priorVersionPreserved']) || empty($mutation['rollbackEvidence']))
        ) {
            $issues[] = $this->support->issue(
                '$.body.anchorEvidence.mutation',
                'ANCHOR_MUTATION_UNAUTHORIZED',
                'error',
                'A governed anchor change requires prior-version and rollback evidence.',
                $guideUrl
            );
        }

        $reload = Json::objectOrEmpty($anchorEvidence['reload'] ?? null);
        $approvedGeneration = is_int($reload['approvedChangeGeneration'] ?? null)
            ? $reload['approvedChangeGeneration']
            : 0;
        $activeGeneration = is_int($reload['activeAnchorGeneration'] ?? null)
            ? $reload['activeAnchorGeneration']
            : 0;
        if (!empty($reload['required']) && (empty($reload['complete']) || $activeGeneration < $approvedGeneration)) {
            $issues[] = $this->support->issue(
                '$.body.anchorEvidence.reload',
                'ANCHOR_CHANGE_NOT_RELOADED',
                'error',
                'An approved anchor change is not active until a new initialization cycle reloads and validates '
                . 'the complete protected set.',
                $guideUrl
            );
        }

        return $issues;
    }
}
