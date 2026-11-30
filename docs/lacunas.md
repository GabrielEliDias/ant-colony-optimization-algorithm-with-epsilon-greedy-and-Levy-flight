# Lacunas, contradições e adaptações

Artigo: Liu, Cao & Li (2021), *Improving ant colony optimization algorithm with epsilon greedy
and Levy flight*, Complex & Intelligent Systems 7:1711–1722 (o PDF original, `s40747-020-00138-3.pdf`,
foi convertido para `docs/liu-cao-li-2021-greedy-levy-aco.md`).
Páginas citadas pela numeração interna do PDF (p. 1 = 1711, p. 5 = 1715, p. 6 = 1716, ...).

**Como ler.** Cada item traz o trecho do artigo, as opções possíveis, a **escolha provisória**
(marcada `ADAPTAÇÃO` quando não sai do artigo) e o impacto esperado na comparação.
O status começa como `ABERTO`; vira `DECIDIDO (equipe)` quando a equipe aprovar.

> Aviso de fonte: as fórmulas foram lidas da extração de texto do PDF (`pdftotext -enc UTF-8`).
> Frações e índices podem ter se deslocado. **Confira cada fórmula olhando o PDF** antes de
> marcar como decidido.

Resumo rápido (o que mais pesa no resultado):

| ID                      | Tema                                                                                           | Pesa no resultado?                             |
| ----------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| L01+L04                 | `P_now`: reaproveitado do teste ε ou sorteio novo? (decide se Alg. 1 l.9 ≠ Eq. 6 importa)  | **Muito**                                |
| L03                     | Eq. 7 (altera cada P_ij) × Alg. 1 (altera o número sorteado)                                 | **Muito**                                |
| L05                     | `P_threshold = 0` liga ou desliga o Lévy?                                                   | **Muito**                                |
| L16                     | Tab. 4 não tem teto de 1000 iterações (prova numérica abaixo)                              | **Muito** (critério de parada)          |
| L17                     | Não há resultado publicado de Max-Min para eil51/eil101                                      | **Muito** (o que comparar)               |
| L15                     | O que conta como "iteração"                                                                  | Muito (métrica da Tab. 4)                     |
| L09–L13                | Detalhes do Max-Min (τmax/τmin, depósito, reinício, 3-opt)                                 | Médio                                         |
| L02, L06, L07, L18, L19 | Condições, rótulos, unidades                                                                | Baixo, mas precisa declarar                    |
| L24                     | Texto diz "A maior ⇒ mais exploração"; as fórmulas dizem o contrário                      | Nenhum nos números; pesa na análise crítica |
| L25–L28                | Diferenças achadas no código dos autores (A divide, depósito 2/L, τ0 com 2-opt, sem τmax) | **Muito** (L25) / Médio                 |

> **Atualização 2026-11-23:** o código dos autores foi consultado a pedido da equipe (bloco H).
> Cada item que ele responde ganhou uma linha "**Código dos autores:**". Os status continuam
> `ABERTO` até a equipe aprovar.

## Painel de fechamento (proposto em 2026-11-28 — a equipe confirma)

**Uma lacuna só sai de `ABERTO` quando tem as quatro coisas:** (1) a escolha registrada; (2) a
justificativa (artigo, código dos autores ou adaptação nossa); (3) onde está implementada
(bloco G); (4) o nome de quem da equipe conferiu (coluna "Conferido por").

**Status finais:**

| Status                               | Significa                                                         |
| ------------------------------------ | ----------------------------------------------------------------- |
| `DECIDIDO (fonte citada)`          | o código dos autores responde, e o nosso faz igual               |
| `DECIDIDO (equipe) — ADAPTAÇÃO` | o grupo escolheu, com justificativa                               |
| `DECLARADO`                        | não precisa de decisão; só precisa aparecer no notebook        |
| `LIMITAÇÃO`                      | não dá para resolver; vira a seção "Limitações" do notebook |

**Lotes, em ordem:** **A** conferir no código dos autores (sem reunião) → **B** reunião do Lévy
(`docs/decisao_levy.md`) → **C** votação rápida + implementação pela IA → **D** declarar →
**E** limitações. Os lotes B e C mudam o código e precisam fechar **antes** da execução completa.

**Quem explica cada item na apresentação.** As partes foram decididas pela equipe em 2026-11-28 e
substituem os papéis P1–P5 da reunião do Lévy: Lucas (1. Introdução), Hugo (2. ε-greedy), João
(3. voo de Lévy), Gabriel (4. implementação) e Anthony (5. resultados). A IA distribuiu os itens pelas
partes de acordo com o tema de cada lacuna; a equipe ajusta. A coluna "Conferido por" registra outra
coisa: o nome de quem conferiu o item, preenchido pela equipe. Como só Hugo e Gabriel
trabalham no repositório, a conferência contra o código dos autores tende a ficar com eles. O que
cada um estuda para a defesa está em `docs/guia_de_estudo.md`.

