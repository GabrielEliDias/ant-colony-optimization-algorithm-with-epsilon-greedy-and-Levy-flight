# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O que é este projeto

Trabalho acadêmico (disciplina de Metaheurísticas) que **replica** o experimento de Liu, Cao & Li (2021),
*Improving ant colony optimization algorithm with epsilon greedy and Levy flight* (Complex & Intelligent
Systems 7:1711–1722, `docs/s40747-020-00138-3.pdf`). O enunciado está em `docs/Lauda Metaheurísticas 2026_2.pdf`.

Recorte: TSP simétrico, instâncias TSPLIB **eil51 / eil101 / ch150** (ótimos 426 / 629 / 6528), três
configurações (`mmas`, `greedy_levy` e a ablação `greedy_only`), 20 trials × 1000 iterações, com
extensão até o ótimo ou 2500 iterações (L16). A entrega final é um **notebook**
(ainda não criado) com células que executam em ordem, saídas salvas, análise crítica em Markdown e uma
seção inicial de declaração de uso de IA Generativa.

Código, comentários, docstrings, mensagens e docs estão em **português**. Mantenha assim.

## Regras do projeto (não violar)

- **`levy_adjust()` em `src/levy.py`:** em 2026-11-28 a equipe pediu que a IA escrevesse o corpo,
  seguindo D1 (a) e D2 (`>`) de `docs/decisao_levy.md`, e isso está declarado em `docs/uso_ia.md`.
  Mudar a fórmula exige nova decisão da equipe. O corpo precisa continuar compatível com Numba
  nopython (só aritmética e `if`). Testes em `tests/test_levy.py`.
- **Regra 1: usar só o que está no artigo.** Tudo que o artigo não define é uma lacuna registrada em
  `docs/lacunas.md` com ID `Lxx`, opções, escolha provisória marcada `ADAPTAÇÃO` e status
  `ABERTO` → `DECIDIDO (equipe)`. O código dos autores (citado na p. 5) foi consultado a pedido da
  equipe e está resumido no bloco H de `docs/lacunas.md`. O clone local fica em
  `/home/hugo/code/greedylevyacotsp/` (commit `5c5eb41`, GPL): leia, mas não copie código dele.
  Stützle & Hoos (2000) não foi consultado. Uma lacuna só sai de `ABERTO` com o nome de quem da
  equipe conferiu (painel de `lacunas.md`).
- Ao mudar uma escolha de implementação: atualizar o comentário `Lxx` no código **e** a tabela do bloco G
  de `docs/lacunas.md` (que mapeia cada lacuna ao lugar no código).
- **Registro de uso de IA:** cada etapa de trabalho feita com IA ganha uma entrada em `docs/uso_ia.md`
  (entrada, finalidade, o que a IA gerou / não gerou, extensão, como validou, limitações). A coluna
  "Validação (equipe)" é preenchida só pela equipe — não marque como validado.
- **Regra 3:** no máximo 4 processos (`MAX_WORKERS = 4`, o notebook-alvo é fino e esquenta). Numba só é
  mantido porque o ganho foi medido (~300× em eil51 no Windows, ~180× no Linux).

## Comandos

```bash
uv venv && uv pip install -r requirements.txt   # ou python -m venv .venv + pip; precisa de Python com wheels do Numba
pytest                                          # todos os testes
pytest tests/test_localsearch.py                # um arquivo
pytest tests/test_aco.py::test_best_so_far_is_monotone   # um teste
ACO_NUMBA=0 pytest tests/test_tsp.py            # Python puro (depuração; muito mais lento)

python scripts/run_experiment.py                # protocolo completo -> results/<inst>/<config>/trial_XX.csv
python scripts/run_experiment.py --instances eil51 --configs mmas --trials 3 --iters 200
python scripts/run_experiment.py --extend-to-bks 2500   # continua até o ótimo (L16, opção b)
python scripts/pilot.py                         # mede ms/iteração, projeta o tempo do protocolo, mede ganho do Numba
python scripts/run_experiment.py --configs mmas_2opt greedy_levy_2opt greedy_only_2opt --extend-to-bks 2500 --out results/diag_l15
bash scripts/diag_l15_autores.sh /home/hugo/code/greedylevyacotsp   # compila e roda o código dos autores (L15)
```

