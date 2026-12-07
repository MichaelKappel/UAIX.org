<?php

declare(strict_types=1);

namespace Uaix\Http;

use Closure;

final class Router
{
    /** @var list<Route> */
    private array $routes = [];

    /**
     * @param HttpMethod|string|list<HttpMethod|string> $methods
     * @param Closure(Request, array<string, string>): Response $handler
     * @param array<string, string> $constraints
     */
    public function add(
        HttpMethod|string|array $methods,
        string $pattern,
        Closure $handler,
        array $constraints = [],
        string $name = ''
    ): self {
        $this->routes[] = new Route($methods, $pattern, $handler, $constraints, $name);

        return $this;
    }

    public function dispatch(Request $request): Response
    {
        $allowedMethods = [];
        foreach ($this->routes as $route) {
            $parameters = $route->match($request->path());
            if ($parameters === null) {
                continue;
            }
            if ($route->allows($request->method())) {
                $response = $route->run(
                    $request->withAttribute('route_name', $route->name()),
                    $parameters
                );

                return $request->method() === 'HEAD' ? $response->withoutBody() : $response;
            }
            $allowedMethods = [...$allowedMethods, ...$route->methods()];
        }

        if ($allowedMethods !== []) {
            $allowedMethods = array_values(array_unique($allowedMethods));
            if (in_array('GET', $allowedMethods, true)) {
                $allowedMethods[] = 'HEAD';
            }
            sort($allowedMethods);

            return Response::problem(
                405,
                'Method Not Allowed',
                'The requested resource does not support this HTTP method.',
                extensions: ['instance' => $request->path()],
                headers: ['Allow' => implode(', ', array_unique($allowedMethods))]
            );
        }

        return Response::problem(
            404,
            'Not Found',
            'The requested UAIX resource was not found.',
            extensions: ['instance' => $request->path()]
        );
    }
}
