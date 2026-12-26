"""Makale revizyonu testleri: parca-cikarma + gorulmemis hucreler.

Protokol: docs/revizyon-testleri-protokol.md. LLM cagrisi YOKTUR.

    python -m problems.covering.paper_tests select
    python -m problems.covering.paper_tests run --test unseen   --out DIR --jobs 3
    python -m problems.covering.paper_tests run --test ablation --out DIR --jobs 3
    python -m problems.covering.paper_tests report --test unseen --out DIR

Kosular idempotent: biten (hucre, kol, seed) results.csv'den okunup atlanir.
Arsiv degeri solver'a verilmez; yalniz report adiminda kiyaslanir.
"""

import argparse
import csv
import hashlib
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from problems.covering.ablation import VARIANTS
from problems.covering.io import parse_instance
from problems.covering.objective import evaluate_text

REPO = Path(__file__).resolve().parents[2]
REF = REPO / "data" / "covering" / "reference"
TARGETS = REF / "targets.csv"
SEEN = REF / "seen_cells.csv"
UNSEEN = REF / "unseen_cells.csv"
SEED_SOLVER = REPO / "problems" / "covering" / "seed_solver.py"
ABLATION = REPO / "problems" / "covering" / "ablation.py"

SALT = "telo-unseen-20261226"
PER_T = 8
SEEDS = (0, 1, 2)
UNSEEN_BUDGET_S = 120

# (v, k, t, butce_sn) — docs/benchmark-covering.md §2 ile birebir ayni.
BENCH = [
    (7, 3, 2, 60), (13, 3, 2, 60), (32, 8, 4, 300),
    (8, 4, 3, 120), (9, 3, 2, 120), (16, 4, 3, 120), (16, 8, 4, 120),
    (25, 5, 2, 120), (27, 3, 2, 120), (27, 9, 3, 120), (32, 4, 3, 120),
    (32, 16, 5, 120), (32, 17, 5, 120), (49, 7, 2, 120), (49, 8, 2, 120),
    (64, 4, 3, 120), (81, 3, 2, 120), (81, 9, 3, 120),
    (27, 10, 3, 300), (32, 18, 5, 300),
    (24, 6, 4, 300), (28, 9, 3, 300), (21, 10, 3, 120), (20, 12, 4, 120),
    (23, 10, 3, 120), (25, 16, 4, 120), (30, 12, 3, 120), (30, 9, 3, 300),
    (22, 15, 5, 120),
]
FIELDS = ["v", "k", "t", "arm", "seed", "budget_s", "feasible", "cost",
          "wall_s", "returncode", "load1", "solution"]


# ------------------------------ secim --------------------------------
def in_frame(r) -> bool:
    """Ornekleme cercevesi: yalniz boyut/bellek sinirlari, sonuc bilgisi yok."""
    return (2 <= int(r["t"]) <= 5 and int(r["C(v,t)"]) <= 50_000
            and 10 <= int(r["size"]) <= 2000)


def select_cells(rows, seen):
    """Her t icin, tuzlu SHA-256 sirasindaki ilk PER_T gorulmemis hucre."""
    def key(c):
        return hashlib.sha256(f"{SALT}:{c[0]},{c[1]},{c[2]}".encode()).hexdigest()
    cells = {(int(r["v"]), int(r["k"]), int(r["t"])) for r in rows if in_frame(r)}
    cells -= set(seen)
    out = []
    for t in (2, 3, 4, 5):
        out += sorted((c for c in cells if c[2] == t), key=key)[:PER_T]
    return out


def read_cells(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return [(int(r["v"]), int(r["k"]), int(r["t"])) for r in csv.DictReader(fh)]


def load_targets():
    with TARGETS.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def cmd_select(_a):
    chosen = select_cells(load_targets(), read_cells(SEEN))
    with UNSEEN.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["v", "k", "t"])
        w.writerows(chosen)
    print(f"{len(chosen)} hucre -> {UNSEEN.relative_to(REPO)}")


# ------------------------------- kosu --------------------------------
def plan(test):
    """(v, k, t, arm, seed, butce) listesi; makine kaymasi kollara esit
    dagilsin diye sira tuzlu hash ile karistirilir."""
    jobs = []
    if test == "ablation":
        for v, k, t, b in BENCH:
            jobs += [(v, k, t, arm, s, b) for arm in VARIANTS for s in SEEDS]
    else:
        for v, k, t in read_cells(UNSEEN):
            jobs += [(v, k, t, "full", s, UNSEEN_BUDGET_S) for s in SEEDS]
            jobs.append((v, k, t, "seed_solver", 0, UNSEEN_BUDGET_S))
    return sorted(jobs, key=lambda j: hashlib.sha256(
        f"{SALT}:order:{j}".encode()).hexdigest())


