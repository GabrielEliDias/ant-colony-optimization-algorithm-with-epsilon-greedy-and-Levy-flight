"""MAX–MIN Ant System + ε-greedy + Lévy (Liu, Cao & Li, 2021), para o TSP simétrico.

Max-Min = mesmo código com ε = 0 e Lévy desligado (artigo, p. 6).
Escolhas que o artigo não define estão em docs/lacunas.md; o ID aparece nos comentários.
Valores marcados "ACOTSP" foram conferidos no código dos autores (lacunas.md, bloco H).
"""
from __future__ import annotations

import time
from dataclasses import asdict, dataclass, replace

import numpy as np

from . import levy
from ._jit import USE_NUMBA, njit
from .localsearch import local_search, local_search_all
from .tsp import Instance, is_valid_tour, nearest_neighbors, tour_length


@dataclass(frozen=True)
class Config:
    name: str
    epsilon: float            # Eq. 2 / Alg. 1 l. 4 — 0 desliga o ε-greedy
    levy: bool                # liga o ajuste de Lévy (Alg. 1 l. 7–12); False ⇒ P_new = P_now (L06)
    A: float = 0.4            # p. 6
    p_threshold: float = 0.0  # p. 6 (ver L05)
    rho: float = 0.1          # p. 5
    alpha: float = 1.0        # p. 5
    beta: float = 2.0         # p. 5
    m: int = 50               # p. 5
    nn_ants: int = 20         # L08 — ADAPTAÇÃO (ACOTSP)
    nn_ls: int = 20           # L13 — ADAPTAÇÃO (ACOTSP)
    local_search: str = "3opt"  # p. 5; "2opt" só como redução registrada (passo 5)
    reuse_pnow: bool = False  # L04 — False: P_now é sorteio novo (ADAPTAÇÃO)
    restart_lambda: float = 0.05      # L12 — ACOTSP
    restart_branch_fac: float = 1.00001  # L12 — ACOTSP
    restart_min_iters: int = 250      # L12 — ACOTSP
    branching_every: int = 100        # L12 — ACOTSP


CONFIGS = {
    "mmas": Config("mmas", epsilon=0.0, levy=False),
    "greedy_levy": Config("greedy_levy", epsilon=0.9, levy=True),
    # Ablação (L05, D3): ε-greedy sem Lévy.
    "greedy_only": Config("greedy_only", epsilon=0.9, levy=False),
}
# Diagnóstico da L15: as mesmas configs com 2-opt no lugar do 3-opt.
CONFIGS |= {f"{k}_2opt": replace(c, name=f"{k}_2opt", local_search="2opt") for k, c in list(CONFIGS.items())}


# ---------------------------------------------------------------- kernels (Numba ou Python puro)

@njit
def _seed(s):
    np.random.seed(s)


@njit
def _levy_off(p_now, p_levy, A, p_threshold):
    return p_now


@njit(cache=False)
def _select_next(cur, cand, prob, nc, s, order, eps, levy_on, A, p_thr, reuse_pnow, levy_fn):
    """Alg. 1 (greedy–Lévy) / Alg. 2 (Max-Min) sobre os `nc` candidatos viáveis."""
    # l. 1–2: ordenar por probabilidade decrescente (inserção estável: empate → vizinho mais próximo)
    for r in range(nc):
        order[r] = r
    for r in range(1, nc):
        key = order[r]
        t = r - 1
        while t >= 0 and prob[order[t]] < prob[key]:
            order[t + 1] = order[t]
            t -= 1
        order[t + 1] = key
    # l. 3–5: ε-greedy
    p = np.random.random()
    if eps > 0.0 and p <= eps:
        return cand[order[0]]
    # L04: P_now reaproveitado do teste ε (Alg. 1 literal) ou sorteio novo (Eq. 2/7)
    p_now = p if reuse_pnow else np.random.random()
    p_new = p_now
    if levy_on:
        p_levy = np.random.random()          # l. 7
        p_new = levy_fn(p_now, p_levy, A, p_thr)  # l. 8–12 (src/levy.py, equipe)
    # l. 13: inversa da CDF na lista ordenada
    target = p_new * s
    acc = 0.0
    for r in range(nc):
        acc += prob[order[r]]
        if acc >= target:
            return cand[order[r]]
    return cand[order[nc - 1]]


