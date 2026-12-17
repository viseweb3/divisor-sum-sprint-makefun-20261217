"""Divisor Sum Sprint: exact sigma(X) for up to 128 integers below 2^62.

Strategy: strip small factors by trial division, prove primality with a
deterministic Miller-Rabin test for 64-bit integers, and split stubborn
composites with Brent's variant of Pollard rho (batched gcd). Sigma is then
built multiplicatively from the prime factorisation.
"""
import os
from math import gcd

# Deterministic Miller-Rabin bases for n < 2^64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _small_primes(limit=1000):
    # Sieve once at import; trial-dividing by these 168 primes strips every
    # smooth factor before the expensive primality / rho machinery runs.
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, ok in enumerate(sieve) if ok]


_SMALL = _small_primes()


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    """Brent's Pollard rho; returns a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 128
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = (q * (x - y)) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def _factor(n, out):
    if n == 1:
        return
    if _is_prime(n):
        out.append(n)
        return
    d = _rho(n)
    _factor(d, out)
    _factor(n // d, out)


def sigma(x):
    if x == 1:
        return 1
    n = x
    counts = {}
    for p in _SMALL:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            counts[p] = e
            if n == 1:
                break
    if n > 1:
        if _is_prime(n):
            counts[n] = counts.get(n, 0) + 1
        else:
            facs = []
            _factor(n, facs)
            for p in facs:
                counts[p] = counts.get(p, 0) + 1
    total = 1
    for p, e in counts.items():
        # (p^(e+1) - 1) / (p - 1), computed exactly.
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def solve(data):
    nums = [int(t) for t in data.split()]
    if not nums:
        return ""
    count = nums[0]
    values = nums[1 : 1 + count]
    cache = {}  # repeated X values in one test are factored only once
    lines = []
    for v in values:
        ans = cache.get(v)
        if ans is None:
            ans = sigma(v)
            cache[v] = ans
        lines.append(str(ans))
    return "\n".join(lines) + ("\n" if lines else "")


def main():
    in_dir = "/input"
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "r", encoding="utf-8") as fh:
            data = fh.read()
        os.makedirs("/output", exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join("/output", out_name), "w", encoding="utf-8") as fh:
            fh.write(solve(data))
    else:
        import sys

        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
