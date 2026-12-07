<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use InvalidArgumentException;
use JsonException;

final class JsonRequestParser
{
    public const MAXIMUM_BODY_BYTES = 1_048_576;

    public function __construct(
        private readonly int $maximumDepth = 64,
        private readonly int $maximumNodes = 50_000,
        private readonly int $maximumCollectionItems = 10_000,
        private readonly int $maximumStringBytes = 262_144
    ) {
        if ($this->maximumDepth < 1 || $this->maximumDepth > 128) {
            throw new InvalidArgumentException('Maximum JSON depth must be between 1 and 128.');
        }
        if ($this->maximumNodes < 1 || $this->maximumNodes > 100_000) {
            throw new InvalidArgumentException('Maximum JSON nodes must be between 1 and 100,000.');
        }
        if ($this->maximumCollectionItems < 1 || $this->maximumCollectionItems > 50_000) {
            throw new InvalidArgumentException('Maximum JSON collection size must be between 1 and 50,000.');
        }
        if ($this->maximumStringBytes < 1 || $this->maximumStringBytes > self::MAXIMUM_BODY_BYTES) {
            throw new InvalidArgumentException(
                'Maximum JSON string bytes must be between 1 and the request-body limit.'
            );
        }
    }

    /**
     * @return array<mixed>
     *
     * @throws ApiProblemException
     */
    public function parse(
        string $body,
        ?string $contentType,
        ?string $contentLength,
        bool $allowEmpty = false
    ): array {
        $this->assertContentType($contentType);
        $this->assertLength($body, $contentLength);

        if (trim($body) === '') {
            if ($allowEmpty) {
                return [];
            }
            throw new ApiProblemException(
                400,
                'UAIX_EMPTY_JSON_BODY',
                'validation',
                'JSON body required',
                'The request must include a JSON object body.'
            );
        }

        try {
            // Decode only far enough for the structural walker to report the
            // configured application boundary without allowing unbounded input.
            $decodingDepth = $this->maximumDepth + 2;
            $value = json_decode($body, true, $decodingDepth, JSON_THROW_ON_ERROR);
        } catch (JsonException $exception) {
            if ($exception->getCode() === JSON_ERROR_DEPTH) {
                throw new ApiProblemException(
                    400,
                    'UAIX_JSON_TOO_DEEP',
                    'validation',
                    'JSON nesting limit exceeded',
                    'The request body exceeds the supported JSON nesting depth.',
                    extensions: ['payloadPointer' => '/', 'maximumDepth' => $this->maximumDepth]
                );
            }
            throw new ApiProblemException(
                400,
                'UAIX_INVALID_JSON',
                'validation',
                'Invalid JSON',
                'The request body could not be decoded as bounded JSON.',
                extensions: ['payloadPointer' => '/'],
                headers: []
            );
        }
        if (!is_array($value)) {
            throw new ApiProblemException(
                400,
                'UAIX_INVALID_JSON_SHAPE',
                'validation',
                'JSON object or array required',
                'The decoded request body must be a JSON object or array.',
                extensions: ['payloadPointer' => '/', 'actual' => get_debug_type($value)]
            );
        }

        $nodes = 0;
        $this->inspect($value, 0, $nodes, '$');

        return $value;
    }

    private function assertContentType(?string $contentType): void
    {
        $mediaType = strtolower(trim(explode(';', (string) $contentType, 2)[0]));
        if ($mediaType !== 'application/json') {
            throw new ApiProblemException(
                415,
                'UAIX_UNSUPPORTED_MEDIA_TYPE',
                'validation',
                'Unsupported media type',
                'UAIX public POST routes require Content-Type: application/json.',
                extensions: [
                    'expected' => 'application/json',
                    'actual' => $mediaType === '' ? 'missing' : $mediaType,
                ],
                headers: ['Accept-Post' => 'application/json']
            );
        }
    }

    private function assertLength(string $body, ?string $contentLength): void
    {
        if ($contentLength !== null && trim($contentLength) !== '') {
            $contentLength = trim($contentLength);
            if (preg_match('/^(0|[1-9][0-9]*)$/D', $contentLength) !== 1) {
                throw new ApiProblemException(
                    400,
                    'UAIX_INVALID_CONTENT_LENGTH',
                    'validation',
                    'Invalid Content-Length',
                    'Content-Length must be an unsigned decimal byte count.'
                );
            }
            if ((int) $contentLength > self::MAXIMUM_BODY_BYTES) {
                throw $this->payloadTooLarge();
            }
        }
        if (strlen($body) > self::MAXIMUM_BODY_BYTES) {
            throw $this->payloadTooLarge();
        }
    }

    private function payloadTooLarge(): ApiProblemException
    {
        return new ApiProblemException(
            413,
            'UAIX_PAYLOAD_TOO_LARGE',
            'validation',
            'Payload too large',
            'The request body exceeds the 1,048,576-byte public API limit.',
            extensions: ['maximumBodyBytes' => self::MAXIMUM_BODY_BYTES]
        );
    }

    /** @param array<mixed> $value */
    private function inspect(array $value, int $depth, int &$nodes, string $path): void
    {
        if ($depth > $this->maximumDepth) {
            throw new ApiProblemException(
                400,
                'UAIX_JSON_TOO_DEEP',
                'validation',
                'JSON nesting limit exceeded',
                'The request body exceeds the supported JSON nesting depth.',
                extensions: ['payloadPointer' => $path, 'maximumDepth' => $this->maximumDepth]
            );
        }
        if (count($value) > $this->maximumCollectionItems) {
            throw new ApiProblemException(
                400,
                'UAIX_JSON_COLLECTION_TOO_LARGE',
                'validation',
                'JSON collection limit exceeded',
                'A request collection contains too many values.',
                extensions: [
                    'payloadPointer' => $path,
                    'maximumCollectionItems' => $this->maximumCollectionItems,
                ]
            );
        }
        foreach ($value as $key => $child) {
            ++$nodes;
            if ($nodes > $this->maximumNodes) {
                throw new ApiProblemException(
                    400,
                    'UAIX_JSON_TOO_BROAD',
                    'validation',
                    'JSON node limit exceeded',
                    'The request body contains too many JSON values.',
                    extensions: ['maximumNodes' => $this->maximumNodes]
                );
            }
            $childPath = $path . (is_int($key) ? '[' . $key . ']' : '.' . $key);
            if (is_string($child) && strlen($child) > $this->maximumStringBytes) {
                throw new ApiProblemException(
                    400,
                    'UAIX_JSON_STRING_TOO_LARGE',
                    'validation',
                    'JSON string limit exceeded',
                    'A request string exceeds the bounded public API limit.',
                    extensions: [
                        'payloadPointer' => $childPath,
                        'maximumStringBytes' => $this->maximumStringBytes,
                    ]
                );
            }
            if (is_array($child)) {
                $this->inspect($child, $depth + 1, $nodes, $childPath);
            }
        }
    }
}
