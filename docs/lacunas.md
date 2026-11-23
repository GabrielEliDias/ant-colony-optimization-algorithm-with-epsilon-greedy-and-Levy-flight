# Lacunas, contradições e adaptações

Artigo: Liu, Cao & Li (2021), *Improving ant colony optimization algorithm with epsilon greedy
and Levy flight*, Complex & Intelligent Systems 7:1711–1722 (arquivo `docs/s40747-020-00138-3.pdf`).
Páginas citadas pela numeração interna do PDF (p. 1 = 1711, p. 5 = 1715, p. 6 = 1716, ...).

**Como ler.** Cada item traz o trecho do artigo, as opções possíveis, a **escolha provisória**
(marcada `ADAPTAÇÃO` quando não sai do artigo) e o impacto esperado na comparação.
O status começa como `ABERTO`; vira `DECIDIDO (equipe)` quando a equipe aprovar.

> Aviso de fonte: as fórmulas foram lidas da extração de texto do PDF (`pdftotext -enc UTF-8`).
> Frações e índices podem ter se deslocado. **Confira cada fórmula olhando o PDF** antes de
> marcar como decidido.

Resumo rápido (o que mais pesa no resultado):

| ID | Tema | Pesa no resultado? |
|----|------|--------------------|
| L01+L04 | `P_now`: reaproveitado do teste ε ou sorteio novo? (decide se Alg. 1 l.9 ≠ Eq. 6 importa) | **Muito** |
| L03 | Eq. 7 (altera cada P_ij) × Alg. 1 (altera o número sorteado) | **Muito** |
| L05 | `P_threshold = 0` liga ou desliga o Lévy? | **Muito** |
| L16 | Tab. 4 não tem teto de 1000 iterações (prova numérica abaixo) | **Muito** (critério de parada) |
| L17 | Não há resultado publicado de Max-Min para eil51/eil101 | **Muito** (o que comparar) |
| L15 | O que conta como "iteração" | Muito (métrica da Tab. 4) |
| L09–L13 | Detalhes do Max-Min (τmax/τmin, depósito, reinício, 3-opt) | Médio |
| L02, L06, L07, L18, L19 | Condições, rótulos, unidades | Baixo, mas precisa declarar |

---

## A. Mecanismo greedy–Lévy (núcleo da contribuição)

Fórmulas como aparecem no artigo (p. 4–5):

- Eq. 4: `S_new = (1/A) · (1 − P_thr)/(1 − P_levy)` se `S_new ≥ 1`; senão `S_new = 1`
- Eq. 5: `1 − P_new = (1/S_new) · (1 − P_now)`
- Eq. 6: `P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · (1 − P_now)` se `P_levy ≥ P_thr`; senão `P_new = P_now`
- Alg. 1, l. 9: `P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · P_now`
- Eq. 7: no ramo `p > ε, P_levy ≥ P_thr`, `P_ij = 1 − A · (1 − P_levy)/(1 − P_thr) · (1 − τ_ij^α η_ij^β / Σ_s τ_is^α η_is^β)`

Abaixo, `k = A · (1 − P_levy)/(1 − P_thr)`. Com os parâmetros do artigo (A = 0,4; P_thr = 0), `k ∈ (0; 0,4]`.

### L01 — Alg. 1 l. 9 usa `P_now`; Eq. 6 usa `(1 − P_now)` · ABERTO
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

### L02 — Condição da Eq. 4 (`S_new ≥ 1`) × condição da Eq. 6 (`P_levy ≥ P_thr`) · ABERTO
- **Trecho.** A Eq. 6 é dita "derivada combinando (4) e (5)", mas troca a condição.
- **Análise.** Combinando de fato (4)+(5), o Lévy atua quando `k ≤ 1`, isto é,
  `P_levy ≥ 1 − (1 − P_thr)/A`. Com A = 0,4 e P_thr = 0, `k ≤ 0,4 < 1` sempre, e a condição da
  Eq. 6 (`P_levy ≥ 0`) também vale sempre. **As duas condições coincidem nos parâmetros do protocolo.**
- **Escolha provisória.** Condição da Eq. 6, com `k` limitado a no máximo 1 (o que a Eq. 4 garante).
  Registrar no notebook que, com estes parâmetros, a diferença não aparece.
- **Impacto.** Nenhum no protocolo; só importaria em re-tuning, que não faremos.

### L03 — Eq. 7 altera cada `P_ij`; Alg. 1 / Eq. 6 alteram o número sorteado · ABERTO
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

### L04 — Papéis de `P_now` · ABERTO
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

### L05 — `P_threshold = 0` liga ou desliga o Lévy? · ABERTO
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

### L06 — `A = 0` "desliga" o Lévy, mas a fórmula dá `P_new = 1` · ABERTO
- **Trecho.** Mesma frase da p. 6. Pela Eq. 4, A = 0 faz `S_new → ∞`; pela Eq. 6, `P_new = 1`
  (escolhe sempre o **último** candidato da lista), não `P_new = P_now`.
- **Escolha provisória.** No código, "Lévy off" é uma flag que faz `P_new = P_now`. Não
  desligamos pondo A = 0. `ADAPTAÇÃO` (de implementação; não muda nenhuma configuração do protocolo).
