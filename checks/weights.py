#!/usr/bin/env python3
"""Exact fibre test for the degree-(6,4,3) substitutions in examples.tex.

Polynomials are coefficient lists in ascending order, over the indicated prime
field. Counts refer to distinct roots over its algebraic closure.
"""
from math import prod


def trim(f, p):
    f = [a % p for a in f]
    while f and f[-1] == 0:
        f.pop()
    return f


def derivative(f, p):
    return trim([i * f[i] for i in range(1, len(f))], p)


def gcd(f, g, p):
    f, g = trim(f, p), trim(g, p)
    while g:
        r = f[:]
        while r and len(r) >= len(g):
            shift = len(r) - len(g)
            c = r[-1] * pow(g[-1], -1, p) % p
            for i, a in enumerate(g):
                r[i + shift] = (r[i + shift] - c * a) % p
            r = trim(r, p)
        f, g = g, r
    return trim([a * pow(f[-1], -1, p) for a in f], p) if f else []


def fibre(j, p, repaired, target):
    f = [0] * (j + 1)
    f[0], f[j] = -target, 1
    if repaired and j % p == 0:
        f[1] = 1
    return trim(f, p)


def distinct_roots(f, p):
    """Count when repeated Frobenius roots leave a squarefree polynomial."""
    while not derivative(f, p):
        if len(f) <= 1:
            raise ValueError('A nonconstant polynomial is required')
        if any(a for i, a in enumerate(f) if i % p):
            raise RuntimeError('Invalid Frobenius root')
        f = f[::p]
    if len(gcd(f, derivative(f, p), p)) != 1:
        raise ValueError('Residual polynomial is outside this finite test')
    return len(f) - 1


def main():
    degrees = (6, 4, 3)
    expected_naive = {2: (3, 1, 3), 3: (2, 4, 1), 5: degrees}
    for p in (2, 3, 5):
        naive = tuple(distinct_roots(fibre(j, p, False, 1), p) for j in degrees)
        repaired = tuple(distinct_roots(fibre(j, p, True, 1), p) for j in degrees)
        if naive != expected_naive[p] or repaired != degrees:
            raise RuntimeError('Unexpected geometric fibre count')
        # The repaired map also has full fibres over zero in bad characteristic.
        for j in degrees:
            if j % p == 0:
                f = fibre(j, p, True, 0)
                if derivative(f, p) != [1] or distinct_roots(f, p) != j:
                    raise RuntimeError('The inseparable-degree repair failed')
        if p == 5 and any(fibre(j, p, False, 1) != fibre(j, p, True, 1)
                          for j in degrees):
            raise RuntimeError('Negative control changed')
        print(f'p={p} naive roots={naive}, product={prod(naive)}; '
              f'repaired roots={repaired}, product={prod(repaired)}')
    print('PASS: exact geometric fibre counts; p=5 is the negative control.')


if __name__ == '__main__':
    main()
