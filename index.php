<?php

declare(strict_types=1);

// phpcs:disable PSR1.Files.SideEffects.FoundWithSymbols -- executable front controller

use Uaix\Application;
use Uaix\Http\Request;

// This entry point is packaged at the document root. Application source and
// writable state stay below the server-denied .uaix-runtime directory.
define('UAIX_PUBLIC_DIRECTORY', __DIR__);

header_remove('X-Powered-By');

if (in_array(parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), ['/api/mcp','/api/mcp/setup'], true)) {
    require_once __DIR__ . '/.uaix-runtime/bootstrap/autoload.php';
    \Uaix\Http\PublicMcp::serve(__DIR__, parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH)==='/api/mcp/setup');
}

if (parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH) === '/api/ag-ui/v1/run') {
    require_once __DIR__ . '/.uaix-runtime/bootstrap/autoload.php';
    \Uaix\Http\PublicAnswerAgent::serve(__DIR__);
}

$application = require __DIR__ . '/.uaix-runtime/bootstrap/app.php';
if (!$application instanceof Application) {
    throw new RuntimeException('Application bootstrap did not return the native application.');
}
$request = Request::fromGlobals();
$application->handle($request)->send($request->method());
