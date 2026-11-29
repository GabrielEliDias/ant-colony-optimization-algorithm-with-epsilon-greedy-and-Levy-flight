# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O que é este projeto

Trabalho acadêmico da disciplina de Inteligência Artificial / Inteligência Computacional (CESUPA,
2026.2, trabalho de Metaheurísticas) que **replica** o experimento de Liu, Cao & Li (2021), *Improving
ant colony optimization algorithm with epsilon greedy and Levy flight* (Complex & Intelligent Systems
7:1711–1722; texto em `docs/liu-cao-li-2021-greedy-levy-aco.md`, figuras em `docs/figures/`). O
enunciado (lauda) está em `docs/lauda-metaheuristicas-2026-2.md`.

Recorte: TSP simétrico, instâncias TSPLIB **eil51 / eil101 / ch150** (ótimos 426 / 629 / 6528), três
configurações (`mmas`, `greedy_levy` e a ablação `greedy_only`), 20 trials × 1000 iterações, com
extensão até o ótimo ou 2500 iterações (L16). A entrega final é o notebook
**`replicacao_greedy_levy_aco.ipynb`** (raiz), com células que executam em ordem, saídas salvas, análise
crítica em Markdown e uma seção inicial de declaração de uso de IA Generativa. Também há defesa oral
(até 15 min, todos falam e precisam demonstrar domínio técnico do experimento inteiro) e slides de
apoio. O material de estudo para a defesa fica em **`docs/guia_de_estudo.md`**.

Código, comentários, docstrings, mensagens e docs estão em **português**. Mantenha assim.

## Foco da disciplina (orienta todo o trabalho)

A professora disse que a disciplina não é de programação; programação fica para o próximo semestre.
O que é avaliado é a última frase da lauda: *seguir um protocolo experimental, produzir e interpretar
resultados e desenvolver leitura crítica, análise e comunicação técnico-científica*. Na prática:

- Só mexa no código quando isso servir ao experimento ou à reprodutibilidade. Nada de refatoração,
  otimização ou recurso novo por gosto.
- No Markdown do notebook e nos docs, explique conceitos, decisões e resultados em termos do
  experimento e do artigo, para quem não lê código. Termo de código só quando necessário, e explicado.
- Toda tabela ou gráfico vem com a pergunta que responde e o que a evidência mostra. A leitura crítica
  do artigo (contradições, lacunas) faz parte da entrega.

## Equipe e partes da apresentação (decididas em 2026-11-28)

| Parte da apresentação | Responsável |
|---|---|
| 1. Introdução | Lucas Alonso de Souza Sarmento |
| 2. ε-greedy (teoria) | Hugo Brasil dos Santos |
| 3. Voo de Lévy (teoria) | João Felipe Pacheco Ferreira |
| 4. Implementação das duas | Gabriel Eli de Almeida Dias |
| 5. Resultados (nossos × artigo) | Anthony Freitas Nascimento de Oliveira |

- Só Hugo e Gabriel trabalham neste repositório (e com a IA). Lucas, João e Anthony estudam para a
  apresentação pelo artigo, pelo notebook e pelo guia de estudo.
- **O notebook contém só o que a lauda pede:** integrantes, declaração de IA, referência, recorte,
  execução, adaptações, resultados lado a lado e análise crítica. Roteiro de apresentação, partes por
  integrante, quadros de resumo e perguntas da banca vão em `docs/guia_de_estudo.md` (pedido da equipe
  em 2026-11-28).
- `docs/guia_de_estudo.md` tem um núcleo comum que todos estudam, porque a lauda exige que todos
  dominem o experimento, e uma seção por parte. Ao mudar um resultado ou uma decisão, atualize o
  notebook e o guia (a tabela de números da seção 1.5 e as partes afetadas).
- A coluna "Explica na apresentação" do painel de `docs/lacunas.md` segue essas partes. Os papéis
  antigos P1–P5 da reunião do Lévy foram substituídos.
- Itens `[EQUIPE: ...]`, caixas de validação do notebook e "Conferido por" são preenchidos pela
  equipe, nunca pela IA.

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
- **Notebook:** só lê `results/` e chama os scripts; a execução do protocolo é retomável, então ele roda
  em segundos com os CSVs presentes. Todo número citado no Markdown tem que bater com a saída das
  células: reexecute e confira antes de dar por pronto.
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
.venv/bin/jupyter nbconvert --to notebook --execute --inplace replicacao_greedy_levy_aco.ipynb   # reexecuta o notebook e salva as saídas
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

Todos os 180 trials do protocolo chegam ao ótimo até a iteração 30, contra centenas na Tab. 4. O código
dos autores, compilado e rodado com os mesmos parâmetros, dá a mesma distribuição que o nosso (L15 em
`docs/lacunas.md`): a Tab. 4 não é reproduzível nem com ele, e a causa não foi encontrada. Com 3-opt e com 2-opt,
`greedy_only` ≈ `greedy_levy` (o efeito vem do ε, não do Lévy). Não há Max-Min publicado para eil51/eil101 (L17). Resultados de
PACO-3Opt e PSO-ACO-3Opt são copiados do artigo, não implementados.
