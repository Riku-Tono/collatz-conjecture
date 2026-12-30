"""Exact visit counts for the shifted 103 family. Python 3.10+, stdlib only.
Run python check_family.py [N] [max_t] > counts.csv
Each start in [3,N] contributes to every marked integer it visits once.
The columns B_r refer to the translated root whose value at t=0 is r.
Rel_A and Rel_D translate the block windows by tau(c_t)-56.
"""
from array import array
import csv
import sys

BASE = (47,143,142,214,322,484,430,646,970,1456,274,412,103)
SLOPE = (18432,55296,55296,82944,124416,186624,165888,248832,
         373248,559872,104976,157464,39366)

def T(n):
    return (3*n+1)//2 if n%2 else n//2

def pre(x):
    return {2*x} | ({(2*x-1)//3} if x%3==2 else set())

def family(t):
    r = [b+s*t for b,s in zip(BASE,SLOPE)]
    assert all((v-b)%9==0 for v,b in zip(r,BASE))
    stem = set()
    for v in r[:2]:
        for _ in range(10):
            v = T(v)
            stem.add(v)
        assert v==r[-1]
    assert len(stem)==15 and not set(r[:-1]) & stem
    assert set.union(*(pre(v) for v in stem)) == (stem-{r[-1]}) | set(r[:-1])
    low,layer = {r[-1]}, {r[-1]}
    for _ in range(7):
        layer = set.union(*(pre(v) for v in layer))
        low |= layer
    assert len(low)==36 and len(layer)==11
    return r,stem,low,{v<<32 for v in layer}

def counts(N,marks):
    # First target met, using the previously resolved part of each trajectory.
    # Zero is a miss. Labels are propagated downstream in a separate pass.
    index = {v:i for i,v in enumerate(sorted(marks),1)}
    total = [0]*(1+len(index))
    memo = array('I',[0])*(N+1)
    for start in range(3,N+1):
        x = start
        steps = 0
        while x>=start and x not in index:
            x = (3*x+1)//2 if x&1 else x//2
            steps += 1
            if steps>20000:
                raise RuntimeError(('descent cap',start))
        label = memo[x] if x<start else index[x]
        memo[start] = label
        total[label] += 1
    assert sum(total)==N-2
    visits = dict.fromkeys(index,0)
    for v,label in index.items():
        x = v
        for _ in range(20000):
            if x==1:
                break
            if x in visits:
                visits[x] += total[label]
            x = T(x)
        else:
            raise RuntimeError(('marked orbit cap',v))
    return visits

def main(N,tmax):
    rows = [family(t) for t in range(tmax+1)]
    marks = {x for r,_,_,high in rows for x in set(r)|high}
    b = counts(N,marks)
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['N','t',*(f'B_{x}' for x in BASE),'stem','low','leap','Rel_A','Rel_D'])
    for t,(r,stem,low,high) in enumerate(rows):
        visit = [b[x] for x in r]
        small = sum(x<=N for x in stem)
        assert sum(visit[:-1])+small==visit[-1],(t,N)
        short = sum(x<=N for x in low)
        leap = sum(b[w]-int(w<=N) for w in high)
        a = visit[0]+visit[1]+int(r[2]<=N)+int(r[6]<=N)
        d = visit[-1]-short-leap
        assert 0<=a<=d
        out.writerow([N,t,*visit,small,short,leap,a,d])

if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 10**7,
         int(sys.argv[2]) if len(sys.argv)>2 else 729)
