# Folha de decisão — `levy_adjust()`

Para a reunião do grupo. Objetivo: decidir o corpo de `levy_adjust()` em `src/levy.py`
(cerca de 10 linhas) e o que registrar em `docs/lacunas.md`.
Referências: artigo, p. 4–6 (Eq. 4–7, Alg. 1); lacunas L01, L02, L04, L05, L06, L24–L27.

> **Atualização 2026-11-23.** O código dos autores (citado na p. 5) foi consultado (`lacunas.md`,
> bloco H). Ele mostra que **o A divide em vez de multiplicar** (L25). Por isso a decisão D1 deixou
> de ser "Eq. 6 × Alg. 1 l.9" e passou a ser "**código dos autores × Eq. 6 impressa**".

---

## 1. O que a função faz

```
entrada:  p_now, p_levy, A, p_threshold
saída:    P_new  (número que a roleta usa no lugar de P_now)
```

O código ao redor já está pronto (`src/aco.py::_select_next`). Ele ordena os candidatos da maior
para a menor probabilidade, faz o teste ε (90% das vezes escolhe o melhor e nem chama o Lévy),
sorteia `p_levy`, chama `levy_adjust()` e usa `P_new` na roleta.
**Quanto maior o `P_new`, menos provável é a cidade escolhida.** Se `P_new` for negativo, a roleta
escolhe o 1º candidato (o mais provável), igual ao código dos autores.

O corpo tem três partes:
1. **Condição:** se o Lévy não liga (`p_levy` abaixo do limiar), devolve `p_now` sem mudar nada.
2. **Fator do salto `k`:** depende da decisão D1.
3. **Fórmula:** `P_new = 1 − k · (1 − p_now)`. Nisso o código e a Eq. 6 concordam (L01).

---

## 2. Decisões

### D1 — O A divide ou multiplica? (L25) — **a decisão que muda o algoritmo**

| Opção | Fator `k` | Limite | Fonte |
|---|---|---|---|
| **(a) código dos autores** | `k = (1/A) · (1 − p_levy)/(1 − p_threshold)` | nenhum; `P_new` pode ficar negativo | `ants.c:656` |
| (b) Eq. 6 impressa | `k = A · (1 − p_levy)/(1 − p_threshold)` | `k ≤ 1` (Eq. 4) | artigo, p. 4 |

Simulação de 1 milhão de passos de Lévy, A = 0,4, P_thr = 0:

| Versão | `P_new` médio | vai para o 1º candidato | `P_new < P_now` | `P_new ≥ 0,9` (cauda) |
|---|---|---|---|---|
| sem Lévy | 0,50 | — | — | 10% |
| **(a) código** | 0,48 | **23%** | 60% | **17%** |
| (b) Eq. 6 | 0,90 | 0% | 0% | 60% |

Argumentos:
- **(a) é o que gerou os números publicados.** A lauda pede "preservar, o máximo possível, as
  condições do estudo original". O nome bate: o "altering ratio" do artigo é o `dGreedyLevyRatio`
  do código, terceiro valor de `-G ε;limiar;razão`.
- **(a) explica a contradição da L24.** No código, A maior dá mais exploração, exatamente como a
  p. 6 diz. A Eq. 6 impressa diz o contrário.
- **Os dois são algoritmos diferentes.** Em (b), o Lévy só empurra para a cauda (exploração
  constante). Em (a), ele salta para os dois extremos: às vezes reforça o melhor candidato, às
  vezes vai bem longe. É o padrão "muitos passos curtos e alguns longos" que dá nome ao voo de Lévy.
- A antiga opção "Alg. 1 l.9" (`k · p_now`) foi descartada: nem o código nem a Eq. 5 a usam.

**Recomendação:** (a) código dos autores. (b) pode entrar como teste de sensibilidade (D3).

### D2 — Condição do limiar (L02, L05) — não muda os números

- Código: `p_levy > p_threshold` (estrita). Eq. 6: `p_levy ≥ p_threshold`. Com P_thr = 0 a diferença
  não aparece (`p_levy` = 0 exatamente é praticamente impossível).
- **Recomendação:** usar `>` do código, para ficar idêntico.

### Já resolvido pelo código (não precisa de decisão)

- **L04 — `P_now` novo ou reaproveitado:** o código reaproveita o número do teste ε, mas reescala
  para (0, 1). Em distribuição, isso é igual a um sorteio novo, que é o nosso padrão
  (`reuse_pnow=False`). Não precisa mexer.
