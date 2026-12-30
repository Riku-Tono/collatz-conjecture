"""Project public CSV fields into portable inputs. Optional online check only."""
from pathlib import Path
from functools import lru_cache
import csv
import hashlib
import io
import tempfile
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
SIDES = ('miss', 'control')
PAIR = ['miss_sample_id','miss_trajectory_id','control_sample_id','control_trajectory_id']
KEY = ['sample_id','trajectory_id','event_index']
R = ['remaining_K_before','remaining_K_after']
FEATURES = ['band','R_before','R_after','transition_k','exit_distance','front','chain_status','residue16','residue32']
ROUTE = '64-95 -> 32-63'

def check(ok, message):
    if not ok:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write(path, header, rows):
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('w',encoding='utf-8',newline='') as out:
        w = csv.writer(out,lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def build(dest, local=None):
    repos = {int(r['id']):r for r in read(ROOT/'repositories.csv')}
    log = {}
    matches = []
    @lru_cache(maxsize=None)
    def archive(i):
        r = repos[i]
        if local:
            data = (local/str(i)/'source.zip').read_bytes()
        else:
            url = 'https://codeload.github.com/Riku-Tono/'+r['repository']+'/zip/'+r['commit']
            with urllib.request.urlopen(url,timeout=90) as response:
                data = response.read()
        z = zipfile.ZipFile(io.BytesIO(data))
        return z, r['repository']+'-'+r['commit']+'/'
    def raw(i, path):
        z,prefix = archive(i)
        file,_,member = path.partition('!')
        b = z.read(prefix+file)
        if member:
            with zipfile.ZipFile(io.BytesIO(b)) as inner:
                keys = [k for k in inner.namelist() if k.split('/')[-1]==member]
                check(len(keys)==1,path)
                b = inner.read(keys[0])
        log[i,path] = sha(b)
        return b
    def rows(i,path):
        return csv.DictReader(io.StringIO(raw(i,path).decode('utf-8-sig'),newline=''))
    def project(out,i,path,cols,condition=lambda r:True):
        if isinstance(cols,str):
            cols = cols.split()
        def stream():
            for r in rows(i,path):
                if condition(r):
                    yield [r[k] for k in cols]
        write(dest/(out+'.csv'),cols,stream())
    def match(i,x,j,y):
        a,b = raw(i,x),raw(j,y)
        check(a==b,x+' differs from '+y)
        matches.append((i,x,j,y,sha(a)))
    z8 = 'zip/2026-06-27_paradoxical-sequence.zip!'
    z7 = 'csv/collatz-waiting-hall_csv_2026-06-30.zip!'
    z6 = 'zip/boundary-front-geometry_2026_07_01.zip!'
    t = 'paradoxical_sequence_entry_route.csv'
    for name in [t,'paradoxical_64_95_entry_route.csv','paradoxical_64_95_joint_patterns.csv',
                 'paradoxical_64_95_start_in_layer_features.csv','paradoxical_sequence_by_focus_state.csv',
                 'paradoxical_sequence_k_window_delta.csv','paradoxical_sequence_transition_examples.csv']:
        match(5,'ours_trace_escape/'+name,8,z8+name)
    for name in ['rozier_paradoxical_integers.csv','rozier_overlay_signature_hits.csv']:
        match(5,'external_benchmark/source_inputs/'+name,8,z8+name)
    hall = 'waiting_hall_interior_detail.csv'
    match(2,'data/waiting-hall/'+hall,7,z7+hall)
    write(dest/'identical_files.csv',['id_a','file_a','id_b','file_b','sha256'],matches)
    project('01_rates',1,'results/tables/remaining_K_chain_conditional_transition.csv',
            'from_actual_mass from_iid_mass actual_mass iid_mass conditional_actual conditional_iid conditional_delta',
            lambda r:r['scope']=='ALL' and r['key']==ROUTE)
    project('01_auc',1,'results/tables/block_length_auc_summary.csv','block_len test_rows logistic_auc_plus_score')
    for kind,name in [('projection','block_maxent_fit_summary'),('reweight','block_reweighting_alpha_sweep')]:
        project('01_'+kind,1,'results/tables/'+name+'.csv','block_len full_rmse')
    project('05_rates',5,'ours_trace_escape/'+t,
            'actual_from_mass iid_from_mass actual_pass_mass iid_pass_mass actual_pass_rate iid_pass_rate conditional_delta',
            lambda r:r['entry_route']=='ALL' and r['transition']==ROUTE)
    project('05_intervals',5,'external_benchmark/pure_reproduction/rt_pure_occurrence_reproduction.csv','n j q Tj_n')
    project('05_modes',5,'rt550_overlay/rt550_coordinate_reaudit_summary.csv','mode metric hits total',
            lambda r:r['metric'] in ('hits_64_95_to_32_63','hits_full_A_signature','first_hit_strict_64_to_32'))
    project('08_intervals',8,z8+'rozier_paradoxical_integers.csv','n j q')
    project('08_passes',8,z8+'postpass_step1_first_pass_classes.csv','n first_pass_index pass_face_class')
    project('06_starts',6,'csv/trajectory_routes.csv','sample_id trajectory_id')
    project('07_events',7,z7+hall,KEY+R+['band','transition_k','distance_from_exit','miss_event','trajectory_behavior_class'])
    project('06_shape',6,'csv/miss_and_control_event_detail.csv',KEY+R+['band','transition_k','exit_distance','near_behavior'])
    project('02_bridge',2,'data/bridge/exit_neighborhood_per_trajectory.csv',KEY+R+['k','original_n'])
    project('02_groups',2,'results/waiting-hall-bridge/waiting_hall_bridge_group_alignment.csv',
            'group_label row_count_expanded_by_H unique_event_count mean_cumulative_log_drift mean_future_net_log_change mean_future_max_log_drawdown',
            lambda r:r['label_column']=='trajectory_behavior_class')
    def numerics(k):
        return [s+'_'+f for s in SIDES for f in ['R_before','R_drop',k,'exit_distance']]
    project('06_candidates',6,z6+'route_difference_candidates.csv',PAIR+['first_divergence_reverse_index']+numerics('k'))
    project('06_positions',6,z6+'paired_numeric_differences.csv',PAIR+['reverse_step_index']+numerics('transition_k'),
            lambda r:r['reverse_step_index'] in ('-3','-4'))
    project('03_pairs',3,'source/local_state_words_by_pair.csv',PAIR+['pair_id','miss_state_word_-5_0','control_state_word_-5_0','terminal_suffix_basin_word'])
    project('03_dictionary',3,'source/local_state_dictionary.csv',
            'state_id band remaining_K_before remaining_K_after transition_k exit_distance front chain_status residue_pair_mod16 residue_pair_mod32')
    project('03_groups',3,'conditioned-audit/conditioned_branching_by_source.csv',
            'level position_pair side_condition basin_id source_state_id out_degree total_out_count dominant_target_state_id branching_class')
    project('03_arrows',3,'position-audit/minus4_to_minus3_transition_table.csv',
            'basin_id source_state_id target_state_id count miss_count control_count bundle_string')
    project('04_flags',4,'data/cross_basin_feature_change_flags.csv',
            ['basin_id','source','target','observation_count','change_bundle']+FEATURES)
    write(dest/'provenance.csv',['id','file_or_zip_member','sha256'],[(i,k,d) for (i,k),d in sorted(log.items())])
    archive.cache_clear()

def compare(a,b):
    files = {p.name for p in a.iterdir() if p.is_file()}
    check(files=={p.name for p in b.iterdir() if p.is_file()},'File set differs')
    for name in sorted(files):
        check((a/name).read_bytes()==(b/name).read_bytes(),'Mismatch in '+name)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        build(Path(d))
        compare(Path(d),ROOT/'inputs')
        print('PASS: pinned GitHub projections match the offline inputs.')
