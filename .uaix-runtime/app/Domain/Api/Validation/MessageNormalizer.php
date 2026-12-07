<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use Uaix\Domain\Api\ArtifactRepository;
use Uaix\Support\Json;

final class MessageNormalizer
{
    /** @var list<string> */
    private const MODES = ['keyed-json', 'minified-keyed-json', 'keyless-json'];

    public function __construct(
        private readonly ArtifactRepository $artifacts,
        private readonly PolicySupport $support
    ) {
    }

    /**
     * @param array<mixed> $message
     * @return array<mixed>
     */
    public function toKeyless(array $message): array
    {
        if ($message === [] || array_is_list($message)) {
            return $message;
        }
        $object = Json::object($message);
        if ($object === null) {
            return [];
        }
        $fieldRegistry = $this->artifacts->document('field-registry');
        $profile = is_string($object['profile'] ?? null) ? strtolower(trim($object['profile'])) : '';

        return $this->compactObject(
            $object,
            $this->fieldPaths($fieldRegistry['root_fields'] ?? []),
            $profile,
            'root',
            $fieldRegistry
        );
    }

    /**
     * @param array<mixed> $message
     * @return array{
     *   message: array<mixed>,
     *   normalization: array<string, mixed>,
     *   issues: list<array<string, string>>,
     *   blocking: bool
     * }
     */
    public function normalize(array $message, string $requestedMode): array
    {
        $mode = $this->normalizeMode($requestedMode);
        $isSupported = in_array($mode, self::MODES, true);
        $keylessMessage = Json::list($message);
        $isList = $keylessMessage !== null;
        $issues = [];
        $blocking = false;
        $normalized = $message;
        $normalizedFlag = false;
        $fieldRegistry = $this->artifacts->document('field-registry');
        $roadmap = $this->artifacts->document('roadmap');
        $registryUrl = $this->support->scalarString(
            $fieldRegistry['route_url'] ?? null,
            'https://uaix.org/wp-json/uaix/v1/field-registry'
        );

        if (!$isSupported) {
            $issues[] = $this->support->issue(
                '$.normalization_mode',
                'normalization_mode_not_supported',
                'error',
                'This normalization mode is not supported by the current public validator. '
                . 'Use keyed-json, minified-keyed-json, or keyless-json.',
                $this->support->scalarString($roadmap['route_url'] ?? null)
            );
            $blocking = true;
        } elseif ($mode === 'keyless-json') {
            if (!$isList) {
                $issues[] = $this->support->issue(
                    '$',
                    'normalization_input_shape',
                    'error',
                    'keyless-json validation expects a JSON array ordered by the public field registry.',
                    $registryUrl
                );
                $blocking = true;
            } else {
                $normalized = $this->expandKeyless($keylessMessage, $issues, $fieldRegistry);
                $normalizedFlag = true;
            }
        } elseif ($isList) {
            $issues[] = $this->support->issue(
                '$',
                'normalization_input_shape',
                'error',
                $mode . ' validation expects a keyed JSON object. Use keyless-json for an ordered array.',
                $registryUrl
            );
            $blocking = true;
        }

        $metadata = [
            'mode' => $mode,
            'status' => $this->normalizationStatus($mode, $roadmap),
            'supported' => $isSupported,
            'input_shape' => $isList ? 'json-list' : 'json-object',
            'normalized' => $normalizedFlag,
            'registry_release' => $this->support->scalarString($fieldRegistry['current_release'] ?? null, 'UAI-1'),
            'registry_release_date' => $this->support->scalarString($fieldRegistry['release_date'] ?? null),
            'field_registry_url' => $registryUrl,
        ];
        if ($isSupported) {
            $metadata['canonicalization'] = 'jcs-compatible-sorted-json';
            $metadata['canonical_hash'] = $this->canonicalHash($normalized);
            $metadata['byte_count'] = strlen(Json::encode($normalized));
        }
        if ($normalizedFlag) {
            $rebuilt = $this->toKeyless($normalized);
            $metadata['expanded_message_ref'] = 'normalized_message';
            $metadata['round_trip'] = [
                'status' => $this->canonicalHash($rebuilt) === $this->canonicalHash($message)
                    ? 'pass'
                    : 'normalized',
                'keyless_rebuild_hash' => $this->canonicalHash($rebuilt),
            ];
        }

        return [
            'message' => $normalized,
            'normalization' => $metadata,
            'issues' => $issues,
            'blocking' => $blocking,
        ];
    }

    private function normalizeMode(string $mode): string
    {
        $mode = strtolower(trim((string) preg_replace('/[^A-Za-z0-9_-]+/', '-', $mode), '-'));

        return match ($mode) {
            '', 'json', 'keyed' => 'keyed-json',
            'minified', 'minified-json' => 'minified-keyed-json',
            'keyless' => 'keyless-json',
            default => $mode,
        };
    }

