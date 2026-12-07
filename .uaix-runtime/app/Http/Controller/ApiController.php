<?php

declare(strict_types=1);

namespace Uaix\Http\Controller;

use Uaix\Domain\Api\ApiCatalogService;
use Uaix\Domain\Api\ApiProblemException;
use Uaix\Domain\Api\ArchitectureProposalRepository;
use Uaix\Domain\Api\Clock;
use Uaix\Domain\Api\IdGenerator;
use Uaix\Domain\Api\JsonRequestParser;
use Uaix\Domain\Api\MockExchangeService;
use Uaix\Domain\Api\ValidationService;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Support\Json;

final class ApiController
{
    /** @var list<string> */
    private const HTTP_METHODS = ['GET', 'HEAD', 'POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS'];

    public function __construct(
        private readonly ApiCatalogService $catalog,
        private readonly ValidationService $validator,
        private readonly MockExchangeService $mockExchange,
        private readonly JsonRequestParser $requestParser,
        private readonly Clock $clock,
        private readonly IdGenerator $ids,
        private readonly ?ArchitectureProposalRepository $proposals = null
    ) {
    }

    /**
     * Catch-all route definitions keep namespace, 404, 405, and OPTIONS behavior
     * under one compatibility contract instead of duplicating it in the router.
     *
     * @return list<array{methods: list<string>, path: string, constraints: array<string, string>, name: string}>
     */
    public function routeDefinitions(): array
    {
        $routes = [];
        foreach (ApiCatalogService::NAMESPACES as $namespace) {
            $routes[] = [
                'methods' => self::HTTP_METHODS,
                'path' => sprintf('/wp-json/%s/v1', $namespace),
                'constraints' => [],
                'name' => 'api.' . $namespace . '.index',
            ];
            $routes[] = [
                'methods' => self::HTTP_METHODS,
                'path' => sprintf('/wp-json/%s/v1/{api_path*}', $namespace),
                'constraints' => ['api_path' => '.*'],
                'name' => 'api.' . $namespace . '.resource',
            ];
        }

        return $routes;
    }

    /** @param array<string, string> $parameters */
    public function handle(Request $request, array $parameters = []): Response
    {
        unset($parameters);

        try {
            $route = $this->resolveRoute($request->path());
            $allowed = $route['allowed'];
            if ($request->method() === 'OPTIONS') {
                return $this->options($allowed, $route['namespace']);
            }
            if (!$this->methodAllowed($request->method(), $allowed)) {
                $allow = $this->allowHeader($allowed);
                throw new ApiProblemException(
                    405,
                    'UAIX_METHOD_NOT_ALLOWED',
                    'method_not_allowed',
                    'Method not allowed',
                    'The requested UAIX REST route does not support the supplied HTTP method.',
                    extensions: [
                        'actualMethod' => $request->method(),
                        'allowedMethods' => explode(', ', $allow),
                    ],
                    headers: ['Allow' => $allow]
                );
            }

            $response = $request->method() === 'POST'
                ? $this->post($request, $route)
                : $this->get($request, $route);
            $response = $response->withHeaders($this->namespaceHeaders($route['namespace']));

            return $request->method() === 'HEAD' ? $response->withoutBody() : $response;
        } catch (ApiProblemException $problem) {
            $response = $this->problem($request, $problem);

            return $request->method() === 'HEAD' ? $response->withoutBody() : $response;
        }
    }

