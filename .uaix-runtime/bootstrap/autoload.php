<?php

declare(strict_types=1);

$root = dirname(__DIR__);
$composerAutoloader = $root . '/vendor/autoload.php';

if (is_file($composerAutoloader)) {
    require_once $composerAutoloader;
} else {
    spl_autoload_register(
        static function (string $class) use ($root): void {
            $prefix = 'Uaix\\';
            if (!str_starts_with($class, $prefix)) {
                return;
            }

            $relativeClass = substr($class, strlen($prefix));
            $file = $root . '/app/' . str_replace('\\', '/', $relativeClass) . '.php';
            if (is_file($file)) {
                require_once $file;
            }
        }
    );
}
