#!/usr/bin/env python3
"""Crack 128 Big Numbers: fastest Python factorer.

Reads one test case (N followed by N integers, each 2 <= X < 2**62) from
the file in MAKEFUN_INPUT_DIR (or /input), and writes one line per X with
its prime factors in non-decreasing order to MAKEFUN_OUTPUT_DIR (or
/output). Standard library only; deterministic (same bytes on every run).

Method, per number:
  1. Trial division by every prime below 1000. This clears smooth numbers
     and the small factor of most semiprimes almost for free.
  2. Deterministic Miller-Rabin for 64-bit integers (the seven bases
     2, 325, 9375, 28178, 450775, 9780504, 1795265022 decide every
     n < 2**64). A prime is then reported as-is, so Pollard's rho is
     never run on a prime.
  3. A perfect-square shortcut (math.isqrt): squares of large primes are
     the worst case for rho, and the shortcut disposes of them at once.
  4. Pollard's rho with Brent's cycle search, a gcd every 128 steps, and
     a per-number seeded RNG, so the run is fully deterministic.

The whole run is single-threaded and allocation-light: the 0.75 s cap
per test is dominated by Python's own start-up, not by the factoring.
"""

import os
import sys
from math import gcd, isqrt
from random import Random

# ---------------------------------------------------------------- sieve

def _sieve(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, v in enumerate(sieve) if v]


SMALL_PRIMES = _sieve(1000)

# Bases that deterministically decide primality for every n < 2**64.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2**64 (n > 1000, no small factor)."""
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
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
    """One non-trivial factor of odd composite n, via Brent's rho."""
    rng = Random(n)
    while True:
        y = rng.randrange(1, n)
        c = rng.randrange(1, n)
        m = 128
        g = 1
        r = 1
        q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(m if m < r - k else r - k):
                    y = (y * y + c) % n
                    # Sign is irrelevant to the gcd; skip abs().
                    q = (q * (x - y)) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            # Batch gcd swallowed the factor; walk back one step at a time.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                continue  # unlucky parameters; retry with fresh ones
        return g


def _factor(n, out):
    """Append the prime factors of n to out (any order; caller sorts)."""
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        for p in SMALL_PRIMES:
            if p * p > m:
                out.append(m)
                m = 1
                break
            while m % p == 0:
                out.append(p)
                m //= p
            if m == 1:
                break
        if m == 1:
            continue
        if _is_prime(m):
            out.append(m)
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        d = _rho(m)
        stack.append(d)
        stack.append(m // d)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n = nums[0]
    xs = nums[1 : 1 + n]
    lines = []
    cache = {}
    for x in xs:
        facs = cache.get(x)
        if facs is None:
            facs = []
            _factor(x, facs)
            facs.sort()
            cache[x] = facs
        lines.append(" ".join(map(str, facs)))
    return "\n".join(lines) + ("\n" if lines else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(in_dir):
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
        if not names:
            return
        with open(os.path.join(in_dir, names[0]), "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        out_name = names[0][:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as fh:
            fh.write(result)
    else:
        # Local convenience only: graders always mount /input.
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
