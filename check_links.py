"""Check shared data across the Collatz studies without rewriting any files.

Python 3.10+, standard library. This compares the saved counts and recalculates
the family ranks. It does not run the large forward scans.
"""

import csv
import hashlib
import math
import struct
from collections import Counter
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FAMILY = ROOT / "family-study" / "family"
ROOTS = (47, 143, 142, 214, 322, 484, 430, 646, 970, 1456, 274, 412)
SLOPES = (18432, 55296, 55296, 82944, 124416, 186624, 165888, 248832,
          373248, 559872, 104976, 157464)
WINDOWS = (10**9, 2*10**9, 5*10**9, 10**10)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def numbers(row, fields):
    return tuple(int(row[k]) for k in fields.split())


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: got {actual!r}, expected {expected!r}")


def benchmark():
    rt = ROOT / "rt550"
    unit = ROOT / "unit-runs"
    conn = ROOT / "connections"
    refs = list(rows(unit / "inputs/reference_sha256.csv"))
    check("RT550 reference hashes", len({r["file"] for r in refs}), 7)
    for r in refs:
        digest = hashlib.sha256((rt / r["file"]).read_bytes()).hexdigest()
        check(r["file"], digest, r["sha256"])

    segments = sorted(numbers(r, "n j q end") for r in rows(rt / "results/rt_occurrences.csv"))
    check("segment count", len(segments), 593)
    for folder in (conn, unit):
        source = sorted(numbers(r, "n j q Tj_n") for r in rows(folder / "inputs/05_intervals.csv"))
        check(f"{folder.name} RT segments match", source == segments, True)

    strict = list(rows(rt / "results/strict_all.csv"))
    check("strict starts in order", [int(r["n"]) for r in strict] == list(range(3, 4615)), True)
    rt_ids = {int(r["n"]) for r in strict if r["rt"] == "1"}
    check("catalogue starts", len(rt_ids), 550)
    check("catalogue membership", rt_ids == {s[0] for s in segments}, True)
    passes = {int(r["n"]): r for r in strict if r["pass_index"]}
    crossing = list(rows(unit / "results/crossings.csv"))
    check("all crossings", len(crossing), 1582)
    check("crossing IDs", {int(r["n"]) for r in crossing} == passes.keys(), True)
    for r in crossing:
        n = int(r["n"])
        s = passes[n]
        check(f"crossing n={n}", numbers(r, "RT tau index source target via_103"),
              numbers(s, "rt total pass_index source target hit103"))
        check(f"face n={n}", (r["class"], int(r["run"]) >= 3), (s["face"], s["A"] == "1"))

    catalogue = {n: r for n, r in passes.items() if n in rt_ids}
    check("RT passes", len(catalogue), 538)
    for path, index, face in (
        (conn / "inputs/08_passes.csv", "first_pass_index", "pass_face_class"),
        (unit / "inputs/08_passes.csv", "first_pass_index", "pass_face_class"),
        (conn / "results/pass_to_hall.csv", "event", "class"),
    ):
        table = list(rows(path))
        check(f"{path.name} rows", len(table), 538)
        check(f"{path.name} starts", {int(r["n"]) for r in table} == catalogue.keys(), True)
        for r in table:
            s = catalogue[int(r["n"])]
            check(f"{path.name} n={r['n']}", (r[index], r[face]), (s["pass_index"], s["face"]))
    edges = Counter(numbers(r, "source target") for r in catalogue.values() if r["A"] == "1")
    check("RT A edges", edges, {(107, 161): 358, (323, 485): 111})

    # The crossing edge alone cannot identify an A-type start.
    x, lengths = 757, []
    for target in (71, 107, 161):
        y = 3*x + 1
        k = (y & -y).bit_length() - 1
        x = y >> k
        check("757 block endpoint", x, target)
        lengths.append(k)
    check("757 block lengths", lengths, [5, 1, 1])
    check("757 strict crossing", (passes[757]["pre3"], passes[757]["A"]), ("5.1.1", "0"))
    print("PASS: 7 RT550 hashes, 593 segments, 538 catalogue crossings, 469 A cases and n=757")

    scale = {int(r["upper_bound"]): r for r in rows(unit / "results/scale.csv")}
    fields = "passes A_starts passes_via_103 A_via_103"
    via = [r for r in passes.values() if r["hit103"] == "1"]
    totals = (len(passes), sum(int(r["A"]) for r in passes.values()),
              len(via), sum(int(r["A"]) for r in via))
    check("strict totals through 4614", totals, (1582, 1168, 1337, 1154))
    check("scale through 4614", numbers(scale[4614], fields), totals)
    previous = 4614
    for r in rows(rt / "results/ranges.csv"):
        check("next range starts", int(r["min_n"]), previous + 1)
        previous = int(r["max_n"])
        totals = tuple(a+b for a, b in zip(totals, numbers(r, "pass A pass_103 A_103")))
        check(f"scale through {previous}", numbers(scale[previous], fields), totals)
    check("scale through 10^7", numbers(scale[10**7], fields + " A_edges"),
          (8516284, 2902197, 3051439, 2606383, 9593))
    return scale


