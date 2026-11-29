"""Roda o protocolo e grava 1 CSV por (instância, config, trial).

    python scripts/run_experiment.py                       # protocolo completo (3 inst × 3 configs × 20 trials × 1000 it)
    python scripts/run_experiment.py --instances eil51 --configs mmas --trials 3 --iters 200

Retomável: um CSV que já existe é pulado. A escrita é atômica (arquivo .tmp + os.replace),
então um trial interrompido não deixa CSV pela metade.
Semente: SeedSequence([base_seed, crc32(instância), trial]). Não depende da config, então o
trial t usa a mesma semente em mmas e greedy_levy (números aleatórios comuns, L21).

Formato do CSV: linhas de metadados "# chave=valor" e depois uma linha por iteração.
Leitura: pandas.read_csv(path, comment="#").
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import sys
import time
import zlib
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.aco import CONFIGS, run_trial  # noqa: E402
from src.tsp import load_instance  # noqa: E402

MAX_WORKERS = 4  # regra 3: notebook fino esquenta
DEFAULT_INSTANCES = ["eil51", "eil101", "ch150"]
DEFAULT_CONFIGS = ["mmas", "greedy_levy", "greedy_only"]  # greedy_only: D3
BASE_SEED = 20210331  # data de publicação do artigo; qualquer valor fixo serve


def trial_seed(base_seed: int, instance: str, trial: int) -> int:
    ss = np.random.SeedSequence([base_seed, zlib.crc32(instance.encode()), trial])
    return int(ss.generate_state(1, dtype=np.uint64)[0] % (2**63))


def csv_path(out_dir: Path, instance: str, config: str, trial: int) -> Path:
    return out_dir / instance / config / f"trial_{trial:02d}.csv"


def _versions() -> dict:
    import numba
    return {"python": platform.python_version(), "numpy": np.__version__,
            "numba": numba.__version__, "platform": platform.platform(),
            "processor": platform.processor()}


def run_job(instance: str, config: str, trial: int, iters: int, extend_to_bks: int,
            base_seed: int, out_dir: str) -> dict:
    out = csv_path(Path(out_dir), instance, config, trial)
    inst = load_instance(instance)
    cfg = CONFIGS[config]
    seed = trial_seed(base_seed, instance, trial)
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    t0 = time.perf_counter()
    res = run_trial(inst, cfg, iters, seed, extend_to_bks=extend_to_bks)
    wall = time.perf_counter() - t0

    meta = {
        "instance": instance, "n": inst.n, "edge_weight_type": inst.edge_weight_type,
        "best_known": inst.best_known, "config": config,
        "config_params": json.dumps(res["config"], sort_keys=True),
        "trial": trial, "seed": seed, "base_seed": base_seed,
        "iterations": iters, "extend_to_bks": extend_to_bks,
        "numba": res["numba"], **_versions(),
        "started_utc": started, "wall_s": f"{wall:.3f}",
        "best_len": res["best_len"], "best_iter": res["best_iter"],
        "best_at_limit": res["best_at_limit"], "iter_to_bks": res["iter_to_bks"],
        "invalid_tours": res["invalid_tours"],
        "best_tour": " ".join(map(str, res["best_tour"].tolist())),
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".csv.tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        for k, v in meta.items():
            fh.write(f"# {k}={v}\n")
        w = csv.writer(fh)
        w.writerow(res["columns"])
        for row in res["rows"]:
            w.writerow([f"{x:.6f}" if isinstance(x, float) else x for x in row])
    os.replace(tmp, out)
    return {"path": str(out), "instance": instance, "config": config, "trial": trial,
            "wall_s": wall, "iterations_run": len(res["rows"]), **{k: meta[k] for k in
            ("best_len", "best_iter", "best_at_limit", "iter_to_bks", "invalid_tours")}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--instances", nargs="+", default=DEFAULT_INSTANCES)
    ap.add_argument("--configs", nargs="+", default=DEFAULT_CONFIGS, choices=sorted(CONFIGS))
    ap.add_argument("--trials", type=int, default=20)
    ap.add_argument("--first-trial", type=int, default=1)
    ap.add_argument("--iters", type=int, default=1000)
    ap.add_argument("--extend-to-bks", type=int, default=0,
                    help="se > iters, continua até achar o melhor conhecido ou até este teto (L16b)")
    ap.add_argument("--workers", type=int, default=MAX_WORKERS)
    ap.add_argument("--base-seed", type=int, default=BASE_SEED)
    ap.add_argument("--out", type=Path, default=ROOT / "results")
    args = ap.parse_args(argv)

    workers = max(1, min(args.workers, MAX_WORKERS))
    jobs, skipped = [], 0
    for inst in args.instances:
        for cfg in args.configs:
            for t in range(args.first_trial, args.first_trial + args.trials):
                if csv_path(args.out, inst, cfg, t).exists():
                    skipped += 1
                    continue
                jobs.append((inst, cfg, t))
    print(f"{len(jobs)} trials a rodar, {skipped} já existentes; {workers} processo(s)", flush=True)
    if not jobs:
        return 0

    t0 = time.perf_counter()
    failures = 0
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(run_job, i, c, t, args.iters, args.extend_to_bks, args.base_seed,
                          str(args.out)): (i, c, t) for i, c, t in jobs}
        for done, fut in enumerate(as_completed(futs), 1):
            i, c, t = futs[fut]
            try:
                r = fut.result()
                print(f"[{done}/{len(jobs)}] {i} {c} t{t:02d}: best={r['best_len']} "
                      f"(it {r['best_iter']}) @limit={r['best_at_limit']} "
                      f"invalid={r['invalid_tours']} {r['wall_s']:.1f}s", flush=True)
            except Exception as e:  # noqa: BLE001 — registra e segue; o CSV não é criado
                failures += 1
                print(f"[{done}/{len(jobs)}] {i} {c} t{t:02d}: FALHOU — {type(e).__name__}: {e}", flush=True)
    print(f"total {time.perf_counter() - t0:.1f}s, {failures} falha(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
