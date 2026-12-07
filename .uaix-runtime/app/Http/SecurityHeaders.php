<?php

declare(strict_types=1);

namespace Uaix\Http;

final class SecurityHeaders
{
    /** @var array<string, string> */
    private const HEADERS = [
        'X-Content-Type-Options' => 'nosniff',
        'Referrer-Policy' => 'strict-origin-when-cross-origin',
        'Permissions-Policy' => 'accelerometer=(), browsing-topics=(), camera=(), geolocation=(), gyroscope=(), '
            . 'magnetometer=(), microphone=(), payment=(), usb=()',
        'X-Frame-Options' => 'SAMEORIGIN',
        'Strict-Transport-Security' => 'max-age=31536000; includeSubDomains',
        'Cross-Origin-Opener-Policy' => 'same-origin',
        'X-Permitted-Cross-Domain-Policies' => 'none',
    ];

    public function apply(Response $response, string $nonce): Response
    {
        $policy = "default-src 'self'; base-uri 'self'; frame-ancestors 'self'; "
            . "form-action 'self'; object-src 'none'; img-src 'self' data:; font-src 'self'; "
            . "style-src 'self'; script-src 'self' 'nonce-{$nonce}'; connect-src 'self'; "
            . "frame-src 'self' https://www.youtube-nocookie.com";

        return $response->withHeaders([
            ...self::HEADERS,
            'Content-Security-Policy' => $policy,
        ]);
    }
}
