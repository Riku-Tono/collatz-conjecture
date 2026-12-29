"""Finite forward counts. Odd tails are memoized. No external data."""
from array import array
from collections import Counter
import csv
from pathlib import Path
import tempfile
from time import perf_counter

ROOT = Path(__file__).resolve().parent
LIMITS = (4614,100_000,1_000_000,10_000_000)

def rows(path,fields,values):
    with path.open('w',encoding='utf-8',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(values)

def scale(dest):
    start = perf_counter()
    size=LIMITS[-1]//2+1
    remaining=array('H',[0])*size
    flags=bytearray(size)  # bit 0 pass, bit 1 visit to 103
    marked=array('Q',[0])*size  # landing y of the ordinary odd three-step chain
    changes=[]
    hits=Counter()
    via=passes=via_a=0
    for n in range(3,LIMITS[-1]+1):
        if n%2:
            x=n
            stack=[]
            while x>=n:
                raw=3*x+1
                k=(raw & -raw).bit_length()-1
                stack.append((x,k))
                if len(stack)>10000:
                    raise ArithmeticError('forward step guard')
                x=raw>>k
            i=x>>1
            r,flag,y=remaining[i],flags[i],marked[i]
            for x,k in reversed(stack):
                if 32<=r<=63 and 64<=r+k<=95:
                    flag |= 1
                if x==103:
                    flag |= 2
                r+=k
                if r==66 and x%16==15:
                    y=54*((x+1)//16)-1
            i=n>>1
            remaining[i],flags[i],marked[i]=r,flag,y
        else:
            k=(n & -n).bit_length()-1
            i=n>>(k+1)
            r,flag,y=remaining[i],flags[i],marked[i]
            if 32<=r<=63 and 64<=r+k<=95:
                flag |= 1
            if r+k==66 and n%16==14:
                # Only at the original start. Never copy this override to another n.
                y=18*((n+2)//16)-1
        if flag & 1:
            passes+=1
            via+=int(flag==3)
        if y:
            if not (flag & 1) or (flag==3)!=(y in (161,485)):
                raise ValueError(('edge inconsistency',n))
            hits[y]+=1
            via_a+=int(flag==3)
        if n in LIMITS:
            values=[n,passes,sum(hits.values()),len(hits),sum(k==1 for k in hits.values()),
                    sum(v%54!=53 for v in hits),hits[161],hits[485],via,via_a]
            if n==1_000_000:
                rows(dest/'edges_1M.csv','source target A_starts',(((2*v-1)//3,v,hits[v]) for v in sorted(hits)))
                if values!=[1000000,708845,286030,1509,898,600,187848,73727,305695,261575]:
                    raise ValueError(values)
            changes.append(values)
            print(values,round(perf_counter()-start,2),'s',flush=True)
    rows(dest/'scale.csv','upper_bound passes A_starts A_edges singleton_edges initial_even_only_edges to_161 to_485 passes_via_103 A_via_103',changes)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        scale(Path(d))
        for f in Path(d).glob('*.csv'):
            if f.read_bytes() != (ROOT/'results'/f.name).read_bytes():
                raise ValueError(f.name)
    print('PASS: finite range tables')
