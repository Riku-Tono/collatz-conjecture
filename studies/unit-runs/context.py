"""Link 06 shape events to 08-style first passes using original_n_strict.

Run python crosscheck.py INPUT_DIR [OUTPUT_DIR]. INPUT_DIR contains
06_shape.csv and 03_pairs.csv from the collatz-connections release.
Output uses one row per distinct start, with 03 pair reuse counted separately.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path
import argparse


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as src:
        return list(csv.DictReader(src))


def write(path, rows):
    with path.open('w', encoding='utf-8', newline='') as dst:
        out = csv.DictWriter(dst, fieldnames=rows[0], lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def strict(n):
    xs = [n]
    ks = []
    while n != 1:
        if n <= 0 or len(ks) > 10000:
            raise ValueError('iteration guard')
        m = 3*n+1 if n % 2 else n
        k = (m & -m).bit_length() - 1
        n = m >> k
        ks.append(k)
        xs.append(n)
    r = [0]
    for k in reversed(ks):
        r.append(r[-1]+k)
    return xs, ks, r[::-1]


def analyze(source, dest):
    # The 03 state pairing uses trajectories, not the original 06 event indices.
    links = defaultdict(list)
    for row in read(source/'03_pairs.csv'):
        for side in ('miss','control'):
            key = row[side+'_sample_id'], int(row[side+'_trajectory_id'])
            word = row[side+'_state_word_-5_0'].split()
            links[key].append((side,word[1],word[2]))
    records = []
    for row in read(source/'06_shape.csv'):
        n, i = int(row['trajectory_id']), int(row['event_index'])
        s = row['sample_id']
        side = {'miss':'miss', 'drift':'control'}[row['near_behavior']]
        xs, ks, r = strict(n)
        b = int(row['band'].split('-')[0])
        if (r[i], r[i+1], ks[i], r[i]-b) != tuple(int(row[k]) for k in
                ['remaining_K_before','remaining_K_after','transition_k','exit_distance']):
            raise ValueError(f'06 mismatch in {n}')
        if (side == 'miss') != (r[i] >= b+3 and r[i+1] < b):
            raise ValueError(f'06 label mismatch in {n}')
        p = next((t for t in range(len(ks)) if 64 <= r[t] <= 95 and 32 <= r[t+1] <= 63), None)
        if p is None:
            relation = 'no_pass'
            cls, pre, steps, x, y = 'no_pass', '', '', '', ''
        else:
            relation = 'before' if p < i else 'after' if p > i else 'same'
            triple = ks[max(0,p-2):p+1]
            cls = 'A' if triple == [1,1,1] else 'other'
            pre = ','.join(map(str,triple))
            steps = '>'.join(map(str,xs[max(0,p-2):p+2]))
            x, y = xs[p:p+2]
        pairs = links.get((s,n),[])
        source_state, target_state = ('','')
        if pairs:
            if len(set(pairs)) != 1 or pairs[0][0] != side:
                raise ValueError(f'03 side or arrow mismatch in {n}')
            _, source_state, target_state = pairs[0]
        records.append(dict(sample_id=s, n=n, side=side, band=row['band'], shape_index=i,
            passes_103=int(103 in xs), first_pass_index=p, pass_relative_to_shape=relation,
            pass_class=cls, k_tail=pre, path_tail=steps, x=x, y=y,
            state_source=source_state,state_target=target_state,pair_uses=len(pairs)))
    if len(records)!=275 or len({v['n'] for v in records})!=275:
        raise ValueError('06 start count mismatch')
    if sum(v['pair_uses'] for v in records)!=100:
        raise ValueError('03 pair coverage')
    write(dest/'shape_pass_275.csv',sorted(records,key=lambda v:v['n']))
    summary=[]
    for side in ['miss','control','all']:
        bands = ['32-63','64-127','128-255','all'] if side!='all' else ['all']
        for band in bands:
            for via in [1,0,'all']:
                subset=[v for v in records if (side=='all' or v['side']==side)
                    and (band=='all' or v['band']==band)
                    and (via=='all' or v['passes_103']==via)]
                cls = Counter((v['pass_class'],v['pass_relative_to_shape']) for v in subset)
                result=dict(side=side,band=band,via_103=via,starts=len(subset),
                    no_pass=cls['no_pass','no_pass'],A=sum(v['pass_class']=='A' for v in subset),
                    other=sum(v['pass_class']=='other' for v in subset))
                for k in ('A','other'):
                    for rel in ('before','same','after'):
                        result[k+'_'+rel]=cls[k,rel]
                for x in [107,323]:
                    result['A_from_'+str(x)]=sum(v['pass_class']=='A' and v['x']==x for v in subset)
                summary.append(result)
    write(dest/'shape_pass_summary.csv',summary)
    print((dest/'shape_pass_summary.csv').read_text(encoding='utf-8'))


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path)
    ap.add_argument('dest',type=Path,nargs='?',default=Path('.'))
    args=ap.parse_args()
    analyze(args.source,args.dest)
