"""One fixed grid, one target. Integer checks of the defect and of both spectra."""

import csv
import hashlib
import struct
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path

from check_defect import hits, verify


HERE = Path(__file__).resolve().parent
L, M = 50_000_000_000, 288
Q = 10**24


def read_scan():
    raw = (HERE / f"raw-{L}.bin").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "bac6f3385e6b5944f9d76a461489e56359a1aab56af75f7320e0eff053374b3e"
    pos = 0

    def take(fmt):
        nonlocal pos
        row = struct.unpack_from("<" + fmt, raw, pos)
        pos += struct.calcsize("<" + fmt)
        return row

    assert take("Qi") == (L, M)
    ends = take(f"{M+1}Q")
    # Certify the nearest-even-integer grid independently of Math.Pow.
    for j, p in enumerate(ends):
        assert (2*p-1)**M < L**M << j < (2*p+1)**M
    edges = sorted({p*k for p in ends for k in (1, 2, 3)})
    assert take("i") == (len(edges),)
    assert list(take(f"{len(edges)}Q")) == edges
    weights = [hits(n) for n in range(128, 256)]
    counts = {edges[0]: 0}
    for start, end in zip(edges, edges[1:]):
        bins = take("128q")
        assert min(bins) >= 0 and sum(bins) == end-start
        counts[end] = counts[start] + sum(n*w for n, w in zip(bins, weights))
    assert pos == len(raw)

    with (HERE.parent / "windows103/direct-100000000000.csv").open(encoding="utf-8-sig") as f:
        prior = {int(row["N"]): int(row["B103"]) for row in csv.DictReader(f)}
    for lo, hi in ((L, 2*L), (L, 3*L//2)):
        assert counts[hi]-counts[lo] == prior[hi]-prior[lo]

    rates, errors = [], []
    for j, (a, b) in enumerate(zip(ends, ends[1:]), 1):
        half, here, upper = (counts[k*b]-counts[k*a] for k in (1, 2, 3))
        class2 = here-half
        assert 0 <= class2 <= b-a and 0 <= upper-class2 <= 2*(b-a)
        rates.append(F(here, 2*(b-a)))
        errors.append(F(3*class2-upper, 6*(b-a)))
        if j == 214:
            assert (2*a, 2*b) == (83_484_677_140, 83_685_846_796)
            assert (half, here, upper) == (34_680_990, 69_531_101, 104_566_484)
    assert max(map(abs, errors)) == -errors[213] == F(16151, 603508968)
    return rates, errors


def unit_vectors():
    def atan_bounds(n):
        terms = [F((-1)**i, n**(2*i+1)*(2*i+1)) for i in range(42)]
        return sum(terms), sum(terms[:-1])

    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    pi = F("3.141592653589793238462643383279502884")
    assert pi-F(1, Q) < 16*a-4*d < 16*b-4*c < pi+F(1, Q)
    assert 7**65 * Q < factorial(65)
    vectors = []
    for j in range(M):
        w = 2*pi*j/M
        assert 0 <= w < 7
        x = y = 0
        top, bottom = Q, 1
        for i in range(65):
            term = (top//bottom) * (-1 if i % 4 >= 2 else 1)
            if i % 2:
                y += term
            else:
                x += term
            top *= w.numerator
            bottom *= w.denominator*(i+1)
        assert max(abs(x), abs(y)) <= Q+70
        vectors.append((x, y))
    return vectors


def amplitudes(values, vectors):
    assert len(values) == M and max(map(abs, values)) <= 1
    scaled = [int(v*Q) for v in values]
    for k in range(1, M//2):
        x = y = 0
        for j, v in enumerate(scaled):
            a, b = vectors[j*k % M]
            x += a*v
            y += b*v
        # Complex conjugation does not change the amplitude.
        value = 2*isqrt(x*x+y*y)//(M*Q)
        yield k, (max(0, value-400), value+400)


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    for n in range(1, 6):
        verify(n)
    rates, errors = read_scan()
    vectors = unit_vectors()
    p = dict(amplitudes(rates, vectors))
    e = dict(amplitudes(errors, vectors))
    assert p[53][0] > p[106][1] > max(p[k][1] for k in p if k not in (53, 106))
    assert p[106][0] > max(p[k][1] for k in p if k not in (53, 106))
    # Bounds below in units of 10^-6 percentage points.
    for (low, high), rounded in ((p[53], 4614092), (p[106], 2498003), (e[53], 164)):
        assert (2*rounded-1)*Q < 2*10**8*low <= 2*10**8*high < (2*rounded+1)*Q
    assert e[53][1]*28000 < p[53][0]
    print("PASS: five depths, 288 exact residuals at 103, 143 frequencies, k=53 and k=106")


if __name__ == "__main__":
    main()