def root_counts(row):
    return tuple(int(row[f"B{x}"]) for x in ROOTS)


def scans(scale, fixed):
    boundary = {int(r["N"]): r for r in rows(ROOT / "boundary103/counts.csv")}
    for n in (4614, 10**5, 10**6, 10**7):
        check(f"unit runs vs boundary N={n}", numbers(scale[n], "passes_via_103 A_via_103 to_161 to_485"),
              numbers(boundary[n], "D A A161 A485"))

    folder = ROOT / "cancellation103"
    summary = {int(r["N"]): r for r in rows(folder / "summary.csv")}
    for n in (10**j for j in range(5, 11)):
        visits = struct.unpack("<65536q", (folder / f"visits-{n}.bin").read_bytes())
        counts = tuple(visits[x] for x in ROOTS)
        check(f"103 stem N={n}", visits[103], sum(counts) + 15)
        # The saved scans found no visits to the high exclusion set for these N.
        d, a = visits[103] - 36, counts[0] + counts[1] + 2
        check(f"summary N={n}", numbers(summary[n], "D A nonA B6101 B10844"),
              (d, a, d-a, visits[6101], visits[10844]))
        if n <= 10**9:
            check(f"boundary roots N={n}", root_counts(boundary[n]), counts)
            check(f"boundary counts N={n}", numbers(boundary[n], "D A stem low leaps"),
                  (d, a, 15, 36, 0))
        if n >= 10**6:
            check(f"family roots t=0 N={n}", fixed[n, 0], counts)
    raw = fixed[10**10, 0]
    check("12-root totals at 10^10", (sum(raw[:2]), sum(raw)), (2599644584, 3045402118))
    check("strict totals at 10^10", numbers(summary[10**10], "A D B6101 B10844"),
          (2599644586, 3045402097, 178418338, 169028608))
    print("PASS: scale through 10^7, 6 visit files, 60 common family counts, raw and strict totals")


def score(counts, weights):
    # Clear the common denominator of both deviations before computing E.
    total, mass = sum(counts), sum(weights)
    a, b = (counts[i]*mass - weights[i]*total for i in (0, 1))
    return Fraction(abs(a+b), abs(a)+abs(b))


def ranks(fixed):
    cumulative, disjoint = {}, {}
    for t in range(2188):
        roots = [x+t*k for x, k in zip(ROOTS, SLOPES)]
        common = math.lcm(*roots)
        weights = [(0, 20, 40, 0, 17, 10, 0, 5, 34)[x % 9] * (common // x) for x in roots]
        previous = (0,) * 12
        parts = []
        for n in WINDOWS:
            counts = fixed[n, t]
            delta = tuple(x-y for x, y in zip(counts, previous))
            if min(delta) < 0:
                raise ValueError(f"decreasing family count at N={n}, t={t}")
            cumulative[n, t] = score(counts, weights)
            parts.append(score(delta, weights))
            previous = counts
        disjoint[t] = max(parts)
    comparison = {int(r["argument"]): r for r in rows(FAMILY / "comparison.csv") if r["kind"] == "fixed"}
    for n, expected in zip(WINDOWS, (4, 1, 4, 4)):
        rank = 1 + sum(cumulative[n, t] < cumulative[n, 0] for t in range(1, 2188))
        check(f"rank N={n}", rank, expected)
        check(f"comparison N={n}", numbers(comparison[n], "controls rank_E"), (2187, rank))
        check(f"E N={n}", comparison[n]["e0"], format(float(cumulative[n, 0]), ".13g"))

    worst = {t: max(cumulative[n, t] for n in WINDOWS) for t in range(2188)}
    for path, column, scores in (("persistence.csv", "worst_E", worst),
                                 ("interval-worst.csv", "max_E", disjoint)):
        ordered = sorted(scores, key=scores.get)
        check(f"{path} top two", ordered[:2], [0, 945])
        table = list(rows(FAMILY / path))
        check(f"{path} rows", len(table), 2188)
        for t, r in zip(ordered, table):
            check(f"{path} t={t}", (int(r["t"]), r[column]), (t, format(float(scores[t]), ".13g")))
    print("PASS: exact 12-root ranks 4/1/4/4, both worst-E tables for 2,188 families")


def main():
    scale = benchmark()
    fixed = {}
    for r in rows(FAMILY / "family.csv"):
        if r["kind"] == "fixed":
            key = numbers(r, "N t")
            if key in fixed:
                raise ValueError(f"duplicate family row (N, t)={key}")
            fixed[key] = root_counts(r)
    scans(scale, fixed)
    ranks(fixed)


if __name__ == "__main__":
    main()
