<?php

declare(strict_types=1);

namespace Uaix;

use Closure;
use InvalidArgumentException;
use Throwable;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Http\Router;
use Uaix\Http\SecurityHeaders;
use Uaix\Support\Json;

final class Application
{
    /** @var array<string, int> */
    private const LOG_LEVELS = [
        'debug' => 10,
        'info' => 20,
        'warning' => 30,
        'error' => 40,
        'critical' => 50,
        'none' => 100,
    ];

    /** @var Closure(array<string, mixed>): void */
    private readonly Closure $logger;

    public function __construct(
        private readonly Router $router,
        private readonly SecurityHeaders $securityHeaders,
        private readonly bool $debug = false,
        private readonly string $logLevel = 'info',
        ?Closure $logger = null
    ) {
        if (!array_key_exists(strtolower($this->logLevel), self::LOG_LEVELS)) {
            throw new InvalidArgumentException('APP_LOG_LEVEL is not a supported log level.');
        }
        $this->logger = $logger ?? static function (array $record): void {
            error_log(Json::encode($record));
        };
    }

    public function handle(Request $request): Response
    {
        $startedAt = hrtime(true);
        $requestId = $this->requestId($request);
        $nonce = rtrim(strtr(base64_encode(random_bytes(18)), '+/', '-_'), '=');
        $request = $request
            ->withAttribute('csp_nonce', $nonce)
            ->withAttribute('request_id', $requestId);
        try {
            $response = $this->retiredQueryBootstrap($request)
                ?? $this->canonicalRedirect($request)
                ?? $this->router->dispatch($request);
        } catch (Throwable $exception) {
            $this->log([
                'timestamp' => gmdate(DATE_ATOM),
                'level' => 'critical',
                'event' => 'request.failed',
                'request_id' => $requestId,
                'method' => $request->method(),
                'route' => $request->path(),
                'exception' => $exception::class,
                'exception_fingerprint' => substr(
                    hash('sha256', $exception::class . "\0" . $exception->getMessage()),
                    0,
                    24
                ),
                'message' => $this->debug
                    ? $this->safeExceptionMessage($exception->getMessage())
                    : 'Unhandled application exception.',
            ]);
            $detail = $this->debug
                ? $this->safeExceptionMessage($exception->getMessage())
                : 'The request could not be completed. Reference: ' . $requestId;
            $response = Response::problem(
                500,
                'Internal Server Error',
                $detail,
                extensions: ['instance' => $request->path(), 'request_id' => $requestId]
            );
        }

        $response = $this->securityHeaders->apply($response, $nonce)
            ->withHeader('X-UAIX-Runtime', 'native-php')
            ->withHeader('X-UAIX-Content-Source', 'immutable-repository')
            ->withHeader('X-Request-ID', $requestId);
        $durationMilliseconds = round((hrtime(true) - $startedAt) / 1_000_000, 3);
        $this->log([
            'timestamp' => gmdate(DATE_ATOM),
            'level' => match (true) {
                $response->status() >= 500 => 'critical',
                $response->status() >= 400 => 'warning',
                default => 'debug',
            },
            'event' => 'request.completed',
            'request_id' => $requestId,
            'method' => $request->method(),
            'route' => $request->path(),
            'status' => $response->status(),
            'duration_ms' => $durationMilliseconds,
        ]);

        return $response;
    }

    private function requestId(Request $request): string
    {
        $candidate = $request->header('x-request-id', '');
        if (
            is_string($candidate)
            && preg_match('/\A[A-Za-z0-9][A-Za-z0-9._:-]{7,127}\z/D', $candidate) === 1
        ) {
            return $candidate;
        }

        return bin2hex(random_bytes(16));
    }

    private function safeExceptionMessage(string $message): string
    {
        if (!mb_check_encoding($message, 'UTF-8')) {
            return '[invalid UTF-8 exception message]';
        }
        $withoutControls = preg_replace('/[\x00-\x1F\x7F]/u', ' ', $message);
        if (!is_string($withoutControls)) {
            return '[unavailable exception message]';
        }

        return mb_substr($withoutControls, 0, 512, 'UTF-8');
    }

    /** @param array<string, mixed> $record */
    private function log(array $record): void
    {
        $level = is_string($record['level'] ?? null) ? $record['level'] : 'info';
        $threshold = self::LOG_LEVELS[strtolower($this->logLevel)] ?? self::LOG_LEVELS['info'];
        $recordLevel = self::LOG_LEVELS[$level] ?? self::LOG_LEVELS['info'];
        if ($recordLevel < $threshold) {
            return;
        }

        ($this->logger)($record);
    }

    private function retiredQueryBootstrap(Request $request): ?Response
    {
        if (!array_key_exists('rest_route', $request->queryParameters())) {
            return null;
        }

        return Response::problem(
            410,
            'Legacy runtime retired',
            'The legacy query-string REST bootstrap was intentionally removed. Use /wp-json/uaix/v1 instead.',
            'https://uaix.org/problems/wordpress-runtime-retired'
        )->withHeader('Cache-Control', 'public, max-age=86400');
    }

    private function canonicalRedirect(Request $request): ?Response
    {
        if (!in_array($request->method(), ['GET', 'HEAD'], true)) {
            return null;
        }
        $path = $request->path();
        $sourceDeclaredRootJson = preg_match('~^/[a-z0-9][a-z0-9-]*\.json/$~D', $path) === 1;
        if (!$sourceDeclaredRootJson && preg_match('~\.[A-Za-z0-9]{1,12}/$~D', $path) === 1) {
            $query = parse_url($request->uri(), PHP_URL_QUERY);
            $location = rtrim($path, '/') . (is_string($query) && $query !== '' ? '?' . $query : '');

            return Response::redirect($location, 301);
        }
        if (
            $path === '/'
            || str_ends_with($path, '/')
            || str_contains(basename($path), '.')
            || str_starts_with($path, '/wp-json/')
            || str_starts_with($path, '/.well-known/')
            || in_array($path, ['/healthz', '/readyz'], true)
        ) {
            return null;
        }
        $query = parse_url($request->uri(), PHP_URL_QUERY);
        $location = $path . '/' . (is_string($query) && $query !== '' ? '?' . $query : '');

        return Response::redirect($location, 301);
    }
}