    /**
     * @return array{namespace: string, resource: string, identifier: string, allowed: list<string>}
     */
    private function resolveRoute(string $path): array
    {
        if (preg_match('#^/wp-json/(uaix|uai)/v1(?:/(.*?))?/?$#D', $path, $matches) !== 1) {
            throw new ApiProblemException(
                404,
                'UAIX_ROUTE_NOT_FOUND',
                'route_not_found',
                'Route not found',
                'The requested resource is not part of the UAIX/UAI v1 compatibility API.'
            );
        }
        $namespace = strtolower($matches[1]);
        $relative = trim((string) ($matches[2] ?? ''), '/');
        if ($relative === '') {
            return [
                'namespace' => $namespace,
                'resource' => '',
                'identifier' => '',
                'allowed' => ['GET'],
            ];
        }
        $segments = explode('/', $relative);
        if (count($segments) > 2) {
            throw $this->routeNotFound($relative);
        }
        $resource = strtolower(rawurldecode($segments[0]));
        $identifier = isset($segments[1]) ? rawurldecode($segments[1]) : '';
        $routes = $this->catalog->routeMethods();
        $routeKey = $identifier === '' ? $resource : $resource . '/{identifier}';
        $allowed = $routes[$routeKey] ?? null;
        $detailResources = ['schemas', 'registry', 'examples', 'architecture-proposals'];
        if (
            $allowed === null
            || ($identifier !== '' && !in_array($resource, $detailResources, true))
            || ($identifier !== '' && preg_match('/^[A-Za-z0-9._:-]+$/D', $identifier) !== 1)
        ) {
            throw $this->routeNotFound($relative);
        }

        return [
            'namespace' => $namespace,
            'resource' => $resource,
            'identifier' => $identifier,
            'allowed' => $allowed,
        ];
    }

    private function routeNotFound(string $relative): ApiProblemException
    {
        return new ApiProblemException(
            404,
            'UAIX_ROUTE_NOT_FOUND',
            'route_not_found',
            'Route not found',
            'The requested UAIX API route is not published.',
            extensions: ['route' => $relative]
        );
    }

    /** @param array{namespace: string, resource: string, identifier: string, allowed: list<string>} $route */
    private function get(Request $request, array $route): Response
    {
        $resource = $route['resource'];
        if ($resource === '') {
            return $this->cachedJson($request, $this->catalog->namespaceIndex($route['namespace']));
        }
        if ($resource === 'architecture-proposals' && $this->proposals !== null) {
            if ($route['identifier'] === '') {
                return $this->cachedJson($request, $this->proposals->catalog());
            }
            $bytes = $this->proposals->artifact($route['identifier']);
            if ($bytes === null) {
                throw $this->routeNotFound('architecture-proposals/' . $route['identifier']);
            }

            return $this->cachedResponse($request, new Response($bytes, 200, [
                'Content-Type' => 'application/json; charset=UTF-8',
            ]));
        }
        if ($route['identifier'] !== '') {
            $record = $this->catalog->detail($resource, $route['identifier']);
            if ($record === null) {
                $kind = match ($resource) {
                    'schemas' => 'Schema',
                    'registry' => 'Registry entry',
                    default => 'Example',
                };
                throw new ApiProblemException(
                    404,
                    'UAIX_' . strtoupper(str_replace(' ', '_', $kind)) . '_NOT_FOUND',
                    'route_not_found',
                    $kind . ' not found',
                    sprintf('The requested UAI %s could not be found.', strtolower($kind)),
                    extensions: ['field' => 'identifier', 'actual' => $route['identifier']]
                );
            }

            return $this->cachedJson($request, $record);
        }
        if ($resource === 'mock-exchange') {
            return $this->cachedJson($request, $this->mockExchange->reference());
        }
        $payload = $this->catalog->document($resource);
        $response = $this->cachedJson($request, $payload);
        if (in_array($resource, ['openapi', 'openapi.json'], true)) {
            $response = $response
                ->withHeader('Content-Type', 'application/vnd.oai.openapi+json; charset=UTF-8')
                ->withHeader(
                    'Content-Disposition',
                    $this->downloadRequested($request)
                        ? 'attachment; filename="uaix-core-openapi.json"'
                        : 'inline; filename="uaix-core-openapi.json"'
                );
        } elseif ($this->downloadRequested($request)) {
            $filename = match ($resource) {
                'adoption-kit' => $this->scalarString(
                    $payload['download_filename'] ?? null,
                    'uai-adoption-kit.json'
                ),
                'conformance-pack' => $this->scalarString(
                    $payload['download_filename'] ?? null,
                    'uai-conformance-pack.json'
                ),
                'roadmap' => 'uai-1-roadmap.json',
                default => '',
            };
            if ($filename !== '') {
                $filename = trim((string) preg_replace('/[^A-Za-z0-9._-]+/', '-', $filename), '-.');
                $response = $response->withHeader('Content-Disposition', 'attachment; filename="' . $filename . '"');
            }
        }

        return $response;
    }

