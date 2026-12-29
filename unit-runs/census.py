"""Exact first-hit enumeration, with two independent inverse recursions."""
from collections import Counter
from pathlib import Path
import csv
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent

def by_blocks(y, budget):
    """Odd ancestors of odd y with exactly budget shortcut steps."""
    if budget == 0:
        yield y
        return
    r = y % 3
    if not r:
        return
    # k even for y=1 (mod 3), odd for y=2 (mod 3). Skip the loop at 1.
    first = 4 if y == 1 else 3 - r
    for k in range(first, budget+1, 2):
        x = ((y << k) - 1) // 3
        if k == budget:
            yield x
        elif x % 3:
            yield from by_blocks(x, budget-k)

def by_steps(y, budget):
    """Reverse the shortcut map one step at a time, observing only odd leaves."""
    if not budget:
        if y & 1:
            yield y
        return
    if y % 3 == 0:
        return  # all ancestors are even at any positive depth
    if budget > 1:
        yield from by_steps(2*y, budget-1)
    if y != 2 and y % 3 == 2:
        x = (2*y-1)//3
        if budget == 1:
            yield x
        else:
            yield from by_steps(x, budget-1)

def v3(n):
    h = 0
    while n % 3 == 0:
        n //= 3
        h += 1
    return h

def summarize(stream):
    hist, totals, minima, residues = Counter(), Counter(), {}, Counter()
    for y in stream:
        h = v3(y+1)
        hist[h] += 1
        totals[h] += y
        if h not in minima or y < minima[h]:
            minima[h] = y
        if h >= 2:
            residues[y % 54] += 1
    return hist, totals, minima, residues

def enumerate_layer(output, method='both'):
    def visit(f):
        t = perf_counter()
        counts = summarize(f(1,63))
        print(f.__name__, sum(counts[0].values()), 'odd targets', dict(sorted(counts[-1].items())),
              round(perf_counter()-t,2),'s',flush=True)
        return counts
    if method == 'both':
        c = visit(by_blocks)
        if visit(by_steps) != c:
            raise ValueError('inverse counts disagree')
    else:
        c = visit({'blocks':by_blocks,'steps':by_steps}[method])
    hist, totals, minima, residues = c
    if sum(hist.values()) != 12474275 or residues != {17:462158,35:462496,53:462298}:
        raise ValueError('unexpected census')
    with output.open('w',encoding='utf-8',newline='') as out:
        w = csv.writer(out,lineterminator='\n')
        w.writerow(['v3_y_plus_1','odd_targets','minimum_y','sum_y','max_odd_units','max_strict_units'])
        for h in sorted(hist):
            w.writerow([h,hist[h],minima[h],totals[h],h,h+1])
    print('A edges',sum(residues.values()),'odd-chain possible',residues[53],flush=True)

if __name__ == '__main__':
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        path = Path(d)/'census.csv'
        enumerate_layer(path,sys.argv[1] if len(sys.argv)>1 else 'both')
        if path.read_bytes() != (ROOT/'results/census.csv').read_bytes():
            raise ValueError('reference mismatch')
        print('PASS: census')
