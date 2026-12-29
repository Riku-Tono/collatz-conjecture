"""Offline cross-study checks. Uses Python 3.10+ with assertions enabled."""
import argparse
import csv
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

import check_links

ROOT = Path(__file__).resolve().parent


def run(folder, script, *args):
    print(f"  {folder.name}/{script}", *args, flush=True)
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", "-B", script, *args], cwd=folder,
        text=True, encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if proc.returncode:
        raise RuntimeError(f"{script} exited with {proc.returncode}\n{proc.stdout}")
    return proc.stdout


def compare(original, actual, pattern, number):
    names = {f.name for f in original.glob(pattern) if f.is_file()}
    if len(names) != number:
        raise ValueError(f"{original.name}: expected {number} reference files")
    if names != {f.name for f in actual.glob(pattern) if f.is_file()}:
        raise ValueError(f"Output file set changed for {original.name}")
    for name in sorted(names):
        if (original / name).read_bytes() != (actual / name).read_bytes():
            raise ValueError(f"{original.name}/{name} differs from the regenerated file")
    print(f"  Matched {number} files byte for byte.", flush=True)


def state_audit():
    folder = ROOT / "state-audit"
    with (ROOT / "connections/inputs/provenance.csv").open(encoding="utf-8") as f:
        hashes = {Path(r["file_or_zip_member"]).name: r["sha256"] for r in csv.DictReader(f)}
    paths = list((folder / "data").glob("*.csv"))
    if len(paths) != 4 or any(hashlib.sha256(p.read_bytes()).hexdigest() != hashes[p.name] for p in paths):
        raise ValueError("State input mismatch against the pinned public tables")
    report = run(folder, "check_states.py", "data")
    for text in ("joined rows 22 observations 100 checked flags 198",
                 "differing flags 5 affected rows 4 affected observations 45 conditioned bundle mismatches 0"):
        if text not in report:
            raise ValueError(report)
    with (folder / "flag-review.csv").open(encoding="utf-8") as f:
        flags = {(r["basin"], r["source"], r["target"], r["feature"], r["observations"],
                  r["reported"], r["recomputed"]) for r in csv.DictReader(f)}
    with (ROOT / "unit-runs/results/state_review.csv").open(encoding="utf-8") as f:
        reviewed = {(r["basin"], r["x"], r["y"], r["feature"], r["arrow_observations"],
                     r["reported_04"], r["direct"]) for r in csv.DictReader(f)}
    if len(flags) != 5 or flags != reviewed:
        raise ValueError("The two state reviews disagree")
    print("  Confirmed the 5 documented differences on 4 transition keys.", flush=True)


def regenerate(temp, full):
    rt = temp / "rt550"
    rt.mkdir()
    for script in ("audit.py", "ranges.py"):
        shutil.copy2(ROOT / "rt550" / script, rt)
    run(rt, "audit.py")
    if full:
        run(rt, "ranges.py")
    else:
        # This is the only RT output not recomputed in the short check.
        for f in (rt / "results").iterdir():
            if f.read_bytes() != (ROOT / "rt550/results" / f.name).read_bytes():
                raise ValueError(f.name)
        if len(list((rt / "results").iterdir())) != 6:
            raise ValueError("Expected 6 RT550 outputs")
        print("  Matched 6 RT550 files. Use --full to recompute ranges.csv.", flush=True)
    if full:
        compare(ROOT / "rt550/results", rt / "results", "*", 7)

    visits = temp / "cancellation103"
    visits.mkdir()
    for f in (ROOT / "cancellation103").iterdir():
        if f.suffix in {".py", ".bin"}:
            shutil.copy2(f, visits)
    run(visits, "analyze.py", *([] if full else ["--counts-only"]))
    if full:
        compare(ROOT / "cancellation103", visits, "*.csv", 9)
    else:
        names = {"parts.csv", "matched.csv", "mixing.csv", "summary.csv", "nodes.csv", "control.csv"}
        if names != {p.name for p in visits.glob("*.csv")}:
            raise ValueError("Unexpected cancellation table list")
        for name in names:
            if (visits / name).read_bytes() != (ROOT / "cancellation103" / name).read_bytes():
                raise ValueError(name)
        print("  Matched 6 tables from saved visits, including the direct scan through 100,000.")

    figures = temp / "figures"
    figures.mkdir()
    shutil.copy2(ROOT / "figures/plot.py", figures)
    run(figures, "plot.py")
    compare(ROOT / "figures", figures, "*.svg", 1)

    if full:
        family = temp / "family"
        family.mkdir()
        src = ROOT / "family-study/family"
        for name in ("family.csv", "analyze.py", "controls.py"):
            shutil.copy2(src / name, family)
        valid = temp / "validation"
        valid.mkdir()
        refs = ROOT / "family-study/validation"
        shutil.copy2(refs / "check_family.py", valid)
        out = run(valid, "check_family.py", "10000000", "729")
        if (refs / "roots-1e7.csv").read_text(encoding="utf-8-sig").splitlines() != out.splitlines():
            raise ValueError("Independent 730-family calculation differs")
        (valid / "roots-1e7.csv").write_text(out, encoding="utf-8", newline="\n")
        run(family, "analyze.py")
        run(family, "controls.py")
        compare(src, family, "*.csv", 8)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true",
                        help="include both depth-63 enumerations, 10^7 checks and all derived family tables")
    full = parser.parse_args().full
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10+ without -O or PYTHONOPTIMIZE")
    start = monotonic()
    check_links.main()
    state_audit()
    run(ROOT / "connections", "verify.py")
    print(run(ROOT / "unit-runs", "verify.py", *(["--full"] if full else [])).strip())
    run(ROOT / "boundary103", "verify.py", "1000000" if full else "100000")
    with TemporaryDirectory() as temp:
        regenerate(Path(temp), full)
    print(f"PASS ({'full' if full else 'quick'}, {monotonic()-start:.1f}s). "
          "The 10^10 scans use saved counts. See REPRODUCE.md for raw rescans.")


if __name__ == "__main__":
    main()