    /** @param array{namespace: string, resource: string, identifier: string, allowed: list<string>} $route */
    private function post(Request $request, array $route): Response
    {
        $body = $this->requestParser->parse(
            $request->body(),
            $request->header('content-type'),
            $request->header('content-length'),
            $route['resource'] === 'mock-exchange'
        );

        return match ($route['resource']) {
            'validate' => $this->validate($body),
            'mock-exchange' => $this->mock($body),
            'events' => $this->event($body),
            default => throw new ApiProblemException(
                405,
                'UAIX_METHOD_NOT_ALLOWED',
                'method_not_allowed',
                'Method not allowed',
                'This route does not accept a JSON POST request.'
            ),
        };
    }

    /** @param array<mixed> $parameters */
    private function validate(array $parameters): Response
    {
        [$message, $mode] = $this->extractMessage($parameters, false);
        $scope = array_key_exists('validation_scope', $parameters)
            ? $parameters['validation_scope'] : 'current-contract';
        if (!is_string($scope) || !in_array($scope, ['current-contract', 'syntax-schema'], true)) {
            throw new ApiProblemException(
                400,
                'UAIX_UNSUPPORTED_VALIDATION_SCOPE',
                'validation',
                'Unsupported validation scope',
                'Use current-contract or syntax-schema.'
            );
        }
        $result = $this->validator->validate($message, $mode, $scope);
        $status = ($result['valid'] ?? false) === true ? 200 : 422;
        $format = $this->scalarToken($parameters['format'] ?? 'result', 'result');
        $payload = in_array($format, ['record', 'conformance_record'], true)
            && is_array($result['conformance_record'] ?? null)
            ? $result['conformance_record']
            : $result;
        $normalization = Json::objectOrEmpty($result['normalization'] ?? null);
        $normalizationMode = $this->scalarString($normalization['mode'] ?? null, $mode);

        return Response::json($payload, $status, [
            'Cache-Control' => 'no-store',
            'Access-Control-Allow-Origin' => '*',
            'X-UAI-Normalization-Mode' => $normalizationMode,
        ]);
    }

    /** @param array<mixed> $parameters */
    private function mock(array $parameters): Response
    {
        [$message, $mode] = $this->extractMessage($parameters, true);
        $scenario = $this->scalarToken($parameters['scenario'] ?? 'accepted-task', 'accepted-task');
        $errorCode = $this->scalarToken($parameters['error_code'] ?? '', '');
        $format = $this->scalarToken($parameters['format'] ?? 'message', 'message');
        $result = $this->mockExchange->run($message, $scenario, $errorCode, $mode);
        $payload = in_array($format, ['exchange', 'result'], true)
            ? $result
            : (is_array($result['response_message'] ?? null) ? $result['response_message'] : []);
        $profile = $this->scalarString($result['response_profile'] ?? null);
        $requestData = Json::objectOrEmpty($result['request'] ?? null);
        $requestValidation = Json::objectOrEmpty($requestData['validation'] ?? null);
        $requestNormalization = Json::objectOrEmpty($requestValidation['normalization'] ?? null);
        $headers = [
            'Cache-Control' => 'no-store',
            'Access-Control-Allow-Origin' => '*',
            'X-UAI-Mock-Scenario' => $scenario,
            'X-UAI-Normalization-Mode' => $this->scalarString($requestNormalization['mode'] ?? null, $mode),
        ];
        if ($profile !== '') {
            $headers['X-UAI-Response-Profile'] = $profile;
            $headers['X-UAI-Mock-Response-Profile'] = $profile;
        }

        $status = is_int($result['http_status'] ?? null) ? $result['http_status'] : 200;

        return Response::json($payload, $status, $headers);
    }

