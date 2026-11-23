"""Leitura de instâncias TSPLIB e funções de distância/validação de tours.

Distâncias seguem o TSPLIB95 (Reinelt, 1995): para EUC_2D, d(i,j) = nint(sqrt(dx² + dy²)),
com nint(x) = int(x + 0.5), aplicado a cada aresta. Sem esse arredondamento os comprimentos
não batem com os do artigo (ex.: eil51 ótimo = 426).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "tsplib"

# Melhores soluções conhecidas usadas pelo artigo (Tab. 6) — coincidem com os ótimos do TSPLIB.
BEST_KNOWN = {"eil51": 426, "eil101": 629, "ch150": 6528}


@dataclass(frozen=True)
class Instance:
    name: str
    n: int
    edge_weight_type: str
    coords: np.ndarray  # (n, 2) float64
    dist: np.ndarray    # (n, n) int64, diagonal 0

    @property
    def best_known(self) -> int | None:
        return BEST_KNOWN.get(self.name)


def _parse_header_and_sections(path: Path) -> tuple[dict[str, str], dict[str, list[str]]]:
    header: dict[str, str] = {}
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for raw in path.read_text(encoding="ascii").splitlines():
        line = raw.strip()
        if not line or line == "EOF":
            continue
        if line.endswith("_SECTION"):
            current = line
            sections[current] = []
            continue
        if current is None and ":" in line:
            key, value = line.split(":", 1)
            header[key.strip().upper()] = value.strip()
            continue
        if current is not None:
            sections[current].append(line)
    return header, sections


def distance_matrix(coords: np.ndarray, edge_weight_type: str) -> np.ndarray:
    """Matriz de distâncias inteiras conforme EDGE_WEIGHT_TYPE do TSPLIB."""
    diff = coords[:, None, :] - coords[None, :, :]
    euclid = np.sqrt((diff ** 2).sum(axis=2))
    if edge_weight_type == "EUC_2D":
        d = np.floor(euclid + 0.5)          # nint
    elif edge_weight_type == "CEIL_2D":
        d = np.ceil(euclid)
    else:
        raise NotImplementedError(
            f"EDGE_WEIGHT_TYPE {edge_weight_type!r} não implementado (só EUC_2D e CEIL_2D)."
        )
    d = d.astype(np.int64)
    np.fill_diagonal(d, 0)
    return d


def load_instance(name: str, data_dir: Path = DATA_DIR) -> Instance:
    path = Path(data_dir) / f"{name}.tsp"
    header, sections = _parse_header_and_sections(path)
    if header.get("TYPE") != "TSP":
        raise ValueError(f"{path}: TYPE={header.get('TYPE')!r}, esperado 'TSP'")
    n = int(header["DIMENSION"])
    ewt = header["EDGE_WEIGHT_TYPE"]
    rows = sections["NODE_COORD_SECTION"]
    if len(rows) != n:
        raise ValueError(f"{path}: {len(rows)} coordenadas, DIMENSION={n}")
    coords = np.zeros((n, 2), dtype=np.float64)
    for row in rows:
        idx, x, y = row.split()[:3]
        coords[int(idx) - 1] = (float(x), float(y))
    return Instance(name=header.get("NAME", name), n=n, edge_weight_type=ewt,
                    coords=coords, dist=distance_matrix(coords, ewt))


def load_opt_tour(name: str, data_dir: Path = DATA_DIR) -> np.ndarray:
    """Tour ótimo do TSPLIB (`<name>.opt.tour`), com cidades indexadas a partir de 0."""
    path = Path(data_dir) / f"{name}.opt.tour"
    _, sections = _parse_header_and_sections(path)
    nodes: list[int] = []
    for row in sections["TOUR_SECTION"]:
        for tok in row.split():
            v = int(tok)
            if v == -1:
                break
            nodes.append(v - 1)
    return np.asarray(nodes, dtype=np.int64)


def tour_length(tour: np.ndarray, dist: np.ndarray) -> int:
    t = np.asarray(tour)
    return int(dist[t, np.roll(t, -1)].sum())


def is_valid_tour(tour: np.ndarray, n: int) -> bool:
    """Permutação de 0..n-1 (cada cidade exatamente uma vez)."""
    t = np.asarray(tour)
    if t.shape != (n,):
        return False
    if t.min() < 0 or t.max() >= n:
        return False
    return bool(np.all(np.bincount(t, minlength=n) == 1))


def nearest_neighbors(dist: np.ndarray, k: int) -> np.ndarray:
    """Para cada cidade, os k vizinhos mais próximos (exclui ela mesma), ordem crescente de distância.

    Desempate estável pelo índice da cidade (L07 / L08 em docs/lacunas.md).
    """
    n = dist.shape[0]
    k = min(k, n - 1)
    d = dist.astype(np.float64).copy()
    np.fill_diagonal(d, np.inf)
    order = np.argsort(d, axis=1, kind="stable")
    return np.ascontiguousarray(order[:, :k].astype(np.int64))
