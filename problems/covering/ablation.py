"""Nihai evrilmis genomun parca-cikarma (ablation) varyantlari.

Sabitlenmis genom DEGISTIRILMEZ; SHA-256'si kontrol edilip modul olarak
yuklenir ve yalniz ilgili fonksiyon bellekte degistirilir. CLI, genomun
kendisiyle aynidir (+ --variant):

    python problems/covering/ablation.py <instance> <cikti> --seed N --variant V

Varyantlar:
  full            degisiklik yok (ayni makinede yeniden kosulan referans)
  no_affine       afin yapi kapali -> kurulum her zaman acgozlu
  no_tabu         sabit-boyut tabu aramasi kapali -> sure soku-kur'a kalir
  no_ruin         sok-yeniden-kur kapali -> sure tabu aramasina kalir
  construct_only  kurulum + fazlalik eleme; ikisi de kapali, erken biter
"""

import argparse
import hashlib
import importlib.util
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
GENOME = REPO / "evolve" / "artifacts" / "best_v32_thinking_620_20260811.py"
GENOME_SHA256 = "dacf97364716bbb778212038908f3c67f1d31e59bf8513a547a3178622366f90"
VARIANTS = ("full", "no_affine", "no_tabu", "no_ruin", "construct_only")


class StopAfterConstruction(Exception):
    """construct_only: kurulum diske yazildi, arama fazlarina girilmez."""


def genome_sha256() -> str:
    # Satir sonu farki (Windows checkout) hash'i bozmasin.
    data = GENOME.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def load_variant(variant: str):
    if variant not in VARIANTS:
        raise ValueError(f"bilinmeyen varyant: {variant}")
    if genome_sha256() != GENOME_SHA256:
        raise RuntimeError("genom dosyasi sabitlenmis SHA-256 ile uyusmuyor")
    spec = importlib.util.spec_from_file_location("pinned_genome", GENOME)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    if variant == "no_affine":
        mod.affine_blocks = lambda v, k, t, rng: None

    if variant == "no_tabu":
        def run(self, deadline):
            if self.cost == 0:  # blok zaten fazlalikti; arama gerekmedi
                return True
            # "cozume yakin" dali ayni havzada sonsuza dek kalirdi; yuksek
            # deger, akisi genomun kendi sok-yeniden-kur fazina gecirir.
            self.best_cost = 1 << 30
            return False
        mod.FixedSize.run = run

    if variant == "no_ruin":
        mod.ruin_recreate = (
            lambda v, k, t, tix, best, rng, deadline, emit: list(best))

    if variant == "construct_only":
        def stop(*_a, **_k):
            raise StopAfterConstruction
        # solve() arama fazina FixedSize kurarak girer; genomun main()'i
        # istisnada diskteki son tam cozumu korur.
        mod.FixedSize = stop
    return mod


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("instance")
    ap.add_argument("output")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--variant", choices=VARIANTS, required=True)
    a = ap.parse_args()
    load_variant(a.variant).main([a.instance, a.output, "--seed", str(a.seed)])


if __name__ == "__main__":
    sys.exit(main())