Não há linter nem build configurados. A primeira execução compila os kernels Numba (alguns segundos).

## Arquitetura

- `src/_jit.py` — decorador `njit` que vira no-op com `ACO_NUMBA=0`. Todo kernel usa esse `njit`, nunca
  `numba.njit` direto. Padrão `cache=True`.
- `src/tsp.py` — parser TSPLIB, matriz de distâncias **inteira** com `nint` por aresta (sem isso o ótimo de
  eil51 não dá 426), `BEST_KNOWN`, `nearest_neighbors` com desempate estável.
- `src/aco.py` — `Config` (dataclass congelada) e `CONFIGS`: `mmas` (ε=0, Lévy off), `greedy_levy`
  (ε=0,9, Lévy on), `greedy_only` (ablação de L05). **Max-Min e greedy–Lévy são o mesmo código**; só
  mudam ε e a flag `levy`. `run_trial` é o driver Python do MMAS, alinhado ao código dos autores:
  depósito 2/L (L26), τ0 com tour NN + 2-opt (L27), só o limite inferior τmin (L28), cronograma
  `_u_gb` e reinício por λ-branching. Os kernels Numba fazem construção (`_construct` → `_select_next`,
  que implementa o Alg. 1 linha a linha) e validação.
  - A função de Lévy é passada como **argumento de primeira classe** (`levy_fn`): `_levy_off` ou
    `njit(levy.levy_adjust)`. Por isso `_select_next` e `_construct` usam `cache=False`.
    `_resolve_levy_fn` chama `levy_adjust` uma vez em Python para falhar cedo.
  - Uma "iteração" = um ciclo da colônia (50 formigas constroem + 3-opt em todas + atualização), L15.
- `src/localsearch.py` — 3-opt próprio (7 reconexões com ganho exato, poda por lista de vizinhos,
  primeira melhoria, don't-look bits), aplicado a todas as formigas. `use_3opt=False` dá 2-opt.
- `scripts/run_experiment.py` — paraleliza trials com `ProcessPoolExecutor`. **Retomável**: CSV existente
  é pulado; escrita atômica (`.csv.tmp` + `os.replace`). Semente por (instância, trial) via `SeedSequence`,
  independente da config → números aleatórios comuns entre `mmas` e `greedy_levy` (L21). Os scripts
  fazem `sys.path.insert(ROOT)` e importam `src.*`; rode-os da raiz.
- CSV de resultado: linhas de metadados `# chave=valor` (config, semente, versões, `best_len`,
  `best_at_limit`, `iter_to_bks`, `best_tour`) seguidas de uma linha por iteração. Ler com
  `pandas.read_csv(path, comment="#")`. `results/pilot/` é do piloto, separado do experimento; o piloto
  do Windows (2026-11-22) está no histórico do git.

## Invariantes verificadas

- Todo tour de toda iteração é checado dentro do laço (`invalid_tours` deve ser 0); o melhor tour é
  revalidado fora dos kernels ao fim de `run_trial`.
- Nenhum comprimento abaixo do ótimo conhecido; `best_so_far` monotônico; mesma semente ⇒ mesmo histórico.
- `data/tsplib/SHA256SUMS` guarda os hashes das instâncias (baixadas do TSPLIB95 em Heidelberg, pois a URL
  do artigo não serve mais o arquivo).

## Contexto dos resultados

Todos os 180 trials do protocolo chegam ao ótimo antes da iteração 30, contra centenas na Tab. 4. O código
dos autores, compilado e rodado com os mesmos parâmetros, dá a mesma distribuição que o nosso (L15 em
`docs/lacunas.md`): a Tab. 4 não é reproduzível nem com ele, e a causa não foi encontrada. Com 3-opt,
`greedy_only` ≈ `greedy_levy`. Não há Max-Min publicado para eil51/eil101 (L17). Resultados de
PACO-3Opt e PSO-ACO-3Opt são copiados do artigo, não implementados.
