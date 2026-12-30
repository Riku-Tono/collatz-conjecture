"""Reconstruct the benchmark, compare gates and test the finite witnesses."""
import csv
import hashlib
import sys
import tempfile
import contextlib
import io
from collections import Counter
from pathlib import Path
from time import perf_counter
sys.dont_write_bytecode=True
from context import analyze, read
from census import v3, by_blocks, by_steps, enumerate_layer
from scale import rows, scale

ROOT=Path(__file__).resolve().parent
IN=ROOT/'inputs'
REF=ROOT/'results'
GATES=[91,137,103,155,233,175,263]

def require(flag,name):
    if not flag:
        raise ValueError(name)

def step(x):
    return (3*x+1)//2 if x&1 else x//2

def trace(n):
    # Construct the full shortcut trajectory first. Every odd term is a block boundary.
    raw=[n]
    while raw[-1]!=1:
        require(len(raw)<10000,'step guard')
        raw.append(step(raw[-1]))
    times=[0]+[t for t in range(1,len(raw)) if raw[t]&1]
    xs=[raw[t] for t in times]
    ks=[b-a for a,b in zip(times,times[1:])]
    return xs,ks,[len(raw)-1-t for t in times]

def observe(n):
    xs,k,r=trace(n)
    p=next((i for i in range(len(k)) if 64<=r[i]<=95 and 32<=r[i+1]<=63),None)
    length=0
    if p is not None:
        while length<=p and k[p-length]==1:
            length+=1
    a=length>=3
    expected=(any(t==66 and x%16==15 for t,x in zip(r,xs)) or (r[0]==66 and n%16==14))
    require(a==expected,'residue test')
    if 175 in xs:
        require(a==(47 in xs or 143 in xs or n in (142,430)),'175 characterization')
        power=n//63 if n%63==0 else 0
        require((length>=5)==(n in (62,190) or (power>0 and power&(power-1)==0)),'five-unit family')
        require((length==6)==(n==126) and length<=6,'six-unit exception')
    if 263 in xs:
        alt=bool(set(xs)&{47,143,1311,3935}) or n in (142,430,3934,11806)
        require(a==alt,'263 characterization')
    if a:
        require(r[p]==64 and r[p+1]==63,'unit crossing')
        require(length<=v3(xs[p+1]+1)+1,'run bound')
    return xs,k,r,p,length

def benchmark(out):
    D=set()
    triples=[]
    for n in range(3,4615):
        x,q=n,0
        for j in range(1,93):
            q+=x%2
            x=step(x)
            if 3**q<2**j and x>=n:
                triples.append((n,j,q,x))
                D.add(n)
    ref=[tuple(map(int,r.values())) for r in read(IN/'05_intervals.csv')]
    require(len(D)==550 and len(triples)==593 and sorted(triples)==sorted(ref),'RT intervals')
    passes={}
    study=[]
    checks=[]
    for n in range(3,4615):
        xs,k,r,p,L=observe(n)
        if p is None:
            continue
        start=r[0]<=95
        face=('A' if L>=3 else 'Other')+('_start' if start else '_inflow')
        if n in D:
            passes[n]=(p,face)
        study.append([n,int(n in D),r[0],p,xs[p],xs[p+1],L,face]+[int(g in xs) for g in GATES])
    require(passes=={int(r['n']):(int(r['first_pass_index']),r['pass_face_class']) for r in read(IN/'08_passes.csv')},'08 row checks')
    rows(out/'crossings.csv','n RT tau index source target run class '+' '.join('via_'+str(g) for g in GATES),study)
    for i,g in enumerate(['any']+GATES):
        pairs=[]
        for rt in (1,0):
            sub=[x for x in study if x[1]==rt and (not i or x[7+i])]
            pairs.append((sum(x[6]>=3 for x in sub),len(sub)))
        (a,b),(c,d)=pairs
        checks.append([g,a,b,c,d,f'{100*(a*d-c*b)/(b*d):.6f}'])
    require([r[1:5] for r in checks]==[[469,538,699,1044],[469,524,685,743],[469,538,685,788],
           [469,538,685,799],[469,538,685,830],[469,538,685,830],[469,538,685,830],[469,538,692,843]],'gate counts')
    rows(out/'gates.csv','gate RT_A RT_pass other_A other_pass RT_minus_other_pp',checks)
    lengths=Counter((x[1],x[6]) for x in study if x[10])
    rows(out/'runs_via_103.csv','length RT other',[(i,lengths[1,i],lengths[0,i]) for i in range(7)])
    require(Counter(x[5] for x in study if x[1] and x[6]>=3)=={161:358,485:111},'two edges in RT')
    require(Counter(x[5] for x in study if x[6]>=3 and x[14] and not x[13])=={4427:3,13283:4},'added edges')