def run_one(job, out_dir):
    v, k, t, arm, seed, budget = job
    inst = out_dir / "instances" / f"cover-v{v}-k{k}-t{t}.cover"
    sol = out_dir / "solutions" / f"C{v}-{k}-{t}-{arm}-s{seed}.txt"
    sol.unlink(missing_ok=True)
    if arm == "seed_solver":
        cmd = [sys.executable, str(SEED_SOLVER), str(inst), str(sol),
               "--seed", str(seed)]
    else:
        cmd = [sys.executable, str(ABLATION), str(inst), str(sol),
               "--seed", str(seed), "--variant", arm]
    env = dict(os.environ, COVERING_SEED_TIME_S=str(budget), PYTHONHASHSEED="0")
    load1 = os.getloadavg()[0] if hasattr(os, "getloadavg") else ""
    t0 = time.time()
    try:
        rc = subprocess.run(cmd, env=env, timeout=budget + 120,
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL).returncode
    except subprocess.TimeoutExpired:
        rc = "timeout"  # anytime: o ana kadarki cikti yine puanlanir
    wall = time.time() - t0
    feasible, cost = False, ""
    if sol.exists():
        verdict = evaluate_text(parse_instance(inst),
                                sol.read_text(encoding="utf-8"))
        feasible = bool(verdict["feasible"])
        cost = verdict["cost"] if feasible else ""
    return dict(v=v, k=k, t=t, arm=arm, seed=seed, budget_s=budget,
                feasible=int(feasible), cost=cost, wall_s=round(wall, 1),
                returncode=rc, load1=load1, solution=sol.name)


def read_results(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def cmd_run(a):
    out = Path(a.out).resolve()
    for d in ("instances", "solutions"):
        (out / d).mkdir(parents=True, exist_ok=True)
    res = out / "results.csv"
    done = {(int(r["v"]), int(r["k"]), int(r["t"]), r["arm"], int(r["seed"]))
            for r in read_results(res)}
    todo = [j for j in plan(a.test) if j[:5] not in done]
    if a.limit:
        todo = todo[:a.limit]
    if a.budget:  # yalniz tesisat testi; protokol kosusunda KULLANILMAZ
        todo = [j[:5] + (a.budget,) for j in todo]
    for v, k, t, *_ in todo:
        (out / "instances" / f"cover-v{v}-k{k}-t{t}.cover").write_text(
            f"v {v}\nk {k}\nt {t}\n", encoding="utf-8")
    print(f"{len(done)} bitmis, {len(todo)} kosulacak, "
          f"en cok ~{sum(j[5] for j in todo) / a.jobs / 3600:.1f} saat", flush=True)
    lock = threading.Lock()
    new = not res.exists()

    def work(job):
        row = run_one(job, out)
        nonlocal new
        with lock:
            with res.open("a", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, FIELDS, lineterminator="\n")
                if new:
                    w.writeheader()
                    new = False
                w.writerow(row)
            print(*(row[f] for f in FIELDS[:9]), flush=True)

    with ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(work, todo))


# ------------------------------- rapor -------------------------------
def cmd_report(a):
    arch = {(int(r["v"]), int(r["k"]), int(r["t"])): r for r in load_targets()}
    rows = read_results(Path(a.out) / "results.csv")
    expected = plan(a.test)
    arms = VARIANTS if a.test == "ablation" else ("full", "seed_solver")
    cells = ([c[:3] for c in BENCH] if a.test == "ablation"
             else read_cells(UNSEEN))
    got = {}
    for r in rows:
        c = (int(r["v"]), int(r["k"]), int(r["t"]))
        got.setdefault((c, r["arm"]), []).append(
            int(r["cost"]) if r["feasible"] == "1" else None)
    print(f"Kosu: {len(rows)}/{len(expected)}\n")
    print("| Hücre | Arşiv | " + " | ".join(arms) + " |")
    print("|---" * (len(arms) + 2) + "|")
    ties = dict.fromkeys(arms, 0)
    for c in cells:
        size = int(arch[c]["size"])
        proven = "*" if size == int(arch[c]["low_bd"]) else ""
        cols = []
        for arm in arms:
            xs = [x for x in got.get((c, arm), []) if x is not None]
            if not xs:
                cols.append("—")
                continue
            ties[arm] += min(xs) <= size
            s = str(min(xs)) if min(xs) == max(xs) else f"{min(xs)}–{max(xs)}"
            if min(xs) < size:
                s += " ADAY"
            cols.append(f"**{s}**" if min(xs) <= size else s)
        print(f"| C({c[0]},{c[1]},{c[2]}) | {size}{proven} | "
              + " | ".join(cols) + " |")
    print("\nEşitleme (en iyi seed ≤ arşiv): "
          + ", ".join(f"{a_} {n}/{len(cells)}" for a_, n in ties.items()))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("select").set_defaults(fn=cmd_select)
    for name, fn in (("run", cmd_run), ("report", cmd_report)):
        p = sub.add_parser(name)
        p.add_argument("--test", choices=("ablation", "unseen"), required=True)
        p.add_argument("--out", required=True)
        p.set_defaults(fn=fn)
        if name == "run":
            p.add_argument("--jobs", type=int, default=1)
            p.add_argument("--limit", type=int, default=0)
            p.add_argument("--budget", type=int, default=0)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
