<?php

declare(strict_types=1);

namespace Uaix\Support;

use Uaix\Exception\ArtifactException;

/** Root package identity is separate from protocol, application and deployment versions. */
final class ReleaseIdentity
{
    /** @return array{package_version: string, base_deployment: string, package_identity_status: string} */
    public static function load(string $publicDirectory, ?string $bindingPath = null): array
    {
        $unavailable = ['package_version' => '', 'base_deployment' => '', 'package_identity_status' => 'missing'];
        $path = $publicDirectory . '/uaix-release.json';
        if (!is_file($path)) {
            return $unavailable;
        }
        $unavailable['package_identity_status'] = 'invalid';
        // Bound the read and reject malformed metadata without guessing a version.
        $size = SafeNativeCall::fileSize($path);
        if ($size === false || $size < 2 || $size > 1048576) {
            return $unavailable;
        }
        try {
            $raw = SafeNativeCall::fileContents($path);
            if (!is_string($raw) || strlen($raw) !== $size) {
                return $unavailable;
            }
            $release = Json::decodeObject($raw, $path);
            // A root handoff must carry a small build-time binding to the exact
            // release JSON. A partially copied older file must not look healthy.
            if ($bindingPath !== null) {
                $bindingSize = SafeNativeCall::fileSize($bindingPath);
                if ($bindingSize === false || $bindingSize < 2 || $bindingSize > 4096) {
                    return $unavailable;
                }
                $binding = Json::readObject($bindingPath);
                $expected = $binding['release_sha256'] ?? null;
                if (($binding['schema'] ?? null) !== 'uaix.root-release-identity.v1'
                    || !is_string($expected) || preg_match('/\A[a-f0-9]{64}\z/D', $expected) !== 1
                    || !hash_equals($expected, hash('sha256', $raw))) {
                    return $unavailable;
                }
            }
        } catch (ArtifactException) {
            return $unavailable;
        }
        $package = Json::objectOrEmpty($release['privateHandoffPackage'] ?? null);
        $version = $package['version'] ?? null;
        $base = $release['deployment_version'] ?? null;
        if (!is_string($version) || preg_match('/\A(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\z/D', $version) !== 1
            || strlen($version) > 64
            || ($package['name'] ?? null) !== 'UAIX.org'
            || ($package['filename'] ?? null) !== 'UAIX.org-' . $version . '.zip'
            || !is_string($base) || strlen($base) > 64
            || preg_match('/\A[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]+\z/D', $base) !== 1) {
            return $unavailable;
        }
        return ['package_version' => $version, 'base_deployment' => $base, 'package_identity_status' => 'valid'];
    }
}
