"""Exact finite comparisons for Sections 1, 2, 6, 7 and 9."""

from math import comb, isqrt, prod


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def threshold(s):
    return (1 << ((s + 47) // 48)) - 2


def comparisons():
    for label, old, expected in (
        ("linear", lambda s: 2*s - 4, 433),
        ("quadratic", lambda s: s//2 * (s-2), 865),
    ):
        first = next(s for s in range(7, 5001) if threshold(s) > old(s))
        require(first == expected, (label, first))
        print(label, first, "old", old(first), "new", threshold(first))
    for s in range(7, 5001):
        t = max(2*s - 4, threshold(s))
        require(t - 1 < 1 << (s-2), ("configuration", s))
        require(t + 2 <= max(2*s - 2, 1 << ((s + 47)//48)), ("marks", s))


def degree_cases():
    for m in range(3, 513):
        for drop in range(2*m + 1):
            delta = 2*m - drop
            bound = drop + 2 + 12*delta + 7*(2*m)
            require(bound <= 2 + 38*m <= 48*m, ("large image", m, drop))
        if m < 9:
            require(2*(48*m+1) - 2 >= 1 << (m+1), ("bootstrap", m))
            continue
        first = 38*m
        positions = 36*m
        h = m//8 + 1
        require(first + m < 48*m and positions <= first - 2*m, ("descent", m))
        require(positions > 3*h and 8*positions > 256*(m+1), ("ratio", m))
        require(comb(positions, h) > 1 << (m+1), ("words", m))
        require(48*m - 2*m > positions, ("positions", m))
        require(10 + 95*m < 96*m + 2, ("unrounded bound", m))
        gap = 2*m + h - 1
        bound = 3*m + 3 + 2 + 12*gap + 19*m
        require(bound <= 48*m, ("small image", m))
    print("degree branches: M = 3..512, asymmetric words from M = 9")


def least_degree(i, t):
    lo, hi = 3, t
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if comb(i + mid, i) >= t:
            hi = mid
        else:
            lo = mid
    return hi


def construction(s, symmetric):
    t = (12 if symmetric else 2) * s*s
    u = isqrt(6*t//s - 1) + 1
    v = isqrt(isqrt(24*t - 1)) + 1
    w = (2 if symmetric else 1)*u + v
    p = (s + 15)//16 if symmetric else 0
    r = (s + 3)//4 if symmetric else 0
    b = (2 if symmetric else 1)*s + p - r
    require(p <= r and b - p >= s and 2*(b+r)**2 <= t, ("cut", s))
    # For i >= v the terminal degree is four.
    require(comb(v+4, 4) >= t, ("end", s))
    terminal = prod(least_degree(i, t) for i in range(1, v)) * 4**(w-v+1)
    require(terminal <= (1 << (2*w+3*v))*t*t, ("terminal", s))
    if symmetric:
        require((b+r+w)*s + s + s*s < t, ("union", s))
        # Divide the width by 4^s and take sixteenth powers.
        lhs = ((1 << (p+w)) * 3**r * 5**p * terminal)**16 * 16**s
        rhs = (2**r * 6**p)**16 * 135**s * (1 << isqrt((16*84)**2*s))
    else:
        lhs = (1 << w) * terminal
        rhs = 1 << isqrt(40**2*s)
    require(lhs <= rhs, ("width", symmetric, s))


if __name__ == "__main__":
    comparisons()
    degree_cases()
    for dimension in (*range(400, 901), 10000):
        for both in (False, True):
            construction(dimension, both)
    print("both widths: s = 400..900, 10000")
