---
title: "Implementação de Metaheurísticas em Experimento Científico"
instituicao: CESUPA
cursos: Ciência da Computação / Engenharia de Computação
professora: Profa. Polyana Santos Fonseca Nascimento
disciplina: Inteligência Artificial / Inteligência Computacional
periodo: 2026.2
---

# Implementação de Metaheurísticas em Experimento Científico

**Cursos:** Ciência da Computação / Engenharia de Computação
**Profa.:** Polyana Santos Fonseca Nascimento
**Disciplina:** Inteligência Artificial / Inteligência Computacional

**Objetivos:** Replicar um experimento com metaheurísticas descrito em um artigo científico revisado por pares. Implementar a metaheurística e executar o protocolo experimental conforme os procedimentos metodológicos originais, respeitando, sempre que possível, os parâmetros e configurações definidos no estudo de referência. Comparar os resultados obtidos com os publicados, analisar possíveis causas de divergência e defender oralmente as decisões e conclusões do trabalho.

**Equipe.** O trabalho será realizado em equipes de 2 a 4 alunos.

## Etapas da Atividade

### 1. Escolha e validação do artigo

O artigo deverá ser um trabalho completo de pesquisa, revisado por pares, publicado em revista científica ou em anais de conferência. A metaheurística deverá ter papel central no experimento. São adequados tanto estudos de aplicação, como roteamento, escalonamento e alocação, quanto estudos que comparam, modificam ou integram algoritmos.

- **Requisitos de elegibilidade do artigo.**
  - Apresentar um experimento em que uma metaheurística tenha papel central.
  - Resolver um problema de aplicação concreto (roteamento, alocação, classificação, entre outros) ou avaliar uma proposta de melhoria, comparação ou integração de algoritmos.
  - Descrever um experimento viável de replicar com os recursos da disciplina e apresentar resultados quantitativos para comparação.
  - Ser preferencialmente dos últimos 5 anos. Artigos de referência mais antigos podem ser propostos com justificativa.
  - Ter sido publicado como artigo completo em revista científica ou em anais de conferência, com revisão por pares.

  > ⚠️ *Escolham um trabalho com metodologia clara, dados acessíveis e resultados que possam ser comparados.*

- **Validação:** Antes de iniciar a replicação, a equipe deverá enviar a ficha prevista no *Guia de Seleção do Artigo Base*, com a referência do artigo, o resultado escolhido e a fonte dos dados ou instâncias. O recorte poderá corresponder a tabelas, figuras ou parte delas, desde que permita uma comparação significativa com o estudo original.

### 2. Planejamento e acompanhamento intermediário

- A equipe deverá preparar material de apoio comparando o que foi feito no artigo e o que será executado na replicação. O material deverá identificar a metaheurística, os dados ou instâncias (caso haja), os parâmetros, os critérios de parada, o número de execuções e as métricas, entre outros.
- Indiquem quais condições serão mantidas, quais exigem adaptação e como essas mudanças podem afetar a comparação.
- Deverá ocorrer pelo menos um encontro de acompanhamento antes da entrega final. Nesse encontro, a equipe apresentará material de comparação e um teste piloto em pequena escala. Cada integrante deverá explicar uma decisão do protocolo e sua contribuição até aquele momento. A pontuação dessa etapa será **individual.**
- A ausência no acompanhamento implica zero no critério individual correspondente.

### 3. Implementação, replicação do experimento e comparação dos resultados

- A metaheurística deverá ser implementada de acordo com o protocolo aprovado (métodos, parâmetros, etc), preservando, o máximo possível, as condições do estudo original. A linguagem e as bibliotecas ficam a critério da equipe.
- Quando a conclusão investigada depender da comparação com outro método, esse método de referência deverá integrar o recorte.
- Os resultados devem ser produzidos e organizados de modo a permitir a comparação com os do artigo.
- Os resultados publicados e os obtidos pela equipe deverão ser apresentados lado a lado, em tabelas ou gráficos, com as mesmas métricas e condições de avaliação sempre que possível.
- A análise deverá discutir em que condições os resultados se aproximaram ou divergiram, quais fatores podem explicar as diferenças e quais conclusões o recorte permite sustentar. **Resultados diferentes dos publicados também são válidos para análise**, desde que a comparação e suas limitações sejam explicitadas.

## Entregas da atividade

- **Notebook contendo:**
  - Integrantes, declaração de uso de IA Generativa, referência do artigo.
  - Descrição e recorte do experimento, instruções de execução, adaptações e resumo dos resultados.
  - Explicações e análise crítica intercalada no próprio notebook (MARKDOWN). Todas as células deverão executar em ordem, com saídas salvas e dependências informadas.
- **Defesa oral (até 15 minutos):** Todos os integrantes devem participar e demonstrar domínio técnico do experimento. ⚠️ *A ausência na apresentação final implica nota zero individual, mesmo com a entrega do código.*
  - A apresentação deverá comunicar o problema, o recorte, as decisões de implementação e, principalmente, a comparação dos resultados (semelhanças e diferenças entre seus resultados e os do experimento original).
  - Avaliem o quão próximo vocês chegaram do experimento original e justifiquem as diferenças com base no que observaram.
- **Slides de apoio da apresentação**
- **Print de comprovação de classificação do veículo (revista ou conferência) para pontuação bônus**

> **IMPORTANTE: Seguindo os princípios institucionais quanto à transparência no uso da IA Generativa e respeitando o regulamento para uso acadêmico de IA disponibilizado, o notebook deverá conter, de forma clara e explícita, uma seção inicial com os nomes dos integrantes da equipe e a declaração de uso de IA Generativa no trabalho, caso tenha sido utilizada, contendo no mínimo: (1) ferramenta utilizada; (2) finalidade do uso; (3) extensão aproximada da contribuição da IA Generativa; e (4) medidas adotadas para validação do conteúdo.**

## Condições especiais

### Bônus pela relevância do veículo

O artigo aprovado e utilizado na replicação vale 1,0 ponto extra quando satisfaz um dos critérios abaixo.

- Artigo de revista: Percentil 50 ou superior no CiteScore anual do Scopus, em uma categoria aceita no guia.
- Artigo de conferência: Estrato A1, A2, A3 ou A4 no ranking da planilha do PPGCOMP (UFPA).

### Integração com Lógica Fuzzy

Os trabalhos de **Metaheurísticas e de Lógica Fuzzy** poderão ser realizados em um único projeto.

- A lógica fuzzy deverá estar integrada à metaheurística, como parte do experimento descrito no artigo ou como uma extensão proposta pela equipe e aprovada na etapa de validação.
- A equipe deverá explicar o papel dessa integração no algoritmo e analisar os resultados obtidos.
- Nessa modalidade, o projeto valerá **a pontuação combinada dos dois trabalhos.**
- O bônus de **1,0 ponto** pela relevância do veículo ainda poderá ser aplicado.

---

***Obs.*** *Neste projeto, vocês seguirão um protocolo experimental, produzirão e interpretarão resultados e desenvolverão habilidades de leitura crítica, análise e comunicação técnico-científica.*