@njit(cache=False)
def _construct(tours, total, NN, nn_k, eps, levy_on, A, p_thr, reuse_pnow, levy_fn):
    m, n = tours.shape
    visited = np.zeros(n, dtype=np.bool_)
    cand = np.empty(nn_k, dtype=np.int64)
    prob = np.empty(nn_k, dtype=np.float64)
    order = np.empty(nn_k, dtype=np.int64)
    for k in range(m):
        visited[:] = False
        cur = np.random.randint(0, n)
        tours[k, 0] = cur
        visited[cur] = True
        for step in range(1, n):
            nc = 0
            s = 0.0
            for t in range(nn_k):
                c = NN[cur, t]
                if not visited[c]:
                    cand[nc] = c
                    prob[nc] = total[cur, c]
                    s += prob[nc]
                    nc += 1
            if nc == 0:
                # L08: todos os vizinhos visitados → melhor cidade não visitada (ACOTSP)
                best = -1.0
                nxt = -1
                for j in range(n):
                    if not visited[j] and total[cur, j] > best:
                        best = total[cur, j]
                        nxt = j
            else:
                nxt = _select_next(cur, cand, prob, nc, s, order, eps, levy_on,
                                   A, p_thr, reuse_pnow, levy_fn)
            tours[k, step] = nxt
            visited[nxt] = True
            cur = nxt


@njit
def _lengths_and_validity(tours, D):
    m, n = tours.shape
    lengths = np.empty(m, dtype=np.int64)
    invalid = 0
    seen = np.zeros(n, dtype=np.int64)
    for k in range(m):
        seen[:] = 0
        L = 0
        ok = True
        for i in range(n):
            c = tours[k, i]
            if c < 0 or c >= n:
                ok = False
                break
            seen[c] += 1
            L += D[c, tours[k, (i + 1) % n]]
        if ok:
            for c in range(n):
                if seen[c] != 1:
                    ok = False
                    break
        if not ok:
            invalid += 1
        lengths[k] = L
    return lengths, invalid


@njit
def _deposit(tau, tour, amount):
    n = tour.shape[0]
    for i in range(n):
        a = tour[i]
        b = tour[(i + 1) % n]
        tau[a, b] += amount
        tau[b, a] += amount


@njit
def _branching_factor(tau, NN, lam):
    """λ-branching factor normalizado (mínimo = 1), como no ACOTSP — L12."""
    n, k = NN.shape
    branches = 0
    for i in range(n):
        lo = tau[i, NN[i, 0]]
        hi = lo
        for t in range(1, k):
            v = tau[i, NN[i, t]]
            if v < lo:
                lo = v
            if v > hi:
                hi = v
        cutoff = lo + lam * (hi - lo)
        for t in range(k):
            if tau[i, NN[i, t]] > cutoff:
                branches += 1
    return branches / (2.0 * n)


# ---------------------------------------------------------------- driver

def _nearest_neighbor_tour(D: np.ndarray, start: int) -> np.ndarray:
    n = D.shape[0]
    visited = np.zeros(n, dtype=bool)
    tour = np.empty(n, dtype=np.int64)
    cur = start
    for i in range(n):
        tour[i] = cur
        visited[cur] = True
        if i < n - 1:
            d = np.where(visited, np.iinfo(np.int64).max, D[cur])
            cur = int(np.argmin(d))
    return tour


def _resolve_levy_fn(cfg: Config):
    if not cfg.levy:
        return _levy_off
    # Falha cedo, em Python, com a mensagem da equipe, antes de compilar.
    levy.levy_adjust(0.5, 0.5, cfg.A, cfg.p_threshold)
    return njit(levy.levy_adjust, cache=False) if USE_NUMBA else levy.levy_adjust


def _u_gb(iters_since_restart: int) -> int:
    """Cronograma de depósito do melhor-desde-o-reinício (MMAS com busca local) — L11, ACOTSP."""
    if iters_since_restart < 25:
        return 25
    if iters_since_restart < 75:
        return 5
    if iters_since_restart < 125:
        return 3
    if iters_since_restart < 250:
        return 2
    return 1


