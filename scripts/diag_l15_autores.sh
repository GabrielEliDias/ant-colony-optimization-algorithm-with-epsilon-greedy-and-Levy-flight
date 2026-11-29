#!/bin/bash
# Diagnóstico da L15: compila o código dos autores (commit 5c5eb41) fora deste repositório e o roda
# com os parâmetros do artigo (m = 50, ρ = 0,1, α = 1, β = 2, 20 vizinhos, DLB), um processo por vez
# (regra 3). Nada do código deles é copiado para cá; só a saída do programa.
#
#   bash scripts/diag_l15_autores.sh /caminho/para/greedylevyacotsp
#
# Saída: results/diag_l15/autores/<inst>_<cfg>_l<ls>.out, com ls = 3 (3-opt), 1 (2-opt), 0 (nenhuma).
# Cada arquivo tem 20 linhas "try t, Best L, found at iteration i, ...". Para no ótimo ou em
# 125.000 tours (2500 iterações de 50 formigas), como o --extend-to-bks 2500 do nosso protocolo.
set -euo pipefail
SRC=$(cd "$1" && pwd)
ROOT=$(cd "$(dirname "$0")/.." && pwd)
OUT=$ROOT/results/diag_l15/autores
BIN=$(mktemp -d)
# compila direto: o makefile_linux deles tem quebras de linha CRLF e o make não o lê
gcc -O2 -w -fcommon -o "$BIN/acotsp" "$SRC"/{acotsp,TSP,utilities,ants,InOut,unix_timer,ls,parse}.c -I"$SRC" -lm
mkdir -p "$OUT"
cd "$BIN"
for ls in 3 1 0; do for cfg in mmas greedy_levy; do for io in eil51:426 eil101:629 ch150:6528; do
  inst=${io%:*}; opt=${io#*:}
  G=(); [ "$cfg" = greedy_levy ] && G=(-G "0.9;0;0.4")
  ./acotsp -i "$ROOT/data/tsplib/$inst.tsp" -x -m 50 -e 0.1 -a 1 -b 2 -l "$ls" -g 20 -k 20 -d 1 \
    -o "$opt" -r 20 -s 125000 -t 0 --seed 20210331 --quiet "${G[@]}" \
    > "$OUT/${inst}_${cfg}_l${ls}.out" 2>/dev/null
  echo "$inst $cfg l$ls: $(grep -c 'found at iteration' "$OUT/${inst}_${cfg}_l${ls}.out") tentativas"
done; done; done
rm -rf "$BIN"
