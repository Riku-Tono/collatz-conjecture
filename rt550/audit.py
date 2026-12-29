"""Recompute a finite Collatz audit, using only Python 3.10+ stdlib.
Usage: python audit.py [--out results]
No data file, network access or non-standard package is needed.
Reference: Rozier and Terracol, arXiv:2502.00948v5, Def. 1.1 and App. C.
This program enumerates only 3 <= n <= 4614 and 1 <= j <= 92.
"""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path


def require(condition, label):
    if not condition:
        raise ValueError(f"Failed check: {label}")


def T(x):
    return (3*x + 1)//2 if x % 2 else x//2


def enumerate_rt():
    for n in range(3, 4615):
        x, q, visited = n, 0, {n}
        for j in range(1, 93):
            q += x % 2
            x = T(x)
            visited.add(x)
            if 3**q < 2**j and x >= n:
                yield dict(n=n, j=j, q=q, end=x, gap=x-n,
                           hit11=int(11 in visited), hit103=int(103 in visited))


def v2(y):
    return (y & -y).bit_length() - 1


def word(n, strict):
    a = v2(n)
    x = n >> a
    w, path = ([a], [n]) if strict and a else ([], [])
    while x != 1:
        require(len(w) < 10000, "guard reached before 1")
        path.append(x)
        y = 3*x + 1
        k = v2(y)
        w.append(k)
        x = y >> k
    return w, path + [1]


def scan(n, strict):
    w, path = word(n, strict)
    total = R = sum(w)
    entry = cross = finish = None
    history = []
    out = dict(n=n, mode="original_n_strict" if strict else "odd_core",
               hit103=int(103 in path), hit47=int(47 in path), hit143=int(143 in path),
               total=total, focus=0, entry_index=None, pass_index=None,
               pass_end_T=None, entry_is_pass=None, from_R=None, to_R=None,
               source=None, target=None, k=None, pre3=None, face="none",
               A=0, continuous=None, lower_source=None, lower_target=None, lower_R=None)
    for i, k in enumerate(w):
        y = path[i]
        for _ in range(k):
            y = T(y)
        require(y == path[i+1], "shortened step alignment")
        after = R - k
        out["focus"] += int(32 <= R <= 127)
        if 64 <= R <= 95:
            if entry is None:
                entry = i
                out["entry_index"] = i
            recent = w[max(0, i-2):i+1]
            is_a = recent == [1, 1, 1]
            history.append(is_a)
            if 32 <= after <= 63:
                require(cross is None, "unique crossing")
                cross = i
                lab = ("A" if is_a else "Other") + ("_start" if entry == 0 else "_inflow")
                continuous = int(all(history[history.index(True):])) if is_a else None
                out.update(pass_index=i, pass_end_T=total-after, entry_is_pass=int(entry==i),
                           from_R=R, to_R=after, source=path[i], target=path[i+1], k=k,
                           pre3=".".join(map(str, recent)), face=lab,
                           A=int(is_a), continuous=continuous)
        if 32 <= R <= 63 and 16 <= after <= 31:
            require(finish is None, "unique lower crossing")
            finish = i
            out.update(lower_source=path[i], lower_target=path[i+1], lower_R=R)
        R = after
    require(R == 0, "end of word")
    if out["hit103"]:
        predicted = (47 in path or 143 in path or (strict and n in (142, 430)))
        require(out["A"] == predicted, "conditional inverse-tree criterion")
        if predicted:
            require((out["source"], out["target"]) in {(107,161), (323,485)}, "A edges")
    return out


