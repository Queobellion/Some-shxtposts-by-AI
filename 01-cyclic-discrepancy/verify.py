"""Enumerate indexed binary words and check the formulas in paper.tex (Python 3.9+)."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import comb, gcd


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def independent_choices(d, limit):
    """Coefficients of F_d through the given power of q; keys are (charge, cost)."""
    counts = Counter({(s, 0): comb(d, s) for s in range(d + 1)})
    for cost in range(1, limit + 1):
        for sign in (-1, 1):
            updated = Counter()
            for (s, j), count in counts.items():
                for picks in range(min(d, (limit - j) // cost) + 1):
                    updated[s + sign * picks, j + cost * picks] += count * comb(d, picks)
            counts = updated
    return counts


def direct_energy_numerator(bits, k):
    """n^2 E from cyclic windows, with no prefix-variance transformation."""
    n = len(bits)
    total = 0
    for i in range(n):
        ones = 0
        for length in range(1, n):
            ones += bits[(i + length - 1) % n]
            total += (n * ones - length * k) ** 2
    return total


def verify(n, k, direct=False):
    d = gcd(n, k)
    m, a, b = n // d, k // d, (n - k) // d
    h = min(a, b)
    baseline = d * m * (m - 1) // 2
    minimum_times_six = d * d * (m * m - 1)
    rows = Counter()
    energy_counts = Counter()
    for positions in combinations(range(n), k):
        bits = bytearray(n)
        for position in positions:
            bits[position] = 1
        height = total = squares = 0
        for bit in bits:
            total += height
            squares += height * height
            height += m * bit - a
        assert height == 0
        numerator = 2 * (n * squares - total * total)  # m^2 E
        if direct:
            assert numerator * d * d == direct_energy_numerator(bits, k)
        energy6, rest = divmod(6 * numerator, m * m)
        assert rest == 0
        shift, rest = divmod(total - baseline, m)
        assert rest == 0
        s = shift % d
        excess6 = energy6 - minimum_times_six - 12 * s * (d - s)
        j, rest = divmod(excess6, 24 * d)
        assert rest == 0 and j >= 0, (n, k, positions)
        rows[s, j] += 1
        energy_counts[energy6] += 1

    free = independent_choices(d, h)
    for s in range(d):
        for j in range(h + 1):
            expected = m * free[s, j]
            if j == h and a != b:
                expected -= m * d * h * comb(d, s)
            elif j == h:
                c = min(2, d)
                expected = 2 * d * (choose(d - c, s - 1 - c) + choose(d - c, s + 1))
            assert rows[s, j] == expected, (n, k, s, j, rows[s, j], expected)
    assert energy_counts[minimum_times_six] == m
    levels = sorted(energy_counts)
    if d > 1:
        assert levels[1] - levels[0] == 12 * (d - 1)
        assert energy_counts[levels[1]] == (n if d == 2 else 2 * n)
    elif h >= 2:
        assert levels[1] - levels[0] == 24 and energy_counts[levels[1]] == n
    else:
        assert len(levels) == 1
    assert sum(rows.values()) == comb(n, k)
    return rows


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--max-n', type=int, default=18)
    parser.add_argument('--pair', nargs=2, type=int, metavar=('N', 'K'))
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run without -O so the verification assertions are active.')
    if args.pair:
        n, k = args.pair
        if not 0 < k < n:
            parser.error('Require 0 < K < N.')
        rows = verify(n, k, direct=n <= 10)
        for s in range(gcd(n, k)):
            print(f's={s}:', sorted((j, count) for (charge, j), count in rows.items() if charge == s))
        return
    if args.max_n < 2:
        parser.error('Require --max-n >= 2.')
    cases = [(n, k) for n in range(2, args.max_n + 1) for k in range(1, n)]
    cases.extend(pair for pair in [(20, 10), (21, 9), (22, 10)] if pair[0] > args.max_n)
    total = direct_total = 0
    for n, k in cases:
        verify(n, k, direct=n <= 10)
        total += comb(n, k)
        if n <= 10:
            direct_total += comb(n, k)
    print(f'PASS: {len(cases)} parameter pairs, {total:,} indexed words, '
          f'{direct_total:,} direct window checks.')


if __name__ == '__main__':
    main()
