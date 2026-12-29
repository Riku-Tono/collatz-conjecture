"""Optional sensitivity checks on two disjoint integer ranges.
Run from the same directory as audit.py. No RT classification is used here.
"""
import csv
from pathlib import Path
from audit import word, require


def evaluate(lo, hi):
    counts = [0, 0, 0, 0]
    for n in range(lo, hi+1):
        w, states = word(n, True)
        r = sum(w)
        for i, k in enumerate(w):
            if r < 64:
                break
            if r <= 95 and 32 <= r-k <= 63:
                face = i >= 2 and w[i-2:i+1] == [1, 1, 1]
                counts[0] += 1
                counts[1] += int(face)
                if 103 in states:
                    counts[2] += 1
                    counts[3] += int(face)
                    require(face == (47 in states or 143 in states or n in (142, 430)),
                            "branch through 103")
                break
            r -= k
    return [lo, hi] + counts


if __name__ == "__main__":
    rows = [evaluate(4615, 100000), evaluate(100001, 1000000)]
    require(rows[0][2:] == [52133, 26256, 28856, 24679], "first range")
    require(rows[1][2:] == [655130, 258606, 275502, 235742], "second range")
    dest = Path("results")
    dest.mkdir(exist_ok=True)
    with (dest/"ranges.csv").open("w",encoding="utf-8",newline="") as f:
        writer = csv.writer(f,lineterminator="\n")
        writer.writerow(["min_n","max_n","pass","A","pass_103","A_103"])
        writer.writerows(rows)
    print(rows)
