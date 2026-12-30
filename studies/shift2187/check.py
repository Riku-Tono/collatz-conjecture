"""Exact checks for the shift by 2187. No files or external packages needed."""

from collections import Counter
from fractions import Fraction


P = 3**7
DEPTH = 16
MAX_LENGTH = 31


def target(t):
    return 103 + 39366*t


def check_bounds():
    assert target(P) - target(0) == 2*3**DEPTH
    assert (Fraction(3, 2)**17 - 1)*40 < target(1)
    gaps = []
    for m in range(18):
        a = 3**m
        length = (30*a).bit_length() - 1
        assert 39 * 2**(length + 1) > 40 * 30*a
        gaps.append(30 - Fraction(2**length, a))
        if m:
            # The first power of two greater than 3**m rules out a return.
            assert 39 * 2**a.bit_length() > 40*a
    assert min(gaps) == Fraction(74, 2187) and min(gaps)*103 > 3
    assert (30*3**17).bit_length() - 1 == MAX_LENGTH


def forward_base():
    """Exhaust the small window independently of any inverse length bound."""
    hits = {}
    for n in range(3, 3091):
        x = n
        path = []
        while x != 1 and x != 103:
            assert len(path) < 10000
            path.append("O" if x % 2 else "E")
            x = (3*x+1)//2 if x % 2 else x//2
        if x == 103 and path.count("O") <= 17:
            hits["".join(reversed(path))] = n
    x = 103
    for _ in range(10000):
        x = (3*x+1)//2 if x % 2 else x//2
        if x == 1:
            break
    assert x == 1
    return hits


def inverse(c):
    """Do not prune on intermediate values. Only the endpoint must fit."""
    hits, prefixes = {}, {}

    def walk(x, word, m):
        if 3 <= x <= 30*c:
            hits[word] = x
        if len(word) == MAX_LENGTH:
            return
        if m == DEPTH and word.endswith("O"):
            prefixes[word] = x
        walk(2*x, word+"E", m)
        if m < 17 and x % 3 == 2:
            walk((2*x-1)//3, word+"O", m+1)

    walk(c, "", 0)
    assert len(hits) == len(set(hits.values()))
    return hits, prefixes


def residue(word):
    """Solve 2**L * c(qP) == B (mod 3**m) by clearing denominators."""
    b, power = 0, 1
    for step in word:
        b *= 2
        if step == "O":
            b += power
            power *= 3
    rhs = b - (103 << len(word))
    assert power > 3**DEPTH and rhs % (3**DEPTH) == 0
    modulus = power // (3**DEPTH)
    return (rhs // (3**DEPTH) * pow(2**(len(word)+1), -1, modulus)) % modulus


def admissible(x, word):
    for step in word:
        x *= 2
        if step == "O":
            if x % 3 != 1:
                return False
            x = (x-1)//3
    return True


def main():
    if not __debug__:
        raise SystemExit("Run without -O or PYTHONOPTIMIZE")
    check_bounds()
    layers = []
    common = []
    for q in range(3):
        c = target(q*P)
        hits, prefixes = inverse(c)
        if q == 0:
            assert hits == forward_base()
            base = prefixes
        assert prefixes == {w: x + (q << (len(w)+1)) for w, x in base.items()}
        exceptional = [(x, len(w), w.count("O")) for w, x in hits.items()
                       if 2**len(w) > 30*3**w.count("O")]
        assert exceptional == ([(3088, 24, 12)] if q == 0 else [])
        layers.append({w for w in hits if w.count("O") == 17})
        shallow = {w: x for w, x in hits.items() if w.count("O") <= 16}
        assert len(shallow) == (604 if q == 0 else 603)
        common.append({w: x for w, x in shallow.items() if x <= 30*c-3})
        assert len(common[q]) == 603
        assert common[q] == {
            w: x + q*2**(len(w)+1)*3**(DEPTH-w.count("O")) for w, x in common[0].items()
        }
    assert 3088 + 2**25 * 3**4 == 2717912080 > 30*target(P)
    assert Counter(map(len, base)) == {27: 1, 28: 6, 29: 11, 30: 18}
    predicted = [set() for _ in range(3)]
    for prefix in base:
        for length in range(len(prefix)+1, MAX_LENGTH+1):
            for j in range(len(prefix)+1, length+1):
                w = prefix + "E"*(j-1-len(prefix)) + "O" + "E"*(length-j)
                predicted[residue(w)].add(w)
    assert predicted == layers
    assert list(map(len, layers)) == [33, 37, 27]
    assert len(set.union(*layers)) == 97
    sample, = (w for w, x in base.items() if x == 313)
    assert len(sample) == 27 and residue(sample+"O") == 1
    assert (2*(313 + 2**28)-1)//3 == 178957179
    for suffix in ("O", "EOOE", "OOEO"):
        w = sample + suffix
        assert [q for q in range(3**suffix.count("O"))
                if admissible(target(q*P), w)] == [residue(w)]
    print("PASS: 604/603/603 starts through 16 odd steps, 603 each after subtracting 3")
    print("PASS: 33 + 37 + 27 = 97 words with 17 odd steps, verified by congruence and enumeration")


if __name__ == "__main__":
    main()
