<?php

declare(strict_types=1);

namespace Uaix\Support;

use RuntimeException;

/** Content-bound cache identity for trusted, local JS/CSS paths. */
final class PublicAssetVersion
{
    public static function url(string $publicRoot, string $path): string
    {
        if (preg_match('~\A/assets/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]+\.(?:js|css)\z~D', $path) !== 1) {
            throw new RuntimeException('Invalid public asset path.');
        }
        $hash = SafeNativeCall::fileHash('sha256', $publicRoot . $path);
        if ($hash === false) {
            throw new RuntimeException('Unable to fingerprint a required public asset.');
        }
        return $path . '?v=' . substr($hash, 0, 16);
    }
}
