"""Certify the three terms at U and a uniform bound for all real X in [U, V].

Python 3.10+, standard library. Floats are used only for display.
"""
import csv
from fractions import Fraction as Fr
from hashlib import sha256
from math import factorial
from pathlib import Path

from certify import B, Q, Ball, ceil, exp, get_root, log_ratio, one

MOMENTS = Path(__file__).with_name("moments.csv")
DIGEST = "076f085f7a77e866f0fef3bb40f89443a9b023a91c9a8aa20a86ce2a4f9bff4d"
U, V = 2**23, 2**29
M = 3*U//2


def shortcut(n):
    return (3*n + 1)//2 if n % 2 else n//2


def initial_terms(z, powers):
    """Directly enumerate all visits up to the first cell, including 103."""
    hit = bytearray(2**15 + 1)
    hit[103] = 1
    signed = Ball()
    n = shortcut(103)
    for _ in range(2000):
        assert n != 103
        if n == 1:
            break
        n = shortcut(n)
    assert n == 1
    for m in range(2, len(hit)):
        if m != 103:
            n = m
            steps = 0
            while n >= m and n != 103:
                n = shortcut(n)
                steps += 1
                assert steps < 2000
            hit[m] = hit[n]
        if hit[m]:
            k = m.bit_length() - 1
            w = powers[k]*exp(-z*log_ratio(m, 1 << k))
            if m == 103:
                seed = w
            signed = signed + w*(2 if m % 3 == 2 else -1)
    return seed, signed, sum(hit)


def cells():
    """Read the 59,392 cells in order, with moment bounds and contiguous ends."""
    assert sha256(MOMENTS.read_bytes()).hexdigest() == DIGEST
    end = 2**15
    with MOMENTS.open(encoding="ascii", newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == "k j F0 F1 F2 F3 F4 G0 G1 G2 G3 G4".split()
        for k in range(15, 30):
            width = (1 << k)//B
            for j in range(B if k < 29 else B//2):
                row = list(map(int, next(rows)))
                assert len(row) == 12 and row[:2] == [k, j]
                lo = 2**k + j*width
                assert lo == end
                end += width
                F, G = row[2:7], row[7:]
                assert 0 <= G[0] <= F[0] <= width
                for h in range(1, 5):
                    assert abs(G[h]) <= G[0]*(width//2)**h
                    assert abs(F[h] - G[h]) <= (F[0] - G[0])*(width//2)**h
                yield k, j, lo, end, F, G
        assert next(rows, None) is None and end == 3*V//2


def weighted_sum(base, poly, lo, mid, moments, mass):
    """Taylor polynomial at mid, with an absolute fifth-order remainder."""
    value = poly[0]*moments[0]
    for h in range(1, 5):
        value = value + poly[h]*moments[h]/(mid**h)
    rem = ceil(Q*mass*6*485**5, 5*lo*factorial(5)*(2*B)**5)
    return (base*value).inflate(rem)


def check_terms(d, seed, signed, projection):
    # H is recovered from the exact identity. Each vector and modulus in
    # the two overviews is checked within one unit in the last decimal.
    offset = projection - seed - signed
    expected = [
        ("R", seed, -56145, -37905, 67743),
        ("D", signed, -99819, -194023, 218194),
        ("H", offset, 137695, 209057, 250329),
        ("C", projection, -18269, -22871, 29272),
    ]
    for label, v, re, im, mag in expected:
        assert (v*10**6 - d*Ball(re*Q, im*Q)).upper() < d.lower()
        assert (mag - 1)*d.upper() < v.lower()*10**6
        assert (mag + 1)*d.lower() > v.upper()*10**6
        print(label, v.approx()/d.approx())
    assert 2927*d.upper() < 100000*projection.lower()
    assert 100000*projection.upper() < 2928*d.lower()


def main():
    if not __debug__:
        raise SystemExit("Run without -O or PYTHONOPTIMIZE")
    z, a, b, d = get_root()
    # For 1 <= x <= 2^30, x^(-Re z) <= (6/5)/x.
    assert 2**21 * 5**100 < 6**100
    poly = [one]
    for h in range(4):
        poly.append(-poly[-1]*(z + one*h)/(h+1))
    bases = [exp(-z*log_ratio(2*B + 2*j + 1, 2*B)) for j in range(B)]
    powers = [one]
    for _ in range(29):
        powers.append(powers[-1]*a)
    seed, signed, count = initial_terms(z, powers)
    projection, prefix = Ball(), Ball()
    max_prefix = max_half = 0
    for k, j, lo, end, F, G in cells():
        assert not any(lo < cut < end for cut in (U//2, U, M))
        base = powers[k]*bases[j]
        mid = (lo + end)//2
        mass = F[0] + G[0]  # |3 I_(2 mod 3) - 1| is 2 or 1
        diff = [3*g - f for f, g in zip(F, G)]
        cell = weighted_sum(base, poly, lo, mid, diff, mass)
        if end <= M:
            count += F[0]
            signed = signed + cell
            if lo >= U//2:
                projection = projection + (a if lo < U else -b)*weighted_sum(
                    base, poly, lo, mid, F, F[0])
        else:
            prefix = prefix + cell
            max_prefix = max(max_prefix, prefix.upper())
            max_half = max(max_half, ceil(Q*3*mass, 5*lo))
    assert count == 3836694
    check_terms(d, seed, b*signed, projection)

    # Any partial cell differs from at least one endpoint by at most half
    # the total absolute weight. The remaining errors are the affine shift
    # on a progression of step 3 and at most one unmatched upper endpoint.
    tail = Fr(3, 4)*481*Fr(1000, 3*993)*Fr(6, 5)*Fr(2, 2*M-5)
    endpoint = Fr(6, 5*(U-1))
    mod = Fr(b.upper()*(max_prefix + max_half), Q*d.lower())
    error = (tail + endpoint)*Fr(Q, d.lower())
    print("max signed endpoint", max_prefix/Q, "max partial correction", max_half/Q)
    print("residue", float(mod), "shift and endpoint", float(error),
          "uniform bound", float(mod + error))
    assert max_prefix*10**9 < 91135*Q
    assert max_half*10**9 < 131121*Q
    assert mod < Fr(748609, 10**9) and error < Fr(78985, 10**9)
    assert mod + error < Fr(828, 10**6) < Fr(3, 100)*Fr(2927, 10**5)
    print("PASS: 59,392 cells, 3 terms at 2^23 and <3% change for all real X through 2^29.")


if __name__ == "__main__":
    main()
