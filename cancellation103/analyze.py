"""Python 3.10+, no dependencies. Recreate the diagnostic tables and check the cuts."""
import csv
import math
import struct
import sys
from fractions import Fraction as F
from pathlib import Path

BASE = Path(__file__).resolve().parent
P = (47, 143)
Q7 = (142, 214, 322, 412, 430, 484, 646, 970, 1456)
Q = (274,) + Q7
R = P + Q
S = {71, 91, 103, 107, 121, 137, 161, 182, 206, 215, 242, 323, 364, 485, 728}
C = (0, 20, 40, 0, 17, 10, 0, 5, 34)
NS = [10**j for j in range(5, 11)]
PATH = [667, 1001, 1502, 751, 1127, 1691, 2537, 3806, 1903, 2855,
        4283, 6425, 9638, 4819, 7229, 10844, 5422, 2711, 4067, 6101,
        9152, 4576, 2288, 1144, 572, 286, 143]


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def pre(x):
    return {2*x} | ({(2*x-1)//3} if x % 3 == 2 else set())


def weight(x):
    return F(C[x % 9], 21*x)


def save(name, header, rows):
    with (BASE / name).open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(header.split())
        for row in rows:
            writer.writerow([f"{float(x):.12g}" if isinstance(x, (F, float)) else x for x in row])


layers = [{103}]
for _ in range(7):
    layers.append(set.union(*(pre(x) for x in layers[-1])))
LOW = set.union(*layers)
J = {x << 32 for x in layers[-1]}
assert len(LOW) == 36 and len(J) == 11
assert set.union(*(pre(x) for x in S)) == (S - {103}) | set(R)
assert all(step(x) == y for x, y in zip(PATH, PATH[1:]))
assert all((32*x-103)//81 == y and (32*x-103) % 81 == 0
           for x, y in [(6425, 2537), (2537, 1001)])
W_A = sum(map(weight, P))
W_Q = sum(map(weight, Q))
W_B = W_Q - sum(map(weight, J))
q0 = W_A/(W_A + W_B)
assert round(float(q0)*100, 8) == 85.37156616


def visits(n):
    return struct.unpack("<65536q", (BASE / f"visits-{n}.bin").read_bytes())


def cut(r, m):
    """Prune multiples of 3 and stop each inverse path on its first value > m."""
    stack = [r]
    inside, leaves, dead = [], [], []
    while stack:
        x = stack.pop()
        if x > m:
            leaves.append(x)
            continue
        inside.append(x)
        for y in pre(x):
            (dead if y % 3 == 0 else stack).append(y)
    assert len(set(inside + leaves + dead)) == len(inside + leaves + dead)
    return sorted(inside), sorted(leaves), sorted(dead)


def check_cut(r, m, n, c):
    inside, leaves, dead = cut(r, m)
    assert max(inside + leaves + dead) < len(c)
    z = sum(x <= n for x in inside)
    for t in dead:
        assert c[t] == (n//t).bit_length()
        z += c[t]
    assert c[r] == z + sum(c[x] for x in leaves)
    return z


def mass(r, m):
    if m <= 11420:
        inside, leaves, _ = cut(r, m)
        return len(inside), len(leaves), sum(map(weight, leaves))
    # DFS for large m. No array up to m is needed.
    stack = [r]
    n = k = 0
    def terms():
        nonlocal n, k
        while stack:
            x = stack.pop()
            if x > m:
                k += 1
                yield C[x % 9]/(21*x)
                continue
            n += 1
            y = 2*x
            stack.append(y)
            if y % 9 in (4, 7):
                stack.append(y//3)
    total = math.fsum(terms())
    return n, k, total


def inverse_tables():
    heights = [0, 61, 62, 187, 188, 673, 674, 3553, 3554, 9151, 9152,
               10000, 10843, 10844, 11419, 11420, 20000, 50000,
               100000, 200000, 500000, 10**6, 2*10**6, 5*10**6, 10**7, 10**8]
    rows = []
    for m in heights:
        vals = [mass(r, m)[2] for r in R]
        total = sum(vals)
        sub = []
        for r, threshold in [(31, 47), (125, 188), (95, 143), (6101, 9152)]:
            if m >= threshold:
                i, f, z = mass(r, m)
                sub.append(100*z/total)
            else:
                sub.append("")
        rows.append([m, 100*vals[0]/total, 100*vals[1]/total,
                     100*sum(vals[:2])/total, *sub,
                     *([i, f, z] if m >= 9152 else ["", "", ""]), total])
    save("heights.csv", "M pct47 pct143 pctA pct31 pct125 pct95 pct6101 "
         "inside6101 frontier6101 mass6101 mass12", rows)
    before, after = 10843, 10844
    jump = mass(10844, after)[2] - weight(10844)
    assert F(14307499, 10**10) < jump < F(14307500, 10**10)
    for r in R + (6101,):
        change = mass(r, after)[2] - mass(r, before)[2]
        assert change == (jump if r in (143, 6101) else 0)
    assert mass(6101, before)[:2] == (8, 4)
    assert mass(6101, after)[:2] == (82, 34)
    assert cut(6101, before)[1] == [10844, 12202, 14456, 16268]
    rows = []
    for m in (before, after):
        for kind, values in zip(("inside", "frontier", "dead"), cut(6101, m)):
            for x in values:
                rows.append([m, kind, x, step(x), str(weight(x)) if kind == "frontier" else ""])
    save("tree6101.csv", "M kind x T_x frontier_weight_fraction", rows)
    print("Exact jump:", float(jump))


def shifted(x):
    scale = 2*3**9
    y = x
    while y != 103:
        scale *= 2
        if y % 2:
            assert scale % 3 == 0
            scale //= 3
        y = step(y)
    return x + scale


def word_tables():
    # An identical exponent prefix requires a definite power of 3 in s.
    rows = []
    for r, seq, target, h0 in [(143, [7,1,1,3,1,2]+[1,1,1,2]*2+[1], 667, 3),
                               (47, [3,1,1], 55, 2)]:
        assert shifted(r)-r == 2**11 * 3**h0
        y, slope = r, F(shifted(r)-r)
        for k, e in enumerate(seq, 1):
            assert (y << e) % 9 in (4,7)
            y = ((y << e)-1)//3
            slope *= F(2**e, 3)
            assert slope.denominator == 3**max(0,k-h0)
            assert slope == F(2**(11+sum(seq[:k]))*3**h0, 3**k)
            rows.append([r, k, e, y, sum(seq[:k]), slope.numerator, slope.denominator])
        assert y == target
    assert (2711 + 2**20) % 3 == 0
    assert F(rows[14][-2], rows[14][-1]) == F(2**37,531441)
    save("words.csv", "root k e node sum_e slope_numerator shift_period", rows)


def mixing():
    rows = []
    alpha = weight(143)/W_A
    beta = weight(274)/W_Q
    center = (alpha+beta)/2
    for n in NS:
        c = visits(n)
        u, v, l, h = [sum(c[x] for x in group)/(n*sum(map(weight,group)))
                      for group in [(47,), (143,), Q7, (274,)]]
        terms = [(alpha-beta)*(v-u+h-l)/2, (1-center)*(u-l), center*(v-h)]
        factor = 100*W_A*W_Q*n/((W_A+W_Q)*(c[103]-15))
        assert sum(terms)*factor == 100*(F(c[47]+c[143], c[103]-15)-W_A/(W_A+W_Q))
        rows.append([n, alpha, beta, u, v, l, h, *terms, sum(terms),
                     *(z*factor for z in terms), sum(terms)*factor])
    save("mixing.csv", "N alpha beta g47 g143 gQ7 g274 composition within47 within143 "
         "raw_gap composition_pp within47_pp within143_pp total_raw_pp", rows)


def details():
    summary, parts, pairs, ctrl, nodes = [], [], [], [], []
    ss = set(map(shifted, S))
    rr = tuple(map(shifted, R))
    assert shifted(103) == 39469 and rr[:2] == (18479, 55439)
    assert all((x-y) % 18 == 0 for x, y in zip(R, rr))
    assert set.union(*(pre(x) for x in ss)) == (ss - {39469}) | set(rr)
    assert len(ss | set(rr)) == 27
    for n in NS:
        c = visits(n)
        assert c[103] == 15 + sum(c[x] for x in R)
        assert all(c[x] == 1 + sum(c[y] for y in pre(x)) for x in range(3, 32768))
        for r in R + (6101, 10844):
            for m in (10843, 10844):
                check_cut(r, m, n, c)
        d, a = c[103]-36, c[47]+c[143]+2
        b = d-a
        assert b == sum(c[x] for x in Q)-23
        K = b/W_B
        g_a, g_b = a/(n*W_A), K/n
        delta = 100*(F(a, d)-q0)
        assert delta == 100*(1-q0)*(a-K*W_A)/d
        u = F(3, 143 << 7)
        j = c[6101]
        summary.append([n, d, a, b, 100*F(a,d), delta, g_a, g_b, g_a/g_b,
                        a-K*W_A, j, j-K*u, c[10844], 100*F(c[10844],j),
                        100*F(a-j,d-j), 100*(W_A-u)/(W_A+W_B-u), K*W_A-a+j])
        for r, children in [(47, [1, 3, 7, 9]), (143, [1, 5, 7])]:
            def report(p, e, count, v):
                parts.append([n, r, p, e, count, 100*v/(W_A+W_B), 100*F(count,d),
                              100*(F(count,d)-v/(W_A+W_B)), K*v, count-K*v, count/(K*v)])
            left, wleft = c[r]+1, weight(r)
            report("total", "", left, wleft)
            for e in children:
                p = ((r << e)-1)//3
                assert (r << e) % 9 in (4, 7)
                v = F(3, r << e)
                report(p, e, c[p], v)
                left -= c[p]
                wleft -= v
            report("rest", "", left, wleft)
        for x in dict.fromkeys(R + tuple(PATH) + (31, 125, 41, 83, 55, 95, 1525, 365, 5845,
                                                  23381, 15587, 10391, 27709, 21688, 7613)):
            nodes.append([n, x, step(x), c[x], weight(x), c[x]/(n*weight(x)) if x % 3 else ""])
        for exps, i, ii, shift in [([1, 3], 47, Q7, 3), ([1, 5, 7], 143, (274,), 1)]:
            x1, x2 = c[i], sum(c[x] for x in ii)
            for e in exps + [None]:
                if e is None:
                    v1, v2 = x1, x2
                else:
                    v1 = c[((i << e)-1)//3]
                    v2 = sum(c[((x << (e+shift))-1)//3] for x in ii)
                    x1 -= v1
                    x2 -= v2
                a1, a2 = v1/(n*weight(i)), v2/(n*sum(map(weight, ii)))
                pairs.append([n, i, e or "rest", v1, v2, a1, a2, a1-a2])
        if n >= max(ss | set(rr)):
            for s, roots, t in [(0, R, 103), (1, rr, 39469)]:
                raw_a, raw_d = c[roots[0]]+c[roots[1]], c[t]-15
                model = sum(map(weight, roots[:2])) / sum(map(weight, roots))
                ctrl.append([n, s, t, raw_a, raw_d-raw_a, 100*model, 100*F(raw_a,raw_d),
                             F(raw_a,raw_d-raw_a)*(1-model)/model])
    save("summary.csv", "N D A nonA pctA delta_pp gA gB lambda A_minus_KWA B6101 "
         "B6101_minus_Ku B10844 pct10844_of6101 pct_without6101 model_pct_without6101 "
         "B6101_for_equality", summary)
    save("parts.csv", "N root child e count model_pct actual_pct delta_pp "
         "nonA_scaled_model_count count_minus_model multiplier_relative_to_nonA", parts)
    save("matched.csv", "N root e_normalized count_A_side count_Q_side g_at_A g_at_Q gap", pairs)
    save("nodes.csv", "N x T_x B_x weight g_raw", nodes)
    save("control.csv", "N shift target A_roots Q_roots model_pct measured_pct lambda_raw", ctrl)
    print("q0 =", float(100*q0), "last row:", [float(v) for v in summary[-1]])


def direct():
    """Plain T, plus a separate block test, without memoization."""
    last = 100000
    count = [0]*65536
    a = d = 0
    for n in range(3, last+1):
        x = n
        hit = False
        while x != 1:
            hit |= x == 103
            if x < len(count):
                count[x] += 1
            x = step(x)
        if not hit:
            continue
        x, ks = n, []
        while x != 1:
            y = 3*x+1 if x % 2 else x
            k = (y & -y).bit_length()-1
            ks.append(k)
            x = y >> k
        rem = sum(ks)
        for i, k in enumerate(ks):
            if 64 <= rem <= 95 and 32 <= rem-k <= 63:
                d += 1
                a += int(i >= 2 and ks[i-2:i+1] == [1,1,1])
            rem -= k
    assert tuple(count) == visits(last)
    assert (d, a) == (30193, 25833)
    print("Plain T and direct blocks verified through", last)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    if "--inverse-only" not in sys.argv:
        direct()
        details()
        mixing()
    if "--counts-only" not in sys.argv:
        word_tables()
        inverse_tables()
    print("Checks passed")