- **Impacto.** Nenhum nos números; evita um Max-Min errado.

### L07 — Como "selecionar usando `P_new`" · ABERTO
- **Trecho.** Alg. 1 l. 1 (ordenar a lista por probabilidade) e l. 13 ("selected using Pnew").
- **Interpretação.** Inversa da distribuição acumulada: ordenar candidatos por probabilidade
  decrescente, acumular, escolher o primeiro cuja soma acumulada ≥ `P_new`. Como `P_new ≥ P_now`,
  o Lévy empurra a escolha para os candidatos menos prováveis. Ordem de desempate não é dada.
- **Escolha provisória.** Essa leitura; desempate estável pelo índice da cidade. `ADAPTAÇÃO`.
- **Impacto.** Baixo. Sem a ordenação o Lévy não teria efeito direcional, então a leitura é
  praticamente forçada.

### L08 — O que é a "candidate list" · ABERTO
- **Trecho.** Alg. 1 l. 1–2; Fig. 2 ("selection probabilities computed for 5 nodes in the
  candidate list of a TSP instance with 100 nodes"); p. 6 cita "nearest neighbor" entre os
  procedimentos de melhoria.
- **Opções.** (a) todos os não visitados; (b) lista dos `nn` vizinhos mais próximos, com fallback
  para o melhor não visitado quando todos os vizinhos já foram visitados (como no ACOTSP).
- **Escolha provisória.** (b), `nn = 20` (padrão do ACOTSP, código-base citado na p. 5;
  **valor de memória, a confirmar no código**). `ADAPTAÇÃO`.
- **Impacto.** Médio: define o tamanho da "cauda" que o Lévy alcança; também define o custo.

---

## B. Max-Min base (o artigo remete a [42] Stützle & Hoos 2000 e ao ACOTSP, p. 5)

Para todos os itens deste bloco, o artigo diz apenas: "We refer the interesting reader to the
max–min ACO paper [42] for details" e que o código foi feito sobre o ACOTSP. As opções abaixo
vêm dessas duas fontes **de memória**; precisam ser conferidas (ver bloco E).

### L09 — τmax e τmin · ABERTO
- **Opções.** (a) [42]: `τmax = 1/(ρ·L_best)`, `τmin = τmax·(1 − p_best^(1/n)) / ((avg − 1)·p_best^(1/n))`,
  `p_best = 0,05`, `avg ≈ n/2`; (b) ACOTSP com busca local: `τmin = τmax/(2n)`.
- **Escolha provisória.** (b), pois o artigo roda com 3-opt sobre o ACOTSP. `ADAPTAÇÃO`.
- **Impacto.** Médio na velocidade de convergência; igual para as duas configurações.

### L10 — Feromônio inicial · ABERTO
- **Opções.** `τ0 = 1/(ρ·L_nn)`, com `L_nn` = tour do vizinho mais próximo (MMAS/ACOTSP); ou `τ0 = τmax` estimado.
- **Escolha provisória.** `τ0 = 1/(ρ·L_nn)`. Pode ser o "nearest neighbor" citado na p. 6. `ADAPTAÇÃO`.

### L11 — Quem deposita feromônio e quanto · ABERTO
- **Opções.** (a) só a melhor da iteração; (b) só a melhor até agora; (c) cronograma alternando as
  duas (usado no MMAS com busca local, [42]/ACOTSP). Quantidade: `1/L`.
- **Escolha provisória.** (c), cronograma do ACOTSP (a confirmar). `ADAPTAÇÃO`.
- **Impacto.** Médio; mesmo para as duas configurações.

### L12 — Critério de reinício do feromônio · ABERTO
- **Trecho.** p. 5: reinicia "all pheromones to their max value when it finds the pheromones are
  concentrated on few edges". Não há limiar nem período.
- **Opções.** Fator de ramificação λ (λ = 0,05) próximo do mínimo **e** N iterações sem melhorar a
  melhor solução ([42]/ACOTSP; N = 250 de memória).
- **Escolha provisória.** Essa, com os valores a confirmar. `ADAPTAÇÃO`.
- **Impacto.** Médio para atingir o ótimo em ch150/eil101.

### L13 — 3-opt: variante e em quem aplicar · ABERTO
- **Trecho.** p. 5–6: "3-opt local search"; p. 7: "3-Opt … were enabled". Nada mais.
- **Decisões abertas.** Aplicar em todas as formigas ou só na melhor? Primeira ou melhor melhoria?
  Lista de vizinhos para a busca (tamanho)? Don't-look bits?
- **Escolha provisória.** Todas as formigas, primeira melhoria, lista de 20 vizinhos, don't-look
  bits (padrões do ACOTSP, a confirmar). `ADAPTAÇÃO`.
- **Impacto.** Alto no **tempo** (50 formigas × 3-opt por iteração domina o custo) e médio na
  qualidade. O piloto vai medir.

### L14 — "nearest neighbor" (p. 6) · ABERTO
- **Trecho.** "employ other improvement procedures including nearest neighbor and the 3-opt local search".
- **Leitura.** Pode ser lista de vizinhos (L08/L13) ou tour NN para τ0 (L10). Usaremos as duas.

---

## C. Protocolo e métricas

### L15 — Definição de "iteração" · ABERTO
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

### L16 — A Tab. 4 não tem teto de 1000 iterações · ABERTO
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
- **Escolha provisória.** (a) agora; decidir (b) depois do piloto, conforme o orçamento.
  `ADAPTAÇÃO` se ficar em (a): a média da Tab. 4 não é comparável diretamente para eil101 e ch150.
- **Impacto.** Alto: define o critério de parada e o custo total.
- **Piloto.** O protocolo inteiro foi projetado em ~0,2 h com 4 processos (ver `docs/uso_ia.md`,
  etapa 2), então o custo não impede (b). Implementado como `--extend-to-bks CAP` em
  `scripts/run_experiment.py`; a melhor solução na iteração `--iters` é sempre gravada
  (`best_at_limit`).

### L17 — Não há Max-Min publicado para eil51 e eil101 · ABERTO
- **Trecho.** As Tab. 4–6 (20 trials, 1000 iterações) trazem só greedy–Lévy, PACO-3Opt e
  PSO-ACO-3Opt. Max-Min só aparece na Tab. 2 (12 instâncias, das quais só **ch150** está no
  nosso recorte), com 100 trials, teto de 86.400 s e métrica "iterações até o ótimo".
- **Opções.** (a) comparar nosso Max-Min com nosso greedy–Lévy (mesmo código, que é a alegação
  central do artigo) e ancorar em ch150 com a Tab. 2; (b) incluir outra instância da Tab. 2.
- **Escolha provisória.** (a). Os valores de PACO-3Opt e PSO-ACO-3Opt da Tab. 6 são copiados do
  artigo, sem implementar esses algoritmos (a professora disse que não é preciso implementar todos).
- **Impacto.** Define o desenho da tabela final; precisa aparecer no notebook como limitação.

### L18 — "Iteration variance" (Tab. 2–3) parece ser desvio-padrão · ABERTO
- **Verificação.** Desvio-padrão das 20 iterações de ch150 na Tab. 4 ≈ 438 (populacional) ou 449
  (amostral); variância ≈ 191.700. A Tab. 2 dá "variance" 522,85 para greedy–Lévy em ch150 (outra
  rodada, 100 trials). A ordem de grandeza é de desvio-padrão.
- **Escolha provisória.** Comparar nosso desvio-padrão amostral com essa coluna, declarando a
  suposição. `ADAPTAÇÃO`.

### L19 — Error% sem o fator 100 · ABERTO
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

## E. Fontes citadas pelo próprio artigo — decisão pendente da equipe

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

| ID | Implementação |
|----|---------------|
| L01, L02, L05 | `src/levy.py::levy_adjust` — **stub; a equipe escreve** |
| L04 | `Config.reuse_pnow` (padrão `False` = sorteio novo), `src/aco.py::_select_next` |
| L06 | `Config.levy` (flag); com `False`, `P_new = P_now` (`_levy_off`) |
| L07 | `_select_next`: ordenação por inserção estável (empate → vizinho mais próximo) + inversa da CDF |
| L08 | `Config.nn_ants = 20`; fallback = melhor não visitado por τ^α·η^β (`_construct`) |
| L09 | `τmax = 1/(ρ·L_best)`, `τmin = τmax/(2n)`, recalculados quando a melhor melhora (`run_trial`) |
| L10 | `τ0 = τmax = 1/(ρ·L_nn)`, tour NN a partir de cidade sorteada, **sem** busca local |
| L11 | `_u_gb`: melhor da iteração, e a cada `u_gb` iterações a melhor-desde-o-reinício (25→5→3→2→1); com `u_gb = 1` e > 50 iterações sem melhorar, a melhor até agora |
| L12 | a cada 100 iterações, fator λ (λ = 0,05) < 1,00001 **e** > 250 iterações sem melhorar a melhor-desde-o-reinício → `τ = τmax` |
| L13 | `src/localsearch.py`: 3-opt **próprio** (não é cópia do `three_opt_first` do ACOTSP): 7 reconexões, ganho exato, cortes podados pela lista de 20 vizinhos com critério de ganho parcial positivo, primeira melhoria, don't-look bits, todas as formigas. `ADAPTAÇÃO` |
| L15 | 1 iteração = 1 ciclo da colônia; CSV grava também `tours_built` e `ls_moves` acumulados |
| L16 | `--iters` (parada) e `--extend-to-bks` (continuar até o ótimo) em `scripts/run_experiment.py` |
| L19 | a calcular no notebook como `100·(média − ótimo)/ótimo` |
| L21 | `trial_seed()` em `scripts/run_experiment.py`: `SeedSequence([20210331, crc32(instância), trial])` |
| η | `η = 1/d` (Eq. 1); o código recusa instâncias com distância zero entre cidades distintas |
| Max-Min | `CONFIGS["mmas"]`: ε = 0, Lévy off. Passa pela mesma ordenação do Alg. 1 (não muda a distribuição da roleta, só qual cidade sai para um mesmo número sorteado) |
