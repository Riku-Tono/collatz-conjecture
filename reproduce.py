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

from studies import check_links

BASE = Path(__file__).resolve().parent
ROOT = BASE / "studies"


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


def verify_manifest():
    """The release archive has a per-file manifest in addition to the chapter digests."""
    path = BASE / "SHA256SUMS"
    if not path.exists():
        return
    checked = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        file = (BASE / name).resolve()
        if name in checked or not file.is_relative_to(BASE) or not file.is_file():
            raise ValueError(f"Invalid manifest entry: {name}")
        if hashlib.sha256(file.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch: {name}")
        checked.add(name)
    if not {"README.md", "reproduce.py", "studies/check_links.py"} <= checked:
        raise ValueError("Incomplete release manifest")
    print(f"PASS: verified {len(checked)} archived files", flush=True)


def source_digest(path):
    data = path.read_bytes()
    if path.name == "local_state_words_by_pair.csv":
        # Restore the original UTF-8 label before comparing the pinned upstream hash.
        published = "\u8907\u6570\u540c\u6642\u306b\u9055\u3046".encode("utf-8")
        if data.count(b",multiple_differences,") != 36:
            raise ValueError("Unexpected split labels in the English table")
        data = data.replace(b",multiple_differences,", b"," + published + b",")
    return hashlib.sha256(data).hexdigest()


def state_audit():
    folder = ROOT / "state-audit"
    with (ROOT / "connections/inputs/provenance.csv").open(encoding="utf-8") as f:
        hashes = {Path(r["file_or_zip_member"]).name: r["sha256"] for r in csv.DictReader(f)}
    paths = list((folder / "data").glob("*.csv"))
    if len(paths) != 4 or any(source_digest(p) != hashes[p.name] for p in paths):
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
    windows = temp / "windows103"
    windows.mkdir()
    counts = "direct-100000000000.csv"
    shutil.copy2(ROOT / "windows103" / counts, windows)
    shutil.copy2(ROOT / "figures/windows.py", figures)
    run(figures, "windows.py")
    compare(ROOT / "figures", figures, "*.svg", 2)

    if full:
        family = temp / "family"
        family.mkdir()
        src = ROOT / "family"
        for name in ("family.csv", "analyze.py", "controls.py"):
            shutil.copy2(src / name, family)
        valid = temp / "validation"
        valid.mkdir()
        refs = ROOT / "validation"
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
                        help="include depth-63 enumerations, 10^7 checks, family tables, bounded odd-step counts and all 332 weighted sums")
    parser.add_argument("--frequency53", action="store_true",
                        help="run only the inverse, congruence, projection, pairing and merger checks")
    args = parser.parse_args()
    full = args.full
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10+ without -O or PYTHONOPTIMIZE")
    start = monotonic()
    verify_manifest()
    for chapter in ("inverse53", "residual103", "projection53", "pairing53", "merge263"):
        options = ["--full"] if full and chapter == "pairing53" else []
        print(run(ROOT / chapter, "check.py", *options).strip(), flush=True)
    if args.frequency53:
        print(f"PASS (frequency53, {'full' if full else 'quick'}, {monotonic()-start:.1f}s). "
              "The fixed-grid scan and projection use saved integer data.")
        return
    check_links.main()
    state_audit()
    run(ROOT / "connections", "verify.py")
    print(run(ROOT / "unit-runs", "verify.py", *(["--full"] if full else [])).strip())
    run(ROOT / "boundary103", "verify.py", "1000000" if full else "100000")
    print(run(ROOT / "shift2187", "check.py").strip())
    print(run(ROOT / "windows103", "check.py").strip())
    print(run(ROOT / "fixed-depth", "check.py", *(["--full"] if full else [])).strip())
    with TemporaryDirectory() as temp:
        regenerate(Path(temp), full)
    print(f"PASS ({'full' if full else 'quick'}, {monotonic()-start:.1f}s). "
          "The large unrestricted scans use saved counts through 10^11. See REPRODUCE.md for raw rescans.")


if __name__ == "__main__":
    main()
