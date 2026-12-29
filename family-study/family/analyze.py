"""Analyze the twelve-root family. Python >=3.10, standard library only.
Run after run.ps1 and check-gap.ps1, from this directory.
"""
import csv,math,statistics,sys
from functools import cache
from collections import defaultdict
from pathlib import Path
from fractions import Fraction
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'validation'))
from check_family import family,BASE,SLOPE
top=2187
windows=[10**9,2*10**9,5*10**9,10**10]
coeff=[0,20,40,0,17,10,0,5,34]
@cache
def targets(t):
    r,s,l,j=family(t)
    assert r[1]==3*r[0]+2
    q=[Fraction(coeff[v%9],v) for v in r[:-1]]
    return r,s,l,q[0]/sum(q),q[1]/sum(q)
def stats(a,b,s,x,y):
    # exact for signs and ranks
    u=Fraction(a,s)-x;v=Fraction(b,s)-y
    assert u or v
    return dict(size=s,obs=100*Fraction(a+b,s),expected=100*(x+y),a_pct=100*Fraction(a,s),
       b_pct=100*Fraction(b,s),da=100*u,db=100*v,absolute_pp=100*abs(u+v),
       E=abs(u+v)/(abs(u)+abs(v)),opposite=int(u*v<0))
def rounded(obj):
    return {k:(format(float(v),'.13g') if isinstance(v,(float,Fraction)) else v) for k,v in obj.items()}
def save(name,rows):
    with open(name,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
        for row in rows:w.writerow(rounded(row))
def load_data(file='family.csv'):
    results=defaultdict(dict);compare={}
    with open('../validation/roots-1e7.csv',encoding='utf-8-sig') as f:
        for r in csv.DictReader(f): compare[int(r['t'])]=r
    checked=0
    with open(file,encoding='utf-8-sig') as f:
        for z in csv.DictReader(f):
            kind=z['kind'];arg,t,N=map(int,[z['argument'],z['t'],z['N']])
            if kind=='fixed' and N<10**8 and N!=10**7: continue
            c=[int(z['B'+str(b)]) for b in BASE[:-1]];s=sum(c)
            roots,stem,low,x,y=targets(t)
            # Shift the R-window by tau(c_t)-56. NoGap.cs separately checks the
            # absence of high jumps at this range. 12-root metrics do not use it.
            D=s+sum(v<=N for v in stem)-sum(v<=N for v in low)
            a=c[0]+(roots[2]<=N);b=c[1]+(roots[6]<=N)
            if kind=='fixed' and N==10**7:
                if t in compare:
                    r=compare[t];assert c==[int(r['B_'+str(j)]) for j in BASE[:-1]]
                    assert D==int(r['Rel_D']) and a+b==int(r['Rel_A'])
                    checked+=1
                continue
            if kind=='equal':assert s==arg
            if kind=='scale':assert N==arg*roots[-1]
            vals=stats(*c[:2],s,x,y)
            row=dict(kind=kind,argument=arg,t=t,c=roots[-1],N=N,**vals)
            if D>0:
                q=stats(a,b,D,x,y)
                row.update(D=D,A=a+b,rel_pct=q['obs'],rel_E=q['E'])
            else:row.update(D=D,A=0,rel_pct='',rel_E='')
            results[kind,arg][t]=row
    assert checked==730
    assert all(len(results['fixed',n])==top+1 for n in windows)
    assert len(results['scale',100])==len(results['equal',1000])==top+1
    return results
def summarize(s):
    x=s[0];v=[r for t,r in s.items() if t]; m=len(v)
    def rank(key):return 1+sum(r[key]<x[key] for r in v)
    return dict(kind=x['kind'],argument=x['argument'],controls=m,n0=x['N'],size0=x['size'],
        e0=x['E'],rank_E=rank('E'),rank_pp=rank('absolute_pp'),rank_shifted=rank('rel_E'),
        median_E=statistics.median(r['E'] for r in v),opposite=sum(r['opposite'] for r in v),
        below_01=sum(r['E']<=Fraction(1,100) for r in v),
        below_001=sum(r['E']<=Fraction(1,1000) for r in v),
        min_size=min(r['size'] for r in v),max_size=max(r['size'] for r in v))
def persistence(data):
    records=[]
    for t in range(top+1):
        seq=[data['fixed',n][t] for n in windows]
        records.append(dict(t=t,**{'E_'+str(n):r['E'] for n,r in zip(windows,seq)},
            worst_E=max(r['E'] for r in seq),worst_pp=max(r['absolute_pp'] for r in seq),
            worst_shifted=max(r['rel_E'] for r in seq),maxE_median=statistics.median(r['E'] for r in seq)))
    return sorted(records,key=lambda r:r['worst_E'])
if __name__=='__main__':
    s=load_data()
    rows=[r for k in sorted(s) for t,r in sorted(s[k].items())]
    save('metrics.csv',rows)
    tab=[summarize(v) for k,v in sorted(s.items()) if len(v)>1]
    save('comparison.csv',tab)
    save('persistence.csv',persistence(s))
    print('Verified 730 x 12 independent counts and relative windows.')
    for x in tab:print(x['kind'],x['argument'],x['controls'],float(x['e0']),x['rank_E'],x['rank_pp'],x['rank_shifted'])
