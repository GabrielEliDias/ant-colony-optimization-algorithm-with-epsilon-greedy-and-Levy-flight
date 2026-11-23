"""Busca local 3-opt (e 2-opt) com lista de vizinhos e don't-look bits.

Escolhas (docs/lacunas.md, L13 — ADAPTAÇÃO): primeira melhoria, lista de `nn_ls` vizinhos,
don't-look bits, cidades visitadas em ordem aleatória, aplicada a todas as formigas.

Representação: `tour` é uma permutação; a aresta de índice e liga tour[e] a tour[(e+1) % n].
Um movimento 3-opt remove as arestas e1 < e2 < e3 e reconecta os segmentos
    X = tour[0..e1] | A = tour[e1+1..e2] | B = tour[e2+1..e3] | Y = tour[e3+1..n-1]
como X + f(A, B) + Y, com f entre as 7 reconexões abaixo (A' = A invertido):
    1: A' B    2: A B'    3: B' A'     (equivalem a 2-opt)
    4: A' B'   5: B A     6: B A'   7: B' A     (3-opt "puros")
O ganho de cada reconexão é calculado exatamente; a lista de vizinhos só poda quais cortes testar.
"""
import numpy as np

from ._jit import njit


@njit
def _write_segment(tour, pos, start, seg, reverse):
    m = seg.shape[0]
    for t in range(m):
        c = seg[m - 1 - t] if reverse else seg[t]
        tour[start + t] = c
        pos[c] = start + t
    return start + m


@njit
def _apply_3opt(tour, pos, e1, e2, e3, case):
    A = tour[e1 + 1:e2 + 1].copy()
    B = tour[e2 + 1:e3 + 1].copy()
    p = e1 + 1
    if case == 1:
        p = _write_segment(tour, pos, p, A, True)
        p = _write_segment(tour, pos, p, B, False)
    elif case == 2:
        p = _write_segment(tour, pos, p, A, False)
        p = _write_segment(tour, pos, p, B, True)
    elif case == 3:
        p = _write_segment(tour, pos, p, B, True)
        p = _write_segment(tour, pos, p, A, True)
    elif case == 4:
        p = _write_segment(tour, pos, p, A, True)
        p = _write_segment(tour, pos, p, B, True)
    elif case == 5:
        p = _write_segment(tour, pos, p, B, False)
        p = _write_segment(tour, pos, p, A, False)
    elif case == 6:
        p = _write_segment(tour, pos, p, B, False)
        p = _write_segment(tour, pos, p, A, True)
    else:  # 7
        p = _write_segment(tour, pos, p, B, True)
        p = _write_segment(tour, pos, p, A, False)


@njit
def _best_3opt_case(tour, D, e1, e2, e3):
    n = tour.shape[0]
    a = tour[e1]; a1 = tour[e1 + 1]
    b = tour[e2]; b1 = tour[e2 + 1]
    c = tour[e3]; c1 = tour[(e3 + 1) % n]
    removed = D[a, a1] + D[b, b1] + D[c, c1]
    best_gain = 0
    best_case = 0
    g = removed - (D[a, b] + D[a1, b1] + D[c, c1])
    if g > best_gain:
        best_gain = g; best_case = 1
    g = removed - (D[a, a1] + D[b, c] + D[b1, c1])
    if g > best_gain:
        best_gain = g; best_case = 2
    g = removed - (D[a, c] + D[b, b1] + D[a1, c1])
    if g > best_gain:
        best_gain = g; best_case = 3
    g = removed - (D[a, b] + D[a1, c] + D[b1, c1])
    if g > best_gain:
        best_gain = g; best_case = 4
    g = removed - (D[a, b1] + D[c, a1] + D[b, c1])
    if g > best_gain:
        best_gain = g; best_case = 5
    g = removed - (D[a, b1] + D[c, b] + D[a1, c1])
    if g > best_gain:
        best_gain = g; best_case = 6
    g = removed - (D[a, c] + D[b1, a1] + D[b, c1])
    if g > best_gain:
        best_gain = g; best_case = 7
    return best_gain, best_case


