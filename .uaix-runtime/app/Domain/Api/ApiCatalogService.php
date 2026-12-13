<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use InvalidArgumentException;
use Uaix\Support\Json;

final class ApiCatalogService
{
    /** @var list<string> */
    public const NAMESPACES = ['uaix', 'uai'];

    /** @var array<string, string> */
    private const DOCUMENTS = [
        'adoption-kit' => 'adoption-kit',
        'catalog' => 'catalog',
        'conformance-levels' => 'conformance-levels',
        'conformance-pack' => 'conformance-pack',
        'discovery' => 'discovery',
        'error-registry' => 'error-registry',
        'examples' => 'examples',
        'field-registry' => 'field-registry',
        'modules' => 'modules',
        'openapi' => 'openapi',
        'openapi.json' => 'openapi',
        'registry' => 'registry',
        'roadmap' => 'roadmap',
        'schemas' => 'schemas',
        'status' => 'status',
        'transport-bindings' => 'transport-bindings',
        'trust-channels' => 'trust-channels',
    ];

    public function __construct(
        private readonly ArtifactRepository $artifacts,
        private readonly Clock $clock,
        private readonly ?ArchitectureProposalRepository $proposals = null
    ) {
    }

    /** @return array<string, mixed> */
    public function document(string $resource): array
    {
        $document = self::DOCUMENTS[$resource] ?? null;
        if ($document === null) {
            throw new InvalidArgumentException(sprintf('Unknown API document: %s', $resource));
        }
        $payload = $this->artifacts->document($document);
        if ($resource === 'status') {
            foreach (['standard_family', 'protocol'] as $field) {
                if (isset($payload[$field]) && is_string($payload[$field])) $payload[$field] = \Uaix\Support\InteroperabilityFoundation::brand($payload[$field]);
            }
            $payload['booted_at'] = $this->clock->now()->format(DATE_ATOM);
            $payload['php_version'] = PHP_VERSION;
            $payload['environment'] = 'production';
        }

        if (in_array($resource, ['status','discovery'], true)) {
            $payload['current_terminology'] = ['AI'=>'Advanced Intelligence','UAIX'=>\Uaix\Support\InteroperabilityFoundation::NAME,'UAI'=>'Universal Advanced Intelligence'];
            $payload['safe_url_interaction_draft'] = \Uaix\Support\InteroperabilityFoundation::transitionAdvisory();
        $payload['capability_definition_draft'] = \Uaix\Support\InteroperabilityFoundation::capabilityAdvisory();
        }
        return $this->proposals === null ? $payload : $this->proposalOverlay($resource, $payload);
    }

    /** @return array<string, mixed>|null */
    public function detail(string $resource, string $identifier): ?array
    {
        return match ($resource) {
            'schemas' => $this->artifacts->schema($identifier),
            'examples' => $this->artifacts->example($identifier),
            'registry' => $this->artifacts->registryEntry($identifier),
            default => null,
        };
    }

    /** @return array<string, mixed> */
    public function namespaceIndex(string $namespace): array
    {
        $namespace = strtolower($namespace);
        if (!in_array($namespace, self::NAMESPACES, true)) {
            throw new InvalidArgumentException('Unsupported UAIX API namespace.');
        }
        $base = sprintf('https://uaix.org/wp-json/%s/v1', $namespace);
        $routes = [];
        foreach ($this->routeMethods() as $route => $methods) {
            $routes[$base . ($route === '' ? '' : '/' . $route)] = [
                'namespace' => $namespace . '/v1',
                'methods' => $methods,
            ];
        }

        return [
            'namespace' => $namespace . '/v1',
            'canonical_namespace' => 'uaix/v1',
            'compatibility_alias' => $namespace === 'uai',
            'routes' => $routes,
        ];
    }

    /** @return array<string, list<string>> */
    public function routeMethods(): array
    {
        $routes = [
            '' => ['GET'],
            'catalog' => ['GET'],
            'discovery' => ['GET'],
            'status' => ['GET'],
            'modules' => ['GET'],
            'schemas' => ['GET'],
            'schemas/{identifier}' => ['GET'],
            'registry' => ['GET'],
            'registry/{identifier}' => ['GET'],
            'field-registry' => ['GET'],
            'transport-bindings' => ['GET'],
            'trust-channels' => ['GET'],
            'conformance-levels' => ['GET'],
            'error-registry' => ['GET'],
            'examples' => ['GET'],
            'examples/{identifier}' => ['GET'],
            'validate' => ['POST'],
            'adoption-kit' => ['GET'],
            'mock-exchange' => ['GET', 'POST'],
            'openapi' => ['GET'],
            'openapi.json' => ['GET'],
            'conformance-pack' => ['GET'],
            'roadmap' => ['GET'],
            'events' => ['POST'],
        ];
        if ($this->proposals !== null) {
            $routes['architecture-proposals'] = ['GET'];
            $routes['architecture-proposals/{identifier}'] = ['GET'];
        }

        return $routes;
    }

