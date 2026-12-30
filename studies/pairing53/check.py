"""Check the odd-chain identity and bounds. Add --full to rescan the weighted sums."""
import argparse
from array import array
import csv
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from projection53.certify import B, Q, Ball, ceil, exp, get_root, log_ratio, one

TOP = 999
TARGETS = [r for r in range(3, TOP + 1, 2) if r % 3]
M, U = 1 << 14, 1 << 23
Y = 3 * U // 2
TEN = [63, 71, 91, 95, 107, 121, 137, 143, 161, 199]
UNIT = 10**12
TAIL = F(73, 10**6)


def step(n):
    return (3*n + 1) // 2 if n % 2 else n // 2


def orbit(n):
    for _ in range(2000):
        if n == 1:
            return
        yield n
        n = step(n)
    raise ValueError("Orbit check exceeded 2000 steps")


def rational_check():
    """At z=1, work throughout with d times the quantities in the note."""
    for r in (71, 103, 167, 701):
        for x in (r + 1, 2*r, 2048):
            y = 3*x // 2
            hits = [n for n in range(2, y + 1) if r in orbit(n)]
            D = sum(F(2 if n % 3 == 2 else -1, 2*n) for n in hits)
            H = sum(F(3, 2) * (F(2, 2*n - 1) - F(1, n)) for n in hits if n % 3 == 2)
            C = sum(F(1 if n <= x else -1, 2*n) for n in hits if 2*n > x)
            edge = sum(F(1, p << (y // p).bit_length()) for p in hits if p % 2)
            edge -= sum(F(1, p) for p in hits if p % 2 and p > x)
            assert F(1, r) + D + H == C == edge


def first_hits(end):
    """First odd h <= TOP. Before the first descent a larger n cannot hit h."""
    first = array("H", [0]) * (end + 1)
    first[1] = 1
    for n in range(2, end + 1):
        if n <= TOP and n % 2:
            first[n] = n
            continue
        p = step(n)
        steps = 1
        while p >= n:
            p = step(p)
            steps += 1
            assert steps < 2000
        first[n] = first[p]
    return first


def small_checks(groups, z, a, b, d):
    def weight(n, half=0):
        k = n.bit_length() - 1
        v = exp(-z * log_ratio(n, 1 << k))
        for _ in range(k - half):
            v = v * a
        return v

    def correction(p):
        m = step(p)
        return (weight(2*m - 1, 1) - weight(m)) * b * 3

    assert [p for p in groups[103] if p < 45] == [27, 31, 41]
    for p in (27, 31):
        assert 1000 * correction(p).upper() < 241 * d.lower()
    assert 2000 * weight(45).upper() < 313 * d.lower()
    hp = correction(41)
    dp = weight(62) * b * 3
    q, w = 41, weight(41)
    while q <= Y:
        dp, w, q = dp - b*w, a*w, 2*q
    assert q == 21495808 and (dp + hp - w).lower() == 0
    check_modulus(hp, d, 3134820694, 10**10)
    check_modulus(dp + hp, d, 3535, 10**10)
    assert 103 in groups[103] and 71 in groups[103] and 103 not in groups[71]
    extra = (set(groups[103]) - {103}) - (set(groups[71]) - {71})
    assert sorted(p for p in extra if p < 200) == TEN
    return sum((correction(p) for p in TEN), Ball())


def check_modulus(v, d, lo, unit):
    assert lo * d.upper() < unit * v.lower()
    assert unit * v.upper() < (lo + 1) * d.lower()


def read_bounds(groups, first, d):
    # Tail on all odd p > U, then the maximum single omitted double for X >= U.
    assert 2**161 * 25**1000 < 28**1000
    assert F(481000*28*Q, 6*993*25*(U - 1)*d.lower()) < TAIL
    assert 2**168 * 100**1000 < 113**1000
    assert F(113, 100) * F(Q, Y*d.lower()) < F(61, 10**8)
    with (HERE / "interior.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 332 and [int(t["r"]) for t in rows] == TARGETS
    counts = [0] * (TOP + 1)
    for p in range(3, M, 2):
        counts[first[p]] += 1
    saved = {}
    for t in rows:
        r, n = int(t["r"]), int(t["count"])
        assert n == sum(counts[h] for h in groups[r]) - 1
        low, change = int(t["absHLo12"]), int(t["HchangeUpper12"])
        saved[r] = low, change
        lower = F(low, UNIT) - TAIL
        bound = n * F(61, 10**8) + F(change, UNIT) + TAIL
        assert lower > F(672, 10**6) and 0 < bound < lower
        assert bound / (2*lower - bound) < F(95, 1000)
    return saved


def project(coeff, t):
    x = y = 0
    for c in reversed(coeff):
        x, y = x*t + c.x, y*t + c.y
    return x, y


def weighted_sums(groups, first, z, a, b):
    """Enclose dH(M), dH(U) for all targets and dD(U) for 103."""
    assert B == 4096 and 2**21 * 5**100 < 6**100
    base = [exp(-z * log_ratio(i, B)) for i in range(B, 2*B + 1)]
    powers = [one]
    for _ in range(23):
        powers.append(powers[-1] * a)

    def small(n, half=0):
        k = n.bit_length() - 1
        return powers[k-half] * base[(n << (12-k)) - B]

    hits103 = set(groups[103])
    hx, hy = [0] * (TOP + 1), [0] * (TOP + 1)
    dx = dy = error = 0
    for m in range(2, B + 1):
        h = first[m]
        w = small(m)
        if m % 3 == 2:
            u = small(2*m - 1, 1)
            hx[h] += u.x - w.x
            hy[h] += u.y - w.y
            error += 2*w.e + u.e
        else:
            error += w.e
        if h in hits103:
            sign = 2 if m % 3 == 2 else -1
            dx += sign * w.x
            dy += sign * w.y

    poly = [one]
    for j in range(1, 10):
        poly.append(-poly[-1] * (z + one*(j-1)) / j)
    snapshots = {}
    for k in range(12, 24):
        width = (1 << k) // B
        for i in range(1, (B if k < 23 else B//2) + 1):
            hi = (1 << k) + i*width
            lo = hi - width
            anchor = powers[k] * base[i]
            coeff = [(anchor * v) / ((2*hi)**j) for j, v in enumerate(poly)]
            point = sum(v.e * (2*width)**j for j, v in enumerate(coeff))
            point += ceil(Q*6*490**10, 5*lo*factorial(10)*B**10)
            error += 2*width*point
            for m in range(lo + 1, hi + 1):
                h = first[m]
                hit = h in hits103
                if not hit and m % 3 != 2:
                    continue
                t = 2 * (m - hi)
                x, y = project(coeff, t)
                if m % 3 == 2:
                    u, v = project(coeff, t - 1)
                    hx[h] += u - x
                    hy[h] += v - y
                    if hit:
                        dx += 2*x
                        dy += 2*y
                elif hit:
                    dx -= x
                    dy -= y
            if hi in (3*M//2, Y):
                # Each m belongs to a single first-hit class. Use the global
                # error bound once per target, before multiplication by 3b.
                snapshots[hi] = {
                    r: Ball(sum(hx[h] for h in heads), sum(hy[h] for h in heads), error) * b * 3
                    for r, heads in groups.items()
                }
    return snapshots[3*M//2], snapshots[Y], Ball(dx, dy, error) * b, small(103)


def full_checks(groups, first, saved, ten, z, a, b, d):
    mid, H, D, R = weighted_sums(groups, first, z, a, b)
    for r in TARGETS:
        change = H[r] - mid[r]
        assert saved[r] == (UNIT*H[r].lower() // d.upper(), ceil(UNIT*change.upper(), d.lower()))
    delta = H[103] - H[71]
    assert delta.lower() * 10**10 > 3294846929 * d.upper()
    assert (delta - ten).upper() * 10**10 < 31735583 * d.lower()
    assert F(31735583 + 730000, 3294846929 - 730000) < F(986, 100000)
    S = D + H[103]
    for v, lo in ((R, 67742675), (D, 218193901), (H[103], 250329047),
                  (S, 40750985), (R + S, 29271602)):
        check_modulus(v, d, lo, 10**9)
    # Use the uniform projection bound from the companion certificate.
    assert F(85, 1000) < F(40750985 - 828000, 218193902 + 250329048 + 974000)
    assert F(40750986 + 828000, 218193901 + 250329047 - 974000) < F(89, 1000)
    print("Recomputed the 332 enclosures, the 71/103 difference and the components at 103.")


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    full = parser.parse_args().full
    down = {h: set(orbit(h)) for h in range(1, TOP + 1, 2)}
    groups = {r: [h for h in down if r in down[h]] for r in TARGETS}
    rational_check()
    z, a, b, d = get_root()
    ten = small_checks(groups, z, a, b, d)
    first = first_hits(Y if full else M)
    saved = read_bounds(groups, first, d)
    print("Verified 12 rational identities, the maximum at 41 and all 332 interior bounds.", flush=True)
    if full:
        full_checks(groups, first, saved, ten, z, a, b, d)


if __name__ == "__main__":
    main()
