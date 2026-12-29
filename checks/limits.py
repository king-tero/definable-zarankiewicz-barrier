#!/usr/bin/env python3
"""Formal Laurent-coordinate illustrations, not a proof of the limit lemma."""
from itertools import combinations
from math import comb
import json


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def clean(terms, p):
    return {e: c % p for e, c in terms.items() if c % p}


def sub(a, b, p):
    return clean({e: a.get(e, 0) - b.get(e, 0) for e in a.keys() | b.keys()}, p)


def mul(a, b, p):
    terms = {}
    for i, x in a.items():
        for j, y in b.items():
            terms[i + j] = terms.get(i + j, 0) + x * y
    return clean(terms, p)


def shift(a, n):
    return {e + n: c for e, c in a.items()}


def minors(columns, p):
    a, b = columns
    return [sub(mul(a[i], b[j], p), mul(a[j], b[i], p), p)
            for i, j in combinations(range(4), 2)]


def example(p, f):
    n = p ** f
    m = n - 1
    one, zero, hm = {0: 1}, {}, {m: 1}
    # Coefficients of (t+h)^n-t^n-h^n in F_p[t,h].
    interior = {j: comb(n, j) % p for j in range(1, n) if comb(n, j) % p}
    require(not interior, f'Frobenius identity failed for p={p}, f={f}')
    increments = ({n: 1}, {1: 1})
    scaled_matrix = [shift(delta, -n) for delta in increments]
    raw = ([one, zero, scaled_matrix[0], zero],
           [zero, one, zero, scaled_matrix[1]])
    plucker = minors(raw, p)
    valuation = min(e for entry in plucker for e in entry)
    scaled = [shift(entry, -valuation) for entry in plucker]
    frame = ([one, zero, one, zero], [zero, hm, zero, one])
    require(valuation == -m and scaled == minors(frame, p), 'frame/minor mismatch')
    expected = [hm, zero, one, {m: p - 1}, zero, one]
    require(scaled == expected, 'unexpected scaled Plucker coefficients')
    special = [entry.get(0, 0) for entry in scaled]
    require(special == [0, 0, 1, 0, 0, 1], 'wrong formal special fibre')
    require(all(e >= 0 for entry in scaled for e in entry), 'pole after scaling')
    # The unit 14-minor gives rank two, with vertical vector e4 at h=0.
    require(scaled[2] == one and frame[1][1].get(0, 0) == 0, 'lost vertical line')
    finite = ([one, zero, one, zero], [zero, one, zero, one])
    naive = [entry.get(0, 0) for entry in minors(finite, p)]
    residual = sub(hm, one, p)
    require(naive != special and residual, 'naive finite graph was not rejected')
    # Wrong frame violates h^(n-1)*output_2=input_2 as a polynomial.
    require(residual == {m: 1, 0: p - 1}, 'wrong negative-control residual')
    print(json.dumps({'p': p, 'f': f, 'ramification': n,
                      'scaled_minors': scaled, 'special': special,
                      'naive_finite_graph': naive, 'wrong_frame_residual': residual},
                     sort_keys=True))


if __name__ == '__main__':
    print('Minor order 12,13,14,23,24,34. Terms map h-exponents to coefficients.')
    for prime in (2, 3, 5, 7, 11):
        for exponent in (1, 2):
            example(prime, exponent)
