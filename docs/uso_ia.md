# Registro de uso de IA Generativa

Base para a seção obrigatória do notebook (lauda): (1) ferramenta, (2) finalidade,
(3) extensão aproximada da contribuição, (4) como o conteúdo foi validado.
Uma entrada por etapa. A coluna "Validação" só é preenchida pela equipe depois de conferir.

**Ferramenta (todas as etapas até aqui):** Claude Code (modelo Claude Opus 5.5, Anthropic),
no app desktop Claude, com acesso de leitura e escrita à pasta do projeto.

**Quem trabalha com a ferramenta:** os dois integrantes que trabalham no repositório, Hugo Brasil dos
Santos e Gabriel Eli de Almeida Dias (informado pela equipe em 2026-11-28). Lucas, João e Anthony
preparam a apresentação a partir do artigo e dos resultados.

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

## Etapa 6 — Notebook final (2026-11-28)

| | |
|---|---|
| **Entrada** | Pedido da equipe: verificar se havia tudo o que é necessário e montar o notebook final, na raiz do projeto, cobrindo o que a lauda pede |
| **Finalidade** | Reunir declaração de IA, recorte, adaptações, execução, auditoria, comparação lado a lado com o artigo, diagnóstico da L15 e análise crítica num notebook que executa em ordem |
| **O que a IA gerou** | `replicacao_greedy_levy_aco.ipynb` inteiro (código e texto Markdown), executado com `nbconvert` e com as saídas salvas. Instalação de `ipykernel`, `nbconvert` e `nbformat` no `.venv` e versões fixadas em `requirements.txt`. `.ipynb_checkpoints/` no `.gitignore`. Atualizações em `CLAUDE.md` e no bloco G de `lacunas.md` (L19) |
| **Correção feita** | Ao conferir os números do texto, a IA achou um erro em `lacunas.md` (L15), escrito por ela na etapa 5: "com 2-opt, o Lévy piora o resultado" e "o greedy–Lévy fica pior que o Max-Min nas duas implementações". Os dados mostram que, com 2-opt, `greedy_only` fica igual ao `greedy_levy` (Mann-Whitney p = 0,10 / 1,0 / 0,98) e que o greedy–Lévy só é pior que o Max-Min nas duas implementações em ch150. O texto da L15 foi corrigido, com a correção indicada |
| **O que a IA NÃO gerou** | Os nomes dos integrantes e os itens marcados `[EQUIPE: ...]` no notebook. As caixas de "Verificações da equipe" da seção 1 ficaram desmarcadas. Nenhum experimento novo foi rodado: o notebook lê os CSVs das etapas 4 e 5 (a célula de execução só confirma que os 360 já existem) |
| **Extensão** | Notebook: 45 células (18 de código), 100% IA |
| **Como a IA validou** | (i) Execução completa do notebook em ordem, sem erro (contagem 1 a 18). (ii) Cada número citado no Markdown foi conferido contra a saída das células e contra um script separado de rascunho. (iii) As listas transcritas das Tab. 4 e 5 são conferidas no próprio notebook contra as médias, os máximos e os extremos publicados. (iv) A auditoria dos 360 CSVs usa um leitor de `.tsp` escrito no notebook, sem `src/`. (v) Os três gráficos foram renderizados e inspecionados (sobreposição de rótulos, títulos) |
| **Limitações conhecidas** | (i) O texto da análise crítica é da IA; a equipe precisa reler e ajustar ao próprio entendimento antes da defesa. (ii) A paleta dos gráficos não passou pelo validador de daltonismo da skill de visualização (sem `node` na máquina); usa os três primeiros tons da paleta de referência, documentados como aprovados. (iii) A etapa de 2026-11-23 (consulta ao código dos autores) continua sem entrada própria neste registro |
| **Validação (equipe)** | _pendente_ — preencher os nomes e os itens `[EQUIPE: ...]`; marcar as caixas da seção 1 do notebook depois de conferir; reler as seções 10 a 15 |

## Etapa 7 — Reorganização pelo foco da disciplina e pelas partes da apresentação (2026-11-28)

