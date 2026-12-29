"""Independent tests. Python 3.10+. No third-party modules.
python verify.py [N]   (default 100000; direct forward and reverse checks)
"""
import math
import sys
from fractions import Fraction as F

roots = (47,143,142,214,322,484,430,646,970,1456,274,412)
stem = {103,206,137,91,182,121,242,161,107,71,364,728,485,323,215}
def pre(x):
    return {2*x} | ({(2*x-1)//3} if x%3==2 else set())

layers = [{103}]
for _ in range(7):
    layers.append(set().union(*(pre(x) for x in layers[-1])))
low = set.union(*layers)
high = {u<<32 for u in layers[-1]}
assert len(low) == 36 and len(high) == 11 and len(stem) == 15
assert set.union(*(pre(x) for x in stem)) == (stem-{103}) | set(roots)
assert set(roots).isdisjoint(stem)
coef = [sum((F(3,2**e) for e in range(1,7) if (2**e*r)%9 in (4,7)), F(0))*F(64,63) for r in range(9)]
assert [21*c for c in coef] == [0,20,40,0,17,10,0,5,34]

def w(r):
    return coef[r%9]/r

def live(r, max_e):
    for e in range(1,max_e+1):
        k = (r<<e)-1
        if k%9 in (3,6):
            yield k//3

def h(r,d):
    if not d:
        return 1/r
    return math.fsum(h(p,d-1) for p in live(r,48))

def classify(n):
    # Direct block method. Return 0 outside D, 1 for D minus A, 2/3 for the edges.
    here, lengths, hit = [], [], False
    while n!=1:
        if len(here)>10000:
            raise RuntimeError("block cap")
        hit |= n==103
        here.append(n)
        m = 3*n+1 if n%2 else n
        k = (m & -m).bit_length()-1
        lengths.append(k)
        n = m >> k
    if not hit:
        return 0
    r = sum(lengths)
    for j,k in enumerate(lengths):
        if 64<=r<=95 and 32<=r-k<=63:
            if j>=2 and lengths[j-2:j+1]==[1,1,1]:
                return {107:2,323:3}[here[j]]
            return 1
        r -= k
    return 0

def split(n):
    x = n
    for _ in range(10001):
        if x in high and x!=n:
            return 0, -1
        if x in stem or x in roots:
            if n in low:
                return 0, x
            if x==47 or n==142:
                return 2, x
            if x==143 or n==430:
                return 3, x
            return 1, x
        if x==1:
            return 0, 0
        x = (3*x+1)//2 if x%2 else x//2
    raise RuntimeError("step cap")

def main(limit):
    assert 4614<=limit<=10**9
    for b in high:
        assert classify(b)==split(b)[0]==1
        for n in pre(b):
            assert classify(n)==split(n)[0]==0
    for n in sorted(low|stem|set(roots)|{142,430,757}):
        assert classify(n)==split(n)[0]
    init = [sum(map(w,roots[:2])),sum(map(w,roots[2:]))-sum(map(w,high))]
    print("one-layer linear %",float(100*init[0]/sum(init)))
    for d in (1,2,3):
        a = sum(h(r,d) for r in roots[:2])
        b = sum(h(r,d) for r in roots[2:])-sum(h(r,d) for r in high)
        print("depth",d,"reciprocal %",100*a/(a+b))
    count = [0]*4
    flux = list(map(float,init))
    # For M<min(high) with no high-root visits, F_M(high)=w(high).
    boundary = [0.0,-float(sum(map(w,high)))]
    for n in range(3,limit+1):
        state = classify(n)
        s,r = split(n)
        assert state==s,(n,state,s,r)
        count[s]+=1
        if r==-1:
            raise AssertionError("unexpected high visit")
        if r in roots:
            j = int(r not in roots[:2])
            if n%3==2:
                p=(2*n-1)//3
                if p%3:
                    flux[j]+=float(w(p))-1.5/n
            if 2*n>limit:
                boundary[j]+=float(w(2*n))
            if n%2 and 3*n+1>2*limit:
                boundary[j]-=float(w(n))
        if n in (4614,10**5,10**6,10**7,limit):
            print("N D A A161 A485 percent flux_percent",n,sum(count[1:]),sum(count[2:]),*count[2:],
                  100*sum(count[2:])/sum(count[1:]),100*flux[0]/sum(flux))
    assert all(abs(a-b)<1e-10 for a,b in zip(flux,boundary)),(flux,boundary)
    print("all tests passed")
if __name__=="__main__":
    main(int(sys.argv[1]) if len(sys.argv)>1 else 100000)
