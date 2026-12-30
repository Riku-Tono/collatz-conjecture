"""Reconstruct all ten windows from saved counts. Optionally compare a fresh scan."""
import argparse
import csv
import struct
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
UNIT = 10**10
ROOTS = (47, 143, 274, 142, 214, 322, 412, 430, 484, 646, 970, 1456)
LOW = ROOTS + (103, 31, 125, 6101, 10844, 7229, 667, 95, 1525, 182, 242, 728, 2711, 2855)
CUTS = sorted([10**5, 10**7, 10**8, 10**9, 25*10**9, 75*10**9]
              + [i*UNIT for i in range(1, 11)])


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return [{k: int(v) for k, v in row.items()} for row in csv.DictReader(stream)]


def exclusions():
    layer = {103}
    short = layer.copy()
    for _ in range(7):
        layer = {2*x for x in layer} | {(2*x-1)//3 for x in layer if x % 3 == 2}
        short.update(layer)
    assert len(short) == 36 and max(short) < min(CUTS)
    high = {x << 32 for x in layer}
    assert len(high) == 11 and min(high) > max(CUTS)
    return high


def weight(r):
    # Sum the geometric tail of all admissible exponents with period six.
    return sum((Fraction(3, r << e) for e in range(1, 7)
                if (r << e) % 9 in (4, 7)), Fraction()) * Fraction(64, 63)


def direct_small(row, high):
    """Check visits and the crossing rule without using the branch identities."""
    seen = dict.fromkeys(set(LOW) | high, 0)
    a = d = 0
    for n in range(3, row["N"]+1):
        x = n
        hit = False
        lengths = []
        while x > 1:
            if x in seen:
                seen[x] += 1
            hit |= x == 103
            if x % 2 or not lengths:
                lengths.append(0)
            lengths[-1] += 1
            x = (3*x+1)//2 if x % 2 else x//2
        if hit:
            r = sum(lengths)
            for i, k in enumerate(lengths):
                if 64 <= r <= 95 and 32 <= r-k <= 63:
                    d += 1
                    a += int(i >= 2 and lengths[i-2:i+1] == [1, 1, 1])
                r -= k
    assert (a, d) == (row["A"], row["D"])
    assert all(seen[r] == row[f"B{r}"] for r in LOW)
    assert all(seen[r] == row[f"J{r >> 32}"] for r in high)


def verify_counts(records, high):
    assert [r["N"] for r in records] == CUTS
    fields = {"N", "A", "D", "high"} | {f"B{x}" for x in LOW} | {f"J{x >> 32}" for x in high}
    previous = dict.fromkeys(fields, 0)
    cumulative = {0: (0, 0, 0)}
    for r in records:
        n = r["N"]
        assert set(r) == fields and all(0 <= r[k]-previous[k] <= n-previous["N"] for k in fields)
        previous = r
        assert r["high"] == sum(r[f"J{x >> 32}"] for x in high) == 0
        assert r["B103"] == sum(r[f"B{x}"] for x in ROOTS) + 15
        assert r["D"] == r["B103"] - 36 - r["high"]
        assert r["A"] == r["B47"] + r["B143"] + 2
        assert 0 < r["A"] < r["D"]
        cumulative[n] = r["B47"] + 1, r["B143"] + 1, r["D"]
        if n <= UNIT:
            old = HERE.parent / "cancellation103" / f"visits-{n}.bin"
            visits = struct.unpack("<65536q", old.read_bytes())
            assert all(visits[x] == r[f"B{x}"] for x in LOW)
    assert (r["A"], r["D"]) == (25988128361, 30447224495)
    assert (r["A"]-2, r["B103"]-15) == (25988128359, 30447224516)
    return cumulative


def windows(cumulative, high):
    den = sum(map(weight, ROOTS)) - sum(map(weight, high))
    q47, q143 = (weight(r)/den for r in ROOTS[:2])
    q = q47 + q143
    assert q == Fraction(412175597250920082419221287990722560, 482801962992993055600155984018279827)
    print(f"Strict mod 9 reference: {float(100*q):.12f}%")
    print("Window (10^10)  A47 A143 A D share(%) d47(pp) d143(pp) net(pp)")

    def report(lo, hi):
        a, b, d = (y-x for x, y in zip(cumulative[lo*UNIT], cumulative[hi*UNIT]))
        assert min(a, b) > 0 and a+b < d
        u = 100*(Fraction(a, d)-q47)
        v = 100*(Fraction(b, d)-q143)
        share = Fraction(100*(a+b), d)
        assert u+v == share-100*q
        print(f"({lo},{hi}]  {a} {b} {a+b} {d} {float(share):.9f}",
              *(f"{float(z):+.9f}" for z in (u, v, u+v)))
        return d, u, v, u+v

    parts = [report(i, i+1) for i in range(10)]
    assert all(u < 0 < v for _, u, v, _ in parts)
    assert sum(abs(s) <= Fraction(1, 100) for _, _, _, s in parts) == 4
    assert parts[6][3] < 0 < parts[7][3]
    for lo, hi in ((6, 8), (0, 10)):
        count, _, _, net = report(lo, hi)
        assert sum(d*s for d, _, _, s in parts[lo:hi]) == count*net


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O or PYTHONOPTIMIZE")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rescan", type=Path, nargs="?", help="full CSV from direct.ps1")
    args = parser.parse_args()
    data = read(HERE / "direct-100000000000.csv")
    if args.rescan:
        assert read(args.rescan) == data, "Rescan differs from the saved table"
        print("All rows and columns match the rescan.")
    high = exclusions()
    direct_small(data[0], high)
    windows(verify_counts(data, high), high)
    print("PASS: direct scan through 100,000, five overlap checks, 16 saved cutoffs, ten windows")


if __name__ == "__main__":
    main()