| | |
|---|---|
| **Entrada** | Informação da equipe: a disciplina não é de programação (programação fica para o próximo semestre); o foco é o da última frase da lauda (protocolo, interpretação, leitura crítica, comunicação). Partes da apresentação e responsáveis: Lucas (introdução), Hugo (ε-greedy), João (voo de Lévy), Gabriel (implementação), Anthony (resultados). Só Hugo e Gabriel trabalham no repositório |
| **Finalidade** | Refletir o foco e os papéis no `CLAUDE.md`, nos documentos e no notebook, e tornar o notebook material de estudo para quem não lê código |
| **O que a IA gerou** | Notebook reorganizado nas cinco partes da apresentação, cada uma com abertura (quem apresenta) e quadro "Em resumo"; seções novas de teoria do ε-greedy (6) e do voo de Lévy (7) com base no texto do artigo; exemplo com uma lista de candidatos real de eil51 (cidade 1, 20 vizinhos, início da execução) e dois gráficos; figuras 1, 2 e 3 do artigo inseridas; seção 3 com o foco do trabalho e o roteiro; declaração de IA com os papéis e sugestão de quem confere cada item. `CLAUDE.md`: seções "Foco da disciplina" e "Equipe". `lacunas.md`: coluna "Explica na apresentação" com nomes no lugar de P1–P5, e ações já cumpridas atualizadas (L15, L17, scripts ausentes). `decisao_levy.md`: coluna "Quem explica na defesa" preenchida pelas partes |
| **O que a IA NÃO gerou** | A divisão das partes e os responsáveis (decisão da equipe). As colunas "Conferido por", as caixas de validação e os itens `[EQUIPE: ...]` continuam em branco. Nenhum código de `src/` ou `scripts/` mudou; nenhum experimento novo foi rodado |
| **Extensão** | Notebook: 57 células (20 de código, das quais 18 reaproveitadas sem mudança de lógica e 2 novas, do exemplo da lista de candidatos). Texto dos documentos citados acima |
| **Decisões da IA a conferir** | (i) A distribuição das lacunas e das decisões D1–D4 pelas cinco partes, feita pelo tema de cada item. (ii) A inferência de que quem trabalha com a ferramenta são Hugo e Gabriel, a partir de "só os dois trabalham no repositório" |
| **Como a IA validou** | (i) Notebook executado em ordem, sem erro (contagem 1 a 20). (ii) Números novos conferidos contra a saída: no exemplo de eil51, o 1º candidato tem 21,0% de chance com a roleta, 92,1% com o ε-greedy e 93,2% com o greedy–Lévy; o Lévy muda 1,9 ponto percentual da distribuição de escolhas. O texto tinha "pouco mais de 1 ponto" e foi corrigido. (iii) Todas as referências "seção N" do notebook conferidas depois da renumeração. (iv) Gráficos renderizados e inspecionados |
| **Limitações conhecidas** | (i) O exemplo da lista de candidatos vale para o início da execução (feromônio uniforme); com o feromônio acumulado, a lista fica mais concentrada. O texto diz isso. (ii) A ligação entre o passo da Eq. 4 e a distribuição de Pareto de índice 1 vem da análise da L24, não do artigo |
| **Validação (equipe)** | _pendente_ — cada responsável relê a sua parte do notebook; a equipe confirma ou ajusta a distribuição das lacunas pelas partes |

## Etapa 8 — Notebook de volta ao que a lauda pede; guia de estudo separado (2026-11-28)

| | |
|---|---|
| **Entrada** | Avaliação da equipe: a etapa 7 transformou o notebook num roteiro de apresentação. Pedido: deixar no notebook só o que a lauda pede e pôr o material de estudo num arquivo separado em `docs/`, lembrando que a lauda exige que todos os integrantes demonstrem domínio técnico do experimento. Pedido seguinte: revisar os textos da sessão com o *humanizer* e o código com o *ponytail* |
| **Finalidade** | Separar a entrega (notebook) do material de estudo (guia) |
| **O que a IA gerou** | Notebook regenerado a partir da versão da etapa 6 (16 seções, sem partes, quadros "Em resumo" ou roteiro), com os integrantes por nome e a declaração de IA atualizada. `docs/guia_de_estudo.md`: núcleo comum para todos (o experimento, o algoritmo, o protocolo, os números para saber de cor, o que se pode e o que não se pode concluir, as decisões que mais pesaram, glossário), uma seção por parte com o que contar, o que dominar, onde estudar e perguntas prováveis da banca, perguntas para qualquer integrante, frases de passagem entre as partes e lista de verificação. Ajustes em `CLAUDE.md`, `lacunas.md` e `decisao_levy.md` para apontar para o guia e para a numeração atual do notebook |
| **O que mudou em relação à etapa 7** | A reorganização do notebook por partes foi desfeita. A teoria do ε-greedy e do voo de Lévy, as figuras do artigo e o exemplo da lista de candidatos de eil51 saíram do notebook e foram para o guia (o exemplo virou uma tabela com os valores já calculados) |
| **Revisão de texto e código** | Texto revisado com a skill *humanizer* (notebook, guia, seções novas do `CLAUDE.md`, trechos de `lacunas.md`): rótulos em negrito viraram subtítulos ou prosa, travessões usados como conectivo saíram, fechos que repetiam o parágrafo foram cortados. A citação da lauda no guia foi corrigida: tinha negritos acrescentados pela IA e faltava o trecho "mesmo com a entrega do código". O notebook dizia rodar "em cerca de 1 minuto"; leva menos (cerca de 8 s com os resultados presentes). Código das células revisado com a skill *ponytail*: import sem uso e `print` de depuração removidos; uma função de uso único, um `groupby().apply` e um `apply`/`map` aninhado trocados por formas diretas. As saídas do notebook ficaram idênticas |
| **O que a IA NÃO gerou** | A divisão das partes e os responsáveis (decisão da equipe). Os itens `[EQUIPE: ...]` do guia (quem prepara slides e print do CiteScore; a resposta de cada um sobre a própria contribuição) |
| **Como a IA validou** | (i) Notebook executado em ordem, sem erro. (ii) Os números do guia foram tirados das saídas do notebook e das contas já conferidas nas etapas 6 e 7. (iii) As citações de página do guia que a IA não tinha conferido (intervalos como "p. 7–10") foram trocadas pelos nomes das seções do artigo; ficaram só as páginas que `lacunas.md` já cita (p. 4, 5 e 6) |
| **Limitações conhecidas** | (i) Os tempos por parte e as respostas às perguntas prováveis são sugestões da IA. (ii) O exemplo da lista de candidatos não está no notebook; os valores do guia vêm de um cálculo feito na etapa 7 |
| **Validação (equipe)** | _pendente_ — cada integrante lê o núcleo comum e a sua parte do guia e corrige o que não corresponder ao entendimento do grupo |
