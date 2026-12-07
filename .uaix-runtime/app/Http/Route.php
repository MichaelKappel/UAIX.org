<?php

declare(strict_types=1);

namespace Uaix\Http;

use Closure;
use InvalidArgumentException;

final class Route
{
    /** @var list<HttpMethod> */
    private array $methods;

    private string $regularExpression;

    /**
     * @param HttpMethod|string|list<HttpMethod|string> $methods
     * @param Closure(Request, array<string, string>): Response $handler
     * @param array<string, string> $constraints
     */
    public function __construct(
        HttpMethod|string|array $methods,
        private readonly string $pattern,
        private readonly Closure $handler,
        array $constraints = [],
        private readonly string $name = ''
    ) {
        $methodList = is_array($methods) ? $methods : [$methods];
        $normalizedMethods = [];
        foreach ($methodList as $method) {
            $normalized = $method instanceof HttpMethod ? $method : HttpMethod::fromInput($method);
            $normalizedMethods[$normalized->value] = $normalized;
        }
        $this->methods = array_values($normalizedMethods);
        if ($this->methods === []) {
            throw new InvalidArgumentException('A route must allow at least one HTTP method.');
        }
        $this->regularExpression = $this->compile($pattern, $constraints);
    }

    public function name(): string
    {
        return $this->name;
    }

    /** @return list<string> */
    public function methods(): array
    {
        return array_map(static fn (HttpMethod $method): string => $method->value, $this->methods);
    }

    public function allows(string $method): bool
    {
        $candidate = HttpMethod::tryFrom(strtoupper(trim($method)));

        if ($candidate === null) {
            return false;
        }

        return in_array($candidate, $this->methods, true)
            || ($candidate === HttpMethod::Head && in_array(HttpMethod::Get, $this->methods, true));
    }

    /** @return array<string, string>|null */
    public function match(string $path): ?array
    {
        if (preg_match($this->regularExpression, $path, $matches) !== 1) {
            return null;
        }

        $parameters = [];
        foreach ($matches as $key => $value) {
            if (is_string($key)) {
                $parameters[$key] = rawurldecode((string) $value);
            }
        }

        return $parameters;
    }

    /** @param array<string, string> $parameters */
    public function run(Request $request, array $parameters): Response
    {
        return ($this->handler)($request, $parameters);
    }

    /** @param array<string, string> $constraints */
    private function compile(string $pattern, array $constraints): string
    {
        if (!str_starts_with($pattern, '/')) {
            throw new InvalidArgumentException('Route patterns must start with a slash.');
        }

        $offset = 0;
        $expression = '';
        preg_match_all('/\{([A-Za-z_][A-Za-z0-9_]*)(\*)?\}/', $pattern, $matches, PREG_OFFSET_CAPTURE);
        foreach ($matches[0] as $index => [$token, $position]) {
            $expression .= preg_quote(substr($pattern, $offset, $position - $offset), '~');
            $parameter = $matches[1][$index][0];
            $catchAll = $matches[2][$index][0] === '*';
            $constraint = $constraints[$parameter] ?? ($catchAll ? '.*' : '[^/]+');
            if (str_contains($constraint, '~')) {
                throw new InvalidArgumentException('Route constraints may not contain the regex delimiter.');
            }
            $expression .= sprintf('(?P<%s>%s)', $parameter, $constraint);
            $offset = $position + strlen($token);
        }
        $expression .= preg_quote(substr($pattern, $offset), '~');

        return '~^' . $expression . '$~uD';
    }
}
