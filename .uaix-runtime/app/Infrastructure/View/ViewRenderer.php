<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\View;

use Uaix\Exception\PresentationException;

final class ViewRenderer
{
    public function __construct(private readonly string $viewDirectory)
    {
    }

    /** @param array<string, mixed> $context */
    public function render(string $view, array $context = []): string
    {
        if (preg_match('/^[A-Za-z0-9_\/-]+\.php$/D', $view) !== 1 || str_contains($view, '..')) {
            throw new PresentationException('Invalid view name.');
        }
        $path = $this->viewDirectory . '/' . $view;
        if (!is_file($path)) {
            throw new PresentationException(sprintf('View not found: %s', $view));
        }

        $renderer = $this;
        $include = static function () use ($path, $context, $renderer): void {
            extract($context, EXTR_SKIP);
            require $path;
        };

        ob_start();
        try {
            $include();
            $output = ob_get_contents();
        } finally {
            ob_end_clean();
        }

        if ($output === false) {
            throw new PresentationException(sprintf('Unable to render view: %s', $view));
        }

        return $output;
    }
}