def local(out):
    cert=[]
    for z in GATES:
        r=trace(z)[2][0]
        d=63-r
        states={z}
        for _ in range(d):
            states={2*y for y in states}|{(2*y-1)//3 for y in states if y%3==2 and y!=2}
        odd=sorted(x for x in states if x%2)
        require(odd==sorted(by_blocks(z,d))==sorted(by_steps(z,d)),'local inverse layers')
        good=[y for y in odd if (y+1)%9==0]
        require(good==([161,485] if z!=263 else [161,485,4427,13283]),'local candidates')
        for y in odd:
            h=v3(y+1)
            g=8*((y+1)//27)-1 if h>=3 else ''
            e=2*(4*((y+1)//9)-1) if h>=2 else ''
            for n in (g,e):
                if n:
                    xs,ks,R,p,L=observe(n)
                    require(xs[p+1]==y and L==3 and z in xs,'local witness')
            cert.append([z,r,d,len(states),len(odd),y,h,int(h>=2),g,e])
    rows(out/'local_inverse.csv','anchor R depth layer_size odd_count y v3_y_plus_1 A_possible odd_root even_start',cert)
    paths=[]
    for n in [31,47,62,63,125,126,142,143,190,430,1311,3934,3935,11806,3582,412366,4551,710491111422]:
        xs,k,r,p,L=observe(n)
        require(p is not None,'example crosses')
        paths.append([n,r[0],L,xs[p],xs[p+1],' '.join(map(str,xs)),' '.join(map(str,k))])
    rows(out/'witnesses.csv','n tau run source target compressed_path lengths',paths)
    largest=read(REF/'census.csv')[-1]
    y=int(largest['minimum_y'])
    require((int(largest['v3_y_plus_1']),int(largest['odd_targets']),y)==(15,1,155559858431237),'maximum row')
    n=2*((((y+1)//(3**15))<<15)-1)
    xs,k,r,p,L=observe(n)
    require((n,L,r[0],xs[p+1])==(710491111422,16,79,y),'maximum witness')
    for depth in range(1,22):
        # Independently check the first-hit convention and exclude the loop through 1.
        require(sorted(by_steps(1,depth))==sorted(by_blocks(1,depth)),'small inverse test')

def appendix(out):
    with contextlib.redirect_stdout(io.StringIO()):
        analyze(IN,out)
    A=[r for r in read(out/'shape_pass_275.csv') if r['pass_class']=='A']
    require(Counter(r['pass_relative_to_shape'] for r in A)=={'before':4,'after':51},'context timing')
    require(sum(r['side']=='control' for r in A)==40,'control A count')
    fields='band R_before R_after transition_k exit_distance front chain_status residue16 residue32'.split()
    D={r['state_id']:list(r.values())[1:] for r in read(IN/'03_dictionary.csv')}
    base={(r['basin_id'],r['source_state_id'],r['target_state_id']):r for r in read(IN/'03_arrows.csv')}
    flags=read(IN/'04_flags.csv')
    conflicts=[]
    for row in flags:
        b,x,y=key=(row['basin_id'],row['source'],row['target'])
        require(base[key]['count']==row['observation_count'],'arrow counts')
        changed=[]
        for name,s,t in zip(fields,D[x],D[y]):
            if s!=t:
                changed.append(name)
            if int(row[name])!=int(s!=t):
                conflicts.append([b,x,y,name,s,t,row[name],int(s!=t),row['observation_count']])
        label='all_features' if len(changed)==9 else ('all_except_'+next(i for i in fields if i not in changed)
                                                      if len(changed)==8 else '+'.join(changed))
        require(label==base[key]['bundle_string'],'dictionary label')
    require(len(flags)==22 and len(conflicts)==5 and len({tuple(a[:3]) for a in conflicts})==4,'flag differences')
    rows(out/'state_review.csv','basin x y feature at_x at_y reported_04 direct arrow_observations',conflicts)

def compute(out):
    benchmark(out)
    local(out)
    appendix(out)

def verify():
    t=perf_counter()
    for line in (ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest,f=line.split('  ',1)
        require(hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==digest,f)
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)
        compute(out)
        print('PASS: RT benchmark, gate counts, local inverse layers, witnesses and state checks',flush=True)
        omit={'census.csv','scale.csv','edges_1M.csv'}
        if '--full' in sys.argv:
            enumerate_layer(out/'census.csv')
            scale(out)
            omit=set()
        require({p.name for p in REF.glob('*.csv')}-omit=={p.name for p in out.glob('*.csv')},'result files')
        for path in out.glob('*.csv'):
            require(path.read_bytes()==(REF/path.name).read_bytes(),path.name)
    print('PASS:', 'full enumeration and range scan' if not omit else 'quick run only. Use --full to repeat the census and range scan.',round(perf_counter()-t,2),'s')

if __name__=='__main__':
    verify()
