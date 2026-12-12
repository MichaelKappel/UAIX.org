<?php

declare(strict_types=1);

use Uaix\Support\Environment;
use Uaix\Domain\Locale\LocaleCatalog;
use Uaix\Support\SafeNativeCall;
use Uaix\Support\ReleaseIdentity;

$root = dirname(__DIR__);
$origin = rtrim(Environment::string('APP_ORIGIN', 'https://uaix.org'), '/');
$environment = Environment::string('APP_ENV', 'production');
$localeCatalog = LocaleCatalog::load($root . '/config/locales.json');
$defaultLocale = $localeCatalog->defaultLocale();
$apiRateLimitFile = Environment::string('API_RATE_LIMIT_FILE');
if ($apiRateLimitFile === '') {
    $apiRateLimitFile = $root . '/var/cache/api-rate-limit.json';
}
$publicDirectory = $root . '/public';
if (defined('UAIX_PUBLIC_DIRECTORY')) {
    $configuredPublicDirectory = constant('UAIX_PUBLIC_DIRECTORY');
    if (!is_string($configuredPublicDirectory) || trim($configuredPublicDirectory) === '') {
        throw new RuntimeException('UAIX_PUBLIC_DIRECTORY must be a non-empty string.');
    }

    $configuredPublicDirectory = rtrim($configuredPublicDirectory, '/\\');
    $isAbsolutePublicDirectory = str_starts_with($configuredPublicDirectory, '/')
        || str_starts_with($configuredPublicDirectory, '\\')
        || preg_match('/^[A-Za-z]:[\\\\\/]/', $configuredPublicDirectory) === 1;
    $resolvedPublicDirectory = realpath($configuredPublicDirectory);
    if (!$isAbsolutePublicDirectory || $resolvedPublicDirectory === false || !is_dir($resolvedPublicDirectory)) {
        throw new RuntimeException('UAIX_PUBLIC_DIRECTORY must name an absolute existing directory.');
    }

    $publicDirectory = $resolvedPublicDirectory;
}

$navigationAssetHash = SafeNativeCall::fileHash('sha256', $publicDirectory . '/assets/js/navigation.js');
if ($navigationAssetHash === false) {
    throw new RuntimeException('Unable to fingerprint the navigation asset.');
}
$siteStyleHash = SafeNativeCall::fileHash('sha256', $publicDirectory . '/assets/css/site.css');
if ($siteStyleHash === false) {
    throw new RuntimeException('Unable to fingerprint the site stylesheet.');
}

return [
    'name' => 'UAIX',
    'environment' => $environment,
    'debug' => Environment::boolean('APP_DEBUG', false),
    'log_level' => Environment::string('APP_LOG_LEVEL', 'info'),
    'origin' => $origin,
    'release_id' => Environment::string('APP_RELEASE_ID', 'unassigned'),
    'source_revision' => Environment::string('APP_SOURCE_REVISION', 'unassigned'),
    'image_digest' => Environment::string('APP_IMAGE_DIGEST', 'unassigned'),
    'build_timestamp' => Environment::string('APP_BUILD_TIMESTAMP', 'unassigned'),
    'root' => $root,
    'content_file' => $root . '/content/' . $defaultLocale['tag'] . '/content.json',
    'content_runtime_directory' => $root . '/content/runtime',
    'locale_directory' => $root . '/content/locales',
    'navigation_file' => $root . '/data/navigation/navigation.json',
    'view_directory' => $root . '/resources/views',
    'api_data_directory' => $root . '/data/api',
    'public_directory' => $publicDirectory,
    'navigation_asset_version' => substr($navigationAssetHash, 0, 16),
    'site_style_version' => substr($siteStyleHash, 0, 16),
    'trusted_proxies' => Environment::commaSeparated('APP_TRUSTED_PROXIES'),
    'api_rate_limit' => max(1, (int) Environment::string('API_RATE_LIMIT', '120')),
    'api_rate_window_seconds' => max(1, (int) Environment::string('API_RATE_WINDOW_SECONDS', '300')),
    'api_rate_limit_file' => $apiRateLimitFile,
    'version' => '3.198.0',
    ...ReleaseIdentity::load($publicDirectory, defined('UAIX_PUBLIC_DIRECTORY') ? $root . '/config/release-identity.json' : null),
    'package_identity_required' => defined('UAIX_PUBLIC_DIRECTORY'),
    'standard' => 'UAI-1 v1.0',
    'attribution' => 'Michael Kappel and the UAIX contributors',
    'locales' => $localeCatalog->locales(),
    'locale_compatibility_aliases' => $localeCatalog->compatibilityAliases(),
];