def inverses(steps):
    layer = {103}
    for _ in range(steps):
        layer = {2*y for y in layer} | {(2*y-1)//3 for y in layer if y%3 == 2}
    return sorted(layer)


def table(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main(outdir):
    occurrences = list(enumerate_rt())
    rt = {r["n"] for r in occurrences}
    require(len(occurrences)==593 and len(rt)==550, "RT counts")
    require(all(r["gap"] > 0 for r in occurrences), "acyclic")
    require(sum(r["hit103"] for r in occurrences)==588, "RT common state")
    require(sum(r["hit11"] for r in occurrences)==5, "RT other common state")
    require(sum(word(103, True)[0])==56, "remaining time at 103")
    odd65 = [y for y in inverses(9) if y%2]
    require(odd65==[71, 215, 645, 1941, 5845, 5859], "odd depth-9 inverse list")
    require([y for y in odd65 if y%8==7]==[71,215], "two consecutive unit moves")
    require([y for y in inverses(10) if y%16 in (14,15)]==[47,142,143,430],
            "depth-10 inverse list")
    rows = []
    for n in range(3, 4615):
        s = scan(n, True)
        s["rt"] = int(n in rt)
        rows.append(s)
    strict = [s for s in rows if s["rt"]]
    odd = [scan(n, False) for n in sorted(rt)]
    by_n = {s["n"]:s for s in strict}
    for r in occurrences:
        s = by_n[r["n"]]
        end = s["pass_end_T"]
        r.update(strict_face=s["face"], pass_end_T=end,
                 j_minus_pass_end=None if end is None else r["j"]-end)
    slacks = [r["j_minus_pass_end"] for r in occurrences if r["pass_end_T"] is not None]
    require(len(slacks)==581 and min(slacks)>=0, "RT interval containment")
    results = {}
    for group, name in [(strict,"strict"),(odd,"odd_core")]:
        results[name] = dict(faces=dict(Counter(s["face"] for s in group)),
                             focus=sum(s["focus"] for s in group),
                             entry_is_pass=sum(s["entry_is_pass"] or 0 for s in group),
                             continuous=dict(Counter(s["face"] for s in group if s["continuous"])))
    require(results["strict"]["faces"]==dict(A_start=365, A_inflow=104,
            Other_start=66, Other_inflow=3, none=12), "strict classes")
    require(results["strict"]["continuous"]==dict(A_start=266, A_inflow=57), "maintenance")
    require(results["odd_core"]["faces"]==dict(A_start=377, A_inflow=91,
            Other_start=66, Other_inflow=2, none=14), "odd core classes")
    require((results["strict"]["focus"],results["odd_core"]["focus"])==(19137,18882),
            "focus rows")
    require((results["strict"]["entry_is_pass"],results["odd_core"]["entry_is_pass"])==(5,7),
            "entry and passage")
    require(not any(s["entry_is_pass"] and s["A"] for s in strict), "entry A")
    paths = Counter((s["source"],s["target"],s["face"]) for s in strict if s["face"]!="none")
    edge_table = [dict(source=x, target=y, face=c, count=count)
                  for (x,y,c),count in sorted(paths.items())]
    lower = Counter((s["lower_source"],s["lower_target"],s["lower_R"]) for s in strict
                    if s["lower_R"] is not None)
    require(lower=={(2429,911,32):545}, "lower edge")
    starts = [s for s in strict if s["A"]]
    require(Counter(s["source"] for s in starts)=={107:358,323:111}, "two edges")
    require((sum(s["hit47"] for s in starts),sum(s["hit143"] for s in starts),
             [s["n"] for s in starts if not (s["hit47"] or s["hit143"])])==(358,110,[430]),
            "strict paths")
    rates = []
    for member, conditioned in [(1,False),(0,False),(1,True),(0,True)]:
        eligible = [s for s in rows if s["rt"]==member and s["pass_index"] is not None
                    and (not conditioned or s["hit103"])]
        a = sum(s["A"] for s in eligible)
        rates.append(dict(rt=member, require_103=int(conditioned), A=a, passes=len(eligible),
                          percent=round(100*a/len(eligible),6)))
    require([(r["A"],r["passes"]) for r in rates]==[(469,538),(699,1044),(469,538),(685,799)],
            "finite comparisons")
    results.update(occurrences=len(occurrences), rt_starts=len(rt), with_pass=len(slacks),
                   slack_min=min(slacks), slack_max=max(slacks), odd_at_R65=odd65,
                   inverse_depth10=inverses(10), shares=rates)
    outdir.mkdir(exist_ok=True, parents=True)
    table(outdir/"rt_occurrences.csv",occurrences)
    table(outdir/"strict_all.csv",rows)
    table(outdir/"odd_core_rt.csv",odd)
    table(outdir/"strict_rt_edges.csv",edge_table)
    table(outdir/"shares.csv",rates)
    payload = json.dumps(results, indent=2, sort_keys=True)
    (outdir/"summary.json").write_text(payload+"\n",encoding="utf-8",newline="\n")
    print(payload)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=Path("results"))
    main(parser.parse_args().out)