def run_trial(inst: Instance, cfg: Config, iterations: int, seed: int,
              extend_to_bks: int = 0) -> dict:
    """Executa um trial. Para em `iterations`; se `extend_to_bks` > iterations, continua até achar
    o melhor conhecido ou até `extend_to_bks` (L16, opção b).

    Uma "iteração" = um ciclo da colônia: m formigas constroem, todas passam pela busca local,
    o feromônio é atualizado (L15 — ADAPTAÇÃO). O log guarda também tours e movimentos acumulados.
    """
    if cfg.local_search not in ("3opt", "2opt"):
        raise ValueError(cfg.local_search)
    levy_fn = _resolve_levy_fn(cfg)
    rng = np.random.default_rng(seed)
    _seed(int(rng.integers(0, 2**31 - 1)))

    n = inst.n
    D = np.ascontiguousarray(inst.dist, dtype=np.int64)
    off = D[~np.eye(n, dtype=bool)]
    if off.min() <= 0:
        raise ValueError("distância zero entre cidades distintas; η = 1/d indefinido")
    eta = np.zeros((n, n))
    np.divide(1.0, D, out=eta, where=D > 0)      # η = 1/d (Eq. 1)
    NN_ants = nearest_neighbors(D, cfg.nn_ants)
    NN_ls = nearest_neighbors(D, cfg.nn_ls)
    use_3opt = cfg.local_search == "3opt"
    bks = inst.best_known

    # L10/L27: τ0 = τmax = 1/(ρ · L_nn), tour NN + 2-opt (código dos autores); L09: τmin = τmax / (2n)
    nn_tour = _nearest_neighbor_tour(D, int(rng.integers(0, n)))
    local_search(nn_tour, D, NN_ls, NN_ls.shape[1], False)
    L_nn = tour_length(nn_tour, D)
    trail_max = 1.0 / (cfg.rho * L_nn)
    trail_min = trail_max / (2.0 * n)
    tau = np.full((n, n), trail_max)

    tours = np.empty((cfg.m, n), dtype=np.int64)
    bs_tour, bs_len, bs_iter = None, np.iinfo(np.int64).max, 0
    rb_tour, rb_len, rb_iter = None, np.iinfo(np.int64).max, 0
    restart_iter = 0
    u_gb = 25
    tours_built = ls_moves = invalid_total = 0
    iter_to_bks = None
    best_at_limit = None
    rows = []
    t0 = time.perf_counter()
    cap = max(iterations, extend_to_bks)

    it = 0
    while True:
        it += 1
        total = (tau ** cfg.alpha) * (eta ** cfg.beta)
        _construct(tours, total, NN_ants, NN_ants.shape[1], cfg.epsilon, cfg.levy,
                   cfg.A, cfg.p_threshold, cfg.reuse_pnow, levy_fn)
        ls_moves += local_search_all(tours, D, NN_ls, NN_ls.shape[1], use_3opt)
        lengths, invalid = _lengths_and_validity(tours, D)
        invalid_total += int(invalid)
        tours_built += cfg.m

        ib = int(np.argmin(lengths))
        ib_len = int(lengths[ib])
        if ib_len < bs_len:
            bs_tour, bs_len, bs_iter = tours[ib].copy(), ib_len, it
            trail_max = 1.0 / (cfg.rho * bs_len)       # L09
            trail_min = trail_max / (2.0 * n)
        if ib_len < rb_len:
            rb_tour, rb_len, rb_iter = tours[ib].copy(), ib_len, it
        if bks is not None and iter_to_bks is None and bs_len <= bks:
            iter_to_bks = it

        # Atualização MMAS: evaporação, depósito (L11; 2/L como no código dos autores, L26) e só o
        # limite inferior (L09, L28: com busca local o código dos autores não aplica τmax)
        tau *= (1.0 - cfg.rho)
        if it % u_gb:
            _deposit(tau, tours[ib], 2.0 / ib_len)
        elif u_gb == 1 and it - rb_iter > 50:
            _deposit(tau, bs_tour, 2.0 / bs_len)
        else:
            _deposit(tau, rb_tour, 2.0 / rb_len)
        np.maximum(tau, trail_min, out=tau)
        u_gb = _u_gb(it - restart_iter)

        # Reinício (L12)
        restarted = 0
        bf = np.nan
        if it % cfg.branching_every == 0:
            bf = float(_branching_factor(tau, NN_ants, cfg.restart_lambda))
            if bf < cfg.restart_branch_fac and it - rb_iter > cfg.restart_min_iters:
                tau[:] = trail_max
                rb_len = np.iinfo(np.int64).max
                restart_iter = it
                restarted = 1

        rows.append((it, bs_len, ib_len, float(lengths.mean()), restarted, bf,
                     tours_built, ls_moves, invalid_total, time.perf_counter() - t0))
        if it == iterations:
            best_at_limit = bs_len
        if it >= iterations:
            if extend_to_bks <= iterations:
                break
            if (bks is not None and bs_len <= bks) or it >= cap:
                break

    # Validação independente do melhor tour (fora dos kernels)
    if not is_valid_tour(bs_tour, n) or tour_length(bs_tour, D) != bs_len:
        raise AssertionError("melhor tour inválido ou comprimento inconsistente")

    return {
        "rows": rows,
        "columns": ["iteration", "best_so_far", "iter_best", "iter_mean", "restart",
                    "branching", "tours_built", "ls_moves", "invalid_tours", "elapsed_s"],
        "best_tour": bs_tour,
        "best_len": int(bs_len),
        "best_iter": int(bs_iter),
        "best_at_limit": int(best_at_limit),
        "iter_to_bks": iter_to_bks,
        "invalid_tours": invalid_total,
        "config": asdict(cfg),
        "numba": USE_NUMBA,
    }