| ID                   | Lote  | Status proposto                                                                   | Ação para fechar                                                                                                                                               | Explica na apresentação               | Conferido por |
| -------------------- | ----- | --------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ------------- |
| L01                  | B     | `DECIDIDO (fonte citada)`: usar `1 − P_now`                                  | decidido com D1 (a); `levy_adjust()` escrita pela IA a pedido da equipe; falta conferência                                                                    | João                                   | Gabriel       |
| L02                  | B     | `DECIDIDO (equipe)`: condição `>` do código, sem limite em S               | D2 decidido (`>`); implementado; falta conferência                                                                                                            | João                                   | Gabriel       |
| L03                  | A     | `DECIDIDO (fonte citada)`                                                       | conferir `ants.c:633–676`                                                                                                                                     | João                                   | Hugo          |
| L04                  | A     | `DECIDIDO (fonte citada)`: sorteio novo ≡ reescala do código                  | conferir `ants.c:633–636`                                                                                                                                     | Hugo                                    | Gabriel       |
| L05                  | B     | `DECIDIDO (fonte citada)`: P_thr = 0 ⇒ sempre ligado                           | D3 decidido: `greedy_only` entra no protocolo; falta conferência                                                                                              | João                                   | Hugo          |
| L06                  | A     | `DECIDIDO (equipe) — ADAPTAÇÃO`: desligar pela flag                          | só confirmar                                                                                                                                                    | João                                   | Hugo          |
| L07                  | A     | `DECIDIDO (fonte citada)`                                                       | conferir a ordenação e a roleta em `ants.c`                                                                                                                  | João                                   | Gabriel       |
| L08                  | A     | `DECIDIDO (fonte citada)`                                                       | conferir `ants.c:578–627`                                                                                                                                     | Hugo                                    | Gabriel       |
| L09                  | A     | `DECIDIDO (fonte citada)`                                                       | conferir `acotsp.c:183, 276–277`                                                                                                                              | Gabriel                                 | Hugo          |
| L10                  | C     | ver L27                                                                           | implementado com L27; falta conferência                                                                                                                         | Gabriel                                 | Anthony       |
| L11                  | A + C | cronograma: `DECIDIDO (fonte citada)`; quantidade: ver L26                      | conferir `acotsp.c:416–443`; 2/L implementado (L26)                                                                                                           | Gabriel                                 | João         |
| L12                  | A     | `DECIDIDO (fonte citada)`                                                       | conferir `acotsp.c:304–318`                                                                                                                                   | Gabriel                                 | Hugo          |
| L13                  | A + E | estrutura: `DECIDIDO (fonte citada)`; implementação própria: `LIMITAÇÃO` | conferir `acotsp.c:200–235`                                                                                                                                   | Gabriel                                 | Hugo          |
| L14                  | A     | `DECIDIDO (fonte citada)` (resolvida por L08 e L10)                             | —                                                                                                                                                               | Gabriel                                 | Hugo          |
| L15                  | A + E | definição: `DECIDIDO (fonte citada)`; diferença de ~100×: `LIMITAÇÃO`   | diagnóstico feito em 2026-11-28 (ver L15): o código dos autores dá os nossos números, não os publicados; limitação escrita no notebook (seções 11 e 14) | Anthony                                 |               |
| L16                  | C     | `DECIDIDO (equipe) — ADAPTAÇÃO`: `--extend-to-bks 2500`                    | votado em 2026-11-28: (b), teto 2500; implementado                                                                                                               | Anthony                                 |               |
| L17                  | E     | `LIMITAÇÃO`                                                                   | escrita no notebook (seções 10.3 e 14)                                                                                                                         | Anthony                                 |               |
| L18                  | D     | `DECLARADO` (desvio-padrão amostral)                                           | —                                                                                                                                                               | Anthony                                 |               |
| L19                  | D     | `DECLARADO` (Error% × 100)                                                     | —                                                                                                                                                               | Anthony                                 |               |
| L20                  | D     | `DECLARADO` (régua de variação entre rodadas)                                | —                                                                                                                                                               | Anthony                                 |               |
| L21                  | D     | `DECLARADO` (sementes fixas)                                                    | —                                                                                                                                                               | Gabriel                                 |               |
| L22                  | D     | `DECLARADO` (C × Python)                                                       | —                                                                                                                                                               | Gabriel                                 |               |
| L23                  | D     | `DECLARADO` (justificar a escolha das instâncias)                              | —                                                                                                                                                               | Lucas                                   |               |
| L24                  | D     | `DECLARADO` (explicada pelo código, L25)                                       | —                                                                                                                                                               | João                                   |               |
| L25                  | B     | `DECIDIDO (equipe)`: recomendação (a), o A divide                             | D1 decidido (a); implementado; falta conferência                                                                                                                | João                                   |               |
| L26                  | C     | `DECIDIDO (equipe) — ADAPTAÇÃO`: alinhar (2/L)                               | D4 decidido e implementado em `src/aco.py`; falta conferência                                                                                                 | Gabriel                                 |               |
| L27                  | C     | `DECIDIDO (equipe) — ADAPTAÇÃO`: alinhar (2-opt no τ0)                      | D4 decidido e implementado em `src/aco.py`; falta conferência                                                                                                 | Gabriel                                 |               |
| L28                  | C     | `DECIDIDO (equipe) — ADAPTAÇÃO`: sem limite superior, como no código        | decidido em 2026-11-28 e implementado; falta conferência                                                                                                        | Gabriel                                 |               |
| Bloco D              | D     | `DECLARADO` → análise crítica                                                | —                                                                                                                                                               | Anthony (análise crítica, seção 13) |               |
| Scripts ausentes (H) | E     | `LIMITAÇÃO`                                                                   | escrita no notebook (seções 11 e 13)                                                                                                                           | Gabriel                                 |               |

Ao fechar um item, troque também o status no cabeçalho dele (ex.: `### L12 — … · DECIDIDO (fonte citada)`).

---

## A. Mecanismo greedy–Lévy (núcleo da contribuição)

Fórmulas como aparecem no artigo (p. 4–5):

- Eq. 4: `S_new = (1/A) · (1 − P_thr)/(1 − P_levy)` se `S_new ≥ 1`; senão `S_new = 1`
- Eq. 5: `1 − P_new = (1/S_new) · (1 − P_now)`
- Eq. 6: `P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · (1 − P_now)` se `P_levy ≥ P_thr`; senão `P_new = P_now`
- Alg. 1, l. 9: `P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · P_now`
- Eq. 7: no ramo `p > ε, P_levy ≥ P_thr`, `P_ij = 1 − A · (1 − P_levy)/(1 − P_thr) · (1 − τ_ij^α η_ij^β / Σ_s τ_is^α η_is^β)`

Abaixo, `k = A · (1 − P_levy)/(1 − P_thr)`. Com os parâmetros do artigo (A = 0,4; P_thr = 0), `k ∈ (0; 0,4]`.

### L01 — Alg. 1 l. 9 usa `P_now`; Eq. 6 usa `(1 − P_now)` · `DECIDIDO (equipe)`

- **Trecho.** Eq. 6: "… × (1 − Pnow)"; Alg. 1 l. 9: "… ∗ Pnow".
- **Opções.** (a) seguir a Eq. 6; (b) seguir o Alg. 1.
- **Análise.** Se `P_now` for um uniforme **novo** em (0,1), `P_now` e `1 − P_now` têm a mesma
  distribuição, e as duas versões produzem a mesma distribuição de `P_new`. A contradição só
  muda o resultado se `P_now` for o mesmo número já usado no teste ε (ver L04). Nesse caso
  `P_now ∈ (0,9; 1)`, e:
  - Eq. 6 → `P_new ∈ (0,96; 1)`: escolhe sempre a cauda extrema da lista ordenada;
  - Alg. 1 → `P_new ∈ (0,6; 1)`: cauda mais larga.
