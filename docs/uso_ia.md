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