    /** @param array<mixed> $parameters */
    private function event(array $parameters): Response
    {
        if (array_is_list($parameters)) {
            throw new ApiProblemException(
                400,
                'UAIX_INVALID_EVENT',
                'validation',
                'Invalid event',
                'The event acknowledgement route expects a JSON object.'
            );
        }
        $name = is_scalar($parameters['name'] ?? null) ? (string) $parameters['name'] : '';
        $payload = Json::objectOrEmpty($parameters['payload'] ?? null);

        return Response::json(
            $this->catalog->acknowledgeEvent($name, $payload),
            headers: ['Cache-Control' => 'no-store', 'Access-Control-Allow-Origin' => '*']
        );
    }

    /**
     * @param array<mixed> $parameters
     * @return array{0: array<mixed>, 1: string}
     */
    private function extractMessage(array $parameters, bool $allowDefault): array
    {
        $mode = $this->scalarToken(
            $parameters['normalization_mode'] ?? $parameters['mode'] ?? 'keyed-json',
            'keyed-json'
        );
        $message = null;
        if (is_array($parameters['message'] ?? null)) {
            $message = $parameters['message'];
        } elseif (is_string($parameters['message_json'] ?? null)) {
            $message = $this->requestParser->parse(
                $parameters['message_json'],
                'application/json',
                (string) strlen($parameters['message_json'])
            );
        } elseif (!array_is_list($parameters) && array_key_exists('profile', $parameters)) {
            $message = $parameters;
        }
        if ($message === null || (!$allowDefault && $message === [])) {
            if ($allowDefault) {
                return [[], $mode];
            }
            throw new ApiProblemException(
                400,
                'UAIX_MISSING_MESSAGE',
                'validation',
                'Message required',
                'Provide a UAI message object or a message_json string for validation.',
                extensions: [
                    'payloadPointer' => '/',
                    'expected' => 'message object or message_json string',
                    'actual' => 'missing',
                ]
            );
        }

        return [$message, $mode];
    }

    /** @param list<string> $allowed */
    private function methodAllowed(string $method, array $allowed): bool
    {
        return in_array($method, $allowed, true)
            || ($method === 'HEAD' && in_array('GET', $allowed, true));
    }

    /** @param list<string> $allowed */
    private function allowHeader(array $allowed): string
    {
        if (in_array('GET', $allowed, true) && !in_array('HEAD', $allowed, true)) {
            $allowed[] = 'HEAD';
        }
        $allowed[] = 'OPTIONS';
        $allowed = array_values(array_unique($allowed));
        sort($allowed);

        return implode(', ', $allowed);
    }

    /** @param list<string> $allowed */
    private function options(array $allowed, string $namespace): Response
    {
        return new Response('', 204, [
            'Allow' => $this->allowHeader($allowed),
            'Access-Control-Allow-Origin' => '*',
            'Access-Control-Allow-Methods' => $this->allowHeader($allowed),
            'Access-Control-Allow-Headers' => 'Content-Type, Traceparent, X-UAI-Correlation-ID',
            'Access-Control-Max-Age' => '300',
            'Cache-Control' => 'public, max-age=300',
            ...$this->namespaceHeaders($namespace),
        ]);
    }

    /** @param array<string, mixed> $payload */
    private function cachedJson(Request $request, array $payload): Response
    {
        return $this->cachedResponse($request, Response::json($payload));
    }

