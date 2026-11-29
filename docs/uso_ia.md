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
