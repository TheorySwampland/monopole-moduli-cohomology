"""Exact finite checks for the worked examples. No geometric input is tested."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, gcd, prod


def partitions(n, maximum=None):
    if not n:
        yield ()
        return
    for a in range(min(n, maximum or n), 0, -1):
        for tail in partitions(n - a, a):
            yield (a, *tail)


def multiply(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        for j, d in enumerate(q):
            result[i + j] += c * d
    return result


@lru_cache(maxsize=None)
def character_average(n, twist):
    """Average det(1+xg) for the full permutation representation, by cycle type."""
    result = [F(0) for _ in range(n + 1)]
    for cycles in partitions(n):
        centralizer = prod(j**m * factorial(m) for j, m in Counter(cycles).items())
        sign = (-1)**(n - len(cycles))
        coefficient = F(sign if twist else 1, centralizer)
        polynomial = [1]
        for j in cycles:
            polynomial = multiply(polynomial, [1] + [0] * (j - 1) + [-(-1)**j])
        for b, value in enumerate(polynomial):
            result[b] += coefficient * value
    return result


def angular_check(bound):
    # Restriction to a Young subgroup for a collision with sizes "parts".
    # Delete one invariant line from the full permutation representation.
    count = 0
    for n in range(1, bound + 1):
        for parts in partitions(n):
            e = len(parts) - 1
            for twist in (False, True):
                product = [1]
                for j in parts:
                    product = multiply(product, character_average(j, twist))
                reduced = [product[0]]
                for c in product[1:-1]:
                    reduced.append(c - reduced[-1])
                assert reduced[-1] == product[-1]
                offset = n - len(parts) if twist else 0
                target = [comb(e, b - offset) if offset <= b <= offset + e else 0
                          for b in range(n)]
                assert reduced == target, (n, parts, twist)
                count += 1
    return count


def phase_check(bound):
    count = 0
    for k in range(2, bound + 1):
        for parts in partitions(k):
            if len(parts) == 1:
                continue
            g = gcd(*parts)
            for p in range(k):
                q = k // gcd(k, p)
                survives = (p * g) % k == 0
                assert survives == all(a % q == 0 for a in parts)
                if survives:
                    assert sum((p * a) // k for a in parts) == p
                count += 1
    return count


def cone_check(bound):
    # Subtract the common internal degree I from all degrees and cutoffs.
    count = 0
    for t in range(1, bound + 1):
        for e in range(1, t + 1):
            inner = t - e
            for b in range(e + 1):
                for a in range(-4, 4 * (t + 1) + 1):
                    low_cut = F(a, 4)
                    weight = F(t, 2) - low_cut
                    inner_cut = F(inner, 2) - (weight + b - F(e, 2))
                    cone_cut = F(4 * inner + e, 2) - weight
                    assert inner_cut == low_cut - b
                    assert cone_cut == low_cut + F(3 * inner, 2)
                    if inner:
                        if inner_cut > 0:
                            assert b < cone_cut
                        if inner_cut == 0:
                            assert b + 1 < cone_cut
                        if inner_cut <= inner:
                            assert 4 * inner + b > cone_cut + 1
                    else:
                        assert cone_cut == low_cut
                    count += 1
    return count


def shifted_degrees(t, u):
    # A single internal trivial character times the total phase circle.
    result = []
    for b in (0, 1):
        cut = F(t, 2) - (u + b - F(1, 2))
        assert cut not in (0, t)
        if cut > 0:
            result.append(b)
        if cut < t:
            result.append(4 * t + b)
    return sorted(result)


def worked_examples():
    for k, p, expected in ((4, 0, (0, 6, 12)), (4, 2, (4, 6, 8)), (6, 3, (6, 10, 14))):
        d = gcd(k, p)
        q = k // d
        degrees = (2 * k - 2 * d, 2 * k - 2, 2 * k + 2 * d - 4)
        assert degrees == expected
        patterns = [m for m in partitions(k) if len(m) > 1 and all(a % q == 0 for a in m)]
        print(f"(k,p) = ({k},{p})   low, middle, high = {degrees}   resonant = {patterns}")
    for u in [F(1, 8), F(1, 4), F(3, 8)]:
        assert shifted_degrees(1, u) == [0, 4, 5]
        assert shifted_degrees(1, -u) == [0, 1, 5]
        assert 5 not in shifted_degrees(2, u)
    # Charge six, equation (7.6). The three possible pair transpositions
    # all fix a line in the plane of zero sum, exemplified by (1, 1, -2).
    for e, f in ((1, 17), (2, 14)):
        assert 2 * 6 + 4 * (2 - e) + e == f
        assert F(f, 2) == (F(17, 2) if e == 1 else 7)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check requires Python assertions")
    print("Phase tests:", phase_check(12))
    print("Exterior character polynomials:", angular_check(12))
    print("Shift and degree tests:", cone_check(12))
    worked_examples()
