"""Additional controls. Run from family/ after analyze.py."""
from analyze import *
from statistics import median,mean
from functools import lru_cache
@lru_cache(None)
def two(z):
    # coefficient of 1/r for the second generation, argument mod 27
    ans=Fraction(0)
    for e in range(1,19):
        a=z*(1<<e)-1
        if a%3==0:
            ans+=Fraction(3*coeff[(a//3)%9],1<<e)
    return ans*Fraction(1<<18,(1<<18)-1)
def second(t):
    roots=targets(t)[0][:-1]
    w=[two(r%27)/r for r in roots]
    return 100*sum(w[:2])/sum(w)
def intervals():
    q={}
    with open('family.csv') as f:
        for row in csv.DictReader(f):
            n=int(row['N']);t=int(row['t'])
            if row['kind']=='fixed' and n in windows:
                q[t,n]=[int(row['B'+str(i)]) for i in BASE[:-1]]
    result=[];sub=[]
    for t in range(top+1):
        s=[];p=0
        for n in windows:
            row=[x-y for x,y in zip(q[t,n],q.get((t,p),[0]*12))]
            d=dict(t=t,lower_exclusive=p if p else 2,upper_inclusive=n,**stats(*row[:2],sum(row),*targets(t)[3:]))
            s.append(d);result.append(d);p=n
        sub.append(dict(t=t,max_E=max(v['E'] for v in s),max_pp=max(v['absolute_pp'] for v in s)))
    save('intervals.csv',result)
    sub.sort(key=lambda x:x['max_E'])
    save('interval-worst.csv',sub)
    print('best three by worst disjoint E',sub[:3])
def robust(data):
    rec=[]
    for mode,seq in [('fixed',windows),('scale',[10,30,100]),('scale',[100,300,1000]),
            ('scale',[300,1000,3000]),('scale',[1000,3000,10000]),('equal',[100,300,1000]),
            ('equal',[3000,10000,30000]),('equal',[10000,30000,100000]),
            ('equal',[30000,100000,300000]),('equal',[100000,300000,1000000])]:
        rows=[data[mode,m] for m in seq]
        ts=set.intersection(*[set(s) for s in rows])
        stat=dict(mode=mode,arguments='/'.join(map(str,seq)),families=len(ts))
        for key in ['E','absolute_pp','rel_E']:
            vals={t:max(s[t][key] for s in rows) for t in ts}
            stat[key+'_0']=vals[0]
            stat[key+'_rank']=1+sum(q<vals[0] for q in vals.values())
        rec.append(stat)
    save('robustness.csv',rec)
    tab=[]
    for k,g in [('fixed',10**10),('fixed',10**9),('scale',100),('equal',1000)]:
        for mod in range(3):
            v=[s for t,s in data[k,g].items() if t and t%3==mod]
            assert len(v)==729
            tab.append(dict(kind=k,argument=g,mod3=mod,count=len(v),
                median_observed=median(x['obs'] for x in v),
                mean_observed=mean(x['obs'] for x in v),
                median_first=median(x['expected'] for x in v),
                median_second=median(second(x['t']) for x in v),
                opp=sum(x['opposite'] for x in v),median_E=median(x['E'] for x in v)))
    save('residues.csv',tab)
    print('residues', [rounded(x) for x in tab[:3]])
    end=data['fixed',10**10]
    print('second generation vs first MAE',*[float(mean(abs(x['obs']-f(x)) for t,x in end.items() if t)) for f in [lambda x:second(x["t"]),lambda x:x['expected']]])
if __name__=='__main__':
    intervals();robust(load_data())
