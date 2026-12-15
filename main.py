#!/usr/bin/env python3
"""Fastest Python factorer for up to 128 integers below 2^62.

Pipeline per number: chunked primorial gcd strips every prime factor up
to 1000, a deterministic Miller-Rabin test (the seven bases proven for
all numbers below 2^64) settles primality, and Pollard-Brent with a
batched gcd splits what is left. Prime squares are caught with isqrt
before rho ever sees them.
"""

import os
from math import gcd, isqrt

# Primes up to 1000, grouped into chunks whose product stays below 2^62
# so one gcd per chunk tests the whole chunk at once.
def _chunks():
    sieve = bytearray(b"\x01") * 1001
    sieve[0:2] = b"\x00\x00"
    for i in range(2, 32):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    chunks = []
    primes = []
    product = 1
    for p in range(2, 1001):
        if not sieve[p]:
            continue
        if product * p >= 1 << 62:
            chunks.append((product, primes))
            primes = []
            product = 1
        primes.append(p)
        product *= p
    if primes:
        chunks.append((product, primes))
    return chunks


CHUNKS = _chunks()
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL_BASES = (2, 3, 5, 7, 11)  # proven below 2,152,302,898,747


def is_prime(n):
    """Deterministic for n < 2^64; n is odd and free of small factors."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in SMALL_BASES if n < 2152302898747 else BASES:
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


def brent(n):
    """Return a nontrivial factor of composite n (Pollard-Brent)."""
    # Deterministic seeds: same bytes out on every run.
    for c in (1, 2, 3, 5, 7, 11, 13, 17, 19, 23):
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                m = r - k
                if m > 128:
                    m = 128
                for _ in range(m):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
    return n


def split(n, out):
    """Append the prime factors of n (no factor <= 1000) to out."""
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        split(r, out)
        split(r, out)
        return
    if is_prime(n):
        out.append(n)
        return
    d = brent(n)
    split(d, out)
    split(n // d, out)


def factor(n):
    out = []
    for product, primes in CHUNKS:
        if n == 1:
            break
        if gcd(n, product) == 1:
            continue
        for p in primes:
            if p * p > n:
                break
            while n % p == 0:
                out.append(p)
                n //= p
            if n == 1:
                break
    if n > 1:
        rest = []
        split(n, rest)
        out.extend(rest)
        out.sort()
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in sorted(os.listdir(in_dir)):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    numbers = [int(tok) for tok in data[1:]]
    cache = {}
    lines = []
    for n in numbers:
        got = cache.get(n)
        if got is None:
            got = " ".join(map(str, factor(n)))
            cache[n] = got
        lines.append(got)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(lines))
        f.write("\n")


if __name__ == "__main__":
    main()
