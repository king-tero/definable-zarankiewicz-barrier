"""Quadratic restriction and its component hypothesis in Section 9.1."""

from itertools import combinations_with_replacement, product


# 0, 1, w, w+1 in F_4, with w^2 = w+1.
MUL = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))


def rank(rows):
    basis = {}
    for row in rows:
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in basis:
                inv = MUL[row[j]][row[j]]
                basis[j] = [MUL[inv][a] for a in row]
                break
            row = [a ^ MUL[row[j]][b] for a, b in zip(row, basis[j])]
    return len(basis)


def vanishes(form, rows):
    for row in rows:
        value = 0
        for j, x in enumerate(row):
            if form & (1 << j):
                value ^= x
        if value:
            return False
    return True


def check(pieces, expected):
    points = set().union(*pieces)
    dim = rank(points)
    dims = [rank(part) for part in pieces]
    rows = [[MUL[x][y] for x, y in combinations_with_replacement(point, 2)]
            for point in sorted(points)]
    r = rank(rows)
    # A homogeneous quadratic on a linear space over F_4 is detected by
    # evaluations there, since the degree in each variable is less than 4.
    count = sum(vanishes(f, rows) for f in range(1 << 10))
    if (dim, dims, r, count) != expected or 2*r < dim*(min(dims)+1):
        raise ValueError((dim, dims, r, count))
    print("Span:", dim, "component dimensions:", dims, "rank:", r,
          "vanishing binary forms:", count, "of 1024")


def main():
    planes = [{(x, y, MUL[a][x], MUL[a][y]) for x, y in product(range(4), repeat=2)}
              for a in (2, 3)]
    if {tuple(MUL[x][x] for x in p) for p in planes[0]} != planes[1]:
        raise ValueError("not conjugate")
    if any(any(p) and max(p) <= 1 for p in planes[0] | planes[1]):
        raise ValueError("unexpected nonzero rational point")
    check(planes, (4, [2, 2], 6, 16))
    space = {(x, y, z, 0) for x, y, z in product(range(4), repeat=3)}
    axis = {(0, 0, 0, z) for z in range(4)}
    check([space, axis], (4, [3, 1], 7, 8))
    print("The maximum component dimension would incorrectly require rank 8.")


if __name__ == "__main__":
    main()
