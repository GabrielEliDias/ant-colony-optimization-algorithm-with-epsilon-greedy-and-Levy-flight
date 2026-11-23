import numpy as np
import pytest

from src.aco import _seed
from src.localsearch import _apply_3opt, _best_3opt_case, local_search
from src.tsp import is_valid_tour, load_instance, nearest_neighbors, tour_length


def _all_case_gains(tour, D, e1, e2, e3):
    """Ganho real de cada uma das 7 reconexões, aplicando e medindo."""
    n = len(tour)
    before = tour_length(tour, D)
    gains = {}
    for case in range(1, 8):
        t = tour.copy()
        pos = np.empty(n, dtype=np.int64)
        pos[t] = np.arange(n)
        _apply_3opt(t, pos, e1, e2, e3, case)
        assert is_valid_tour(t, n)
        assert np.array_equal(pos[t], np.arange(n))
        gains[case] = before - tour_length(t, D)
    return gains


def test_best_case_gain_is_exact():
    inst = load_instance("eil51")
    rng = np.random.default_rng(0)
    n = inst.n
    for _ in range(300):
        tour = rng.permutation(n).astype(np.int64)
        e1, e2, e3 = sorted(rng.choice(n, size=3, replace=False))
        gains = _all_case_gains(tour, inst.dist, e1, e2, e3)
        g, case = _best_3opt_case(tour, inst.dist, e1, e2, e3)
        if g > 0:
            assert gains[case] == g
            assert g == max(gains.values())
        else:
            assert max(gains.values()) <= 0


@pytest.mark.parametrize("use_3opt", [True, False])
def test_local_search_improves_and_keeps_valid(use_3opt):
    inst = load_instance("ch150")
    NN = nearest_neighbors(inst.dist, 20)
    rng = np.random.default_rng(1)
    _seed(1)
    for _ in range(10):
        tour = rng.permutation(inst.n).astype(np.int64)
        before = tour_length(tour, inst.dist)
        local_search(tour, inst.dist, NN, 20, use_3opt)
        assert is_valid_tour(tour, inst.n)
        assert tour_length(tour, inst.dist) < before


def test_3opt_result_is_2opt_local_optimum_on_neighbor_moves():
    """Depois do 3-opt, nenhum 2-opt restrito à lista de vizinhos melhora o tour."""
    inst = load_instance("eil101")
    D = inst.dist
    NN = nearest_neighbors(D, 20)
    _seed(3)
    tour = np.random.default_rng(3).permutation(inst.n).astype(np.int64)
    local_search(tour, D, NN, 20, True)
    n = inst.n
    pos = np.empty(n, dtype=np.int64)
    pos[tour] = np.arange(n)
    for i in range(n):
        a, a1 = tour[i], tour[(i + 1) % n]
        for b in NN[a]:
            j = pos[b]
            b1 = tour[(j + 1) % n]
            if len({a, a1, b, b1}) < 4:
                continue
            assert D[a, a1] + D[b, b1] - D[a, b] - D[a1, b1] <= 0
