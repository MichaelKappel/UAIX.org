<?php

declare(strict_types=1);

namespace Uaix\Http\Controller;

use Uaix\Exception\ArtifactException;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Infrastructure\Tool\ToolViewService;

final class ToolController
{
    public function __construct(private readonly ToolViewService $tools)
    {
    }

    public function wizardPayload(Request $request): Response
    {
        if ($request->method() === 'OPTIONS') {
            return $this->wizardOptionsResponse();
        }

        return $this->wizardJsonResponse($request, $this->tools->wizardPayload());
    }

    public function wizardClientPayload(Request $request): Response
    {
        if ($request->method() === 'OPTIONS') {
            return $this->wizardOptionsResponse();
        }

        return $this->wizardJsonResponse($request, $this->tools->wizardClientPayload());
    }

    /** @param array<string, string> $parameters */
    public function wizardBundlePayload(Request $request, array $parameters): Response
    {
        if ($request->method() === 'OPTIONS') {
            return $this->wizardOptionsResponse();
        }
        $bundleId = $parameters['bundle'] ?? '';
        $payload = $this->tools->wizardBundlePayload($bundleId);
        if ($payload === null) {
            return Response::problem(
                404,
                'Wizard bundle not found',
                'The requested AI Memory Wizard bundle payload is not published.',
                headers: [
                    'Access-Control-Allow-Origin' => '*',
                    'Cache-Control' => 'no-store',
                    'X-Content-Type-Options' => 'nosniff',
                ]
            );
        }

        return $this->wizardJsonResponse($request, $payload);
    }

    /** @param array<string, mixed> $payload */
    private function wizardJsonResponse(Request $request, array $payload): Response
    {
        if ($request->method() === 'OPTIONS') {
            return $this->wizardOptionsResponse();
        }

        $response = Response::json($payload);
        $etag = '"' . hash('sha256', $response->body()) . '"';
        $headers = [
            'Access-Control-Allow-Origin' => '*',
            'Cache-Control' => 'public, max-age=300, stale-while-revalidate=86400',
            'ETag' => $etag,
            'Vary' => 'Accept-Encoding',
            'X-Content-Type-Options' => 'nosniff',
            'X-UAIX-API-Namespace' => str_contains($request->path(), '/wp-json/uai/v1/')
                ? 'uai/v1'
                : 'uaix/v1',
            'X-UAIX-Canonical-Namespace' => 'uaix/v1',
        ];
        if ($request->header('if-none-match') === $etag) {
            return new Response('', 304, $headers);
        }

        return $response->withHeaders($headers);
    }

    private function wizardOptionsResponse(): Response
    {
        return new Response('', 204, [
            'Allow' => 'GET, HEAD, OPTIONS',
            'Access-Control-Allow-Origin' => '*',
            'Access-Control-Allow-Methods' => 'GET, HEAD, OPTIONS',
            'Access-Control-Allow-Headers' => 'Content-Type',
            'Access-Control-Max-Age' => '300',
            'Cache-Control' => 'public, max-age=300',
            'X-Content-Type-Options' => 'nosniff',
        ]);
    }

    public function download(Request $request): Response
    {
        $artifact = $this->tools->download($request->path());
        if ($artifact === null) {
            throw new ArtifactException('A registered UAIX download route did not resolve to an artifact.');
        }

        $etag = '"' . $artifact['sha256'] . '"';
        $headers = [
            'Content-Type' => $artifact['mediaType'],
            'Content-Disposition' => 'attachment; filename="' . $artifact['filename'] . '"',
            'Content-Length' => (string) $artifact['bytes'],
            'Cache-Control' => 'no-store',
            'ETag' => $etag,
            'X-Content-Type-Options' => 'nosniff',
            'X-Robots-Tag' => 'noindex, nofollow',
        ];
        if ($request->header('if-none-match') === $etag) {
            return new Response('', 304, $headers);
        }

        return new Response($artifact['body'], 200, $headers);
    }
}
