# Registro de uso de IA Generativa

Base para a seção obrigatória do notebook (lauda): (1) ferramenta, (2) finalidade,
(3) extensão aproximada da contribuição, (4) como o conteúdo foi validado.
Uma entrada por etapa. A coluna "Validação" só é preenchida pela equipe depois de conferir.

**Ferramenta (todas as etapas até aqui):** Claude Code (modelo Claude Opus 5.5, Anthropic),
no app desktop Claude, com acesso de leitura e escrita à pasta do projeto.

---

## Etapa 1 — Leitura dos documentos e levantamento de lacunas (2026-11-22)

| | |
|---|---|
| **Entrada** | `docs/s40747-020-00138-3.pdf` (artigo), `docs/Lauda Metaheurísticas 2026_2.pdf`, `docs/transcricao_final.txt`, prompt da equipe com protocolo e lista inicial de lacunas |
| **Finalidade** | Extrair o texto dos PDFs, identificar onde o artigo é omisso ou se contradiz, propor escolhas provisórias e a estrutura de arquivos |
| **O que a IA gerou** | `docs/lacunas.md` (texto integral); este arquivo; proposta de estrutura de arquivos (na conversa, ainda não aplicada) |
| **Extensão** | Redação 100% IA. A lista inicial de 10 lacunas veio da equipe; a IA acrescentou L02, L03, L06, L07, L16 (verificação trial a trial), L17, L18, L19, L20, L23 e o bloco D, e detalhou as opções de todas |
| **Como a IA chegou aos números** | Texto extraído com `pdftotext` (poppler). Médias e desvios da Tab. 4 recalculados com `awk` a partir dos valores transcritos |
| **Limitações conhecidas** | (i) A extração de texto perde a formatação das frações; as fórmulas das Eq. 4–7 e do Alg. 1 foram remontadas dessa extração. (ii) Os valores atribuídos ao ACOTSP e a Stützle & Hoos (2000) no bloco B de `lacunas.md` vêm da memória do modelo, **não foram verificados** em fonte. (iii) A transcrição do áudio já existia antes desta etapa (Whisper, conforme o cabeçalho do arquivo); a equipe deve declarar quem a gerou |
| **Validação (equipe)** | _pendente_ — conferir cada fórmula de A contra o PDF; refazer as contas de L16/L18 a partir das Tab. 4 e 5; decidir os itens marcados ABERTO |

## Etapa 2 — Instâncias, Max-Min base, 3-opt, scripts e piloto (2026-11-22)

| | |
|---|---|
| **Entrada** | Aprovação da equipe para seguir os passos 2–6 do plano. As fontes do bloco E de `lacunas.md` **não** foram consultadas (decisão pendente) |
| **Finalidade** | Baixar e validar as instâncias; implementar o Max-Min com ε-greedy e o 3-opt; preparar o script retomável e o piloto; medir o tempo e o ganho do Numba |
| **O que a IA gerou** | `src/tsp.py`, `src/aco.py`, `src/localsearch.py`, `src/_jit.py`, docstring e stub de `src/levy.py`, `scripts/run_experiment.py`, `scripts/pilot.py`, `tests/` (18 testes), `requirements.txt`, ambiente `.venv` (uv); download de `data/tsplib/` |
| **O que a IA NÃO gerou** | O corpo de `levy_adjust()` (`src/levy.py`) — reservado à equipe |
| **Extensão** | Código 100% IA, exceto `levy_adjust` |
| **Como a IA validou** | (i) Tours ótimos do TSPLIB medidos com nossa distância = 426 / 629 / 6528. (ii) Teste que aplica cada uma das 7 reconexões do 3-opt em 300 triplas aleatórias e confere o ganho calculado com a variação real do comprimento. (iii) Todo tour de toda iteração é checado como permutação dentro do laço (`invalid_tours` no CSV = 0 em todas as rodadas). (iv) Os comprimentos dos melhores tours do piloto foram recalculados por um script independente, que lê o `.tsp` sem usar `src/`. (v) Reprodutibilidade: mesma semente ⇒ mesmo histórico (teste). (vi) Retomada: segunda execução pulou os 4 CSVs já existentes |
| **Piloto (máquina de desenvolvimento: AMD Ryzen 7 5700U, Windows 11, Python 3.15.2, NumPy 2.5.5, Numba 0.68.1 — não é o notebook-alvo)** | Max-Min, 1 processo: eil51 6,3 ms/it; eil101 22,8 ms/it; ch150 38,1 ms/it. Projeção do protocolo (3 × 2 × 20 × 1000): 0,75 h sequencial, ~0,19 h com 4 processos (ideal), contra orçamento de 4 h. Numba ≈ 300× mais rápido que Python puro em eil51 (1890 ms/it) — ganho medido, Numba mantido. Aceite: todos os tours válidos; menor comprimento em eil51 = 426. Melhor solução: eil51 426 (it 1–2), ch150 6528 (it 4), eil101 629 (it 14) |
| **Limitações conhecidas** | (i) Projeção supõe que greedy–Lévy custa o mesmo por iteração que o Max-Min (a medir quando `levy_adjust` existir). (ii) Tempos medidos em outra máquina; repetir `python scripts/pilot.py` no notebook Linux. (iii) Valores "ACOTSP" do bloco G de `lacunas.md` são de memória do modelo. (iv) O 3-opt é implementação própria, não do ACOTSP |
| **Validação (equipe)** | _pendente_ — revisar `src/aco.py` contra o Alg. 1/2; rodar `pytest`; repetir o piloto no Linux |

