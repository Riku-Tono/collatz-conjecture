"""Check counts by odd depth at 103. Run with --full for the large cutoffs."""
import argparse
import csv
from pathlib import Path


def check_binary_tree():
    """Check the two-branch construction used in the lower bound."""
    layer = {47}
    for depth in range(1, 10):
        children = set()
        for u in layer:
            candidates = [(2**e * u - 1) // 3 for e in range(1, 7)
                          if 2**e * u % 9 in (4, 7)]
            assert len(candidates) == 2
            for x in candidates:
                assert x > 1 and x % 2 and x % 3 and 3 * x < 64 * u
                y = 3 * x + 1
                assert y // (y & -y) == u
                children.add(x)
        assert len(children) == 2**depth
        layer = children


def forward(limit, k):
    """Independent block test. The arrival at 103 contributes no odd step."""
    visits = crossings = pattern = 0
    for n in range(3, limit + 1):
        x, m, blocks = n, 0, []
        while x not in (1, 103) and m <= k:
            if x % 2:
                x = 3 * x + 1
                m += 1
            length = (x & -x).bit_length() - 1
            x >>= length
            blocks.append(length)
        if x != 103 or m > k:
            continue
        visits += 1
        remaining = 56 + sum(blocks)
        for i, length in enumerate(blocks):
            if 64 <= remaining <= 95 and 32 <= remaining - length <= 63:
                crossings += 1
                pattern += i >= 2 and blocks[i-2:i+1] == [1, 1, 1]
            remaining -= length
    return visits, crossings, pattern


def inverse(limit, k):
    """Enumerate odd nodes. Count the possible initial halvings in one step."""
    # Reversing an odd step multiplies x+1 by 2/3. A reverse halving
    # increases it. A node above limit can therefore still lead to a start.
    cap = [(limit + 1) * 3**r // 2**r - 1 for r in range(k + 1)]
    stack = [(103, k, 0, False, False)]
    visits = crossings = pattern = 0
    while stack:
        x, left, distance, passed, via_a_root = stack.pop()
        # Each start is x * 2**j with 0 <= j < count, where x is odd.
        count = (limit // x).bit_length()
        visits += count
        # 103 has 56 remaining steps. Any odd block source in the band
        # suffices, since the first block exiting below it still has >=56.
        passed |= 8 <= distance <= 39
        if passed:
            crossings += count
        elif distance < 8:
            # Only an initial even block can now supply the crossing.
            crossings += max(0, min(count, 40 - distance) - (8 - distance))
        via_a_root |= x in (47, 143)
        if via_a_root:
            pattern += count
        elif x in (71, 215) and count >= 2:
            pattern += 1  # j = 1 only, giving precisely 142 and 430

        if not left or x % 3 == 0:
            continue
        # The next odd predecessor is (2**e * x - 1) / 3.
        e = 1 if x % 3 == 2 else 2
        while (x << e) <= 3 * cap[left - 1] + 1:
            child = ((x << e) - 1) // 3
            stack.append((child, left - 1, distance + e, passed, via_a_root))
            e += 2
    return visits, crossings, pattern


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    check_binary_tree()
    x = 103
    for _ in range(56):
        assert x > 1
        x = (3*x + 1) // 2 if x % 2 else x // 2
    assert x == 1
    for k in (0, 5, 6, 7, 16):
        assert forward(3090, k) == inverse(3090, k)
    assert inverse(3090, 16)[0] == 604
    small = forward(10**5, 16)
    data = Path(__file__).resolve().parents[1] / "windows103/direct-100000000000.csv"
    with data.open(encoding="utf-8-sig", newline="") as f:
        totals = {int(r["N"]): (int(r["D"]), int(r["A"])) for r in csv.DictReader(f)}
    expected = {
        10**5: (7125, 4459),
        10**7: (116414, 44677),
        10**9: (1409037, 328355),
        10**10: (4347039, 727035),
        10**11: (13803657, 1729819),
    }
    print("N,D_le16,A_le16,D_all,A_all,percent_le16,percent_A,percent_A_deeper")
    for n, restricted in expected.items():
        if not args.full and n > 10**5:
            break
        visits, d, a = inverse(n, 16)
        if n == 10**5:
            assert (visits, d, a) == small
        total, total_a = totals[n]
        assert visits - d == 36 and (d, a) == restricted
        assert 0 <= a <= d < total and 0 <= total_a - a <= total - d
        assert abs(a * total - total_a * d) <= d * (total - d)
        print(f"{n},{d},{a},{total},{total_a},{100*d/total:.6f},"
              f"{100*total_a/total:.6f},{100*(total_a-a)/(total-d):.6f}", flush=True)


if __name__ == "__main__":
    main()
