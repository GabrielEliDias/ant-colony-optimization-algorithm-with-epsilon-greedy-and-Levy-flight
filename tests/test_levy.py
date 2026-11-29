import numpy as np
import pytest

from src.levy import levy_adjust


@pytest.mark.parametrize("p_now, p_levy, esperado", [
    (0.6, 0.5, 0.5), (0.6, 0.9, 0.9), (0.6, 0.1, 0.1), (0.2, 0.1, -0.8),
])
def test_valores_da_folha_de_decisao(p_now, p_levy, esperado):
    # docs/decisao_levy.md, seção 3: A = 0,4, P_thr = 0, opção D1 (a)
    assert levy_adjust(p_now, p_levy, 0.4, 0.0) == pytest.approx(esperado)


def test_abaixo_do_limiar_devolve_p_now():
    assert levy_adjust(0.6, 0.2, 0.4, 0.3) == 0.6


def test_distribuicao_bate_com_a_simulacao_da_L25():
    # lacunas.md, L25: ≈ 23% vão para o 1º candidato (P_new < 0), ≈ 17% com P_new ≥ 0,9 e média
    # ≈ 0,48 contando P_new < 0 como 0 (é o que a roleta faz: escolhe o 1º candidato)
    rng = np.random.default_rng(0)
    p_new = np.array([levy_adjust(a, b, 0.4, 0.0) for a, b in rng.random((100_000, 2))])
    assert (p_new < 0).mean() == pytest.approx(0.23, abs=0.01)
    assert (p_new >= 0.9).mean() == pytest.approx(0.17, abs=0.01)
    assert np.clip(p_new, 0, None).mean() == pytest.approx(0.48, abs=0.01)
    assert (p_new < 1).all()
