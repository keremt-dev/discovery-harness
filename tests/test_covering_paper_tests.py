"""Revizyon testlerinin (parca-cikarma + gorulmemis hucreler) enstrumani."""

import csv

import pytest

from problems.covering import ablation, paper_tests as pt
from problems.covering.io import Instance
from problems.covering.objective import evaluate_text


def solve(variant, v, k, t, budget=1.0, seed=0):
    mod = ablation.load_variant(variant)
    best = []
    try:
        best = mod.solve(v, k, t, budget, seed=seed,
                         on_improve=lambda b, full: best.append(b) if full else None)
        blocks = best
    except ablation.StopAfterConstruction:
        blocks = best[-1]
    verdict = evaluate_text(Instance("x", v, k, t), mod.format_solution(blocks))
    assert verdict["feasible"], verdict["violations"]
    return verdict["cost"]


def test_genome_is_pinned():
    assert ablation.genome_sha256() == ablation.GENOME_SHA256


@pytest.mark.parametrize("variant", ablation.VARIANTS)
def test_every_variant_is_feasible(variant):
    assert solve(variant, 9, 3, 2) >= 12
    assert solve(variant, 10, 4, 2) >= 9


def test_affine_switch_changes_construction():
    assert solve("construct_only", 16, 8, 4) == 30  # AG(4,2) 3-duzlemleri
    assert ablation.load_variant("no_affine").affine_blocks(16, 8, 4, None) is None


def test_variants_do_not_leak_into_each_other():
    ablation.load_variant("no_affine")
    assert ablation.load_variant("full").affine_blocks(8, 4, 3, None)


def test_disabled_phases_are_not_called(monkeypatch):
    real = ablation.load_variant
    for variant, phase in (("no_ruin", "tabu"), ("no_tabu", "ruin")):
        mod = real(variant)
        calls = []
        if phase == "tabu":
            orig = mod.FixedSize.run
            monkeypatch.setattr(mod.FixedSize, "run",
                                lambda s, d: calls.append(1) or orig(s, d))
        else:
            orig_r = mod.ruin_recreate
            mod.ruin_recreate = lambda *a: calls.append(1) or orig_r(*a)
        mod.solve(11, 5, 3, 1.0)
        assert calls  # kalan faz sureyi gercekten devraliyor


def test_selection_is_frozen_and_disjoint_from_seen():
    seen = pt.read_cells(pt.SEEN)
    chosen = pt.read_cells(pt.UNSEEN)
    assert chosen == pt.select_cells(pt.load_targets(), seen)
    assert len(chosen) == 32 and not set(chosen) & set(seen)
    assert {c[:3] for c in pt.BENCH} <= set(seen)


def test_plan_sizes():
    assert len(pt.plan("ablation")) == 29 * 5 * 3
    assert len(pt.plan("unseen")) == 32 * 4


def test_run_is_resumable(tmp_path, monkeypatch):
    monkeypatch.setattr(pt, "plan", lambda _t: [(7, 3, 2, "full", 0, 1),
                                               (7, 3, 2, "seed_solver", 0, 1)])
    a = type("A", (), dict(test="unseen", out=str(tmp_path), jobs=2, limit=1,
                           budget=0))
    pt.cmd_run(a)
    a.limit = 0
    pt.cmd_run(a)
    pt.cmd_run(a)
    with (tmp_path / "results.csv").open() as fh:
        rows = list(csv.DictReader(fh))
    assert sorted(r["arm"] for r in rows) == ["full", "seed_solver"]
    assert all(r["feasible"] == "1" and r["cost"] == "7" for r in rows)