    /** @param array<string, mixed> $roadmap */
    private function normalizationStatus(string $mode, array $roadmap): string
    {
        foreach (Json::list($roadmap['normalization_modes'] ?? null) ?? [] as $value) {
            $entry = Json::object($value);
            if ($entry !== null && ($entry['mode'] ?? null) === $mode) {
                return $this->support->scalarString($entry['status'] ?? null, 'planned');
            }
        }

        return 'unknown';
    }

    /**
     * @param list<mixed> $message
     * @param list<array<string, string>> $issues
     * @param array<string, mixed> $fieldRegistry
     * @return array<string, mixed>
     */
    private function expandKeyless(array $message, array &$issues, array $fieldRegistry): array
    {
        $rootOrder = $this->fieldPaths($fieldRegistry['root_fields'] ?? []);
        $expanded = $this->expandObject($message, $rootOrder, '$', $issues, $fieldRegistry);
        $profile = is_string($expanded['profile'] ?? null) ? strtolower(trim($expanded['profile'])) : '';
        $componentOrders = Json::objectOrEmpty($fieldRegistry['component_orders'] ?? null);
        $profileBodyOrders = Json::objectOrEmpty($fieldRegistry['profile_body_orders'] ?? null);
        foreach (['source', 'target', 'conversation', 'delivery', 'trust', 'provenance', 'integrity'] as $component) {
            $value = $expanded[$component] ?? null;
            if (is_array($value) && array_is_list($value)) {
                $order = $this->fieldPaths($componentOrders[$component] ?? null);
                if ($order === []) {
                    $issues[] = $this->support->issue(
                        '$.' . $component,
                        'normalization_component_order_missing',
                        'error',
                        sprintf('The field registry does not publish a component order for %s.', $component)
                    );
                } else {
                    $value = $this->expandObject(
                        $value,
                        $order,
                        '$.' . $component,
                        $issues,
                        $fieldRegistry
                    );
                }
            }
            $valueObject = Json::object($value);
            $lineage = $valueObject === null ? null : Json::list($valueObject['lineage'] ?? null);
            if ($component === 'provenance' && $valueObject !== null && $lineage !== null) {
                $valueObject['lineage'] = $this->expandListItems(
                    $lineage,
                    'lineage_item',
                    '$.provenance.lineage',
                    $issues,
                    $fieldRegistry
                );
            }
            if ($valueObject !== null) {
                $expanded[$component] = $valueObject;
            } elseif (is_array($value)) {
                $expanded[$component] = $value;
            }
        }
        $body = $expanded['body'] ?? null;
        if (is_array($body) && array_is_list($body)) {
            $order = $this->fieldPaths($profileBodyOrders[$profile] ?? null);
            if ($order === []) {
                $issues[] = $this->support->issue(
                    '$.body',
                    'normalization_body_order_missing',
                    'error',
                    'The field registry does not publish a body order for the declared profile.'
                );
            } else {
                $body = $this->expandObject($body, $order, '$.body', $issues, $fieldRegistry);
            }
        }
        if (is_array($body)) {
            if ($profile === 'uai.conformance.result.v1' && is_array($body['issues'] ?? null)) {
                $body['issues'] = $this->expandListItems(
                    $body['issues'],
                    'issue_item',
                    '$.body.issues',
                    $issues,
                    $fieldRegistry
                );
            }
            if ($profile === 'uai.error.v1' && is_array($body['errors'] ?? null)) {
                $body['errors'] = $this->expandListItems(
                    $body['errors'],
                    'error_detail_item',
                    '$.body.errors',
                    $issues,
                    $fieldRegistry
                );
            }
            $expanded['body'] = $body;
        }
        if (is_array($expanded['extensions'] ?? null)) {
            $expanded['extensions'] = $this->expandListItems(
                $expanded['extensions'],
                'extension_item',
                '$.extensions',
                $issues,
                $fieldRegistry
            );
        }

        return $expanded;
    }

    /**
     * @param list<mixed> $values
     * @param list<string> $order
     * @param list<array<string, string>> $issues
     * @param array<string, mixed> $fieldRegistry
     * @return array<string, mixed>
     */
    private function expandObject(
        array $values,
        array $order,
        string $path,
        array &$issues,
        array $fieldRegistry
    ): array {
        if (count($values) > count($order)) {
            $issues[] = $this->support->issue(
                $path,
                'normalization_field_count_mismatch',
                'error',
                sprintf('The keyless value at %s has more fields than the public field registry can map.', $path),
                $this->support->scalarString($fieldRegistry['route_url'] ?? null)
            );
        }
        $expanded = [];
        foreach ($values as $index => $value) {
            if (!isset($order[$index]) || $value === null) {
                continue;
            }
            $expanded[$order[$index]] = $value;
        }

        return $expanded;
    }