## Etapa 3 — Aplicação das recomendações de `docs/decisao_levy.md` (2026-11-28)

As etapas anteriores a esta (consulta ao código dos autores em 2026-11-23 e o painel de fechamento
de `lacunas.md`) ainda não têm entrada própria neste registro.

| | |
|---|---|
| **Entrada** | Pedido da equipe: seguir todas as decisões recomendadas em `docs/decisao_levy.md` |
| **Finalidade** | Registrar D1 a D4 e implementar a parte que cabe à IA (D3 e D4) |
| **O que a IA gerou** | Em `src/aco.py`: depósito de 2/L no lugar de 1/L (L26) e 2-opt no tour do vizinho mais próximo antes de calcular τ0 (L27). Em `scripts/run_experiment.py`: `greedy_only` entra nas configurações padrão (D3). Em `src/levy.py`: a docstring passa a descrever D1 (a) e D2 (`>`) e lista os valores de teste da seção 3 da folha de decisão. Nos documentos: caixas marcadas na seção 4 de `decisao_levy.md`; painel, bloco G e itens L25 a L27 de `lacunas.md` |
| **O que a IA NÃO gerou** | O corpo de `levy_adjust()` e `tests/test_levy.py`, que continuam com a equipe. A variante "Eq. 6 impressa" do D3 ficou em aberto, porque a recomendação só exige `greedy_only` e essa variante também é uma função de Lévy. Os nomes nas colunas "Conferido por" e "Quem explica na defesa" |
| **Extensão** | Cerca de 10 linhas de código; texto dos documentos citados acima |
| **Como a IA validou** | (i) `pytest`: 18 testes passam. (ii) Rodada curta no Linux, 3 trials × 200 iterações por instância, `mmas` e `greedy_only`: nenhum tour inválido, e todos os trials chegaram ao ótimo. Iteração em que o ótimo apareceu: eil51 1 a 3, eil101 5 a 30, ch150 3 a 20 |
| **Limitações conhecidas** | (i) A diferença de cerca de 100× em relação às iterações publicadas (L15) continua depois do lote C. (ii) A rodada curta não usou `scripts/pilot.py`; o piloto no Linux ainda precisa ser repetido. (iii) As linhas `ants.c:314` e `ants.c:1022–1024` não foram relidas nesta etapa; a mudança segue o que está no bloco H de `lacunas.md` |
| **Validação (equipe)** | _pendente_ — conferir as duas mudanças em `src/aco.py` contra o código dos autores e assinar L26 e L27 no painel |

## Etapa 4 — `levy_adjust()`, conferência prévia, L28, piloto no Linux e execução completa (2026-11-28)