- **L05 — P_thr = 0:** o Lévy fica sempre ligado, como no código.
- **L06:** quem desliga o Lévy é a flag `Config.levy`.

### D3 — Testes de sensibilidade — fora da função

| Rodada extra | O que responde | Custo estimado* | Precisa de código? |
|---|---|---|---|
| `greedy_only` (ε = 0,9, sem Lévy) | Quanto do ganho vem do ε e quanto do Lévy | ~0,1 h | não (`--configs greedy_only`) |
| greedy–Lévy com a Eq. 6 impressa | Se a versão impressa muda o resultado | ~0,1 h | sim: uma 2ª função e uma config |

\* Projeção do piloto com 4 processos, na máquina de desenvolvimento.

**Recomendação:** pelo menos `greedy_only`. A da Eq. 6 é um bom argumento extra na defesa.

### D4 — Alinhar o nosso Max-Min ao código dos autores? (L26, L27) — muda código que não é da equipe

| Item | Nosso | Código dos autores | Impacto |
|---|---|---|---|
| L26 — depósito | 1/L (ACOTSP original) | **2/L** | médio na convergência; igual nas duas configs |
| L27 — τ0 | tour NN sem busca local | tour NN + 2-opt | baixo; τmax é recalculado na 1ª iteração |

**Recomendação:** alinhar as duas (são mudanças de 1–3 linhas em `src/aco.py`, feitas pela IA e
registradas em `uso_ia.md`). Com isso, o nosso Max-Min fica igual ao que os autores rodaram em
tudo o que dá para verificar.

---

## 3. Valores para conferir a implementação

Com A = 0,4 e P_thr = 0:

| `p_now` | `p_levy` | (a) código | (b) Eq. 6 |
|---|---|---|---|
| 0,6 | 0,5 | 0,5 | 0,92 |
| 0,6 | 0,9 | 0,9 | 0,984 |
| 0,6 | 0,1 | 0,1 | 0,856 |
| 0,2 | 0,1 | **−0,8** (⇒ 1º candidato) | 0,712 |

Condição: com P_thr = 0,3 e `p_levy = 0,2`, a função tem que devolver `p_now` sem alteração.

Para valer como implementada, a função ainda precisa de três coisas:
- [x] passar no Numba (só contas e `if`);
- [x] ter os valores acima em `tests/test_levy.py`;
- [x] substituir `test_greedy_levy_needs_team_implementation` em `tests/test_aco.py` por um teste
      de que `greedy_levy` roda e não gera tours inválidos.

---

## 4. Registro da decisão (preencher na reunião)

Em 2026-11-28 a equipe adotou as recomendações deste documento. A IA marcou as caixas a pedido
da equipe. A coluna "Quem explica na defesa" segue as partes da apresentação que a equipe definiu no
mesmo dia (`CLAUDE.md`, seção "Equipe"): João explica o mecanismo de Lévy, Gabriel a implementação e
Anthony o resultado da ablação. A distribuição foi proposta pela IA; a equipe ajusta.

| Item | Decisão do grupo | Quem explica na defesa |
|---|---|---|
| D1 — A | ☒ (a) divide (código) ☐ (b) multiplica (Eq. 6) | João |
| D2 — condição | ☒ `>` (código) ☐ `≥` (Eq. 6) | João |
| D3 — `greedy_only` | ☒ rodar ☐ não rodar | João (por que rodar) / Anthony (o que deu) |
| D3 — variante Eq. 6 | ☐ rodar ☐ não rodar (em aberto: a recomendação só exige `greedy_only`, e a 2ª função de Lévy também seria escrita pela equipe) | — (não rodada) |
| D4 — depósito 2/L (L26) | ☒ alinhar ☐ manter 1/L | Gabriel |
| D4 — τ0 com 2-opt (L27) | ☒ alinhar ☐ manter | Gabriel |
| Quem escreve `levy_adjust()` | a IA, a pedido da equipe (2026-11-28); declarado em `docs/uso_ia.md` | Gabriel |

Depois da reunião:
- em `docs/lacunas.md`, mudar L01, L02, L04, L05 e L25–L27 de `ABERTO` para `DECIDIDO (equipe)`;
- em `docs/uso_ia.md`, registrar que o corpo de `levy_adjust()` é da equipe.

Na defesa final, cada decisão é explicada por quem apresenta a parte em que ela entra (parte 3 do
`docs/guia_de_estudo.md` para D1 a D3, parte 4 para D4, parte 5 para o resultado da ablação).