    /**
     * @param array<mixed> $items
     * @param list<array<string, string>> $issues
     * @param array<string, mixed> $fieldRegistry
     * @return array<mixed>
     */
    private function expandListItems(
        array $items,
        string $orderName,
        string $path,
        array &$issues,
        array $fieldRegistry
    ): array {
        $componentOrders = Json::objectOrEmpty($fieldRegistry['component_orders'] ?? null);
        $order = $this->fieldPaths($componentOrders[$orderName] ?? null);
        if ($order === []) {
            return $items;
        }
        foreach ($items as $index => $item) {
            if (is_array($item) && array_is_list($item)) {
                $items[$index] = $this->expandObject(
                    $item,
                    $order,
                    $path . '[' . $index . ']',
                    $issues,
                    $fieldRegistry
                );
            }
        }

        return $items;
    }

    /**
     * @param array<string, mixed> $value
     * @param list<string> $order
     * @param array<string, mixed> $fieldRegistry
     * @return array<mixed>
     */
    private function compactObject(
        array $value,
        array $order,
        string $profile,
        string $context,
        array $fieldRegistry
    ): array {
        $items = [];
        $lastIndex = -1;
        foreach ($order as $index => $field) {
            if (!array_key_exists($field, $value)) {
                continue;
            }
            $items[$index] = $this->compactKnown(
                $field,
                $value[$field],
                $profile,
                $context,
                $fieldRegistry
            );
            $lastIndex = $index;
        }
        if ($lastIndex < 0) {
            return [];
        }
        $result = [];
        for ($index = 0; $index <= $lastIndex; ++$index) {
            $result[] = $items[$index] ?? null;
        }

        return $result;
    }

    /** @param array<string, mixed> $fieldRegistry */
    private function compactKnown(
        string $field,
        mixed $value,
        string $profile,
        string $context,
        array $fieldRegistry
    ): mixed {
        $components = ['source', 'target', 'conversation', 'delivery', 'trust', 'provenance', 'integrity'];
        $object = Json::object($value);
        $componentOrders = Json::objectOrEmpty($fieldRegistry['component_orders'] ?? null);
        $profileBodyOrders = Json::objectOrEmpty($fieldRegistry['profile_body_orders'] ?? null);
        if ($context === 'root' && in_array($field, $components, true) && $object !== null) {
            $order = $this->fieldPaths($componentOrders[$field] ?? null);
            return $order === [] ? $value : $this->compactObject(
                $object,
                $order,
                $profile,
                'component:' . $field,
                $fieldRegistry
            );
        }
        if ($context === 'root' && $field === 'body' && $object !== null) {
            $order = $this->fieldPaths($profileBodyOrders[$profile] ?? null);
            return $order === [] ? $value : $this->compactObject(
                $object,
                $order,
                $profile,
                'body:' . $profile,
                $fieldRegistry
            );
        }
        if ($context === 'root' && $field === 'extensions' && is_array($value)) {
            return $this->compactListItems($value, 'extension_item', $profile, $fieldRegistry);
        }
        if ($context === 'component:provenance' && $field === 'lineage' && is_array($value)) {
            return $this->compactListItems($value, 'lineage_item', $profile, $fieldRegistry);
        }
        if ($context === 'body:uai.conformance.result.v1' && $field === 'issues' && is_array($value)) {
            return $this->compactListItems($value, 'issue_item', $profile, $fieldRegistry);
        }
        if ($context === 'body:uai.error.v1' && $field === 'errors' && is_array($value)) {
            return $this->compactListItems($value, 'error_detail_item', $profile, $fieldRegistry);
        }

        return $value;
    }

    /**
     * @param array<mixed> $items
     * @param array<string, mixed> $fieldRegistry
     * @return array<mixed>
     */
    private function compactListItems(
        array $items,
        string $orderName,
        string $profile,
        array $fieldRegistry
    ): array {
        $componentOrders = Json::objectOrEmpty($fieldRegistry['component_orders'] ?? null);
        $order = $this->fieldPaths($componentOrders[$orderName] ?? null);
        foreach ($items as $index => $item) {
            $object = Json::object($item);
            if ($object !== null && $order !== []) {
                $items[$index] = $this->compactObject(
                    $object,
                    $order,
                    $profile,
                    'component:' . $orderName,
                    $fieldRegistry
                );
            }
        }

        return $items;
    }

    /** @return list<string> */
    private function fieldPaths(mixed $entries): array
    {
        if (!is_array($entries)) {
            return [];
        }
        $paths = [];
        foreach ($entries as $entry) {
            if (is_string($entry)) {
                $paths[] = $entry;
            } elseif (is_array($entry) && is_string($entry['path'] ?? null)) {
                $paths[] = $entry['path'];
            }
        }

        return $paths;
    }
    private function canonicalHash(mixed $value): string
    {
        return 'sha256:' . hash('sha256', Json::encode($this->sortJson($value)));
    }

    private function sortJson(mixed $value): mixed
    {
        if (!is_array($value)) {
            return $value;
        }
        if (array_is_list($value)) {
            return array_map(fn (mixed $item): mixed => $this->sortJson($item), $value);
        }
        ksort($value, SORT_STRING);
        foreach ($value as $key => $item) {
            $value[$key] = $this->sortJson($item);
        }

        return $value;
    }
}
