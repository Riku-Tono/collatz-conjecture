"""Exact checks of the finite identities in proof.md.

No asymptotic estimates are inferred from these checks. Python 3.10+, stdlib.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb


def compositions(s, n):
    for dividers in combinations(range(1, s), n-1):
        points = (0, *dividers, s)
        yield tuple(b-a for a, b in zip(points, points[1:]))


def offset_numerator(word):
    # D = 2^s F_n, exponents in reverse chronological order.
    D = 0
    for j, a in enumerate(word):
        D = (D << a) + 3**j
    return D


def law(s, n, q):
    # Exact atom counts, scaled up by 2^s from the subprobability law.
    return Counter(offset_numerator(w)*pow(2, -s, q) % q
                   for w in compositions(s, n))


def untilted_law(s, n, q):
    shift = 3**n * pow(2, -s, q)
    return Counter({(z-shift) % q: count for z, count in law(s, n+1, q).items()})


def nu2(x):
    return (x & -x).bit_length()-1


def forward(x, n):
    c = nu2(x)
    y, exp = x >> c, []
    for _ in range(n):
        t = 3*y+1
        a = nu2(t)
        exp.append(a)
        y = t >> a
    return c, tuple(reversed(exp)), y


def odd_grid(a, b, z, q):
    # Odd y in (a,b], y = z mod q.
    y0 = z if z & 1 else z+q
    return range(a+1+(y0-a-1) % (2*q), b+1, 2*q)


@lru_cache(maxsize=50000)
def hits(x):
    for _ in range(3000):
        if x in (1, 103):
            return int(x == 103)
        x = (3*x+1)//2 if x & 1 else x//2
    raise ArithmeticError("trajectory exceeds the guard")


def verify(n):
    a, b = (1 << (4*n+9)) + 113, (1 << (4*n+9)) + 11291
    assert a >> (4*n) > 103
    p, q = 3**n, 3**(n+1)
    direct = {}
    for x in range(a+1, b+1):
        c, w, y = forward(x, n)
        if c <= n and sum(w) <= 3*n:
            direct[x] = (c, w, y)
    recovered = {}
    for s in range(n, 3*n+1):
        counts = law(s, n, q)
        assert sum(counts.values()) == comb(s-1, n-1)
        # 2^s mu_s = 2^(s+1) nu_tilde_(s+1) - 2^s nu_tilde_s.
        assert untilted_law(s+1, n, q) == counts + untilted_law(s, n, q)
        for c in range(n+1):
            shifts = [p*pow(2, -c-s, q)*d % q for d in range(3)]
            assert sorted(shifts) == [0, p, 2*p]
            left, right = a*p >> (c+s), b*p >> (c+s)
            signed = [0]*3
            grid_sum = {}
            for word in compositions(s, n):
                D = offset_numerator(word)
                z0 = D*pow(2, -s, q) % q
                low = (a*p+(D << c)) >> (c+s)
                high = (b*p+(D << c)) >> (c+s)
                for d, delta in enumerate(shifts):
                    z = (z0+delta) % q
                    grid = odd_grid(low, high, z, q)
                    main = odd_grid(left, right, z, q)
                    assert len(set(grid) ^ set(main)) <= 2
                    for y in grid:
                        u, remainder = divmod((y << s)-D, p)
                        x = u << c
                        assert remainder == 0 and x % 3 == d and x not in recovered
                        assert hits(x) == hits(y)
                        recovered[x] = (c, word, y)
                    value = sum(hits(y) for y in main)
                    grid_sum[z] = value
                    signed[d] += value
            for d, delta in enumerate(shifts):
                # Both sides scale the signed sum in (D1) by a factor 3.
                after_H = sum(value*(3*counts[(z-delta)%q] -
                                      sum(counts[(z-j*p)%q] for j in range(3)))
                              for z, value in grid_sum.items())
                assert 3*signed[d]-sum(signed) == after_H
    assert recovered == direct
    assert len(direct) == (7336, 8712, 9539, 10020, 10304)[n-1]
    print(f"n={n}  words={comb(3*n,n)}  starts={len(direct)}  OK")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    for depth in range(1, 6):
        verify(depth)
