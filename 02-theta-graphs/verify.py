"""Independent checks of theta-graph counts; Python 3.9+, standard library."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd, isqrt


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def mobius(n):
    sign = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1
    return -sign if n > 1 else sign


def shell_count(edges, trees):
    delta = edges**2 - 3 * trees
    if delta == 0:
        return int(edges % 3 == 0)
    assert delta > 0 and trees > 0
    character = (0, 1, -1)
    count = sum(character[t % 3] for t in divisors(delta))
    count += int(isqrt(delta)**2 == delta)
    if edges % 3:
        assert count % 2 == 0
        count //= 2
    u = 0
    while True:
        discriminant = edges**2 - 4*trees - 2*edges*u - 3*u*u
        if discriminant < 0:
            return count
        if isqrt(discriminant)**2 == discriminant:
            count -= 1
        u += 1


def exact_group_counts(edges, trees):
    counts = Counter()
    for e in divisors(edges):
        if trees % (e * e):
            continue
        divisible = shell_count(edges // e, trees // (e * e))
        for g in divisors(e):
            counts[g] += mobius(e // g) * divisible
    assert all(v >= 0 for v in counts.values())
    return +counts


def laplacian(lengths):
    # Vertex 0 and vertex 1 are the common endpoints. Delete vertex 0.
    order = sum(lengths) - 1
    matrix = [[0] * order for _ in range(order)]
    fresh = 2
    for length in lengths:
        path = [0, *range(fresh, fresh + length - 1), 1]
        fresh += length - 1
        for u, v in zip(path, path[1:]):
            matrix[u][u] += 1
            matrix[v][v] += 1
            matrix[u][v] -= 1
            matrix[v][u] -= 1
    return [row[1:] for row in matrix[1:]]


def determinant(matrix):
    # Fraction-free Gaussian elimination, including det(empty) = 1.
    n = len(matrix)
    if not n:
        return 1
    a = [row[:] for row in matrix]
    sign = previous = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[k][k]*a[i][j] - a[i][k]*a[k][j]) // previous
        previous = a[k][k]
    return sign * a[-1][-1]


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    shells = triples = 0
    for edges in range(3, 121):
        observed = {}
        for a in range(1, edges // 3 + 1):
            for b in range(a, (edges-a) // 2 + 1):
                c = edges-a-b
                trees = a*b + a*c + b*c
                observed.setdefault(trees, Counter())[gcd(a, b, c)] += 1
                triples += 1
        for trees in range(1, edges**2 // 3 + 1):
            counts = observed.get(trees, Counter())
            assert shell_count(edges, trees) == sum(counts.values())
            assert exact_group_counts(edges, trees) == counts, (edges, trees)
            shells += 1
    small = 0
    for a, b, c in combinations_with_replacement(range(1, 5), 3):
        lap = laplacian((a, b, c))
        assert determinant(lap) == a*b + a*c + b*c
        divisor = 0
        for i in range(len(lap)):
            for j in range(len(lap)):
                minor = [row[:j]+row[j+1:] for t, row in enumerate(lap) if t != i]
                divisor = gcd(divisor, determinant(minor))
        assert divisor == gcd(a, b, c)
        small += 1
    pairs = [(a, b, 39-a-b) for a in range(1, 14) for b in range(a, (39-a)//2+1)
             if a*b + (a+b)*(39-a-b) == 416]
    assert len(pairs) == 4 and all(gcd(*p) == 1 for p in pairs)
    print("Example:", pairs)
    print(f"PASS: {triples:,} length triples, {shells:,} (edge, tree) pairs, "
          f"{small} reduced-Laplacian checks.")


if __name__ == "__main__":
    main()
