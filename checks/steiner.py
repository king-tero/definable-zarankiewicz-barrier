"""Check the six-point closure calculation of Section 3.3 on a Steiner system."""

from itertools import combinations
from math import comb


def design():
    # Candidates from the extended binary Golay code. Verify the design directly.
    generator = sum(1 << i for i in (0, 1, 5, 6, 7, 9, 11))
    blocks = {}
    for message in range(1 << 12):
        word = 0
        for i in range(12):
            if (message >> i) & 1:
                word ^= generator << i
        word |= (word.bit_count() & 1) << 23
        if word.bit_count() != 8:
            continue
        points = [i for i in range(24) if (word >> i) & 1]
        for five in combinations(points, 5):
            key = sum(1 << i for i in five)
            if key in blocks:
                raise ValueError("five points in two octads")
            blocks[key] = word
    if len(blocks) != comb(24, 5):
        raise ValueError("missing five-point set")
    return blocks


def main():
    blocks = design()
    print("Five-point sets:", len(blocks), "octads:", len(set(blocks.values())))
    independent = 0
    for six in combinations(range(24), 6):
        a, b, c, x, y, z = (1 << i for i in six)
        anchors = a | b | c
        line = blocks[anchors | x | y] ^ anchors
        if z & line:
            continue
        independent += 1
        covered = z
        while line:
            point = line & -line
            line ^= point
            join = blocks[anchors | point | z] ^ anchors
            if join.bit_count() != 5 or join & covered != z:
                raise ValueError(("incorrect join", six, point))
            covered |= join
        if covered.bit_count() != 21 or covered & anchors:
            raise ValueError(("incomplete closure", six))
    if independent != comb(24, 6) - len(set(blocks.values())) * comb(8, 6):
        raise ValueError("wrong number of independent sets")
    print("Independent six-sets:", independent)
    print("Using the first three anchors in increasing order, all closures have size 24.")


if __name__ == "__main__":
    main()
