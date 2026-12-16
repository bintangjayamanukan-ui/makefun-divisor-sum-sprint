"""Divisor Sum Sprint: sigma(X) for up to 128 integers below 2^62.

Reads the single /input/<id>.in file (N, then N integers) and writes
/output/<id>.out with one divisor sum per line.  The input/output
directories can be overridden with MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR for local testing; they default to /input and
/output as the grader expects.

Method, fastest first for the common cases:
  * one gcd against the primorial 47# strips every prime factor
    up to 47 (far cheaper than trial-dividing by each of them);
  * perfect squares and cubes are recognised with isqrt / cbrt, so
    p^2 and p^3 never reach Pollard's rho;
  * deterministic Miller-Rabin (few bases for small n, the known
    seven-base set that decides every n < 2^64 for large n);
  * Pollard's rho with Brent's cycle search and batched gcd,
    retrying other polynomials x^2 + c when a cycle closes
    without splitting n.
"""

import os
from math import cbrt, gcd, isqrt

SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
PRIMORIAL = 614889782588491410  # product of the primes up to 47

# Testing these seven bases decides primality for every n < 2^64.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic Miller-Rabin; n has no prime factor <= 47."""
    if n < 2809:  # 53^2: nothing left that could divide n
        return True
    if n < 4759123141:
        bases = (2, 7, 61)
    elif n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        bases = MR_BASES
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n.

    Tries polynomials x^2 + c for c = 1, 2, 3, ... until one splits
    n; a single constant can cycle without finding a factor.
    """
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r:
                ys = y
                m = r - k
                if m > 128:
                    m = 128
                for _ in range(m):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                if g != 1:
                    break
                k += 128
            r <<= 1
        if g == n:
            # The batch overshot: replay it one step at a time.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor_into(n, factors, scale=1):
    """Add the prime factorisation of n (no factor <= 47) to `factors`.

    `scale` multiplies every exponent, for perfect powers.
    """
    r = isqrt(n)
    if r * r == n:
        factor_into(r, factors, scale * 2)
        return
    r = int(cbrt(n) + 0.5)
    if r * r * r == n:
        factor_into(r, factors, scale * 3)
        return
    if is_prime(n):
        factors[n] = factors.get(n, 0) + scale
        return
    d = pollard_brent(n)
    factor_into(d, factors, scale)
    factor_into(n // d, factors, scale)


def sigma(x):
    """Sum of all positive divisors of x."""
    factors = {}
    n = x
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in SMALL_PRIMES:
            if g % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                factors[p] = e
        if n == 1:
            return _sigma_from(factors)
    factor_into(n, factors)
    return _sigma_from(factors)


def _sigma_from(factors):
    result = 1
    for p, e in factors.items():
        result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    count = int(data[0])
    cache = {}
    lines = []
    for token in data[1:1 + count]:
        x = int(token)
        value = cache.get(x)
        if value is None:
            value = sigma(x)
            cache[x] = value
        lines.append(str(value))
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
