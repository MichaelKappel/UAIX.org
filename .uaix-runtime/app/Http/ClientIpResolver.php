<?php

declare(strict_types=1);

namespace Uaix\Http;

final class ClientIpResolver
{
    /** @param list<string> $trustedProxies */
    public function __construct(private readonly array $trustedProxies = [])
    {
    }

    public function resolve(Request $request): string
    {
        $remote = $this->validIp($request->remoteAddress()) ?? '0.0.0.0';
        if (!$this->trusted($remote)) {
            return $remote;
        }
        $forwarded = $request->header('x-forwarded-for', '') ?? '';
        // Walk from the trusted edge inward. The leftmost value can be supplied by
        // an untrusted client unless every intermediary is known to overwrite it.
        foreach (array_reverse(explode(',', $forwarded)) as $candidate) {
            $candidate = $this->validIp(trim($candidate));
            if ($candidate !== null && !$this->trusted($candidate)) {
                return $candidate;
            }
        }

        return $remote;
    }

    private function trusted(string $address): bool
    {
        foreach ($this->trustedProxies as $trusted) {
            $trusted = trim($trusted);
            if ($trusted === $address || ($trusted !== '' && $this->matchesCidr($address, $trusted))) {
                return true;
            }
        }

        return false;
    }

    private function validIp(string $candidate): ?string
    {
        return filter_var($candidate, FILTER_VALIDATE_IP) !== false ? $candidate : null;
    }

    private function matchesCidr(string $address, string $cidr): bool
    {
        if (!str_contains($cidr, '/')) {
            return false;
        }
        [$network, $prefix] = explode('/', $cidr, 2);
        if (!ctype_digit($prefix)) {
            return false;
        }
        if (
            filter_var($address, FILTER_VALIDATE_IP) === false
            || filter_var($network, FILTER_VALIDATE_IP) === false
        ) {
            return false;
        }
        $addressBytes = inet_pton($address);
        $networkBytes = inet_pton($network);
        if ($addressBytes === false || $networkBytes === false || strlen($addressBytes) !== strlen($networkBytes)) {
            return false;
        }
        $bits = (int) $prefix;
        $maximumBits = strlen($addressBytes) * 8;
        if ($bits < 0 || $bits > $maximumBits) {
            return false;
        }
        $wholeBytes = intdiv($bits, 8);
        $remainingBits = $bits % 8;
        if ($wholeBytes > 0 && substr($addressBytes, 0, $wholeBytes) !== substr($networkBytes, 0, $wholeBytes)) {
            return false;
        }
        if ($remainingBits === 0) {
            return true;
        }
        $mask = (0xff << (8 - $remainingBits)) & 0xff;

        return (ord($addressBytes[$wholeBytes]) & $mask) === (ord($networkBytes[$wholeBytes]) & $mask);
    }
}
