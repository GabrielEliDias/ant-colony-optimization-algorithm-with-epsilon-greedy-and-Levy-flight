"""Piloto (passo 5): mede s/iteração de cada config do protocolo e projeta o tempo completo.

    python scripts/pilot.py              # roda e imprime o relatório
    python scripts/pilot.py --budget-h 4

Rodadas (cada config de DEFAULT_CONFIGS, 1 processo, para medir tempo sem disputa de CPU):
  * eil51  — 3 trials × 200 iterações   (pedido do protocolo)
  * ch150  — 1 trial  × 20 iterações    (pedido do protocolo)
  * eil101 — 1 trial  × 20 iterações    (extra, só para a projeção não precisar interpolar)
Também mede o ganho do Numba: eil51, 5 iterações, com ACO_NUMBA=0 em um subprocesso.

Critério de aceite: todo tour válido; nenhum comprimento em eil51 abaixo de 426.
CSVs vão para results/pilot/ (separados do experimento). Resumo: results/pilot/pilot_summary.json.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.run_experiment import BASE_SEED, DEFAULT_CONFIGS, csv_path, run_job  # noqa: E402
from src.aco import CONFIGS, run_trial  # noqa: E402
from src.tsp import load_instance  # noqa: E402

PILOT_RUNS = [("eil51", 3, 200), ("ch150", 1, 20), ("eil101", 1, 20)]
PROTOCOL = {"instances": ["eil51", "eil101", "ch150"], "trials": 20, "iters": 1000}


def _s_per_iter(df: pd.DataFrame) -> float:
    # exclui a 1ª iteração (feromônio uniforme → busca local mais cara; e ruído de aquecimento)
    t = df["elapsed_s"].to_numpy()
    return float((t[-1] - t[0]) / (len(t) - 1))


def measure_python_speed(iters: int = 5) -> float:
    code = (
        "import sys,time; sys.path.insert(0, r'%s');"
        "from src.tsp import load_instance; from src.aco import run_trial, CONFIGS;"
        "r=run_trial(load_instance('eil51'), CONFIGS['mmas'], %d, seed=1);"
        "t=r['rows']; print((t[-1][-1]-t[0][-1])/(len(t)-1))" % (ROOT, iters)
    )
    env = dict(os.environ, ACO_NUMBA="0")
    out = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
    return float(out.stdout.strip().splitlines()[-1])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget-h", type=float, default=4.0, help="orçamento [valor provisório]")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", type=Path, default=ROOT / "results" / "pilot")
    ap.add_argument("--skip-python", action="store_true", help="não medir o modo sem Numba")
    args = ap.parse_args(argv)

    # aquecimento: compila os kernels Numba fora da medição
    t = time.perf_counter()
    run_trial(load_instance("eil51"), CONFIGS["mmas"], 2, seed=0)
    print(f"compilação/aquecimento: {time.perf_counter() - t:.1f}s")

    per_trial = []
    for (inst, trials, iters), cfg in ((run, c) for run in PILOT_RUNS for c in DEFAULT_CONFIGS):
        for tr in range(1, trials + 1):
            p = csv_path(args.out, inst, cfg, tr)
            if p.exists():
                p.unlink()  # piloto sempre mede de novo
            r = run_job(inst, cfg, tr, iters, 0, BASE_SEED, str(args.out))
            df = pd.read_csv(r["path"], comment="#")
            per_trial.append({
                "instance": inst, "config": cfg, "trial": tr, "iters": iters,
                "best_len": int(df["best_so_far"].iloc[-1]),
                "best_iter": int(r["best_iter"]),
                "min_iter_best": int(df["iter_best"].min()),
                "invalid_tours": int(df["invalid_tours"].iloc[-1]),
                "s_per_iter": _s_per_iter(df),
                "restarts": int(df["restart"].sum()),
            })
            print(f"  {inst} {cfg} t{tr}: best={per_trial[-1]['best_len']} na it {r['best_iter']}, "
                  f"{per_trial[-1]['s_per_iter']*1000:.1f} ms/it, inválidos={per_trial[-1]['invalid_tours']}")

    pt = pd.DataFrame(per_trial)
    s_it = {f"{i}/{c}": v for (i, c), v in pt.groupby(["instance", "config"])["s_per_iter"].mean().items()}

    # Projeção: soma das configs, cada uma com o próprio custo por iteração (teto de 1000 iterações)
    per_inst_h = {i: sum(s_it[f"{i}/{c}"] for c in DEFAULT_CONFIGS) * PROTOCOL["trials"]
                  * PROTOCOL["iters"] / 3600 for i in PROTOCOL["instances"]}
    seq_h = sum(per_inst_h.values())
    par_h = seq_h / max(1, min(args.workers, 4))

    py_s_it = None if args.skip_python else measure_python_speed()

    ok_valid = bool((pt["invalid_tours"] == 0).all())
    eil51_min = int(pt.loc[pt.instance == "eil51", "min_iter_best"].min())
    ok_eil51 = eil51_min >= 426
    summary = {
        "per_trial": per_trial, "s_per_iter": s_it,
        "projection_hours": {"per_instance_sequential": per_inst_h, "sequential": seq_h,
                             f"parallel_{min(args.workers, 4)}_ideal": par_h},
        "budget_h": args.budget_h, "within_budget": par_h <= args.budget_h,
        "numba_speedup_eil51": (py_s_it / s_it["eil51/mmas"]) if py_s_it else None,
        "python_s_per_iter_eil51": py_s_it,
        "acceptance": {"all_tours_valid": ok_valid, "eil51_min_len": eil51_min,
                       "eil51_not_below_426": ok_eil51},
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "pilot_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("\n=== s/iteração (1 processo) ===")
    for k, v in s_it.items():
        print(f"  {k:20s} {v*1000:8.1f} ms/it")
    for i, h in per_inst_h.items():
        print(f"  {i:7s} → protocolo: {h:.2f} h sequencial")
    print(f"  total sequencial {seq_h:.2f} h; com {min(args.workers, 4)} processos (ideal) {par_h:.2f} h; "
          f"orçamento {args.budget_h} h → {'OK' if par_h <= args.budget_h else 'ESTOURA'}")
    if py_s_it:
        print(f"  Python puro eil51: {py_s_it*1000:.0f} ms/it → Numba {py_s_it/s_it['eil51/mmas']:.0f}× mais rápido")
    print(f"\n=== aceite === tours válidos: {ok_valid}; menor comprimento eil51 = {eil51_min} "
          f"({'OK' if ok_eil51 else 'FALHA: abaixo de 426'})")
    return 0 if (ok_valid and ok_eil51) else 1


if __name__ == "__main__":
    raise SystemExit(main())
