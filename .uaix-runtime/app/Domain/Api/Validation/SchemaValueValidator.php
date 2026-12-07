<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

use Uaix\Support\Json;
use Uaix\Support\SafeNativeCall;

final class SchemaValueValidator
{
    public function __construct(private readonly PolicySupport $support)
    {
    }

    /**
     * @param array<string, mixed> $schema
     * @return list<array<string, string>>
     */
    public function validate(mixed $value, array $schema, string $path): array
    {
        $issues = [];
        if (array_key_exists('const', $schema) && $value !== $schema['const']) {
            $issues[] = $this->support->issue(
                $path,
                'const',
                'error',
                sprintf('Expected %s to equal %s.', $path, Json::encode($schema['const']))
            );
        }
        if (is_array($schema['enum'] ?? null) && !in_array($value, $schema['enum'], true)) {
            $issues[] = $this->support->issue(
                $path,
                'enum',
                'error',
                sprintf('Expected %s to use a published value.', $path)
            );
        }
        $type = is_string($schema['type'] ?? null) ? $schema['type'] : null;
        if ($type === 'object') {
            if (!is_array($value) || array_is_list($value)) {
                return [
                    ...$issues,
                    $this->support->issue($path, 'type', 'error', sprintf('Expected %s to be an object.', $path)),
                ];
            }
            $object = Json::object($value);
            if ($object === null) {
                return [
                    ...$issues,
                    $this->support->issue(
                        $path,
                        'type',
                        'error',
                        sprintf('Expected %s to use string field names.', $path)
                    ),
                ];
            }
            foreach (is_array($schema['required'] ?? null) ? $schema['required'] : [] as $required) {
                if (is_string($required) && !array_key_exists($required, $object)) {
                    $issues[] = $this->support->issue(
                        $path . '.' . $required,
                        'required',
                        'error',
                        sprintf('Missing required field %s.', $path . '.' . $required)
                    );
                }
            }
            $properties = Json::objectOrEmpty($schema['properties'] ?? null);
            foreach ($object as $property => $propertyValue) {
                $propertySchema = Json::object($properties[$property] ?? null);
                if ($propertySchema !== null) {
                    $issues = [
                        ...$issues,
                        ...$this->validate($propertyValue, $propertySchema, $path . '.' . $property),
                    ];
                } elseif (($schema['additionalProperties'] ?? null) === false) {
                    $issues[] = $this->support->issue(
                        $path . '.' . $property,
                        'undeclared_field',
                        'error',
                        sprintf('Field %s is not declared by the published profile schema.', $path . '.' . $property)
                    );
                }
            }
        } elseif ($type === 'array') {
            if (!is_array($value) || !array_is_list($value)) {
                return [
                    ...$issues,
                    $this->support->issue($path, 'type', 'error', sprintf('Expected %s to be an array.', $path)),
                ];
            }
            $minItems = is_int($schema['minItems'] ?? null) ? $schema['minItems'] : null;
            $maxItems = is_int($schema['maxItems'] ?? null) ? $schema['maxItems'] : null;
            if ($minItems !== null && count($value) < $minItems) {
                $issues[] = $this->support->issue(
                    $path,
                    'min_items',
                    'error',
                    sprintf('Expected %s to include more items.', $path)
                );
            }
            if ($maxItems !== null && count($value) > $maxItems) {
                $issues[] = $this->support->issue(
                    $path,
                    'max_items',
                    'error',
                    sprintf('Expected %s to include fewer items.', $path)
                );
            }
            $itemSchema = Json::object($schema['items'] ?? null);
            if ($itemSchema !== null) {
                foreach ($value as $index => $item) {
                    $issues = [
                        ...$issues,
                        ...$this->validate($item, $itemSchema, $path . '[' . $index . ']'),
                    ];
                }
            }
        } elseif ($type === 'string') {
            if (!is_string($value)) {
                return [
                    ...$issues,
                    $this->support->issue($path, 'type', 'error', sprintf('Expected %s to be a string.', $path)),
                ];
            }
            $minLength = is_int($schema['minLength'] ?? null) ? $schema['minLength'] : null;
            $maxLength = is_int($schema['maxLength'] ?? null) ? $schema['maxLength'] : null;
            if ($minLength !== null && strlen($value) < $minLength) {
                $issues[] = $this->support->issue(
                    $path,
                    'min_length',
                    'error',
                    sprintf('Expected %s to be longer.', $path)
                );
            }
            if ($maxLength !== null && strlen($value) > $maxLength) {
                $issues[] = $this->support->issue(
                    $path,
                    'max_length',
                    'error',
                    sprintf('Expected %s to be shorter.', $path)
                );
            }
            if (($schema['format'] ?? null) === 'date-time' && $this->support->parseRfc3339($value) === null) {
                $issues[] = $this->support->issue(
                    $path,
                    'format',
                    'error',
                    sprintf('Expected %s to be a valid RFC 3339 date-time.', $path)
                );
            }
            if (
                ($schema['format'] ?? null) === 'uri'
                && preg_match('/^[A-Za-z][A-Za-z0-9+.-]*:[^\s]+$/D', $value) !== 1
            ) {
                $issues[] = $this->support->issue(
                    $path,
                    'format',
                    'error',
                    sprintf('Expected %s to be a valid URI.', $path)
                );
            }
            if (is_string($schema['pattern'] ?? null)) {
                $pattern = '~' . str_replace('~', '\\~', $schema['pattern']) . '~u';
                $matched = SafeNativeCall::regexMatch($pattern, $value);
                if ($matched === false) {
                    $issues[] = $this->support->issue(
                        $path,
                        'pattern',
                        'error',
                        sprintf('Schema pattern for %s is invalid.', $path)
                    );
                } elseif ($matched !== 1) {
                    $issues[] = $this->support->issue(
                        $path,
                        'pattern',
                        'error',
                        sprintf('Expected %s to match the required pattern.', $path)
                    );
                }
            }
        } elseif ($type === 'integer') {
            if (!is_int($value)) {
                return [
                    ...$issues,
                    $this->support->issue($path, 'type', 'error', sprintf('Expected %s to be an integer.', $path)),
                ];
            }
            $issues = [...$issues, ...$this->numericBounds($value, $schema, $path)];
        } elseif ($type === 'number') {
            if (!is_int($value) && !is_float($value)) {
                return [
                    ...$issues,
                    $this->support->issue($path, 'type', 'error', sprintf('Expected %s to be numeric.', $path)),
                ];
            }
            $issues = [...$issues, ...$this->numericBounds((float) $value, $schema, $path)];
        } elseif ($type === 'boolean' && !is_bool($value)) {
            $issues[] = $this->support->issue($path, 'type', 'error', sprintf('Expected %s to be a boolean.', $path));
        } elseif ($type === 'null' && $value !== null) {
            $issues[] = $this->support->issue($path, 'type', 'error', sprintf('Expected %s to be null.', $path));
        }

        return $issues;
    }

    /**
     * @param array<string, mixed> $schema
     * @return list<array<string, string>>
     */
    private function numericBounds(int|float $value, array $schema, string $path): array
    {
        $issues = [];
        $minimum = $this->number($schema['minimum'] ?? null);
        $maximum = $this->number($schema['maximum'] ?? null);
        if ($minimum !== null && $value < $minimum) {
            $issues[] = $this->support->issue(
                $path,
                'minimum',
                'error',
                sprintf('Expected %s to be at least %s.', $path, $minimum)
            );
        }
        if ($maximum !== null && $value > $maximum) {
            $issues[] = $this->support->issue(
                $path,
                'maximum',
                'error',
                sprintf('Expected %s to be no more than %s.', $path, $maximum)
            );
        }

        return $issues;
    }

    private function number(mixed $value): int|float|null
    {
        return is_int($value) || is_float($value) ? $value : null;
    }
}
