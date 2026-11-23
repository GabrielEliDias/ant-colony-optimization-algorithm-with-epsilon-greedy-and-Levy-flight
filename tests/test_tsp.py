import numpy as np
import pytest

from src.tsp import BEST_KNOWN, is_valid_tour, load_instance, load_opt_tour, nearest_neighbors, tour_length

EXPECTED_N = {"eil51": 51, "eil101": 101, "ch150": 150}


@pytest.mark.parametrize("name", sorted(EXPECTED_N))
def test_dimension_and_type(name):
    inst = load_instance(name)
    assert inst.n == EXPECTED_N[name]
    assert inst.edge_weight_type == "EUC_2D"
    assert inst.dist.shape == (inst.n, inst.n)
    assert np.array_equal(inst.dist, inst.dist.T)
    assert np.all(np.diag(inst.dist) == 0)


@pytest.mark.parametrize("name", sorted(EXPECTED_N))
def test_opt_tour_matches_best_known(name):
    """Validação da função de distância: tour ótimo do TSPLIB tem o comprimento da Tab. 6."""
    inst = load_instance(name)
    opt = load_opt_tour(name)
    assert is_valid_tour(opt, inst.n)
    assert tour_length(opt, inst.dist) == BEST_KNOWN[name]


def test_rounding_matters():
    """Sem nint por aresta, eil51 não daria 426 — confirma que o arredondamento é necessário."""
    inst = load_instance("eil51")
    opt = load_opt_tour("eil51")
    c = inst.coords[opt]
    float_len = np.sqrt(((c - np.roll(c, -1, axis=0)) ** 2).sum(axis=1)).sum()
    assert abs(float_len - 426) > 1.0


def test_is_valid_tour_rejects_bad_tours():
    assert not is_valid_tour(np.array([0, 1, 1]), 3)
    assert not is_valid_tour(np.array([0, 1]), 3)
    assert not is_valid_tour(np.array([0, 1, 3]), 3)
    assert is_valid_tour(np.array([2, 0, 1]), 3)


def test_nearest_neighbors_sorted():
    inst = load_instance("eil51")
    nn = nearest_neighbors(inst.dist, 20)
    assert nn.shape == (51, 20)
    for i in range(inst.n):
        assert i not in nn[i]
        assert np.all(np.diff(inst.dist[i, nn[i]]) >= 0)