| | |
|---|---|
| **Entrada** | Pedido da equipe: fazer os passos 1 a 5 do plano de fechamento. Respostas da equipe: a IA escreve `levy_adjust()` com a autoria declarada; L16 com teto de 2500 iterações; sem a variante "Eq. 6 impressa"; L28 resolvida tirando o limite superior. Clone local do repositório dos autores (`5c5eb41`) indicado pela equipe para a conferência |
| **Finalidade** | Fechar o código do greedy–Lévy, comparar o nosso Max-Min com o código dos autores, medir o custo no Linux e rodar o protocolo |
| **O que a IA gerou** | **O corpo de `levy_adjust()`** (`src/levy.py`, 4 linhas, opção D1 (a) e condição D2 `>`), contrariando a separação original de autoria por decisão da equipe. `tests/test_levy.py` (valores da seção 3 da folha de decisão e a distribuição da simulação da L25). `test_greedy_levy_valid_and_reproducible` no lugar do teste do stub. Em `src/aco.py`, só o limite inferior do feromônio (L28). `scripts/pilot.py` passa a medir as três configs. Em `lacunas.md`: L28, voto da L16 e a tabela "Pré-conferência pela IA" no bloco H. Atualizações em `decisao_levy.md` e `CLAUDE.md` |
| **O que a IA NÃO gerou** | Nenhum código foi copiado do repositório dos autores (GPL); ele foi lido. A coluna "Conferido por" do painel continua em branco |
| **Extensão** | Código: cerca de 50 linhas entre função, testes e piloto. Documentos: os trechos citados acima |
| **Como a IA validou** | (i) `pytest`: 24 testes passam. (ii) A distribuição de `P_new` com 100 mil sorteios bate com a simulação da L25: 23% negativos, 17% ≥ 0,9, média 0,48 contando os negativos como 0. A média de 0,48 da L25 só bate com essa leitura; sem contar os negativos como 0, a média é 0,37. (iii) Pré-conferência linha a linha no clone dos autores (tabela no bloco H de `lacunas.md`), que encontrou a L28. (iv) Piloto no Linux: tours todos válidos, eil51 nunca abaixo de 426. Custo: eil51 4,5 / 4,1 / 3,7 ms/it, eil101 25,1 / 12,3 / 12,6, ch150 35,1 / 20,8 / 20,4 (mmas / greedy_levy / greedy_only). Projeção de 0,19 h com 4 processos. Numba 179× mais rápido que Python puro em eil51. (v) Execução completa (`run_experiment.py --extend-to-bks 2500`, 180 trials, 618 s com 4 processos, log em `results/run_experiment.log`): nenhuma falha. Um script separado, que lê o `.tsp` sem usar `src/`, recalculou o comprimento do melhor tour de cada CSV e conferiu permutação, `invalid_tours = 0`, nenhum comprimento abaixo do ótimo, `best_so_far` monotônico e `best_at_limit` igual à linha da iteração 1000. Todos os 180 trials chegaram ao ótimo antes da iteração 1000, então a extensão até 2500 não chegou a ser usada. Média de iterações até o ótimo (mmas / greedy_levy / greedy_only): eil51 1,95 / 1,50 / 2,50; eil101 14,40 / 3,95 / 4,20; ch150 13,75 / 3,40 / 3,25 |
| **Limitações conhecidas** | (i) A pré-conferência é da IA; a equipe ainda precisa conferir. (ii) Os valores padrão do ACOTSP com busca local (25 formigas, ρ = 0,2) diferem do artigo (50, 0,1); seguimos o artigo, e sem os scripts dos autores não dá para saber o que eles usaram. (iii) A evaporação só nas listas de vizinhos (parte da L28) não foi replicada. (iv) A Tab. 4 publica 226 / 813,95 / 894,65 iterações médias para o greedy–Lévy em eil51 / eil101 / ch150, contra 1,5 / 3,95 / 3,4 aqui. A diferença da L15 continua depois de alinhar o Max-Min ao código dos autores e ainda não tem explicação |
| **Validação (equipe)** | _pendente_ — revisar `levy_adjust()` e `tests/test_levy.py`; conferir as linhas da tabela do bloco H; assinar o painel |

## Etapa 5 — Diagnóstico da L15: 2-opt e execução do código dos autores (2026-11-28)

| | |
|---|---|
| **Entrada** | Pedido da equipe: rodar o protocolo com 2-opt e investigar por que o nosso algoritmo chega ao ótimo muito antes do publicado. Clone local do repositório dos autores (`5c5eb41`) |
| **Finalidade** | Separar três explicações: erro na nossa implementação, busca local mais forte que a deles ou diferença entre o código publicado e as tabelas publicadas |
| **O que a IA gerou** | Configs `*_2opt` em `src/aco.py` (1 linha). `scripts/diag_l15_autores.sh`, que compila o código dos autores fora do repositório e o roda com os parâmetros do artigo. Resultados em `results/diag_l15/` (180 CSVs com 2-opt e 18 saídas do programa dos autores). Item "Diagnóstico" da L15 em `lacunas.md` |
| **O que a IA NÃO gerou** | Nenhum código dos autores foi copiado ou alterado. O clone foi só lido, e a compilação foi feita numa pasta temporária |
| **Extensão** | Cerca de 30 linhas de script; texto da L15 |
| **Como a IA validou** | (i) O script refez a rodada dos autores e gerou exatamente as mesmas 18 saídas da rodada manual anterior. (ii) Os 180 CSVs com 2-opt passaram sem tours inválidos. (iii) Mann-Whitney bilateral, nosso × autores, 20 × 20 trials por célula: com 3-opt, p entre 0,55 e 0,91 em cinco dos seis pares, e 0,044 em eil51/mmas (as duas medianas = 1). (iv) Parâmetros conferidos na ordem de leitura do `parse.c`: os padrões de busca local entram antes, e `-m 50 -e 0,1` os sobrescreve |
| **Resultado** | O código dos autores, com os parâmetros do artigo e 3-opt, chega ao ótimo em 1 a 15 iterações (mediana), igual ao nosso. Não gera os números da Tab. 4. Nem 2-opt, nem a ausência de busca local, nem contagens alternativas (tours, movimentos do 3-opt) reproduzem a tabela |
| **Limitações conhecidas** | (i) A IA disparou uma primeira rodada do código dos autores em paralelo com a do 2-opt, passando de 4 processos (regra 3). Ela foi interrompida em menos de um minuto e refeita depois, um processo por vez; nenhum resultado vem dela. (ii) A causa da diferença com a Tab. 4 não foi encontrada; as explicações que restam não podem ser verificadas com o que os autores publicaram. (iii) O nosso 2-opt é uma redução do nosso 3-opt, não o `two_opt_first` deles, e as duas versões dão distribuições diferentes em parte das células |
| **Validação (equipe)** | _pendente_ — rodar `scripts/diag_l15_autores.sh` de novo e conferir a tabela da L15 |