    private function cachedResponse(Request $request, Response $response): Response
    {
        $etag = '"' . hash('sha256', $response->body()) . '"';
        $headers = [
            'Cache-Control' => 'public, max-age=300, stale-while-revalidate=86400',
            'ETag' => $etag,
            'Access-Control-Allow-Origin' => '*',
            'Vary' => 'Accept-Encoding',
        ];
        if ($request->header('if-none-match') === $etag) {
            return new Response('', 304, $headers);
        }

        return $response->withHeaders($headers);
    }

    private function problem(Request $request, ApiProblemException $problem): Response
    {
        $categoryName = str_replace('_', '-', strtolower($problem->category));
        $category = trim((string) preg_replace('/[^a-z0-9-]+/', '-', $categoryName), '-');
        $seed = implode('|', [
            $request->method(),
            $request->path(),
            $this->clock->now()->format(DATE_ATOM),
            $problem->uaixCode,
        ]);
        $traceparent = trim((string) $request->header('traceparent', ''));
        $traceId = $this->validTraceparent($traceparent)
            ? strtolower($traceparent)
            : $this->ids->generate('trace', $seed);
        $correlation = trim((string) $request->header('x-uai-correlation-id', ''));
        if (preg_match('/^[A-Za-z0-9._:-]{1,128}$/D', $correlation) !== 1) {
            $correlation = $this->ids->generate('corr', $seed);
        }
        $extensions = [
            'instance' => 'https://uaix.org/problems/' . $this->ids->generate('instance', $seed),
            'uaixCode' => $problem->uaixCode,
            'uaixCategory' => $problem->category,
            'uaixSeverity' => $problem->status >= 500 ? 'critical' : 'error',
            'retryable' => $problem->retryable,
            'documentationUrl' => 'https://uaix.org/wp-json/uaix/v1/error-registry',
            'safeHarborUrl' => 'https://uaix.org/en-us/about/contact-and-review/',
            'supportReference' => 'uaix-native-public-api',
            'traceId' => $traceId,
            'correlationId' => $correlation,
            'evidenceRecommended' => true,
            'suspensionRecommended' => !$problem->retryable,
            'redactionApplied' => true,
            ...$problem->extensions,
        ];

        return Response::problem(
            $problem->status,
            $problem->problemTitle,
            $problem->detail,
            'https://uaix.org/problems/' . ($category === '' ? 'unknown' : $category),
            $extensions,
            [
                'Cache-Control' => 'no-store',
                'Access-Control-Allow-Origin' => '*',
                'X-Content-Type-Options' => 'nosniff',
                ...$problem->headers,
            ]
        );
    }

    /** @return array<string, string> */
    private function namespaceHeaders(string $namespace): array
    {
        return [
            'X-UAIX-API-Namespace' => $namespace . '/v1',
            'X-UAIX-Canonical-Namespace' => 'uaix/v1',
        ];
    }

    private function scalarToken(mixed $value, string $default): string
    {
        if (!is_scalar($value)) {
            return $default;
        }
        $token = strtolower(trim((string) preg_replace('/[^A-Za-z0-9_-]+/', '-', (string) $value), '-'));

        return $token === '' ? $default : substr($token, 0, 128);
    }

    private function scalarString(mixed $value, string $default = ''): string
    {
        return is_scalar($value) ? (string) $value : $default;
    }

    private function downloadRequested(Request $request): bool
    {
        return in_array(strtolower($request->query('download')), ['1', 'true', 'yes', 'on'], true);
    }

    private function validTraceparent(string $value): bool
    {
        $value = strtolower(trim($value));
        if (preg_match('/^[0-9a-f]{2}-[0-9a-f]{32}-[0-9a-f]{16}-[0-9a-f]{2}$/D', $value) !== 1) {
            return false;
        }
        $parts = explode('-', $value);

        return $parts[1] !== str_repeat('0', 32) && $parts[2] !== str_repeat('0', 16);
    }
}