@njit
def _sort3(x, y, z):
    if x > y:
        x, y = y, x
    if y > z:
        y, z = z, y
    if x > y:
        x, y = y, x
    return x, y, z


@njit
def _mark_endpoints(tour, dlb, e):
    n = tour.shape[0]
    dlb[tour[e]] = False
    dlb[tour[(e + 1) % n]] = False


@njit
def _search_from(city, tour, pos, D, NN, nn_k, use_3opt, dlb):
    """Procura um movimento melhorante envolvendo uma aresta incidente a `city`.

    Aplica o primeiro encontrado e devolve o ganho (0 se nenhum).
    """
    n = tour.shape[0]
    for side in range(2):
        e1 = (pos[city] - 1 + side) % n
        p = tour[e1]; q = tour[(e1 + 1) % n]
        d1 = D[p, q]
        for us in range(2):
            u = p if us == 0 else q
            for xi in range(nn_k):
                x = NN[u, xi]
                g1 = d1 - D[u, x]
                if g1 <= 0:
                    break
                for s2 in range(2):
                    e2 = (pos[x] - 1 + s2) % n
                    if e2 == e1:
                        continue
                    # --- 2-opt entre e1 e e2 ---
                    lo = min(e1, e2); hi = max(e1, e2)
                    a = tour[lo]; a1 = tour[lo + 1]; b = tour[hi]; b1 = tour[(hi + 1) % n]
                    g2opt = D[a, a1] + D[b, b1] - D[a, b] - D[a1, b1]
                    if g2opt > 0:
                        seg = tour[lo + 1:hi + 1].copy()
                        _write_segment(tour, pos, lo + 1, seg, True)
                        _mark_endpoints(tour, dlb, lo); _mark_endpoints(tour, dlb, hi)
                        return g2opt
                    if not use_3opt:
                        continue
                    # --- terceiro corte ---
                    r = tour[e2]; s = tour[(e2 + 1) % n]
                    g_open = g1 + D[r, s]
                    for vs in range(2):
                        v = r if vs == 0 else s
                        for yi in range(nn_k):
                            y = NN[v, yi]
                            if g_open - D[v, y] <= 0:
                                break
                            for s3 in range(2):
                                e3 = (pos[y] - 1 + s3) % n
                                if e3 == e1 or e3 == e2:
                                    continue
                                f1, f2, f3 = _sort3(e1, e2, e3)
                                gain, case = _best_3opt_case(tour, D, f1, f2, f3)
                                if gain > 0:
                                    _apply_3opt(tour, pos, f1, f2, f3, case)
                                    _mark_endpoints(tour, dlb, f1)
                                    _mark_endpoints(tour, dlb, f2)
                                    _mark_endpoints(tour, dlb, f3)
                                    return gain
    return 0


@njit
def local_search(tour, D, NN, nn_k, use_3opt):
    """Melhora `tour` in-place até um ótimo local. Devolve o número de movimentos aplicados."""
    n = tour.shape[0]
    pos = np.empty(n, dtype=np.int64)
    for i in range(n):
        pos[tour[i]] = i
    dlb = np.zeros(n, dtype=np.bool_)
    order = np.random.permutation(n)
    moves = 0
    improved = True
    while improved:
        improved = False
        for idx in range(n):
            city = order[idx]
            if dlb[city]:
                continue
            while _search_from(city, tour, pos, D, NN, nn_k, use_3opt, dlb) > 0:
                moves += 1
                improved = True
            dlb[city] = True
    return moves


@njit
def local_search_all(tours, D, NN, nn_k, use_3opt):
    total = 0
    for k in range(tours.shape[0]):
        total += local_search(tours[k], D, NN, nn_k, use_3opt)
    return total
