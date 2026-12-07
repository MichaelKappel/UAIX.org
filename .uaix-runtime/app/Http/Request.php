<?php

declare(strict_types=1);

namespace Uaix\Http;

use JsonException;
use Uaix\Support\Json;

final class Request
{
    /** @var array<string, string> */
    private array $headers;

    /** @var array<string, string|list<string>> */
    private array $query;

    /** @var array<string, mixed> */
    private array $attributes = [];

    /**
     * @param array<string, string> $headers
     * @param array<string, string|list<string>> $query
     */
    public function __construct(
        private readonly string $method,
        private readonly string $uri,
        array $headers = [],
        array $query = [],
        private readonly string $body = '',
        private readonly string $remoteAddress = '127.0.0.1'
    ) {
        $this->headers = [];
        foreach ($headers as $name => $value) {
            $this->headers[strtolower($name)] = trim($value);
        }
        $this->query = $query;
    }

    public static function fromGlobals(): self
    {
        $methodValue = $_SERVER['REQUEST_METHOD'] ?? null;
        $method = strtoupper(is_string($methodValue) ? $methodValue : 'GET');
        $uriValue = $_SERVER['REQUEST_URI'] ?? null;
        $uri = is_string($uriValue) ? $uriValue : '/';
        $headers = [];

        foreach ($_SERVER as $name => $value) {
            if (!is_string($value)) {
                continue;
            }
            if (str_starts_with($name, 'HTTP_')) {
                $header = strtolower(str_replace('_', '-', substr($name, 5)));
                $headers[$header] = $value;
            }
        }
        foreach (['CONTENT_TYPE' => 'content-type', 'CONTENT_LENGTH' => 'content-length'] as $server => $header) {
            if (isset($_SERVER[$server]) && is_string($_SERVER[$server])) {
                $headers[$header] = $_SERVER[$server];
            }
        }

        $query = [];
        $queryString = parse_url($uri, PHP_URL_QUERY);
        if (is_string($queryString) && $queryString !== '') {
            parse_str($queryString, $query);
        }
        $normalizedQuery = [];
        foreach ($query as $name => $value) {
            if (is_scalar($value)) {
                $normalizedQuery[(string) $name] = (string) $value;
                continue;
            }
            $items = [];
            foreach ($value as $item) {
                if (is_scalar($item)) {
                    $items[] = (string) $item;
                }
            }
            $normalizedQuery[(string) $name] = $items;
        }

        $body = file_get_contents('php://input');

        $remoteAddress = is_string($_SERVER['REMOTE_ADDR'] ?? null) ? $_SERVER['REMOTE_ADDR'] : '';

        return new self($method, $uri, $headers, $normalizedQuery, $body === false ? '' : $body, $remoteAddress);
    }

    public function method(): string
    {
        return strtoupper($this->method);
    }

    public function uri(): string
    {
        return $this->uri;
    }

    public function path(): string
    {
        $path = parse_url($this->uri, PHP_URL_PATH);
        if (!is_string($path) || $path === '') {
            return '/';
        }

        return str_starts_with($path, '/') ? $path : '/' . $path;
    }

    public function header(string $name, ?string $default = null): ?string
    {
        return $this->headers[strtolower($name)] ?? $default;
    }

    /**
     * @return array<string, string>
     */
    public function headers(): array
    {
        return $this->headers;
    }

    public function query(string $name, string $default = ''): string
    {
        $value = $this->query[$name] ?? $default;

        return is_array($value) ? ($value[0] ?? $default) : $value;
    }

    /**
     * @return array<string, string|list<string>>
     */
    public function queryParameters(): array
    {
        return $this->query;
    }

    public function body(): string
    {
        return $this->body;
    }

    public function remoteAddress(): string
    {
        return $this->remoteAddress;
    }

    /**
     * @return array<string, mixed>
     *
     * @throws JsonException
     */
    public function json(int $maximumDepth = 64): array
    {
        $value = json_decode($this->body, true, max(1, $maximumDepth), JSON_THROW_ON_ERROR);
        $object = Json::object($value);
        if ($object === null) {
            throw new JsonException('The JSON request body must be an object.');
        }

        return $object;
    }

    public function withAttribute(string $name, mixed $value): self
    {
        $request = clone $this;
        $request->attributes[$name] = $value;

        return $request;
    }

    public function attribute(string $name, mixed $default = null): mixed
    {
        return $this->attributes[$name] ?? $default;
    }
}
