"""Recount the published B001-B004 state words and independently audit nine flags."""
import argparse
import csv
import hashlib
import sys
from collections import Counter, defaultdict
from pathlib import Path

FEATURES = dict(zip(
    "band R_before R_after transition_k exit_distance front chain_status residue16 residue32".split(),
    ("band remaining_K_before remaining_K_after transition_k exit_distance front chain_status "
     "residue_pair_mod16 residue_pair_mod32").split()))


def read(folder, name):
    path = folder / (name + ".csv")
    print("SHA256", path.name, hashlib.sha256(path.read_bytes()).hexdigest())
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows or any(None in r or None in r.values() for r in rows):
        raise ValueError("Check the CSV format: " + str(path))
    return rows


def index(rows, fields):
    result = {}
    for row in rows:
        key = tuple(row[f] for f in fields.split())
        if key in result:
            raise ValueError(f"Repeated key: {key}")
        result[key] = row
    return result


def label(flags):
    absent = [f for f in flags if not flags[f]]
    if not absent:
        return "all_features"
    if len(absent) == 1:
        return "all_except_" + absent[0]
    return "+".join(f for f in flags if flags[f])


def profile(events, cols):
    # Count observed targets per key. Multiplicities affect the 95% criterion.
    groups = defaultdict(Counter)
    for event in events:
        groups[tuple(event[c] for c in cols.split())][event["y"]] += 1
    n = len(groups)
    exact = sum(len(c) == 1 for c in groups.values())
    high = sum(20 * max(c.values()) >= 19 * sum(c.values()) for c in groups.values())
    single = sum(sum(c.values()) == 1 for c in groups.values())
    print(f"  {cols:23} unique={exact}/{n}  dominant>=95%={high}/{n}  singleton={single}")


def run(folder):
    states = index(read(folder, "local_state_dictionary"), "state_id")
    pairs = index(read(folder, "local_state_words_by_pair"), "pair_id")
    flags = index(read(folder, "cross_basin_feature_change_flags"), "basin_id source target")
    audit = index(read(folder, "minus4_to_minus3_transition_table"),
                  "basin_id source_state_id target_state_id")
    if flags.keys() != audit.keys():
        raise ValueError(f"Unmatched arrows: {flags.keys() ^ audit.keys()}")
    events, missing = [], Counter()
    ids = {"miss": Counter(), "control": Counter()}
    controls = defaultdict(set)
    split = 0
    for row in pairs.values():
        suffix = tuple(row["terminal_suffix_basin_word"].split())
        split += row["miss_state_-4"] != row["control_state_-4"]
        for side in ids:
            tid = row[side + "_trajectory_id"]
            ids[side][tid] += 1
            if side == "control":
                controls[suffix].add(tid)
            word = [row[f"{side}_state_{p}"] for p in range(-5, 1)]
            if tuple(word[2:]) != suffix:
                raise ValueError("Suffix mismatch in " + row["pair_id"])
            for p, (x, y) in enumerate(zip(word, word[1:]), -5):
                if "S000" in (x, y):
                    missing[p] += 1
                    continue
                if (x,) not in states or (y,) not in states:
                    raise ValueError(f"Unknown state in {x} -> {y}")
                events.append(dict(p=p, x=x, y=y, side=side, suffix=suffix))
    print("pairs", len(pairs), "different at -4", split, "same", len(pairs) - split)
    print("trajectory IDs: miss", len(ids["miss"]), "control", dict(ids["control"]),
          "combined", len(ids["miss"].keys() | ids["control"].keys()))
    print("slots", 10 * len(pairs), "excluded S000 by position", dict(missing),
          "valid", len(events), "distinct edges", len({(e["x"], e["y"]) for e in events}))
    print("All valid transitions")
    for cols in ("x", "x p", "x p side", "x p side suffix", "x suffix"):
        profile(events, cols)
    for pos in range(-5, 0):
        part = [e for e in events if e["p"] == pos]
        print(f"{pos} -> {pos+1} observations={len(part)}")
        profile(part, "x")
        profile(part, "x suffix")
    print("Suffix words (positions -3 to 0) and control IDs")
    for suffix in sorted(controls):
        print(" ", " ".join(suffix), sorted(controls[suffix]))

    # The four suffixes are used directly. Numeric basin IDs are needed only
    # for joining the two arrow files. Cross-check pooled counts by (x,y).
    edge_counts = Counter((e["x"], e["y"]) for e in events if e["p"] == -4)
    pooled, row_count, weight = Counter(), Counter(), Counter()
    differences, affected, n_obs, disagree = 0, 0, 0, 0
    print("Differences between published change flags and dictionary comparisons")
    for key, row in sorted(flags.items()):
        basin, x, y = key
        n = int(row["observation_count"])
        if n != int(audit[key]["count"]):
            raise ValueError(f"Weight mismatch for {key}")
        pooled[x, y] += n
        before, after = states[x,], states[y,]
        bits = {f: int(before[k] != after[k]) for f, k in FEATURES.items()}
        bundle = label(bits)
        row_count[bundle] += 1
        weight[bundle] += n
        if bundle != audit[key]["bundle_string"]:
            disagree += 1
            print("  Conditioned table mismatch", key, audit[key]["bundle_string"], bundle)
        diff = [f for f in bits if int(row[f]) != bits[f]]
        if diff:
            affected += 1
            n_obs += n
            differences += len(diff)
            for f in diff:
                k = FEATURES[f]
                print(f"  {basin} {row['arrow_id']} {x}->{y} n={n} {f}: "
                      f"{row[f]} -> {bits[f]}  ({before[k]} / {after[k]})")
    if pooled != edge_counts:
        raise ValueError("Counts from the words disagree with the pooled arrow counts.")
    print("joined rows", len(audit), "observations", sum(pooled.values()),
          "checked flags", len(FEATURES)*len(flags))
    print("differing flags", differences, "affected rows", affected,
          "affected observations", n_obs, "conditioned bundle mismatches", disagree)
    for bundle, count in sorted(row_count.items()):
        print(f"  {bundle}: rows={count} observations={weight[bundle]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=Path("."),
                        help="Folder with the four input CSV files (default: current folder)")
    try:
        run(parser.parse_args().folder)
    except (OSError, csv.Error, KeyError, ValueError) as error:
        sys.exit(f"Input error: {error}")