    /**
     * @param array<string, mixed> $payload
     * @return array<string, mixed>
     */
    private function proposalOverlay(string $resource, array $payload): array
    {
        $base = 'https://uaix.org/wp-json/uaix/v1/architecture-proposals';
        $links = ['status' => 'PROPOSED', 'catalog_url' => $base,
            'public_page_url' => 'https://uaix.org/en-us/specification/architecture-proposals/',
            'conformance_pack_url' => $base . '/architecture-conformance-pack',
            'boundary' => 'Separate proposals and local references; current schemas and profile counts retained.'];
        if ($resource === 'catalog') {
            $payload['routes'] = [
                ...Json::objectOrEmpty($payload['routes'] ?? null), 'architecture_proposals' => $base,
            ];
            $payload['public_pages'] = [...Json::objectOrEmpty($payload['public_pages'] ?? null),
                'architecture_proposals' => $links['public_page_url']];
            $payload['architecture_proposals'] = $links;
        } elseif ($resource === 'discovery') {
            $payload['architecture_proposals'] = $links;
        } elseif ($resource === 'conformance-pack') {
            $payload['proposal_reference'] = [...$links, 'status' => 'EXPERIMENTAL/REFERENCE'];
        } elseif (in_array($resource, ['openapi', 'openapi.json'], true)) {
            $components = Json::objectOrEmpty($payload['components'] ?? null);
            $schemas = Json::objectOrEmpty($components['schemas'] ?? null);
            $validation = Json::objectOrEmpty($schemas['ValidationRequest'] ?? null);
            $properties = Json::objectOrEmpty($validation['properties'] ?? null);
            $properties['validation_scope'] = [
                'type' => 'string', 'enum' => ['current-contract', 'syntax-schema'], 'default' => 'current-contract',
                'description' => 'Schema inspection separates policy findings and does not issue a conformance record.',
            ];
            $validation['properties'] = $properties;
            $schemas['ValidationRequest'] = $validation;
            $components['schemas'] = $schemas;
            $payload['components'] = $components;
            $paths = Json::objectOrEmpty($payload['paths'] ?? null);
            foreach (['/architecture-proposals', '/architecture-proposals/{identifier}'] as $route) {
                $operation = ['summary' => 'Read separately labeled proposal artifacts',
                    'responses' => ['200' => ['description' => 'Proposal catalog or exact JSON source bytes'],
                        '304' => ['description' => 'Unchanged representation'],
                        '404' => ['description' => 'Artifact not allowlisted']]];
                if (str_contains($route, '{identifier}')) {
                    $operation['parameters'] = [['name' => 'identifier', 'in' => 'path', 'required' => true,
                        'schema' => ['type' => 'string', 'pattern' => '^[a-z0-9][a-z0-9-]{0,127}$']]];
                }
                $paths[$route] = ['get' => $operation, 'head' => $operation];
            }
            $payload['paths'] = $paths;
        }

        return $payload;
    }

    /**
     * @param array<string, mixed> $payload
     * @return array<string, mixed>
     */
    public function acknowledgeEvent(string $name, array $payload): array
    {
        $name = strtolower(trim((string) preg_replace('/[^a-zA-Z0-9_-]+/', '-', $name), '-'));
        if ($name === '') {
            throw new ApiProblemException(
                400,
                'UAIX_EVENT_NAME_REQUIRED',
                'validation',
                'Event name required',
                'The privacy-bounded event acknowledgement requires a non-empty name.'
            );
        }

        return [
            'name' => substr($name, 0, 64),
            'payload' => $this->redactEventPayload($payload),
            'occurredAt' => $this->clock->now()->format(DATE_ATOM),
            'source' => 'uaix-native-api',
            'persisted' => false,
        ];
    }

    /**
     * @param array<string, mixed> $payload
     * @return array<string, mixed>
     */
    private function redactEventPayload(array $payload): array
    {
        foreach ($payload as $key => $value) {
            if (preg_match('/(?:authorization|cookie|credential|password|secret|token|api[_-]?key)/i', $key) === 1) {
                $payload[$key] = '[redacted]';
                continue;
            }
            $object = \Uaix\Support\Json::object($value);
            if ($object !== null) {
                $payload[$key] = $this->redactEventPayload($object);
            }
        }

        return $payload;
    }
}