- **Escolha provisória.** (a) Eq. 6, porque é a fórmula derivada explicitamente de (4)+(5) e é a
  única que preserva o propósito declarado da Eq. 5 ("garantir que a probabilidade alterada fique
  entre 0 e 1"). `ADAPTAÇÃO`.
- **Impacto.** Nulo se L04 = sorteio novo. Grande se L04 = reaproveitar.
- **Código dos autores:** usa `(1 − rnd)`, a forma da **Eq. 6** (`ants.c:656`). Mas o A entra
  como `1/A` (ver L25).

### L02 — Condição da Eq. 4 (`S_new ≥ 1`) × condição da Eq. 6 (`P_levy ≥ P_thr`) ·`DECIDIDO (equipe)`

- **Trecho.** A Eq. 6 é dita "derivada combinando (4) e (5)", mas troca a condição.
- **Análise.** Combinando de fato (4)+(5), o Lévy atua quando `k ≤ 1`, isto é,
  `P_levy ≥ 1 − (1 − P_thr)/A`. Com A = 0,4 e P_thr = 0, `k ≤ 0,4 < 1` sempre, e a condição da
  Eq. 6 (`P_levy ≥ 0`) também vale sempre. **As duas condições coincidem nos parâmetros do protocolo.**
- **Escolha provisória.** Condição da Eq. 6, com `k` limitado a no máximo 1 (o que a Eq. 4 garante).
  Registrar no notebook que, com estes parâmetros, a diferença não aparece.
- **Impacto.** Nenhum no protocolo; só importaria em re-tuning, que não faremos.
- **Código dos autores:** condição `rndLevy > threshold` (estrita; irrelevante) e **nenhum
  limite** `S_new ≥ 1`. `P_new` pode ficar negativo; nesse caso a roleta escolhe o 1º candidato
  da lista ordenada (`ants.c:654–676`). Com A = 0,4 isso acontece em ~23% dos passos de Lévy (L25).

### L03 — Eq. 7 altera cada `P_ij`; Alg. 1 / Eq. 6 alteram o número sorteado ·`DECIDIDO (equipe)`

- **Trecho.** Eq. 7 aplica a transformação a cada probabilidade de candidato. Alg. 1 aplica a
  transformação a `P_now` e depois "seleciona usando P_new na lista de candidatos".
- **Análise.** Na Eq. 7 os valores transformados não somam 1 (somam `N − k(N − 1)` para N
  candidatos) e o artigo não diz como normalizar. Normalizando, `P'_j ∝ (1 − k) + k·P_j`: uma
  mistura com peso ≥ 0,6 na **distribuição uniforme**. No Alg. 1, a distribuição original fica
  intacta e só o ponto de corte da roleta é empurrado para a cauda. São comportamentos diferentes.
- **Opções.** (a) Alg. 1 + Eq. 6 (transformar o número sorteado, roleta sobre a lista ordenada);
  (b) Eq. 7 com normalização (escolha de normalização seria nossa).
- **Escolha provisória.** (a). O Alg. 1 é apresentado como "o mecanismo de seleção" e a Eq. 7
  exigiria inventar a normalização. `ADAPTAÇÃO`.
- **Impacto.** Alto. Se os resultados divergirem muito, (b) é a primeira hipótese a testar.
- **Código dos autores:** confirma (a). O código altera o número sorteado e usa a roleta sobre a
  lista ordenada; não altera as probabilidades dos candidatos. A Eq. 7 não descreve o código.

### L04 — Papéis de `P_now` ·`DECIDIDO (equipe)`

- **Trecho.** Alg. 1 l. 3–4: "Generate a uniform random number Pnow … if Pnow ≤ ε then …".
  O mesmo `P_now` é usado na l. 9. Na Eq. 2 / Eq. 7, o teste ε usa outra variável (`p`), e a lista
  de definições (p. 4) diz que `P_now` é "a uniform distribution-based random number" (sem condicionar).
- **Opções.** (a) reaproveitar: um só sorteio decide o ε e alimenta a roleta, então a roleta só
  vê `P_now ∈ (ε; 1)`; (b) sortear de novo: `p` para o teste ε e `P_now` novo para a roleta.
- **Análise.** Em (a), mesmo **sem** Lévy, a roleta só alcança os últimos 10% da massa acumulada
  da lista ordenada (exploração forte embutida). Em (b), o ramo `p > ε` é uma roleta comum
  deformada pelo Lévy.
- **Escolha provisória.** (b), por coerência com a Eq. 2/7 e com a definição de `P_now`. `ADAPTAÇÃO`.
- **Impacto.** Alto e acoplado a L01. Com (b), L01 deixa de importar.
- **Código dos autores:** reaproveita o número do teste ε, mas o **reescala** para (0, 1):
  `rnd = (rnd − ε)/(1 − ε)` (`ants.c:633–636`). Em distribuição, isso é igual a um sorteio novo.
  O nosso padrão (b) é equivalente. A leitura literal do Alg. 1 (sem reescalar) não é o que o
  código faz.

### L05 — `P_threshold = 0` liga ou desliga o Lévy? ·`DECIDIDO (equipe)`

- **Trecho.** p. 6: "Levy flight will be switched off if Levy flight threshold value is set to 0
  or altering ratio is set to 0." Configuração escolhida (p. 6): ε = 0,9; P_thr = 0; A = 0,4.
  Domínio declarado (p. 4): `0 < P_threshold < 1` (exclui o 0).
- **Análise.** Pela Eq. 6 / Alg. 1 l. 8, `P_levy ≥ 0` é sempre verdadeiro: **Lévy sempre ligado**.
  Pela frase da p. 6, a configuração "ótima" seria **Max-Min + ε-greedy, sem Lévy**, o que
  esvaziaria metade da contribuição.
- **Opções.** (a) seguir as fórmulas (Lévy sempre ligado); (b) seguir a frase (Lévy desligado).
- **Escolha provisória.** (a). As fórmulas e o pseudocódigo são mais específicos que a frase.
  `ADAPTAÇÃO`. Se o orçamento permitir, rodar também a configuração (b) como ablação
  (`greedy_only`: ε = 0,9, Lévy off). Ela separa o efeito do ε do efeito do Lévy.
- **Impacto.** Alto. É o ponto mais fácil de ser questionado na defesa.
- **Código dos autores:** confirma (a). Com limiar 0, `rndLevy > 0` vale sempre e o Lévy fica
  ligado. O valor padrão do limiar no código é **1** (Lévy desligado, `acotsp.c:77`), o que sugere
  que a frase da p. 6 trocou 1 por 0.

### L06 — `A = 0` "desliga" o Lévy, mas a fórmula dá `P_new = 1` ·`DECIDIDO (equipe)`

- **Trecho.** Mesma frase da p. 6. Pela Eq. 4, A = 0 faz `S_new → ∞`; pela Eq. 6, `P_new = 1`
  (escolhe sempre o **último** candidato da lista), não `P_new = P_now`.
- **Escolha provisória.** No código, "Lévy off" é uma flag que faz `P_new = P_now`. Não
  desligamos pondo A = 0. `ADAPTAÇÃO` (de implementação; não muda nenhuma configuração do protocolo).
- **Impacto.** Nenhum nos números; evita um Max-Min errado.

### L24 — Sentido do efeito de A: o texto e as fórmulas se contradizem ·`DECIDIDO (equipe)`

- **Trecho.** p. 6: "The larger Levy flight altering ratio is, the more exploration is."
- **Análise.** A está no denominador do passo: `S_new = (1/A) · (1 − P_thr)/(1 − P_levy)` (Eq. 4).
  Pela Eq. 5, `1 − P_new = (1 − P_now)/S_new`. Então **A maior ⇒ passo menor ⇒ `P_new` mais perto
  de `P_now`**, ou seja, menos deslocamento para a cauda da lista ordenada e **menos** exploração.
  Para `A ≥ (1 − P_thr)/(1 − P_levy)`, `S_new` chega a 1 e o Lévy não muda nada. No outro extremo,
  A → 0 leva a `P_new → 1` (sempre o último candidato), que é o máximo de exploração. Isso também
  contradiz a frase de que A = 0 "desliga" o Lévy (L06).
- **Leitura complementar.** Dado `P_levy ≥ P_thr`, a razão `(1 − P_levy)/(1 − P_thr)` é uniforme
  em (0, 1]. Logo `S_new = 1/(A·U)`, uma Pareto de índice 1 (a "cauda pesada" que justifica o nome
  Lévy), e P_thr só controla com que frequência o Lévy liga. A escala do salto é dada só por A.
- **Opções.** (a) seguir as fórmulas (A maior = menos exploração); (b) supor que o código dos
  autores usa A de outro jeito (ex.: multiplicando o passo) e que as fórmulas impressas têm erro.
- **Escolha provisória.** (a). As Eq. 4–6 e o Alg. 1 l. 9 concordam entre si quanto ao papel de A;
  só a frase da p. 6 diverge. `ADAPTAÇÃO` (só de interpretação).
- **Impacto.** Nenhum nos números, porque não há re-tuning e A = 0,4 fica fixo. Pesa na análise
  crítica: a curva de tuning (Fig. 4) e a frase da p. 6 não podem ser lidas literalmente com as
  fórmulas impressas. Com A = 0,4, `S_new ≥ 2,5` sempre, então o limite `S_new ≥ 1` da Eq. 4 nunca
  é usado. Nos passos não gulosos, `P_new ≥ 0,6`: o candidato mais provável só é escolhido se a
  probabilidade dele passar de 0,6.
- **Código dos autores:** explica a contradição. No código o A **divide** (L25), então A maior ⇒
  multiplicador menor ⇒ mais exploração, como diz a frase da p. 6. O texto descreve o código; as
  Eq. 4–6 impressas têm o A invertido. Com a semântica do código, a última frase acima deixa de
  valer.

### L07 — Como "selecionar usando `P_new`" ·`DECIDIDO (equipe)`

- **Trecho.** Alg. 1 l. 1 (ordenar a lista por probabilidade) e l. 13 ("selected using Pnew").
- **Interpretação.** Inversa da distribuição acumulada: ordenar candidatos por probabilidade
  decrescente, acumular, escolher o primeiro cuja soma acumulada ≥ `P_new`. Como `P_new ≥ P_now`,
  o Lévy empurra a escolha para os candidatos menos prováveis. Ordem de desempate não é dada.
- **Escolha provisória.** Essa leitura; desempate estável pelo índice da cidade. `ADAPTAÇÃO`.
- **Impacto.** Baixo. Sem a ordenação o Lévy não teria efeito direcional, então a leitura é
  praticamente forçada.

### L08 — O que é a "candidate list" ·`DECIDIDO (equipe)`

- **Trecho.** Alg. 1 l. 1–2; Fig. 2 ("selection probabilities computed for 5 nodes in the
  candidate list of a TSP instance with 100 nodes"); p. 6 cita "nearest neighbor" entre os
  procedimentos de melhoria.
- **Opções.** (a) todos os não visitados; (b) lista dos `nn` vizinhos mais próximos, com fallback
  para o melhor não visitado quando todos os vizinhos já foram visitados (como no ACOTSP).
- **Escolha provisória.** (b), `nn = 20` (padrão do ACOTSP, código-base citado na p. 5;
  **valor de memória, a confirmar no código**). `ADAPTAÇÃO`.
- **Impacto.** Médio: define o tamanho da "cauda" que o Lévy alcança; também define o custo.
- **Código dos autores:** confirma (b), com `nn_ants = 20` e fallback para a melhor cidade não
  visitada (`ants.c:578–627`). O argmax do ε-greedy também é só sobre a lista de vizinhos.

---

## B. Max-Min base (o artigo remete a [42] Stützle & Hoos 2000 e ao ACOTSP, p. 5)

Para todos os itens deste bloco, o artigo diz apenas: "We refer the interesting reader to the
max–min ACO paper [42] for details" e que o código foi feito sobre o ACOTSP. As opções abaixo
vêm dessas duas fontes **de memória**; precisam ser conferidas (ver bloco E).

### L09 — τmax e τmin ·`DECIDIDO (equipe)`

- **Opções.** (a) [42]: `τmax = 1/(ρ·L_best)`, `τmin = τmax·(1 − p_best^(1/n)) / ((avg − 1)·p_best^(1/n))`,
  `p_best = 0,05`, `avg ≈ n/2`; (b) ACOTSP com busca local: `τmin = τmax/(2n)`.
- **Escolha provisória.** (b), pois o artigo roda com 3-opt sobre o ACOTSP. `ADAPTAÇÃO`.
- **Impacto.** Médio na velocidade de convergência; igual para as duas configurações.
- **Código dos autores:** confirma (b), `trail_min = trail_max / (2n)` com busca local
  (`acotsp.c:183, 276–277`).

### L10 — Feromônio inicial ·`DECIDIDO (equipe)`

- **Opções.** `τ0 = 1/(ρ·L_nn)`, com `L_nn` = tour do vizinho mais próximo (MMAS/ACOTSP); ou `τ0 = τmax` estimado.
- **Escolha provisória.** `τ0 = 1/(ρ·L_nn)`. Pode ser o "nearest neighbor" citado na p. 6. `ADAPTAÇÃO`.
- **Código dos autores:** `τ0 = 1/(ρ·L_nn)`, mas o tour NN passa por **2-opt** antes de medir
  (`ants.c:1022–1024`). O nosso não aplica busca local. Ver L27.

### L11 — Quem deposita feromônio e quanto ·`DECIDIDO (equipe)`

- **Opções.** (a) só a melhor da iteração; (b) só a melhor até agora; (c) cronograma alternando as
  duas (usado no MMAS com busca local, [42]/ACOTSP). Quantidade: `1/L`.
- **Escolha provisória.** (c), cronograma do ACOTSP (a confirmar). `ADAPTAÇÃO`.
- **Impacto.** Médio; mesmo para as duas configurações.
- **Código dos autores:** confirma o cronograma (c) (`acotsp.c:416–443`), mas a quantidade
  depositada é **2/L**, não 1/L (`ants.c:314`). Ver L26.

### L12 — Critério de reinício do feromônio ·`DECIDIDO (equipe)`

- **Trecho.** p. 5: reinicia "all pheromones to their max value when it finds the pheromones are
  concentrated on few edges". Não há limiar nem período.
- **Opções.** Fator de ramificação λ (λ = 0,05) próximo do mínimo **e** N iterações sem melhorar a
  melhor solução ([42]/ACOTSP; N = 250 de memória).
- **Escolha provisória.** Essa, com os valores a confirmar. `ADAPTAÇÃO`.
- **Impacto.** Médio para atingir o ótimo em ch150/eil101.
- **Código dos autores:** confirma. A cada 100 iterações, λ = 0,05, `branch_fac = 1,00001` e mais
  de 250 iterações sem melhorar a melhor-desde-o-reinício ⇒ `τ = τmax` (`acotsp.c:304–318`).

### L13 — 3-opt: variante e em quem aplicar ·`DECIDIDO (equipe)`

- **Trecho.** p. 5–6: "3-opt local search"; p. 7: "3-Opt … were enabled". Nada mais.
- **Decisões abertas.** Aplicar em todas as formigas ou só na melhor? Primeira ou melhor melhoria?
  Lista de vizinhos para a busca (tamanho)? Don't-look bits?
- **Escolha provisória.** Todas as formigas, primeira melhoria, lista de 20 vizinhos, don't-look
  bits (padrões do ACOTSP, a confirmar). `ADAPTAÇÃO`.
- **Impacto.** Alto no **tempo** (50 formigas × 3-opt por iteração domina o custo) e médio na
  qualidade. O piloto vai medir.
- **Código dos autores:** `three_opt_first` em **todas** as formigas, `nn_ls = 20`, don't-look
  bits ligados (`acotsp.c:200–235`; padrões em `InOut.c:474–478`). A busca segue a mesma ideia da
  nossa, mas a implementação é outra (a nossa não é cópia).

### L14 — "nearest neighbor" (p. 6) ·`DECIDIDO (equipe)`

- **Trecho.** "employ other improvement procedures including nearest neighbor and the 3-opt local search".
- **Leitura.** Pode ser lista de vizinhos (L08/L13) ou tour NN para τ0 (L10). Usaremos as duas.

---

## C. Protocolo e métricas

### L15 — Definição de "iteração" ·`DECIDIDO (equipe)`

- **Trecho.** p. 6: as iterações registradas "includes the iterations of 3-Opt local search which
  are the major iterations in max–min ACO and greedy–Levy ACO".
- **Opções.** (a) um ciclo da colônia (50 formigas constroem + 3-opt + atualização) = contador
  `iteration` do ACOTSP; (b) contar passos do 3-opt ou tours construídos.
- **Observação.** Na Tab. 4 há um "piso" estranho: berlin52 nunca abaixo de 131, eil51 de 121,
  st70 de 135. Com MMAS + 3-opt, instâncias de ~50 cidades costumam chegar ao ótimo em poucas
  dezenas de ciclos. Isso sugere que a contagem não é só ciclos da colônia, ou que há um
  aquecimento que não está descrito. É uma hipótese, não uma conclusão.
- **Escolha provisória.** (a), registrando também, por iteração, o nº acumulado de tours
  construídos e de movimentos aplicados pelo 3-opt. Assim a métrica pode ser recalculada sob (b).
  `ADAPTAÇÃO`.
- **Impacto.** Alto na comparação da Tab. 4 (iterações até o ótimo).
- **Piloto (2026-11-22, config `mmas`).** Nosso Max-Min atinge o ótimo muito antes do publicado:
  eil51 na iteração 1–2 (3 trials), eil101 na 14, ch150 em 4, 4, 21 e 32 (5 trials no total).
  O artigo dá, para o greedy–Lévy, médias de 226 / 814 / 895 (Tab. 4) e, para o Max-Min em
  ch150, 1087 (Tab. 2). A diferença é de duas ordens de grandeza. Hipóteses, da mais à menos
  provável: (1) "iteração" no artigo não é ciclo da colônia; (2) a busca local do artigo é mais
  fraca que a nossa (variante do 3-opt, tamanho da lista, em quantas formigas); (3) algo no
  ACOTSP que atrasa a convergência e não está descrito. **Consequência:** a métrica "iterações
  até o ótimo" provavelmente não será comparável em valor absoluto, só na razão
  Max-Min/greedy–Lévy. Os comprimentos (Tab. 5–6) continuam comparáveis.
- **Código dos autores:** "iteração" é o ciclo da colônia; o número reportado é `found_best`, a
  iteração em que a melhor solução melhorou pela última vez (`acotsp.c:264`, `InOut.c:626–629`).
  É a mesma definição que a nossa. Logo, a hipótese (1) acima está **descartada**, e a diferença
  de ~100× continua sem explicação. Sobram as opções de execução (os scripts não estão no
  repositório) e diferenças de implementação (3-opt, L26, L27).
- **Diagnóstico (2026-11-28).** Três rodadas, todas com 20 trials, parada no ótimo ou em 2500
  iterações, mesmos parâmetros do artigo:

  1. nosso protocolo com 3-opt (`results/<inst>/`), depois de alinhar L26, L27 e L28;
  2. as mesmas configs com 2-opt (`results/diag_l15/`);
  3. o **código dos autores** compilado do commit citado, com 3-opt, 2-opt e sem busca local
     (`scripts/diag_l15_autores.sh`, saída em `results/diag_l15/autores/`).

  Mediana das iterações até o ótimo (entre parênteses, quantos dos 20 trials chegaram ao ótimo
  até 2500 iterações, quando não foram todos):

  | Instância | Config      | Nosso, 3-opt | Autores, 3-opt | Nosso, 2-opt   | Autores, 2-opt | Autores, sem busca local | Tab. 4 (mediana) |
  | ---------- | ----------- | ------------ | -------------- | -------------- | -------------- | ------------------------ | ---------------- |
  | eil51      | mmas        | 1            | 1              | 44,5           | 31             | (7/20)                   | —               |
  | eil51      | greedy_levy | 1            | 1              | 307,5          | 15             | (0/20)                   | 139              |
  | eil101     | mmas        | 15,5         | 15,5           | 93,5           | 61             | (2/20)                   | —               |
  | eil101     | greedy_levy | 4            | 4              | 46,5           | 129            | (0/20)                   | 914              |
  | ch150      | mmas        | 14,5         | 15             | 69             | 59,5           | (0/20)                   | —               |
  | ch150      | greedy_levy | 3            | 2,5            | 1375,5 (13/20) | 398,5          | (0/20)                   | 823,5            |
- **Conclusões.**

  - Com 3-opt, o nosso código e o dos autores dão a mesma distribuição de iterações (Mann-Whitney
    bilateral, 20 × 20: p entre 0,55 e 0,91 em cinco dos seis pares; p = 0,044 em eil51/mmas, onde
    as duas medianas são 1). A replicação do código está correta.
  - **O código publicado, com os parâmetros publicados, não gera os números da Tab. 4.** Ele chega
    ao ótimo em 1 a 15 iterações, e não em centenas.
  - Nenhuma variante da busca local reproduz a Tab. 4. Com 2-opt as iterações sobem para centenas,
    sem padrão estável: em ch150 o greedy–Lévy fica pior que o Max-Min nas duas implementações, ao
    contrário do artigo; em eil51 e eil101 o sinal muda conforme a implementação (corrigido em
    2026-11-28 ao montar o notebook; a versão anterior dizia "pior nas duas implementações" sem ressalva).
    Sem busca local, quase nenhum trial chega ao ótimo em 2500 iterações. E nenhuma delas tem o
    piso estreito da Tab. 4 (eil51 entre 121 e 142 em 14 dos 20 trials).
  - Contagens alternativas também não batem. No momento em que o ótimo aparece, os tours
    construídos dão médias de 75 / 198 / 170 (eil51 / eil101 / ch150) contra 226 / 814 / 895 na
    Tab. 4, e os movimentos do 3-opt dão milhares. O programa publicado não tem contador de
    iterações do 3-opt (`ls.c`), então a frase da p. 6 não se traduz em nada que dê para medir.
  - O que sobra são explicações que não dá para verificar: outra versão do código, opções de
    execução diferentes (os scripts não estão no repositório) ou outra forma de contar.
- **Status proposto.** `LIMITAÇÃO`: a coluna "iterações até o ótimo" da Tab. 4 não é reproduzível
  nem com o código dos autores. Os comprimentos (Tab. 5–6) continuam comparáveis, e o nosso
  greedy–Lévy chega ao ótimo em todos os trials.
- **Achado lateral.** `greedy_only` e `greedy_levy` ficam iguais com 3-opt (Mann-Whitney, p ≥ 0,47) e
  também com 2-opt (p = 0,10 / 1,0 / 0,98): o ganho ou a perda em relação ao Max-Min vem do ε, e o
  Lévy não tem efeito mensurável. (Correção de 2026-11-28: a versão anterior dizia que, com 2-opt, o
  Lévy piora o resultado; quem piora em ch150 é o ε-greedy, com ou sem Lévy.)

### L16 — A Tab. 4 não tem teto de 1000 iterações · DECIDIDO (equipe) — ADAPTAÇÃO

- **Trecho.** Título da Tab. 4: "Iterations … to achieve the best-known solution"; rodapé: "bold
  … within 1000 iterations". Mas há valores > 1000 (ch150: 2079; eil101: 1531).
- **Verificação feita (trial a trial).** Os trials da Tab. 4 com valor ≤ 1000 são exatamente os
  trials que aparecem com o ótimo na Tab. 5:
  - eil101: 12 trials ≤ 1000 na Tab. 4 ↔ 12 trials = 629 na Tab. 5, nas mesmas linhas;
  - ch150: 11 ↔ 11 trials = 6528, nas mesmas linhas; ex.: trial 3 = 2079 iterações ↔ 6549 em 1000;
  - eil51: 20 ↔ 20.
  - Médias recalculadas batem com as publicadas: ch150 894,65; eil101 813,95; eil51 226; e média da Tab. 5 ch150 = 6532,6.
- **Conclusão.** As Tab. 4 e 5 vêm das **mesmas execuções**. Cada execução continuou até achar o
  ótimo; a Tab. 5 é a melhor solução na iteração 1000.
- **Opções.** (a) parar em 1000 (protocolo atual) e reportar, para a Tab. 4, quantos trials chegam
  ao ótimo em ≤ 1000 e as iterações desses; (b) continuar até o ótimo com um teto (ex.: 2500,
  acima do maior valor publicado, 2079) e gravar a melhor solução em 1000 de passagem.
- **Decisão (2026-11-28).** (b), com teto de 2500 iterações.
- **Escolha provisória (anterior).** (a) agora; decidir (b) depois do piloto, conforme o orçamento.
  `ADAPTAÇÃO` se ficar em (a): a média da Tab. 4 não é comparável diretamente para eil101 e ch150.
- **Impacto.** Alto: define o critério de parada e o custo total.
- **Piloto.** O protocolo inteiro foi projetado em ~0,2 h com 4 processos (ver `docs/uso_ia.md`,
  etapa 2), então o custo não impede (b). Implementado como `--extend-to-bks CAP` em
  `scripts/run_experiment.py`; a melhor solução na iteração `--iters` é sempre gravada
  (`best_at_limit`).

### L17 — Não há Max-Min publicado para eil51 e eil101 ·`DECIDIDO (equipe)`

- **Trecho.** As Tab. 4–6 (20 trials, 1000 iterações) trazem só greedy–Lévy, PACO-3Opt e
  PSO-ACO-3Opt. Max-Min só aparece na Tab. 2 (12 instâncias, das quais só **ch150** está no
  nosso recorte), com 100 trials, teto de 86.400 s e métrica "iterações até o ótimo".
- **Opções.** (a) comparar nosso Max-Min com nosso greedy–Lévy (mesmo código, que é a alegação
  central do artigo) e ancorar em ch150 com a Tab. 2; (b) incluir outra instância da Tab. 2.
- **Escolha provisória.** (a). Os valores de PACO-3Opt e PSO-ACO-3Opt da Tab. 6 são copiados do
  artigo, sem implementar esses algoritmos (a professora disse que não é preciso implementar todos).
- **Impacto.** Define o desenho da tabela final; precisa aparecer no notebook como limitação.

### L18 — "Iteration variance" (Tab. 2–3) parece ser desvio-padrão ·`DECIDIDO (equipe)`

- **Verificação.** Desvio-padrão das 20 iterações de ch150 na Tab. 4 ≈ 438 (populacional) ou 449
  (amostral); variância ≈ 191.700. A Tab. 2 dá "variance" 522,85 para greedy–Lévy em ch150 (outra
  rodada, 100 trials). A ordem de grandeza é de desvio-padrão.
- **Escolha provisória.** Comparar nosso desvio-padrão amostral com essa coluna, declarando a
  suposição. `ADAPTAÇÃO`.

### L19 — Error% sem o fator 100 · `DECIDIDO (equipe)`ABER

- **Trecho.** Tab. 6: "Error% = (AverageSolution − BestKnownSolution)/BestKnownSolution".
- **Verificação.** ch150: (6532,6 − 6528)/6528 = 0,000705 → a tabela mostra 0,07. Logo está em %.
- **Escolha.** Reportar `100 · (média − ótimo)/ótimo`. Não é adaptação, só a unidade correta.

### L20 — Três médias diferentes do mesmo greedy–Lévy em ch150 · observação

- Tab. 2: 731,33; Tab. 3: 664,38; Tab. 4: 894,65 iterações. Rodadas diferentes (100, 100 e 20 trials).
- **Uso.** É a variação entre rodadas dos próprios autores. Serve de régua para dizer quando nosso
  resultado está "próximo" do publicado.

### L21 — Sementes e gerador aleatório não informados · ADAPTAÇÃO

- Semente fixa por (instância, trial), derivada de uma semente base com `numpy.random.SeedSequence`.
  O mesmo trial usa a mesma semente nas duas configurações (números aleatórios comuns).

### L22 — Linguagem e ambiente · ADAPTAÇÃO

- Artigo: C, Windows 10, 8 núcleos a 2,7 GHz, 32 GB. Nós: Python + NumPy (Numba se medir ganho),
  notebook pessoal, até 4 processos. Iterações são comparáveis; tempo de relógio não.

### L23 — Recorte de instâncias × orientação da professora · observação

- A professora sugeriu "a menor, uma do meio e a maior". No conjunto das Tab. 4–6, a maior é
  **kroA200** (200 cidades), não ch150. O recorte eil51 / eil101 / ch150 também atende à outra
  sugestão dela (uma em que o método melhora muito e outra em que melhora pouco): na Tab. 6, ch150
  tem erro 0,07% contra 1,12% do PACO-3Opt, e eil51 tem 0,00% contra 0,08%.
  Justificar a escolha no notebook (custo do 3-opt em n = 200).

---

## D. Inconsistências menores (não afetam o recorte, mas valem para a análise crítica)

- **Número de combinações do tuning.** p. 6: ε com 6 valores, P_thr de 0 a 1 em passos de 0,05
  (21 valores) e A de 0 a 2 em passos de 0,2 (11 valores) dá 6 × 21 × 11 = 1386, não 726.
  726 = 6 × 11 × 11, o que sugere P_thr em passos de 0,1.
- **Nome da instância.** Tab. 4 e 5 dizem "korB200", o texto diz "kroB200", a Tab. 6 diz
  "kroA200". O ótimo usado (29.368) é o do **kroA200**.
- **Tuning nas instâncias de teste.** Os parâmetros foram ajustados nas mesmas 12 instâncias do
  benchmark (p. 6). Há risco de sobreajuste, o que favorece o método proposto.
- **Teste estatístico.** A Tab. 1 usa `scipy.stats.wilcoxon` (pareado) em amostras de trials
  independentes; para amostras independentes, o adequado seria rank-sum/Mann-Whitney (que eles
  também reportam).
- **"Every benchmark case ran 100 trials"** (p. 5) vale para as Tab. 1–3; as Tab. 4–6 usam 20 trials.

---

## E. Fontes citadas pelo próprio artigo — fonte 1 consultada em 2026-11-23 (bloco H)

O artigo cita três fontes que resolveriam boa parte de A e B:

1. Código dos autores: `https://github.com/akeyliu/greedylevyacotsp/` (p. 5). Resolveria L01–L08 e L15.
2. ACOTSP de Thomas Stützle: `http://www.aco-metaheuristic.org/aco-code/` (p. 5). Resolveria L08–L13.
3. Stützle & Hoos (2000), *MAX–MIN Ant System* [42], indicado explicitamente para "details" (p. 5).

A regra 1 do projeto diz "use só o que está no artigo". Essas fontes estão **referenciadas** no
artigo, mas consultá-las é uma decisão da equipe. Se aprovado, cada item resolvido por elas muda
de `ADAPTAÇÃO` para `FONTE CITADA (…)`, com o link e a linha de código.

## F. Fora do artigo, mas necessário para começar

- `docs/` não contém o **Guia de Seleção do Artigo Base** nem a ficha de validação citados na
  lauda, nem o **regulamento de uso acadêmico de IA**.
- **TSPLIB (resolvido no passo 2).** A URL da p. 5 hoje devolve uma página HTML, não o arquivo.
  Os arquivos foram baixados do TSPLIB95 no servidor atual da Universidade de Heidelberg
  (`https://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/tsp/`, `.gz` descompactados) para
  `data/tsplib/`, com hashes em `data/tsplib/SHA256SUMS`. As 3 instâncias são `EUC_2D`. O
  comprimento dos tours ótimos (`*.opt.tour`), calculado com `src/tsp.py`, dá 426 / 629 / 6528.
  Sem o arredondamento por aresta daria 429,98 / 642,31 / 6532,28 (`tests/test_tsp.py`).
- O bônus exige o print do CiteScore da revista (Complex & Intelligent Systems, Springer).

## G. Onde cada escolha provisória está no código

| ID            | Implementação                                                                                                                                                                                                                                                                          |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| L01, L02, L05 | `src/levy.py::levy_adjust`: D1 (a) e D2 (`>`). Corpo escrito pela IA a pedido da equipe (2026-11-28); testes em `tests/test_levy.py`                                                                                                                                               |
| L05 (D3)      | `greedy_only` está em `DEFAULT_CONFIGS` de `scripts/run_experiment.py`                                                                                                                                                                                                            |
| L04           | `Config.reuse_pnow` (padrão `False` = sorteio novo), `src/aco.py::_select_next`                                                                                                                                                                                                   |
| L06           | `Config.levy` (flag); com `False`, `P_new = P_now` (`_levy_off`)                                                                                                                                                                                                                 |
| L07           | `_select_next`: ordenação por inserção estável (empate → vizinho mais próximo) + inversa da CDF                                                                                                                                                                                 |
| L08           | `Config.nn_ants = 20`; fallback = melhor não visitado por τ^α·η^β (`_construct`)                                                                                                                                                                                               |
| L09           | `τmax = 1/(ρ·L_best)`, `τmin = τmax/(2n)`, recalculados quando a melhor melhora (`run_trial`). τmax só serve para o valor inicial e o reinício; não há corte superior (L28)                                                                                              |
| L28           | `np.maximum(tau, trail_min)` em `run_trial`, no lugar de `np.clip(tau, trail_min, trail_max)`                                                                                                                                                                                      |
| L10           | `τ0 = τmax = 1/(ρ·L_nn)`, tour NN a partir de cidade sorteada **+ 2-opt** (`local_search(..., use_3opt=False)`), como no código dos autores (L27)                                                                                                                         |
| L11           | `_u_gb`: melhor da iteração, e a cada `u_gb` iterações a melhor-desde-o-reinício (25→5→3→2→1); com `u_gb = 1` e > 50 iterações sem melhorar, a melhor até agora; quantidade depositada 2/L, como no código dos autores (L26)                                          |
| L12           | a cada 100 iterações, fator λ (λ = 0,05) < 1,00001 **e** > 250 iterações sem melhorar a melhor-desde-o-reinício → `τ = τmax`                                                                                                                                           |
| L13           | `src/localsearch.py`: 3-opt **próprio** (não é cópia do `three_opt_first` do ACOTSP): 7 reconexões, ganho exato, cortes podados pela lista de 20 vizinhos com critério de ganho parcial positivo, primeira melhoria, don't-look bits, todas as formigas. `ADAPTAÇÃO` |
| L15           | 1 iteração = 1 ciclo da colônia; CSV grava também `tours_built` e `ls_moves` acumulados. Diagnóstico: configs `*_2opt` em `CONFIGS` (resultados em `results/diag_l15/`) e `scripts/diag_l15_autores.sh` (código dos autores, saída em `results/diag_l15/autores/`)  |
| L16           | `--iters` (parada) e `--extend-to-bks` (continuar até o ótimo) em `scripts/run_experiment.py`                                                                                                                                                                                    |
| L19           | `erro_pct()` em `replicacao_greedy_levy_aco.ipynb` (seção 10.1): `100·(média − ótimo)/ótimo`                                                                                                                                                                                |
| L21           | `trial_seed()` em `scripts/run_experiment.py`: `SeedSequence([20210331, crc32(instância), trial])`                                                                                                                                                                                |
| η            | `η = 1/d` (Eq. 1); o código recusa instâncias com distância zero entre cidades distintas                                                                                                                                                                                           |
| Max-Min       | `CONFIGS["mmas"]`: ε = 0, Lévy off. Passa pela mesma ordenação do Alg. 1 (não muda a distribuição da roleta, só qual cidade sai para um mesmo número sorteado)                                                                                                                |

## H. Código dos autores (consultado em 2026-11-23)

**Fonte.** `https://github.com/akeyliu/greedylevyacotsp`, commit
`5c5eb4164fceaa12e2749c1e44dbcdaf30e6579c` (25/10/2019), citado na p. 5 do artigo. É o ACOTSP 1.03
de Stützle modificado. Foi lido como texto, sem compilar nem copiar código para este repositório
(licença GPL). Linhas citadas referem-se a esse commit.

**O que falta no repositório.** O artigo promete "source code and running script", mas não há
scripts. O README cita uma pasta `shell/` que não existe. Sem eles, não se sabe com que opções
exatas as tabelas foram geradas. O README também sugere outros valores (`-G 0.7;0.8–0.9;4`)
diferentes dos usados no artigo (0,9 / 0 / 0,4).

**Mecanismo (`ants.c`, `neighbour_choose_and_move_to_next`, ~l. 543–700), em resumo:**

1. sorteia `rnd`; se `rnd < ε`, argmax na lista de vizinhos;
2. senão, ordena os candidatos por probabilidade decrescente (só quando o Lévy está ativo);
3. reescala `rnd = (rnd − ε)/(1 − ε)`;
4. sorteia `rndLevy`; se `rndLevy > limiar`:
   `rnd = 1 − (1/A) · (1 − rnd) · (1 − rndLevy) / (1 − limiar)`;
5. roleta sobre a lista ordenada com `rnd · soma`; se `rnd < 0`, sai o 1º candidato.

### L25 — No código o A divide; na Eq. 6 multiplica ·`DECIDIDO (equipe)`

- **Trecho.** Eq. 6: `P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · (1 − P_now)`. Código (`ants.c:656`):
  `1 − 1/dGreedyLevyRatio · …`. O "altering ratio" do artigo é o `dGreedyLevyRatio` do código: o
  nome e a posição no parâmetro `-G ε;limiar;razão` coincidem.
- **Análise (simulação de 10⁶ passos de Lévy, A = 0,4, P_thr = 0, `P_now` uniforme).**

  | Versão                        | `P_new` médio | vai para o 1º candidato | `P_new < P_now` | `P_new ≥ 0,9` |
  | ------------------------------ | ---------------- | ------------------------ | ----------------- | ---------------- |
  | sem Lévy                      | 0,50             | —                       | —                | 10%              |
  | Eq. 6 impressa (A multiplica)  | 0,90             | 0%                       | 0%                | 60%              |
  | código (A divide, sem limite) | 0,48             | 23%                      | 60%               | 17%              |

  Na Eq. 6 o Lévy só empurra para a cauda. No código, ele salta **para os dois extremos**, com a
  média próxima da roleta comum. São dois algoritmos diferentes. Isso também explica L24.
- **Opções.** (a) código: `k = (1/A)·(1 − P_levy)/(1 − P_thr)`, sem limite, `P_new` negativo ⇒ 1º
  candidato; (b) Eq. 6 impressa.
- **Recomendação.** (a), porque foi o código que gerou os números publicados e a lauda pede
  "preservar, o máximo possível, as condições do estudo original". (b) pode entrar como teste de
  sensibilidade.
- **Impacto.** Alto: muda o comportamento do greedy–Lévy. Decisão D1 em `docs/decisao_levy.md`.
- **Decisão (2026-11-28, D1).** (a), o A divide. O corpo de `levy_adjust()` ainda será escrito pela equipe.

### L26 — Depósito de feromônio 2/L no código · `DECIDIDO (equipe)`

- **Trecho.** O artigo não define a quantidade depositada. ACOTSP original e o nosso: `1/L`. Código
  dos autores (`ants.c:314`): `2 / (L + dContribution·n·d_ij)`, com `dContribution = 0` por
  padrão ⇒ **2/L**. É resto de uma variante "contribution-based" e vale **também para o Max-Min deles**.
- **Opções.** (a) manter 1/L (ACOTSP original); (b) 2/L (código dos autores).
- **Impacto.** Médio na convergência. Afeta as duas configurações igualmente, então deve pesar
  pouco na comparação, mas é uma diferença real em relação ao que os autores rodaram.
- **Decisão (2026-11-28, D4).** (b) 2/L, implementado em `src/aco.py::run_trial`. Falta a conferência da equipe.

### L27 — τ0 a partir de tour NN + 2-opt no código ·`DECIDIDO (equipe)`

- **Trecho.** `nn_tour()` aplica 2-opt ao tour vizinho-mais-próximo quando há busca local
  (`ants.c:1022–1024`). O nosso mede o tour NN sem busca local (L10).
- **Opções.** (a) manter; (b) aplicar 2-opt ao tour NN (já temos `local_search(..., use_3opt=False)`).
- **Impacto.** Baixo: só muda o τmax inicial, que é recalculado na 1ª iteração quando surge uma
  solução melhor.
- **Decisão (2026-11-28, D4).** (b) 2-opt no tour NN, implementado em `src/aco.py::run_trial`. Falta a conferência da equipe.

### L28 — Com busca local, o código dos autores não aplica τmax ·`DECIDIDO (equipe)`

- **Trecho.** O artigo não fala de limites do feromônio além de citar o MMAS. No código dos autores,
  com busca local, a evaporação só atinge os arcos das listas de vizinhos e só corta por baixo
  (`ants.c:714–737`, `mmas_evaporation_nn_list`). `check_pheromone_trail_limits` só roda sem busca
  local (`acotsp.c:540–544`), e o comentário de `mmas_update` diz que não é preciso manter o
  limite superior (`acotsp.c:409–410`). O nosso cortava nos dois limites.
- **Consequência.** Com o depósito de 2/L (L26), uma aresta reforçada em toda iteração converge
  para 2/(ρL) = 2·τmax. Com o corte em τmax, a razão entre o máximo e o mínimo era 2n; sem ele,
  chega a cerca de 4n.
- **Opções.** (a) manter os dois cortes; (b) tirar só o corte superior; (c) replicar também a
  evaporação restrita às listas de vizinhos.
- **Decisão (2026-11-28).** (b). A evaporação só nas listas de vizinhos fica de fora: ela muda
  apenas os arcos fora da lista, que só entram no fallback (todos os 20 vizinhos já visitados).
  `ADAPTAÇÃO`.
- **Impacto.** Médio na convergência; igual nas três configurações.

### Confirmações (o código bate com o que já está implementado)

L01 (forma da Eq. 6), L03 (altera o número sorteado), L04 (equivalente a sorteio novo), L05 (limiar
0 ⇒ sempre ligado), L08 (lista de 20 vizinhos + fallback), L09 (τmin = τmax/2n), L11 (cronograma
u_gb), L12 (reinício), L13 (3-opt em todas as formigas, nn_ls = 20, DLB), L15 (iteração = ciclo da
colônia). Os valores "ACOTSP" que vieram da memória do modelo (bloco G) foram **conferidos** e estão
corretos.

### Pré-conferência pela IA (2026-11-28)

Feita no clone local do repositório dos autores, no commit `5c5eb41` (o mesmo citado acima). Não
substitui a conferência da equipe: a coluna "Conferido por" do painel continua em branco.

| Item          | Linhas                                                   | Resultado                                                                                                                                                                                                            |
| ------------- | -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| L03, L04, L07 | `ants.c:543–700`                                      | Bate. Reescala `(rnd − ε)/(1 − ε)`, fórmula com `1/dGreedyLevyRatio` (l. 656), ordenação estável (bolha com `<`), roleta sobre a lista ordenada                                                        |
| L08           | `ants.c:578–590, 624–627, 434–460`                  | Bate. 20 vizinhos; se todos visitados, a melhor cidade não visitada por τ·η                                                                                                                                      |
| L09           | `acotsp.c:181–184, 275–283`                          | Bate. τmax = 1/(ρ·L), τmin = τmax/(2n), recalculados quando a melhor melhora                                                                                                                                    |
| L11           | `acotsp.c:400–444`                                    | Bate, inclusive `u_gb == 1` e mais de 50 iterações sem melhorar ⇒ melhor até agora                                                                                                                             |
| L12           | `acotsp.c:304–318`, `acotsp.c:162`, `InOut.c:488` | Bate. A cada 100 iterações, λ = 0,05, fator < 1,00001 e mais de 250 iterações sem melhorar ⇒ τ = τmax                                                                                                        |
| L13           | `acotsp.c:200–235`, `InOut.c:444`, `ls.c:67`      | Bate a estrutura: 3-opt em todas as formigas, nn_ls = 20, don't-look bits, cidades em ordem aleatória (`ls.c:553`; o nosso em `src/localsearch.py:173`). O código do 3-opt é nosso (continua `LIMITAÇÃO`) |
| L26           | `ants.c:314`                                           | Bate. 2/L                                                                                                                                                                                                            |
| L27           | `ants.c:1022–1024`                                    | Bate. 2-opt no tour NN quando há busca local                                                                                                                                                                        |
| L28           | `ants.c:714–737`, `acotsp.c:540–544`               | Divergência nova; ver L28                                                                                                                                                                                           |

Diferenças que ficam só declaradas, porque têm probabilidade zero ou quase zero:

- teste ε com `rnd < ε` no código e `p ≤ ε` no nosso;
- roleta com `partial_sum > rnd` no código e `acc ≥ alvo` no nosso;
- se o arredondamento esgota a lista, o código escolhe o argmax e o nosso o último candidato;
- `node_branching` (`InOut.c:542`) calcula mínimo e máximo a partir do 2º vizinho; o nosso, a partir do 1º.

Observação para o notebook: os valores padrão do ACOTSP com busca local são 25 formigas e ρ = 0,2
para o MMAS (`InOut.c:446–457`). O artigo diz m = 50 e ρ = 0,1 (p. 5), e é o que usamos. Como os
scripts de execução não existem, não dá para saber se os autores passaram esses valores na linha
de comando.
