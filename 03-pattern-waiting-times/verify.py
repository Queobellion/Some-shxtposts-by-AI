"""Recover binary border compositions from exact waiting times. Python 3.9+."""
from fractions import Fraction as F
from itertools import product


def borders(word):
    result = []
    for length in range(len(word), 0, -1):
        prefix = word[:length]
        if word.endswith(prefix):
            ones = prefix.count("1")
            result.append((ones, length - ones))
    return result


def exponent_of_base(integer, base):
    """Largest k such that base**k divides integer; base may be composite."""
    assert integer > 0 and base > 1
    k = 0
    while integer % base == 0:
        integer //= base
        k += 1
    return k


def decode(mean, p):
    """Precondition: mean is an exact waiting time for some nonempty word."""
    q = 1 - p
    if not 0 < p < 1 or p == q:
        raise ValueError("A nonfair bias in (0,1) is required.")
    if p > q:
        return [(b, a) for a, b in decode(mean, q)]
    u, v = p.numerator, q.numerator
    profile = []
    while mean:
        b = exponent_of_base(mean.denominator, v)
        if u > 1:
            a = exponent_of_base(mean.denominator, u)
        else:
            scaled = mean * q**b
            a = 0
            while scaled >= 1/p:
                scaled *= p
                a += 1
        profile.append((a, b))
        mean -= 1 / (p**a * q**b)
        assert mean >= 0
    return profile


def fallback_states(word):
    """Mismatched next letter: longest suffix which is a target prefix."""
    result = []
    for i, letter in enumerate(word):
        seen = word[:i] + ("0" if letter == "1" else "1")
        result.append(next(j for j in range(i, -1, -1) if seen.endswith(word[:j])))
    return result


def automaton(word, fallbacks, p, pgf=False):
    # E_i = E_0 - offsets[i]. For the PGF at z=1/2 use F_i = factors[i]*F_0.
    offsets = [F(0)]
    factors = [F(1)]
    for letter, fallback in zip(word, fallbacks):
        match = p if letter == "1" else 1 - p
        other = 1 - match
        offsets.append((1 + offsets[-1] - other*offsets[fallback]) / match)
        if pgf:
            factors.append((2*factors[-1] - other*factors[fallback]) / match)
    return offsets[-1], 1 / factors[-1] if pgf else None


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    biases = [F(1,3), F(1,10), F(2,5), F(4,13), F(9,16)]
    checked = pgfs = 0
    for length in range(1, 13):
        for bits in product("01", repeat=length):
            word = "".join(bits)
            actual = borders(word)
            failure = fallback_states(word)
            for p in biases:
                q = 1-p
                mean, generating = automaton(word, failure, p, pgf=length <= 7)
                assert mean.denominator == p.numerator**word.count("1") * q.numerator**word.count("0")
                assert decode(mean, p) == actual, (word, p)
                if length <= 7:
                    z = F(1,2)
                    overlap = sum(z**(length-a-b)/(p**a * q**b) for a,b in actual)
                    assert generating == z**length / (z**length + (1-z)*overlap)
                    pgfs += 1
                checked += 1
    sample = "010010"
    example, _ = automaton(sample, fallback_states(sample), F(1,3))
    assert example == F(861,16)
    print(f"Example: {sample}, mean {example}, profile {decode(example, F(1,3))}")
    print(f"PASS: {checked:,} exact state-equation means and decoded profiles, "
          f"{pgfs:,} independent generating-function evaluations.")


if __name__ == "__main__":
    main()
