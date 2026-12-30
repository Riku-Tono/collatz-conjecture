"""Check inverse-branch addition at 263. Only integer bounds decide the tests."""

import sys
from math import factorial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "projection53"))
from certify import B, Q, Ball, ceil, exp, get_root, log_ratio, one

X = 1 << 23
Y = 3*X//2
DEG = 10**8
N = 12
NODES = (103, 310, 466, 700, 175, 526, 263)


def T(x):
    return x//2 if not x%2 else (3*x+1)//2


def orbit(n):
    for _ in range(2000):
        yield n
        if n == 1:
            return
        n = T(n)
    raise RuntimeError("orbit limit")


def buckets(nodes):
    # ID 0 means the trajectory misses every node.
    first = bytearray(Y+1)
    top = max(nodes)
    for i, r in enumerate(nodes, 1):
        first[r] = i
    for n in range(2, Y+1):
        if first[n]:
            continue
        x = n
        steps = 0
        while x >= n:
            if x <= top and first[x]:
                break
            x = x//2 if not x%2 else (3*x+1)//2
            steps += 1
            assert steps < 2000
        first[n] = first[x]
    return first


def moments(nodes, first, z, a, b):
    assert 2**21 * 5**100 < 6**100
    powers = [one]
    for _ in range(23):
        powers.append(powers[-1]*a)
    base = [exp(-z*log_ratio(i, B)) for i in range(B, 2*B+1)]
    coeff = [one]
    for j in range(1, N):
        coeff.append(-coeff[-1]*(z+one*(j-1))/j)
    # coefficients of (m-hi)^j in (m/hi)^(-z), before division by hi^j
    sums = [Ball() for _ in range(len(nodes)+1)]
    mass = [[0, 0] for _ in sums]
    for k in (22, 23):
        width = (1<<k)//B
        for i in range(1, (B if k == 22 else B//2)+1):
            hi = (1<<k)+i*width
            lo = hi-width
            terms = {}
            for m in range(lo+1, hi+1):
                h = first[m]
                if not h:
                    continue
                if h not in terms:
                    terms[h] = [0]*N
                v = terms[h]
                t = m-hi
                p = 1
                for j in range(N):
                    v[j] += p
                    p *= t
            anchor = powers[k]*base[i]
            for h, v in terms.items():
                mass[h][k-22] += v[0]
                s = one*v[0]
                for j in range(1, N):
                    s = s+coeff[j]*v[j]/(hi**j)
                rem = ceil(6*Q*v[0]*492**N, 5*lo*factorial(N)*B**N)
                sums[h] = sums[h]+(anchor*s).inflate(rem)*(a if k == 22 else -b)
    assert hi == Y
    boundary = {}
    counts = {}
    for r in nodes:
        ids = [i for i, h in enumerate(nodes, 1) if r in orbit(h)]
        boundary[r] = sum((sums[i] for i in ids), Ball())
        counts[r] = [sum(mass[i][j] for i in ids) for j in (0, 1)]
    return boundary, counts


def divide(u, v):
    # Center = floor of complex quotient of centers on the Q-grid.
    assert v.lower() > 0
    den = v.x*v.x+v.y*v.y
    x = (u.x*v.x+u.y*v.y)*Q//den
    y = (u.y*v.x-u.x*v.y)*Q//den
    center = Ball(x, y)
    rad = ceil((u-center*v).upper()*Q, v.lower())
    return center.inflate(rad)


def arctan_inv(n):
    s = 0
    for i in range(48):
        s += Q*(-1)**i//((2*i+1)*n**(2*i+1))
    assert 97*n**97 > Q
    return Ball(s, 0, 49)

pi = arctan_inv(5)*16-arctan_inv(239)*4
assert 3*Q < pi.lower() < pi.upper() < 4*Q


def angle(v):
    # Directed principal angle in degrees on the DEG-grid.
    assert v.lower() > 0
    if v.y > v.e:
        lo, hi = 0, 180*DEG
    else:
        assert v.y < -v.e
        lo, hi = -180*DEG, 0
    while hi-lo > 1:
        m = (hi+lo)//2
        alpha = pi*(-m)/(180*DEG)
        t = v*exp(Ball(0, alpha.x, alpha.e))
        if t.y > t.e:
            lo = m
        elif t.y < -t.e:
            hi = m
        else:
            # Rare case where the interval straddles a grid point.
            for i in (m-1, m+1):
                alpha = pi*(-i)/(180*DEG)
                t = v*exp(Ball(0, alpha.x, alpha.e))
                assert t.y > t.e if i < m else t.y < -t.e
            return m-1, m+1
    return lo, hi


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    z, a, b, d = get_root()
    for r in NODES:
        path = list(orbit(r))
        assert 263 in path and len(path) == len(set(path))
    assert T(175) == T(526) == 263
    for u, side in [(103, 310), (155, 466), (233, 700)]:
        assert T(u) == T(side) and side == 2*T(u)
    assert T(350) == 175 and 175 % 3 != 2
    c, counts = moments(NODES, buckets(NODES), z, a, b)
    for v, children in [(175, (103, 310, 466, 700)), (263, (175, 526))]:
        assert v <= X//2
        assert (c[v] - sum((c[r] for r in children), Ball())).lower() == 0
        for i in range(2):
            assert counts[v][i] == sum(counts[r][i] for r in children)
    assert counts[175] == [1329790, 1328705] and counts[526] == [41447, 41560]
    A, B2, S = c[175], c[526], c[263]  # common factor d
    assert B2.upper() < S.lower() and S.upper() < A.lower()
    assert S.upper()**2 + B2.upper()**2 < A.lower()**2
    ratio = divide(B2, A)
    assert ratio.lower()*10**12 > 289165433220*Q
    assert ratio.upper()*10**12 < 289165433221*Q
    for u, v, low, high in [
        (175, 526, 14591548942, 14591548943),
        (175, 263, 1202892631, 1202892632),
        (526, 263, -13388656312, -13388656311),
        (103, 263, -44465656, -44465652),
    ]:
        left, right = angle(divide(c[v], c[u]))
        assert low <= left < right <= high
        print(f"C{v}/C{u} angle in [{left}, {right}] x 10^-8 degrees")
    print("PASS: two disjoint inverse branches at 263, X = 2^23")


if __name__ == "__main__":
    main()
