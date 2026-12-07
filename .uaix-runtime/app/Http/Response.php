<?php

declare(strict_types=1);

namespace Uaix\Http;

use InvalidArgumentException;
use Uaix\Support\Json;

final class Response
{
    /** @var array<string, string> */
    private array $headers;

    /**
     * @param array<string, string> $headers
     */
    public function __construct(
        private readonly string $body = '',
        private readonly int $status = 200,
        array $headers = []
    ) {
        if ($status < 100 || $status > 599) {
            throw new InvalidArgumentException('HTTP status must be between 100 and 599.');
        }
        $this->headers = [];
        foreach ($headers as $name => $value) {
            $this->assertHeader($name, $value);
            $this->headers[$name] = $value;
        }
    }

    /** @param array<string, string> $headers */
    public static function html(string $body, int $status = 200, array $headers = []): self
    {
        return new self($body, $status, ['Content-Type' => 'text/html; charset=UTF-8', ...$headers]);
    }

    /** @param array<string, string> $headers */
    public static function text(string $body, int $status = 200, array $headers = []): self
    {
        return new self($body, $status, ['Content-Type' => 'text/plain; charset=UTF-8', ...$headers]);
    }

    /** @param array<string, string> $headers */
    public static function json(mixed $value, int $status = 200, array $headers = []): self
    {
        return new self(
            Json::encode($value),
            $status,
            ['Content-Type' => 'application/json; charset=UTF-8', ...$headers]
        );
    }

    /**
     * @param array<string, mixed> $extensions
     * @param array<string, string> $headers
     */
    public static function problem(
        int $status,
        string $title,
        string $detail,
        string $type = 'about:blank',
        array $extensions = [],
        array $headers = []
    ): self {
        return new self(
            Json::encode([
                'type' => $type,
                'title' => $title,
                'status' => $status,
                'detail' => $detail,
                ...$extensions,
            ]),
            $status,
            ['Content-Type' => 'application/problem+json; charset=UTF-8', ...$headers]
        );
    }

    public static function redirect(string $location, int $status = 302): self
    {
        if (!in_array($status, [301, 302, 303, 307, 308], true)) {
            throw new InvalidArgumentException('Unsupported redirect status.');
        }

        return new self('', $status, ['Location' => $location, 'Cache-Control' => 'no-store']);
    }

    public function status(): int
    {
        return $this->status;
    }

    public function body(): string
    {
        return $this->body;
    }

    /** @return array<string, string> */
    public function headers(): array
    {
        return $this->headers;
    }

    public function withHeader(string $name, string $value): self
    {
        $this->assertHeader($name, $value);
        $headers = $this->headers;
        $headers[$name] = $value;

        return new self($this->body, $this->status, $headers);
    }

    /** @param array<string, string> $headers */
    public function withHeaders(array $headers): self
    {
        $response = $this;
        foreach ($headers as $name => $value) {
            $response = $response->withHeader($name, $value);
        }

        return $response;
    }

    public function withoutBody(): self
    {
        return new self('', $this->status, $this->headers);
    }

    public function send(string $requestMethod = 'GET'): void
    {
        http_response_code($this->status);
        foreach ($this->headers as $name => $value) {
            header(sprintf('%s: %s', $name, $value), true);
        }
        if (strtoupper($requestMethod) !== 'HEAD' && !in_array($this->status, [204, 304], true)) {
            echo $this->body;
        }
    }

    private function assertHeader(string $name, string $value): void
    {
        if ($name === '' || preg_match('/^[!#$%&\'*+.^_`|~0-9A-Za-z-]+$/D', $name) !== 1) {
            throw new InvalidArgumentException('Invalid HTTP header name.');
        }
        if (str_contains($value, "\r") || str_contains($value, "\n")) {
            throw new InvalidArgumentException('Invalid HTTP header value.');
        }
    }
}
