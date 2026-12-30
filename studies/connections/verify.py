"""Recount links from the portable field projections. Python standard library only."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import log2
from random import Random
from statistics import mean
from pathlib import Path
import tempfile
import sys
sys.dont_write_bytecode = True
from sources import ROOT, PAIR, SIDES, FEATURES, check, compare, read, sha, write

def data(key):
    return read(ROOT/'inputs'/(key+'.csv'))

def eq(value, expected, label):
    if value != expected:
        raise ValueError(f'{label}: {str(value)[:160]} != {str(expected)[:160]}')

def key(row):
    return row['sample_id'],int(row['trajectory_id']),int(row['event_index'])

def rates(out):
    files=data('identical_files')
    eq(Counter((r['id_a'],r['id_b']) for r in files),{('5','8'):9,('2','7'):1},'shared inputs')
    prov={(r['id'],r['file_or_zip_member']):r['sha256'] for r in data('provenance')}
    for r in files:
        for side in 'ab':
            eq(prov[r['id_'+side],r['file_'+side]],r['sha256'],'input digest')
    table=[]
    for id in ['01','05']:
        [row]=data(id+'_rates')
        a,b,x,y,p,q,d=map(float,row.values())
        check(max(abs(p-x/a),abs(q-y/b),abs(d-(p-q)))<1e-11,'rate arithmetic')
        table.append([id,p,q,d,x-y,a-b])
    check(max(abs(x-y) for x,y in zip(table[0][1:],table[1][1:]))<1e-10,'01 vs 05')
    eq(round(table[0][3],8),0.00786124,'conditional gap')
    write(out/'rates.csv',['study','actual','iid','conditional_gap','transition_mass_gap','origin_mass_gap'],table)
    eq([round(float(r['logistic_auc_plus_score']),4) for r in data('01_auc')],[.5363,.5436,.5536,.5643],'AUC')
    eq([round(min(float(r['full_rmse']) for r in data('01_'+name)),9) for name in ('projection','reweight')],
       [.000493147,.000440978],'minimum full RMSE')

@lru_cache(maxsize=None)
def orbit(n):
    # Include a leading valuation for even inputs in original_n_strict mode.
    xs=[n]
    word=[]
    while n!=1:
        check(len(word)<10000 and n>0,'trajectory guard')
        m=3*n+1 if n%2 else n
        k=(m & -m).bit_length()-1
        n=m>>k
        word.append(k)
        xs.append(n)
    return xs,word

def face(word):
    total=r=sum(word)
    first=True
    for t,k in enumerate(word):
        if 64<=r<=95:
            if 32<=r-k<=63:
                a=word[t-2:t+1]==[1,1,1] and t>=2
                category=('A' if a else 'Other')+('_start' if total<=95 else '_inflow')
                return (t,category,first)
            first=False
        r-=k
    return None

def benchmark():
    rows=data('05_intervals')
    triple=lambda r:tuple(int(r[x]) for x in ('n','j','q'))
    eq(Counter(map(triple,rows)),Counter(map(triple,data('08_intervals'))),'RT interval multiset')
    ns={int(r['n']) for r in rows}
    eq((len(rows),len(ns)),(593,550),'RT counts')
    for row in rows:
        n,j,q=triple(row)
        m=n
        count=0
        for _ in range(j):
            count+=m%2
            m=(3*m+1)//2 if m%2 else m//2
        eq((count,m),(q,int(row['Tj_n'])),'T iteration')
        check(m>=n and 3**q<2**j,'RT condition')
    for mode in ('odd_core','original_n_strict'):
        passes={}
        for n in ns:
            word=orbit(n)[1]
            result=face(word[1:] if mode=='odd_core' and n%2==0 else word)
            if result:
                passes[n]=result
        counts={'hits_64_95_to_32_63':len(passes),
                'hits_full_A_signature':sum(c=='A_start' for t,c,f in passes.values()),
                'first_hit_strict_64_to_32':sum(f for t,c,f in passes.values())}
        eq(counts,{r['metric']:int(r['hits']) for r in data('05_modes') if r['mode']==mode},mode)
    observed=data('08_passes')
    eq(len(observed),538,'pass rows')
    eq({n:(t,c) for n,(t,c,f) in passes.items()},
       {int(r['n']):(int(r['first_pass_index']),r['pass_face_class']) for r in observed},'08 classes')
    return ns,passes

def hall(out,ns,passes):
    starts=data('06_starts')
    a='Sample_A_baseline'
    eq({int(r['trajectory_id']) for r in starts if r['sample_id']==a},ns,'sample A')
    eq((len(starts),len({r['trajectory_id'] for r in starts})),(2750,2750),'starts')
    groups=Counter(r['sample_id'] for r in starts)
    eq(sorted(groups.values()),[550]*5,'sample sizes')
    # Replay the three published bands. Keep sample-band cells with >=10 passes.
    expected={}
    cells=Counter()
    for row in starts:
        s,n=row['sample_id'],int(row['trajectory_id'])
        w=orbit(n)[1]
        r=sum(w)
        for t,k in enumerate(w):
            if 32<=r<=255:
                b=1<<(r.bit_length()-1)
                d=r-b
                expected[s,n,t]=(r,r-k,k,f'{b}-{2*b-1}',d,int(d>=3 and k>d))
                if k>d:
                    cells[s,b]+=1
            r-=k
    H={}
    behavior={}
    for row in data('07_events'):
        x=key(row)
        check(x not in H,'duplicated hall key')
        H[x]=(int(row['remaining_K_before']),int(row['remaining_K_after']),int(row['transition_k']),
              row['band'],int(row['distance_from_exit']),int(row['miss_event']))
        behavior[x]=row['trajectory_behavior_class']
    eq(len(expected),76542,'unfiltered events')
    ref={x:y for x,y in expected.items() if cells[x[0],y[0]-y[4]]>=10}
    eq(H,ref,'event reconstruction')
    eq(len(H),76530,'event rows')
    M={x for x,y in H.items() if y[5]}
    P={x for x,y in H.items() if 3<=y[4]<=8}
    shape=lambda y:(y[0]%32,y[1]%32)
    supported={shape(H[x]) for x in M}
    S={x for x,y in H.items() if shape(y) in supported}
    eq(P&S,M,'position and shape intersection')
    eq((len(M),len(P),len(S),max(y[2] for y in H.values())),(228,14743,275,13),'selectors')
    eq(Counter(H[x][4] for x in S-M),{35:27,36:12,37:8},'control distances')
    rows=data('06_shape')
    eq(len(rows),275,'shape size')
    eq({key(r):(int(r['remaining_K_before']),int(r['remaining_K_after']),int(r['transition_k']),r['band'],
                 int(r['exit_distance']),int(r['near_behavior']=='miss')) for r in rows},
       {x:H[x] for x in S},'07 vs 06')
    summary=[]
    for s in sorted(groups):
        group=[x for x in H if x[0]==s]
        summary.append([s,groups[s],len({x[1] for x in group}),len(group),
                        sum(x in M for x in group),sum(x in S-M for x in group)])
    write(out/'samples.csv',['sample','starts','starts_in_hall','events','miss','shape_controls'],summary)
    joined=[]
    for n,(t,c,f) in sorted(passes.items()):
        r,post,k,band,d,miss=H[a,n,t]
        eq(band,'64-127','wider band')
        check(64<=r<=95 and 32<=post<=63,'narrow pass')
        joined.append([n,t,c,int(f),r,post,k,d,miss])
    eq(Counter(j[2] for j in joined),{'A_start':365,'A_inflow':104,'Other_start':66,'Other_inflow':3},'classes')
    eq([j[0] for j in joined if j[-1]],[2289,4578,4579],'miss at pass')
    eq(sum(x[0]==a for x in M),3,'sample A misses')
    write(out/'pass_to_hall.csv',['n','event','class','immediate_pass','R','R_next','k','distance','miss'],joined)
    return H,behavior

def prefix(out,H,behavior):
    B={}
    count=0
    for row in data('02_bridge'):
        x=key(row)
        eq(x[1],int(row['original_n']),'bridge identity')
        y=tuple(int(row[k]) for k in ('remaining_K_before','remaining_K_after','k'))
        eq(B.setdefault(x,y),y,'duplicated bridge key with inconsistent values')
        count+=1
    joined=B.keys() & H.keys()
    eq((count,len(B),len(joined)),(140623,104272,74116),'bridge')
    check(all(B[x]==H[x][:3] for x in joined),'joined R or k mismatch')
    sample=set(Random(10001).sample(range(1,500001,2),5000)+Random(20001).sample(range(500001,1000001,2),5000))
    horizons=[4,8,12,16,20,24,28,32,40,48,64,80,96,128]
    groups=defaultdict(list)
    for x in sorted(joined):
        s,n,t=x
        if n not in sample:
            continue
        xs,w=orbit(n)
        eq(w[t],B[x][2],'event indexing')
        logs=list(map(log2,xs))
        for h in horizons:
            if t+h<len(xs):
                groups[behavior[x]].append((n,t,h,logs[t]-logs[0],logs[t+h]-logs[t],
                                           max(0.0,logs[t]-min(logs[t+1:t+h+1]))))
    stats=[]
    for r in data('02_groups'):
        label=r['group_label']
        vals=groups[label]
        counts=len(vals),len({v[:2] for v in vals})
        eq(counts,(int(r['row_count_expanded_by_H']),int(r['unique_event_count'])),'prefix counts')
        means=[mean(v[i] for v in vals) for i in (3,4,5)]
        check(all(abs(x-float(y))<1e-7 for x,y in zip(means,list(r.values())[3:])),'prefix means')
        stats.append([label,len({v[0] for v in vals}),counts[1],counts[0]]+[round(x,8) for x in means])
    allrows=[v for g in groups.values() for v in g]
    eq((len({v[0] for v in allrows}),len({v[:2] for v in allrows}),len(allrows)),(22,532,3382),'prefix support')
    write(out/'prefix_groups.csv',['group','starts_in_group','events','horizon_rows','drift','net','drawdown'],stats)
    target=groups['drift_down']
    rest=[v for name,v in groups.items() if name!='drift_down']
    effects=[]
    for i,name in enumerate(['drift','net','drawdown'],3):
        m=mean(v[i] for v in target)
        effects.append([name,round(m-mean(mean(v[i] for v in g) for g in rest),6),
                        round(m-mean(v[i] for g in rest for v in g),6)])
    eq([v[1] for v in effects],[-1.96329,-.415749,-.070986],'group-weighted contrasts')
    write(out/'prefix_contrasts.csv',['measure','equal_other_groups','pooled_other_rows'],effects)

def states(out):
    def pair(r):
        return tuple(r[k] for k in PAIR)
    def numbers(r,k):
        return tuple(float(v) if v else None for s in SIDES for f in ['R_before','R_drop',k,'exit_distance']
                     for v in [r[s+'_'+f]])
    candidates=data('06_candidates')
    positions={(pair(r),int(r['reverse_step_index'])):numbers(r,'transition_k') for r in data('06_positions')}
    ids={pair(r) for r in candidates}
    eq((len(ids),len(candidates),len(positions)),(210,210,420),'candidate pairs')
    for r in candidates:
        eq(r['first_divergence_reverse_index'],'-4','candidate index')
        eq(numbers(r,'k'),positions[pair(r),-3],'terminal-zero correspondence')
        check(numbers(r,'k')!=positions[pair(r),-4],'unexpected index tie')
    words=data('03_pairs')
    eq(len({pair(r) for r in words}&ids),50,'03 subset of 06')
    eq(sorted(Counter(pair(r)[2:] for r in words).values()),[4,8,12,26],'control reuse')
    G=data('03_groups')
    # Infer the suffix dictionary from the published conditioned table.
    suffix={}
    for b in ('B001','B002','B003','B004'):
        rows={r['position_pair']:r for r in G if r['level']=='F_p_side_basin_x' and
              r['side_condition']=='miss' and r['basin_id']==b}
        chain=[rows['-3->-2']['source_state_id']]+[rows[f'{i}->{i+1}']['dominant_target_state_id'] for i in (-3,-2,-1)]
        suffix[' '.join(chain)]=b
    eq(len(suffix),4,'suffix dictionary')
    D={r['state_id']:list(r.values())[1:] for r in data('03_dictionary')}
    levels=['F_x','F_p_x','F_p_side_x','F_p_side_basin_x']
    transitions=defaultdict(Counter)
    arrows=defaultdict(Counter)
    distinct=0
    for row in words:
        b=suffix[row['terminal_suffix_basin_word']]
        for side in SIDES:
            seq=row[side+'_state_word_-5_0'].split()
            eq(' '.join(seq[-4:]),row['terminal_suffix_basin_word'],'terminal word')
            arrows[b,seq[1],seq[2]][side]+=1
            for p,(x,y) in enumerate(zip(seq,seq[1:]),-5):
                if 'S000' in (x,y):
                    continue
                for j,lvl in enumerate(levels):
                    transitions[lvl,f'{p}->{p+1}' if j>0 else '',side if j>1 else '',b if j>2 else '',x][y]+=1
        distinct+=row['miss_state_word_-5_0'].split()[1]!=row['control_state_word_-5_0'].split()[1]
    eq(distinct,36,'distinct sources')
    eq(len(transitions),len(G),'conditioned groups')
    counts=defaultdict(Counter)
    for r in G:
        key=tuple(list(r.values())[:5])
        tally=transitions[key]
        n=sum(tally.values())
        eq((len(tally),n),(int(r['out_degree']),int(r['total_out_count'])),'state counts')
        eq(tally[r['dominant_target_state_id']],max(tally.values()),'modal target')
        p=max(tally.values())/n
        label='function_like' if p>=.95 else 'weak_branching' if p>=.75 else 'strong_branching'
        eq(label,r['branching_class'],'branch classification')
        counts[key[0]].update(dict(rows=1,observations=n,unique=int(len(tally)==1),singleton=int(n==1),function_like=int(p>=.95)))
    cols=['rows','observations','unique','singleton','function_like']
    eq([counts[l]['function_like'] for l in levels],[24,24,31,56],'conditioning')
    write(out/'conditioning.csv',['level']+cols,([l]+[counts[l][k] for k in cols] for l in levels))
    audit=[]
    F={(r['basin_id'],r['source'],r['target']):r for r in data('04_flags')}
    base={(r['basin_id'],r['source_state_id'],r['target_state_id']):r for r in data('03_arrows')}
    eq(set(arrows),set(F),'04 arrow keys')
    eq(set(arrows),set(base),'03 arrow keys')
    eq(len(arrows),22,'arrow count')
    for key,observations in sorted(arrows.items()):
        b,x,y=key
        n=sum(observations.values())
        eq((n,n,observations['miss'],observations['control']),
           (int(F[key]['observation_count']),int(base[key]['count']),int(base[key]['miss_count']),int(base[key]['control_count'])),'arrow tallies')
        diffs=[k for k,a,c in zip(FEATURES,D[x],D[y]) if a!=c]
        flag=[k for k in FEATURES if F[key][k]=='1']
        def label(features):
            if len(features)==9:
                return 'all_features'
            if len(features)==8:
                return 'all_except_'+next(k for k in FEATURES if k not in features)
            return '+'.join(features)
        eq(label(diffs),base[key]['bundle_string'],'03 vs dictionary')
        eq(label(flag),F[key]['change_bundle'],'04 flag name')
        errors=[k for k in FEATURES if (k in diffs)!=(k in flag)]
        audit.append([b,x,y,n,label(flag),label(diffs),len(errors),'|'.join(errors)])
    issues=[v for v in audit if v[6]]
    eq((len(issues),sum(r[3] for r in issues),sum(r[6] for r in issues)),(4,45,5),'label differences')
    eq([sum(v[k]=='all_features' for v in audit) for k in (4,5)],[12,9],'all features')
    write(out/'bundle_comparison.csv',['basin','source','target','observations','04_reported','03_direct','flag_mismatches','fields'],audit)

def run(out):
    rates(out)
    ns,passes=benchmark()
    H,behavior=hall(out,ns,passes)
    prefix(out,H,behavior)
    states(out)
    check([2289,1717,161]==orbit(2289)[0][:3] and sum(orbit(2289)[1])==70,'worked orbit')
    check(any(r==dict(n='2289',j='46',q='29',Tj_n='2308') for r in data('05_intervals')),'worked RT row')
    eq(H['Sample_A_baseline',2289,1],(68,63,5,'64-127',4,1),'worked miss')
    eq(H['Sample_C_higher_range_550',50415,16],(100,95,5,'64-127',36,0),'worked control')
    [example]=[r for r in data('03_pairs') if r['pair_id']=='TW0048']
    eq([example[k] for k in ['miss_trajectory_id','control_trajectory_id','miss_state_word_-5_0','control_state_word_-5_0']],
       ['2289','4551','S000 S026 S012 S011 S031 S016','S000 S017 S012 S011 S031 S016'],'worked pair')

def integrity():
    lines=(ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for line in lines:
        digest,name=line.split('  ',1)
        eq(sha((ROOT/name).read_bytes()),digest,name)

if __name__=='__main__':
    integrity()
    with tempfile.TemporaryDirectory() as folder:
        run(Path(folder))
        compare(Path(folder),ROOT/'results')
    print('PASS | manifest and all derived tables verified')
    print('593 intervals | 538 joined passes | 76530 hall events | 275 shape matches')
    print('532 events / 22 starts | 50 state pairs | 4 known label discrepancies retained')
