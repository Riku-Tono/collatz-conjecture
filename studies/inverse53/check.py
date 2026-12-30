"""Recompute the depth-32 amplitudes at 103 and check the average's inequalities."""

import argparse
import csv
import sys
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path


R, J, K = 103, 32, 305
Q = 2**72
SCALE = 10**12
TABLE = Path(__file__).with_name("amplitudes.csv")


def check_average():
    assert 53*485 - 306*84 == 1
    assert 3**(53*350) > 2**(84*350+1)
    assert 3**(53*300) < 2**(84*300+1)
    assert 2**(485*800-1) > 3**(306*800)
    assert 2**(485*600-1) < 3**(306*600)
    assert 1/F(350) + 1/F(800) > 1/F(250)
    x = F(3, 250)
    assert x**2/2 - x**4/24 > 1/F(15000)
    assert (1+2*F(22, 7)*K/F(2, 3))*F(4, 3)**2 < 6000
    assert F(17999, 18000)**31/90000 > F(12000, 2**32)

    # Small exhaustive check of the congruence argument. Bit i = parity at step i.
    for j in range(1, 8):
        for word in range(1 << j):
            h, d = word.bit_count(), 0
            for i in range(j):
                if word & (1 << i):
                    d = 3*d + 2**i
            assert 0 <= d <= 3**j - 2**j
            found = 0
            for r in range(3**j, 3**(j+1), 2):
                x, rem = divmod((r << j)-d, 3**h)
                if rem:
                    continue
                found += 1
                for i in range(j):
                    assert x % 2 == (word >> i) & 1
                    x = (3*x+1)//2 if x % 2 else x//2
                assert x == r
            assert found == 3**(j-h)


def scaled_pi():
    # Machin's identity. An even number of terms gives a lower bound.
    def arctan(q):
        lo = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(20))
        return lo, lo + F(1, 41*q**41)

    a, b = arctan(5)
    c, d = arctan(239)
    lo = int(Q*(16*a-4*d))
    assert lo == int(Q*(16*b-4*c))
    return lo


def scaled_log(a, b):
    """Approximate Q ln(a/b) with error at most 193 in scaled units."""
    assert b <= a <= 2*b
    t = Q*(a-b)//(a+b)
    power, total = t, 0
    for j in range(1, 48):
        if j % 2:
            total += power//j
        power = power*t//Q
    return 2*total


def unit(n, pi, ln2):
    """Approximate Q exp(2 pi i log2(R/n)). Remove whole turns first."""
    a, b = R, n
    shift = b.bit_length() - a.bit_length()
    a <<= max(0, shift)
    b <<= max(0, -shift)
    if a < b:
        a *= 2
    quarter, rem = divmod(4*scaled_log(a, b), ln2)
    angle = rem*pi//(2*ln2)
    c, s, term = Q, 0, Q
    for j in range(1, 33):
        term = term*angle//(j*Q)
        signed = term if j % 4 in (0, 1) else -term
        if j % 2:
            s += signed
        else:
            c += signed
    return ((c, s), (-s, c), (-c, -s), (s, -c))[quarter % 4]


def preimages():
    layer = [R]
    for _ in range(J):
        layer = [2*y for y in layer] + [(2*y-1)//3 for y in layer if y % 3 == 2]
    assert len(layer) == len(set(layer)) == 18230
    assert sum((R*Q)//n + 1 for n in layer) < 10*Q
    return layer


def compute():
    pi, ln2 = scaled_pi(), scaled_log(2, 1)
    assert ln2 >= Q//2
    assert 2*F(9, 8)*F(1, 3)**49/49 < F(1, Q)
    assert F(8, 5)**33/factorial(33) < F(1, Q)
    assert 2*F(22, 7)*772 + 2 + 32*4 + 1 < 8192
    assert (1+F(8192, Q))**K < 2
    layer = preimages()
    real, imag = [0]*K, [0]*K
    for n in layer:
        c, s = unit(n, pi, ln2)
        x, y = R*Q//n, 0
        for i in range(K):
            x, y = (x*c-y*s)//Q, (x*s+y*c)//Q
            real[i] += x
            imag[i] += y

    error = 2*((1+2*K)*len(layer) + 8192*K*10) + 1
    assert error*SCALE < Q
    rows = []
    for k, (x, y) in enumerate(zip(real, imag), 1):
        mag = isqrt(x*x+y*y)
        lo = (mag-error)*SCALE//Q
        hi = ((mag+error)*SCALE+Q-1)//Q
        rows.append((k, lo, hi))

    _, lo5, hi5 = rows[4]
    _, lo53, hi53 = rows[52]
    assert 348461154*10**4 <= lo5 <= hi5 <= 348461155*10**4
    assert 66107199*10**4 <= lo53 <= hi53 <= 66107200*10**4
    assert all(hi < lo5 for k, _, hi in rows if k != 5)
    assert all(hi < lo53 or lo > hi53 for k, lo, hi in rows if k != 53)
    assert sum(lo > hi53 for _, lo, _ in rows) == 43
    return [("k", "lower_1e12", "upper_1e12"), *rows]


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="emit regenerated CSV to stdout")
    args = parser.parse_args()
    check_average()
    rows = compute()
    if args.csv:
        csv.writer(sys.stdout, lineterminator="\n").writerows(rows)
        return
    with TABLE.open(encoding="utf-8", newline="") as f:
        assert list(csv.reader(f)) == [list(map(str, row)) for row in rows]
    print("PASS: average inequalities, parity words through 7, 18230 preimages at depth 32,"
          " 305 amplitude bounds at 103, unique maximum 5, rank of 53 = 44")


if __name__ == "__main__":
    main()
