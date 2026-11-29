from src.aco import CONFIGS, run_trial
from src.tsp import load_instance


def test_mmas_reproducible_with_same_seed():
    inst = load_instance("eil51")
    r1 = run_trial(inst, CONFIGS["mmas"], 15, seed=7)
    r2 = run_trial(inst, CONFIGS["mmas"], 15, seed=7)
    assert [row[1:3] for row in r1["rows"]] == [row[1:3] for row in r2["rows"]]
    assert (r1["best_tour"] == r2["best_tour"]).all()


def test_mmas_never_below_optimum_and_all_tours_valid():
    inst = load_instance("eil51")
    r = run_trial(inst, CONFIGS["mmas"], 20, seed=11)
    assert r["invalid_tours"] == 0
    assert min(row[2] for row in r["rows"]) >= 426


def test_best_so_far_is_monotone():
    inst = load_instance("eil101")
    r = run_trial(inst, CONFIGS["mmas"], 10, seed=3)
    bs = [row[1] for row in r["rows"]]
    assert all(x >= y for x, y in zip(bs, bs[1:]))


def test_greedy_levy_valid_and_reproducible():
    inst = load_instance("eil51")
    r1 = run_trial(inst, CONFIGS["greedy_levy"], 15, seed=5)
    r2 = run_trial(inst, CONFIGS["greedy_levy"], 15, seed=5)
    assert r1["invalid_tours"] == 0
    assert min(row[2] for row in r1["rows"]) >= 426
    assert [row[1:3] for row in r1["rows"]] == [row[1:3] for row in r2["rows"]]


def test_greedy_only_runs():
    inst = load_instance("eil51")
    r = run_trial(inst, CONFIGS["greedy_only"], 5, seed=0)
    assert r["invalid_tours"] == 0
