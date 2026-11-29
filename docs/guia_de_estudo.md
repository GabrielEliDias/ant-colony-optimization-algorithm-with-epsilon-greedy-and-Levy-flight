# Guia de estudo para a defesa oral

A entrega para a professora é o notebook (`replicacao_greedy_levy_aco.ipynb`). Este guia reúne o que
cada integrante precisa estudar para a defesa oral.

O que a lauda cobra na defesa:

> **Defesa oral (até 15 minutos):** Todos os integrantes devem participar e demonstrar domínio
> técnico do experimento. *A ausência na apresentação final implica nota zero individual, mesmo com a
> entrega do código.* A apresentação deverá comunicar o problema, o recorte, as decisões de
> implementação e, principalmente, a comparação dos resultados (semelhanças e diferenças entre seus
> resultados e os do experimento original). Avaliem o quão próximo vocês chegaram do experimento
> original e justifiquem as diferenças com base no que observaram.

Cada um apresenta uma parte, mas a professora pode perguntar qualquer coisa a qualquer um, e
"domínio técnico do experimento" inclui as partes dos colegas. Por isso o guia tem duas camadas:

1. O núcleo comum (seção 1), que todos estudam inteiro. É o mínimo para responder uma pergunta geral
   sem travar.
2. As partes (seção 2). Cada um aprofunda a sua e lê as outras por cima, para saber o que o colega vai
   dizer e conseguir emendar.

## 0. A defesa em números

| Parte | Responsável | Tempo sugerido | O que a lauda cobra nela |
|---|---|---|---|
| 1. Introdução | Lucas Alonso de Souza Sarmento | 2,5 min | o problema e o recorte |
| 2. ε-greedy (teoria) | Hugo Brasil dos Santos | 2,5 min | o método (primeira metade) |
| 3. Voo de Lévy (teoria) | João Felipe Pacheco Ferreira | 3 min | o método (segunda metade) e a decisão mais importante da replicação |
| 4. Implementação | Gabriel Eli de Almeida Dias | 3 min | as decisões de implementação |
| 5. Resultados | Anthony Freitas Nascimento de Oliveira | 4 min | a comparação dos resultados, a parte principal |

Os tempos somam 15 minutos e são só uma sugestão. A parte 5 tem mais tempo porque a lauda diz que a
comparação dos resultados é o principal. Também são entregas: os slides de apoio e o print do
CiteScore da revista (bônus de 1 ponto). `[EQUIPE: definir quem prepara cada um]`

## 1. Núcleo comum: o que todos precisam saber

### 1.1 O experimento em um parágrafo

Liu, Cao e Li (2021) propuseram o greedy–Lévy ACO: o algoritmo de colônia de formigas Max-Min com
uma nova regra para a formiga escolher a próxima cidade. A regra junta duas ideias, a política
ε-greedy e o voo de Lévy. O artigo afirma que, no problema do caixeiro-viajante (TSP), o método
(1) chega ao ótimo com menos iterações que o Max-Min e (2) acha soluções melhores que dois métodos
recentes em 1000 iterações. Nós replicamos o experimento em três instâncias (eil51, eil101 e ch150),
com 20 execuções por configuração, e comparamos com as tabelas do artigo.

### 1.2 O algoritmo, passo a passo (uma iteração)

1. Construção: 50 formigas montam uma rota cada, cidade por cidade. Em cada passo, a formiga olha
   os 20 vizinhos mais próximos ainda não visitados (a lista de candidatos) e escolhe um.
2. A escolha é o único ponto em que os métodos diferem:
   - Max-Min: roleta. Cada candidato tem chance proporcional a (feromônio × atração da distância).
   - ε-greedy: em 90% dos passos vai direto para o melhor candidato; nos outros 10%, roleta.
   - greedy–Lévy: igual ao ε-greedy, mas nos 10% de roleta o número sorteado sofre um "salto de
     Lévy", que pode levar a formiga ao candidato mais provável ou a um bem improvável.
3. Busca local: cada uma das 50 rotas passa pelo 3-opt, que troca até três arestas de lugar
   enquanto isso encurtar a rota.
4. Feromônio: todo feromônio evapora 10%, e só uma rota (a melhor da iteração ou a melhor desde o
   último reinício) reforça as suas arestas.
5. Limites e reinício: o feromônio nunca cai abaixo de um mínimo. Se ele se concentrar demais em
   poucas arestas e a busca parar de melhorar, tudo é reiniciado.
6. Repete. Uma iteração = uma volta desses passos. É a unidade de tempo do experimento.

### 1.3 As três configurações

| Configuração | ε | Lévy | Papel no experimento |
|---|---|---|---|
| `mmas` (Max-Min) | 0 | desligado | método de referência; o artigo compara contra ele |
| `greedy_levy` | 0,9 | ligado | o método do artigo |
| `greedy_only` | 0,9 | desligado | ablação nossa: o artigo não tem. Separa o efeito do ε do efeito do Lévy |

As três rodam no mesmo programa; só esses dois ajustes mudam. Por isso, qualquer diferença nos
resultados vem da regra de escolha.

### 1.4 O protocolo

| Item | Valor |
|---|---|
| Instâncias | eil51, eil101, ch150 (TSPLIB). Ótimos: 426, 629, 6528 |
| Parâmetros (todos do artigo) | 50 formigas, α = 1, β = 2, ρ = 0,1, ε = 0,9, limiar do Lévy = 0, A = 0,4 |
| Execuções | 20 trials por instância e configuração: 180 trials |
| Parada | grava a melhor solução na iteração 1000 e continua até achar o ótimo, com teto de 2500 |
| Métricas (as do artigo) | iterações até o ótimo (Tab. 4); melhor, média e pior em 1000 iterações e Error% (Tab. 5 e 6); redução de iterações em relação ao Max-Min (Tab. 2) |
| Testes estatísticos | Mann-Whitney (principal), *rank sums* e Wilcoxon, como na Tab. 1 |

### 1.5 Os números para saber de cor

| O quê | eil51 | eil101 | ch150 |
|---|---|---|---|
| Ótimo | 426 | 629 | 6528 |
| Trials no ótimo na iteração 1000: nosso greedy–Lévy | 20/20 | 20/20 | 20/20 |
| Trials no ótimo na iteração 1000: artigo (Tab. 5) | 20/20 | 12/20 | 11/20 |
| Error% em 1000 iterações: nosso / artigo | 0,00 / 0,00 | 0,00 / 0,10 | 0,00 / 0,07 |
| Média de iterações até o ótimo: nosso greedy–Lévy | 1,5 | 3,95 | 3,4 |
| Média de iterações até o ótimo: artigo (Tab. 4) | 226 | 813,95 | 894,65 |
| Média de iterações até o ótimo: nosso Max-Min | 1,95 | 14,4 | 13,75 |
| Redução de iterações, greedy–Lévy × Max-Min (nosso) | 23% (não significativa) | 73% | 75% |
| Mann-Whitney, Max-Min × greedy–Lévy (p) | 0,28 | 0,00004 | 0,00002 |
| Mann-Whitney, greedy–Lévy × greedy_only (p) | 0,47 | 1,0 | 1,0 |

Três números de contexto: o artigo publica 32,73% de redução sobre o Max-Min em ch150 (Tab. 2, 100
trials); o protocolo inteiro rodou em 618 s com 4 processos; e o código dos autores, rodado por nós,
dá os mesmos números que o nosso.

### 1.6 O que podemos e o que não podemos concluir

Podemos concluir:
1. O greedy–Lévy resolve as três instâncias até o ótimo em todos os 20 trials, dentro de 1000
   iterações.
2. Em eil101 e ch150, ele chega ao ótimo antes do Max-Min, com diferença estatisticamente
   significativa. Em eil51 empatam: os dois resolvem em 1 ou 2 iterações.
3. Essa vantagem vem do ε-greedy. Desligar o Lévy não muda o resultado.

Não podemos concluir:
- Que os números de iterações da Tab. 4 estão certos. Ficamos de 150 a 260 vezes abaixo deles, e o
  código dos próprios autores também fica.
- Que o voo de Lévy ajuda. Não tem efeito mensurável, nem com 3-opt nem com 2-opt.
- Algo sobre PSO–ACO–3Opt e PACO–3Opt além do que a Tab. 6 diz: não os implementamos, os números são
  copiados.

Resposta curta para "quão perto vocês chegaram?" (a lauda pede explicitamente): reproduzimos o
algoritmo (o nosso código e o dos autores dão a mesma distribuição de resultados) e a direção da
alegação principal (greedy–Lévy mais rápido que o Max-Min). A qualidade das soluções ficou igual ou
melhor que a publicada. Não reproduzimos a escala das iterações da Tab. 4, e mostramos que o código
publicado também não reproduz. E descobrimos que a melhoria vem do ε, não do Lévy.

### 1.7 As decisões que mais pesaram

1. Consultar o código dos autores. O artigo deixa muita coisa sem definir e se contradiz. O
   código está citado no próprio artigo (p. 5), então foi a primeira fonte depois do texto. Foi lido,
   não copiado (licença GPL).
2. Usar a fórmula do Lévy do código, não a impressa (D1). O artigo traz fórmulas que se
   contradizem, e o código traz outra. Escolhemos a do código porque foi ela que gerou os números
   publicados (parte 3).
3. Rodar a ablação `greedy_only` (D3). O artigo diz que limiar 0 desliga o Lévy, mas as fórmulas
   o deixam sempre ligado. A ablação resolve a dúvida na prática e mostrou de onde vem o ganho.
4. Continuar até o ótimo, com teto de 2500 iterações (L16). A Tab. 4 tem valores acima de 1000,
   então o artigo também continuou além de 1000. Gravamos a solução da iteração 1000 para as Tab. 5–6
   e seguimos para a Tab. 4.
5. Investigar a diferença da Tab. 4 antes de concluir (L15). Rodamos o código dos autores, o
   2-opt e o algoritmo sem busca local, e vimos que a Tab. 4 não sai nem do código publicado.

### 1.8 Glossário

| Termo | Significado |
|---|---|
| TSP | caixeiro-viajante: menor ciclo que passa uma vez por cada cidade |
| TSPLIB | biblioteca padrão de instâncias de TSP, com os ótimos conhecidos |
| Ótimo conhecido (*best-known*) | menor comprimento já encontrado; nas nossas instâncias é o ótimo provado (o TSPLIB publica a rota) |
| Iteração | uma volta do algoritmo: 50 formigas constroem, 3-opt, atualização do feromônio |
| Trial | uma execução completa com uma semente; 20 por configuração |
| Feromônio (τ) | "memória" da colônia em cada aresta; cresce nas arestas das boas rotas e evapora |
| Lista de candidatos | os 20 vizinhos mais próximos ainda não visitados, ordenados do mais para o menos provável |
| Roleta | sorteio em que cada candidato tem chance proporcional à sua probabilidade |
| 3-opt | busca local que troca até três arestas de uma rota enquanto isso a encurtar |
| Error% | 100 × (média − ótimo) / ótimo |
| Ablação | desligar uma peça do método para medir quanto ela contribui |
| Mediana | valor do meio; menos sensível que a média a poucos trials demorados |
| p-valor | chance de ver uma diferença assim só por acaso; abaixo de 0,05 indica diferença real |
| Mann-Whitney | teste que compara duas amostras independentes sem supor distribuição normal |
| Semente | número que fixa o sorteio; a mesma semente gera exatamente o mesmo trial |
| Lacuna (`Lxx`) | ponto que o artigo não define ou em que se contradiz; registrado em `docs/lacunas.md` |

## 2. Parte a parte

"Notebook, seção N" se refere a `replicacao_greedy_levy_aco.ipynb`. As seções do artigo têm o nome
que aparece em `docs/liu-cao-li-2021-greedy-levy-aco.md`; "p. N" é a numeração interna do PDF
(p. 1 = 1711), a mesma de `docs/lacunas.md`.

### Parte 1: Introdução (Lucas)

#### O que contar, nesta ordem

1. O problema: TSP, por que é difícil (NP-difícil; o número de rotas cresce como (n − 1)!/2) e por que
   se usam metaheurísticas.
2. O ACO em uma imagem: formigas reais e feromônio; a Eq. 1 em palavras (feromônio × atração da
   distância). O Max-Min como versão forte do ACO e base do artigo.
3. O artigo: o que propõe (mudar só a regra de escolha) e as duas afirmações que o recorte testa.
4. O recorte: três instâncias, por que essas, 20 trials, parâmetros do artigo, e a ablação que nós
   acrescentamos.

#### O que dominar a fundo

- A Eq. 1: $P_{ij} = \tau_{ij}^{\alpha}\eta_{ij}^{\beta} / \sum_s \tau_{is}^{\alpha}\eta_{is}^{\beta}$, com
  $\eta = 1/d$. Com β = 2, a cidade com metade da distância tem 4 vezes mais atração.
- Os três traços do Max-Min: só uma formiga deposita; feromônio com limite mínimo; reinício quando o
  feromônio se concentra.
- O artigo trata o ACO como aprendizado por reforço (Fig. 1): formigas = agentes, feromônio =
  recompensa, cidades = ambiente. É a ponte para a parte 2.
- Por que essas instâncias: a professora sugeriu a menor, uma do meio e a maior, e uma em que o
  método melhora muito e outra em que melhora pouco (orientação gravada,
  `docs/transcricao_final.txt`). Na Tab. 6, o greedy–Lévy melhora muito em ch150 (0,07% de erro contra
  1,12% do PACO–3Opt) e pouco em eil51 (0,00% contra 0,08%). A maior instância das Tab. 4–6 é a
  kroA200, que ficou de fora pelo custo do 3-opt com 200 cidades. ch150 é a única do recorte que também
  aparece na Tab. 2, onde há Max-Min publicado.

#### Onde estudar

Artigo: seções *Introduction* e *Data and environment settings* (p. 5). Notebook: seções 4 e 5.
`docs/lacunas.md`: L17 e L23.

#### Perguntas prováveis

- *Por que não usaram a maior instância (kroA200)?* Custo do 3-opt com 200 cidades dentro do limite
  de 4 processos do projeto. Ficamos com 51, 101 e 150 cidades, que cobrem pequena, média e grande do
  que era viável, e uma em que o método melhora muito e outra em que melhora pouco.
- *O que é "ótimo conhecido"? Como sabem que 426 é o ótimo?* O TSPLIB publica a rota ótima dessas
  instâncias. Medimos essas rotas com a nossa distância e deu 426, 629 e 6528.
- *Por que o Max-Min é a referência?* Porque o artigo compara contra ele (Tab. 1 e 2) e porque o
  greedy–Lévy é o Max-Min com uma regra de escolha diferente. Comparar os dois isola o efeito da regra.
- *O que é uma iteração?* Uma volta completa: 50 formigas constroem rotas, todas passam pelo 3-opt e
  o feromônio é atualizado. Confirmamos no código dos autores que eles contam igual.
- *Por que 20 trials?* É o número das Tab. 4–6, que são as que comparamos. As Tab. 1–3 usam 100.

### Parte 2: ε-greedy (Hugo)

#### O que contar, nesta ordem

1. O dilema aproveitar × explorar (aprendizado por reforço) e onde ele aparece no ACO: a cada passo,
   ir para a cidade mais atraente ou arriscar outra.
2. Como o Max-Min decide: roleta (Alg. 2).
3. A regra ε-greedy (Eq. 2): com probabilidade ε, o melhor candidato; senão, roleta. ε = 0,9.
4. O exemplo numérico abaixo: o que o ε faz com uma lista de candidatos real.
5. O risco (convergir cedo demais) e o que o contrabalança. Gancho para a parte 3: os 10% de roleta
   são onde o Lévy entra.

#### O que dominar a fundo

- A convenção do ε. Na literatura de aprendizado por reforço, o comum é ε ser a chance de
  *explorar* (por exemplo, 0,1). No artigo, ε é a chance de *aproveitar*. Por isso o artigo diz que
  "quanto maior o ε, menos exploração" (p. 6). ε = 0 desliga o ε-greedy e devolve o Max-Min. É fácil
  inverter isso sob pressão.
- De onde veio o 0,9: do ajuste de parâmetros do artigo, com ε em 0, 0,5, 0,6, 0,7, 0,8 e 0,9
  (p. 6, Fig. 4). O *Ant Colony System* (ACS) já usava a mesma regra; o artigo cita isso.
- Exemplo numérico (eil51, cidade 1, seus 20 vizinhos mais próximos, no início da execução, quando
  o feromônio ainda é igual em todas as arestas e a chance depende só da distância):

  | Chance de escolher… | Max-Min (roleta) | ε-greedy (ε = 0,9) | greedy–Lévy |
  |---|---|---|---|
  | o 1º candidato | 21,0% | 92,1% | 93,2% |
  | do 2º ao 5º | 37,7% | 3,8% | 2,2% |
  | do 6º ao 20º | 41,4% | 4,1% | 4,6% |

  Com a roleta, a formiga explora muito: os 15 últimos candidatos somam 41%. O ε-greedy concentra a
  escolha no melhor candidato. As rotas ficam mais parecidas com a melhor conhecida, e a colônia
  converge mais rápido. Ao longo da execução, com o feromônio acumulado nas boas arestas, a
  concentração aumenta ainda mais. (Os valores foram calculados com o código do projeto para este
  guia; não estão no notebook.)
- O risco e o contrapeso: o artigo avisa que ε maior acelera, mas facilita cair em ótimos locais
  (p. 6). O que segura isso é o reinício do feromônio e o 3-opt, que continuam ligados.
- Detalhe que o artigo deixa ambíguo (L04): o Alg. 1 usa o mesmo número sorteado para o teste do ε
  e para a roleta. Ao pé da letra, a roleta só veria números acima de 0,9. O código dos autores
  reescala esse número para o intervalo de 0 a 1, o que equivale a sortear de novo, e é o que fazemos.
- Ligação com os resultados: na ablação, `greedy_only` (só o ε) dá o mesmo resultado que o
  greedy–Lévy. O ε explica o ganho sobre o Max-Min.

#### Onde estudar

Artigo: seções *Candidate selection mechanism in ACO* (Eq. 1, Fig. 2), *ε-Greedy policy* (Eq. 2) e
*Parameter tuning* (p. 6). Notebook: seção 4. `docs/lacunas.md`: L04 e L08.

#### Perguntas prováveis

- *Se 90% das escolhas são gulosas, como o algoritmo não fica preso?* Três coisas: os 10% de roleta,
  o reinício do feromônio quando ele se concentra demais e o 3-opt. E, de fato, todos os 180 trials
  chegaram ao ótimo.
- *Qual a diferença para o ε-greedy de aprendizado por reforço?* A ideia é a mesma, mas a convenção é
  invertida: no artigo, ε é a chance de aproveitar. E a parte "aleatória" não é uniforme: é a roleta
  do ACO, que já favorece os candidatos mais atraentes.
- *Como vocês sabem que o ganho vem do ε e não do Lévy?* Pela ablação: rodamos o ε sem o Lévy
  (`greedy_only`), e o resultado é estatisticamente igual ao greedy–Lévy (p ≥ 0,47) e bem melhor que o
  Max-Min em eil101 e ch150.
- *Por que ε = 0,9 e não outro valor?* Usamos o valor do artigo, que saiu do ajuste deles. Não
  refizemos o ajuste, porque o objetivo era replicar.

### Parte 3: Voo de Lévy (João)

#### O que contar, nesta ordem

1. O que é uma distribuição de cauda pesada e um voo de Lévy: muitos passos curtos e alguns muito
   longos; cobre mais área que o movimento browniano (Fig. 3 do artigo). A analogia dos animais
   procurando comida.
2. Como o artigo leva o Lévy para o ACO: o salto é aplicado ao número sorteado da roleta. Número perto
   de 1 = candidato pouco provável.
3. O problema: o artigo traz três fórmulas diferentes, e o código dos autores, uma quarta. Qual
   escolhemos e por quê.
4. O que isso muda (a simulação) e quanto o Lévy mexe nas escolhas na prática. Gancho para a parte 5:
   na ablação, o Lévy não muda o resultado.

#### O que dominar a fundo

- As fórmulas (artigo, p. 4):
  - Eq. 4, tamanho do passo: $S_{new} = \frac{1}{A}\cdot\frac{1 - P_{thr}}{1 - P_{levy}}$
  - Eq. 5: $1 - P_{new} = (1 - P_{now}) / S_{new}$
  - Eq. 6: $P_{new} = 1 - A\cdot\frac{1 - P_{levy}}{1 - P_{thr}}\cdot(1 - P_{now})$
  - $P_{now}$ é o número da roleta; $P_{levy}$ é um segundo sorteio que decide se o Lévy liga (se passar
    do limiar $P_{thr}$).
- Por que ainda é "Lévy": a fórmula original (Eq. 3) precisa de dois sorteios de uma normal. A
  Eq. 4 usa um só sorteio uniforme. Com limiar 0, o passo fica $S = 1/(A \cdot U)$, com $U$ uniforme
  entre 0 e 1: uma distribuição de Pareto de índice 1, que tem cauda pesada como a de Lévy. A maioria
  dos passos é moderada, e alguns são enormes. (Essa leitura é nossa, da análise da L24; o artigo não
  a faz.)
- As contradições do artigo (a pergunta mais provável da parte):

  | Fonte | O que faz |
  |---|---|
  | Eq. 6 | o A multiplica; o Lévy só empurra para o fim da lista |
  | Alg. 1, linha 9 | usa $P_{now}$ no lugar de $(1 - P_{now})$ (L01) |
  | Eq. 7 | aplica a transformação a cada probabilidade, sem dizer como normalizar (L03) |
  | Código dos autores (`ants.c:656`), adotado | o A divide; $P_{new}$ pode ficar negativo, e aí sai o 1º candidato |

- Por que o código (decisão D1): foi ele que gerou os números publicados, e a lauda pede para
  preservar ao máximo as condições do estudo original. O código também explica duas frases do artigo
  que contradizem as fórmulas impressas:
  - "limiar 0 desliga o Lévy" (p. 6): no código e nas fórmulas, limiar 0 deixa o Lévy sempre
    ligado. O valor padrão que desliga no código é 1. Por isso rodamos a ablação `greedy_only`, que
    é o que a frase descreveria (L05);
  - "quanto maior o A, mais exploração" (p. 6): falso na Eq. 6, verdadeiro no código (L24).
- A simulação (200 mil passos de Lévy, A = 0,4, limiar 0; notebook, seção 4):

  | Versão | P_new médio | vai para o 1º candidato | P_new ≥ 0,9 (fim da lista) |
  |---|---|---|---|
  | sem Lévy | 0,50 | — | 10% |
  | Eq. 6 impressa | 0,90 | 0% | 60% |
  | código (adotado) | 0,48 | 23% | 17% |

  Na Eq. 6, o Lévy só empurra para o fim da lista. No código, ele salta para os dois extremos.
- Quanto o Lévy mexe na prática: ele só atua nos 10% de passos que vão para a roleta. No exemplo
  da parte 2 (eil51, cidade 1), o Lévy tira chance dos candidatos do meio e a dá aos extremos, mas a
  distribuição total de escolhas muda só 1,9 ponto percentual em relação ao ε-greedy. Depois, o
  3-opt ainda corrige boa parte das escolhas ruins. Isso ajuda a entender por que desligá-lo não muda
  o resultado.

#### Onde estudar

Artigo: final da *Introduction* e seções *Levy flight and Levy distribution* (Eq. 3, Fig. 3),
*Integration of epsilon greedy and Levy flight mechanism* (Eq. 4–7, Alg. 1, p. 4–5) e *Parameter
tuning* (frases sobre limiar e A, p. 6). Notebook: seção 4. `docs/decisao_levy.md`, a folha da decisão
D1. `docs/lacunas.md`: L01–L06, L24 e L25.

#### Perguntas prováveis

- *Por que vocês não usaram a fórmula impressa no artigo? Isso não é desviar do artigo?* O artigo
  traz três versões que se contradizem; qualquer escolha desvia de alguma. Usamos a do código porque foi
  ela que produziu as tabelas publicadas, e o objetivo é replicar o experimento. Está declarado como
  decisão da equipe (D1).
- *O que significa P_new negativo?* Que o salto foi para o lado "guloso": a roleta para no primeiro
  candidato. Acontece em cerca de 23% dos passos de Lévy com A = 0,4.
- *Com limiar 0, o Lévy está ligado ou desligado?* Ligado, sempre. A frase da p. 6 diz o contrário,
  mas as fórmulas e o código dizem ligado. Para cobrir a outra leitura, rodamos a configuração sem Lévy.
- *Se o Lévy não muda nada, o artigo está errado?* No nosso recorte, com 3-opt, o Lévy não tem efeito
  mensurável. O artigo nunca testou o Lévy separado do ε, então atribuiu aos dois o ganho que, aqui, vem
  do ε. Não podemos afirmar o mesmo para instâncias maiores, que não rodamos.

### Parte 4: Implementação (Gabriel)

#### O que contar, nesta ordem

1. Um só programa para as três configurações; só mudam ε e a chave do Lévy. A escolha segue o Alg. 1
   do artigo linha a linha.
2. Linguagem: Python com Numba (o artigo usou C). Iterações e comprimentos são comparáveis; tempo não.
3. De onde veio cada escolha: artigo → código dos autores → adaptação declarada. As adaptações que
   mais pesam.
4. Como sabemos que o código está certo: testes, ótimos do TSPLIB, auditoria e, principalmente, a
   comparação com o código dos autores.

#### O que dominar a fundo

- Por que Python + Numba: Python puro seria cerca de 180 vezes mais lento (medido). O Numba compila
  os trechos que rodam milhões de vezes (construção das rotas e 3-opt). O protocolo inteiro levou
  618 s com 4 processos, cerca de 5 / 13 / 22 ms por iteração em eil51 / eil101 / ch150.
- As adaptações principais (`docs/lacunas.md`):
  - 3-opt próprio (L13): mesma estrutura do dos autores (todas as formigas, 20 vizinhos, primeira
    melhoria, *don't-look bits*), mas código nosso. É uma limitação declarada.
  - Feromônio (L09–L12, L26–L28): tudo como no código dos autores: limite mínimo, depósito de 2/L,
    2-opt no tour inicial, sem teto superior, reinício pelo fator de ramificação.
  - Parada (L16): grava a melhor solução em 1000 e continua até o ótimo (teto 2500).
  - Sementes (L21): o trial 7 do Max-Min e o trial 7 do greedy–Lévy partem do mesmo sorteio
    (números aleatórios comuns), o que deixa a comparação mais justa.
- As verificações:
  - 24 testes automáticos (por exemplo: cada uma das 7 reconexões do 3-opt calcula o ganho certo;
    `levy_adjust()` devolve os valores definidos pela equipe; mesma semente dá o mesmo resultado);
  - as rotas ótimas publicadas no TSPLIB medem 426 / 629 / 6528 com a nossa distância;
  - auditoria dos 360 resultados por um leitor que não usa o código do algoritmo: rota válida,
    comprimento recalculado, nada abaixo do ótimo, melhor solução que nunca piora. Zero falhas;
  - comparação com o código dos autores: compilado e rodado com os mesmos parâmetros, ele dá a
    mesma distribuição de iterações que o nosso (Mann-Whitney com p entre 0,55 e 0,91 em cinco das seis
    comparações).
- Uso de IA: o código foi escrito com o Claude Code; as decisões foram da equipe. Está declarado no
  notebook (seção 1) e em `docs/uso_ia.md`. O corpo da função do Lévy também foi escrito pela IA, a
  pedido da equipe, depois das decisões D1 e D2.

#### Onde estudar

Notebook: seções 6 a 9 e 12. `docs/lacunas.md`: blocos B, G e H. `docs/uso_ia.md`.

#### Perguntas prováveis

- *Como vocês sabem que o código está certo, se os números não batem com o artigo?* Porque o código
  dos próprios autores, com os mesmos parâmetros, dá os nossos números, não os do artigo. Além disso,
  os testes, os ótimos do TSPLIB e a auditoria independente.
- *Vocês copiaram o código dos autores?* Não. Ele foi lido para responder o que o artigo não define e
  compilado numa pasta separada para o diagnóstico. A licença (GPL) e a própria proposta do trabalho
  pediam implementação própria.
- *O 3-opt de vocês é igual ao deles?* A estrutura é a mesma, o código não. A comparação com o código
  dos autores mostra que, com 3-opt, os resultados coincidem.
- *Por que usar a mesma semente nas três configurações?* Para as configurações enfrentarem os mesmos
  sorteios iniciais; a diferença no resultado fica por conta do método.
- *Qual foi o papel da IA?* Escreveu o código e os documentos a pedido da equipe. A equipe decidiu o
  recorte e cada ponto em aberto (D1 a D4, L16, L28). A validação está descrita na seção 1 do notebook.

### Parte 5: Resultados (Anthony)

#### O que contar, nesta ordem

Esta é a parte principal da defesa.

1. Qualidade em 1000 iterações (Tab. 5 e 6): igualamos ou superamos o artigo, mas a métrica satura.
2. Iterações até o ótimo (Tab. 4): a grande divergência, de 150 a 260 vezes.
3. O diagnóstico: o código dos autores dá os nossos números. A Tab. 4 não é reproduzível.
4. A alegação central (Tab. 1 e 2): o greedy–Lévy é mais rápido que o Max-Min em eil101 e ch150.
5. A ablação: o ganho vem do ε, não do Lévy.
6. O que concluímos, o que não concluímos e a leitura crítica do artigo.

#### O que dominar a fundo

- Tab. 5 e 6: nosso greedy–Lévy no ótimo em 20/20 trials nas três instâncias, contra 20, 12 e 11
  no artigo. Error% 0,00 contra 0,00 / 0,10 / 0,07. A ordem entre os métodos se mantém (greedy–Lévy à
  frente de PSO–ACO–3Opt e PACO–3Opt). Mas o Max-Min também dá 0,00: com 1000 iterações, todas as
  configurações resolvem as três instâncias, então essa métrica não separa os métodos.
- Tab. 4: médias de 1,5 / 3,95 / 3,4 contra 226 / 813,95 / 894,65. O pior trial nosso fica abaixo do
  melhor trial publicado. Régua: três rodadas dos próprios autores para o greedy–Lévy em ch150 variam
  cerca de 35% entre si (731 / 664 / 895, Tab. 2, 3 e 4); a nossa diferença é de mais de 200 vezes.
  Estranheza na Tab. 4: em eil51, 14 dos 20 trials ficam entre 121 e 142 iterações, um "piso" que nem o
  nosso código nem o dos autores produz.
- Diagnóstico (L15), três hipóteses testadas:
  1. "Iteração" quer dizer outra coisa: descartada. O código dos autores conta igual, e contagens
     alternativas (tours, movimentos do 3-opt) também não batem.
  2. Erro nosso: descartada. O código dos autores dá a mesma distribuição que o nosso.
  3. Busca local mais fraca: com 2-opt as iterações sobem para dezenas ou centenas, mas sem padrão
     estável, e o greedy–Lévy fica pior que o Max-Min em ch150. Sem busca local, quase nenhum trial
     chega ao ótimo. Nenhuma variante reproduz a Tab. 4.

  O que sobra não dá para verificar: outra versão do código, opções de execução diferentes (o artigo
  promete os scripts de execução, mas eles não estão no repositório) ou outra forma de contar.
- Tab. 1 e 2: redução de 73% e 75% nas iterações em eil101 e ch150 (p < 0,001 nos três testes);
  23% em eil51, não significativa (p = 0,28). O artigo publica 32,73% em ch150. As porcentagens não são
  comparáveis porque as escalas absolutas são muito diferentes (13,75 → 3,4 aqui; 1087 → 731 lá).
- Como ler os testes: p-valor pequeno (abaixo de 0,05) indica diferença real. Usamos o Mann-Whitney
  como principal porque compara amostras independentes. O artigo aplicou o Wilcoxon, que é para
  amostras pareadas, a trials independentes. Nós podemos usá-lo porque pareamos os trials pela semente.
- Ablação: greedy–Lévy × `greedy_only`, p = 0,47 / 1,0 / 1,0. Com 2-opt, também igual (p = 0,10 /
  1,0 / 0,98).
- Leitura crítica do artigo: fórmulas que se contradizem (parte 3); frases que contradizem as
  fórmulas; Tab. 4 com valores acima das 1000 iterações declaradas; parâmetros ajustados nas mesmas
  instâncias do teste; número de combinações do ajuste (726) que não bate com a grade descrita (1386);
  Wilcoxon em amostras independentes; scripts de execução ausentes.

#### Onde estudar

Artigo: seções *Benchmarks between max–min ACO and greedy–Levy ACO* (Tab. 1 e 2) e *Benchmarks
against the latest TSP solver* (Tab. 4, 5 e 6). Notebook: seções 2, 10, 11, 13 e 14.
`docs/lacunas.md`: L15–L20 e bloco D.

#### Perguntas prováveis

- *Seus resultados são melhores que os do artigo. Isso não é suspeito?* Seria, se viessem só do nosso
  código. Mas o código dos próprios autores, com os parâmetros do artigo, dá os mesmos números. A
  diferença está entre o código publicado e as tabelas publicadas, não na nossa replicação.
- *Então a replicação falhou?* Não. Replicamos o algoritmo e a direção da alegação principal. O que
  não se reproduz é a escala das iterações da Tab. 4, e mostramos que ela não se reproduz nem com o
  código deles. A lauda aceita resultados diferentes quando a diferença é explicada.
- *Por que a qualidade em 1000 iterações não separa os métodos?* Porque, com 3-opt, instâncias de até
  150 cidades são resolvidas em poucas iterações, e todas as configurações chegam ao ótimo muito antes
  de 1000. Quem separa os métodos é o número de iterações até o ótimo.
- *O que vocês concluem sobre a proposta do artigo?* Que o ε-greedy acelera o Max-Min nas instâncias
  em que há o que acelerar, e que o voo de Lévy não acrescenta nada mensurável neste recorte.
- *Por que não testaram instâncias maiores?* Custo, dentro do limite de 4 processos. Seria o próximo
  passo: nas instâncias de 200 a 318 cidades da Tab. 2, as métricas saturariam menos.

## 3. Perguntas que qualquer um pode receber

- *Quão perto vocês chegaram do experimento original?* Use a resposta curta da seção 1.6. Todos
  devem saber dizê-la.
- *Qual foi a maior dificuldade?* O artigo não define vários pontos e se contradiz em outros (a
  fórmula do Lévy é o caso mais grave). Cada ponto virou uma lacuna registrada, resolvida pelo código
  dos autores ou por decisão da equipe.
- *O que fariam com mais tempo?* Rodar instâncias maiores, onde as métricas não saturam; testar a
  versão impressa da Eq. 6 como comparação; tentar contato com os autores sobre a Tab. 4.
- *Como a IA foi usada, e como vocês validaram?* Claude Code, usado por Hugo e Gabriel, escreveu o
  código e os documentos; a equipe tomou as decisões. Validação: testes, ótimos do TSPLIB, auditoria
  independente dos resultados e comparação com o código dos autores. Detalhes na seção 1 do notebook.
- *Por que replicar, se o código dos autores existe?* Replicar é refazer o experimento a partir da
  descrição publicada e ver se as conclusões se sustentam. O código dos autores serviu para resolver o
  que o texto não define e para mostrar que a diferença na Tab. 4 não é nossa.
- *O artigo é confiável?* A direção da alegação principal se confirma. Mas há contradições entre
  texto, fórmulas e código, uma tabela que nem o código deles reproduz e um ganho atribuído ao Lévy que,
  aqui, vem do ε.
- *Qual foi a sua contribuição?* Cada um responde pelo que fez. `[EQUIPE: cada integrante prepara a
  sua resposta]`

## 4. Ligações entre as partes

Frases de passagem para a apresentação não parecer cinco falas soltas:

- 1 → 2 (Lucas → Hugo): "O greedy–Lévy muda só a regra de escolha da formiga. A primeira peça dessa
  regra é o ε-greedy."
- 2 → 3 (Hugo → João): "Em 10% dos passos a formiga ainda vai para a roleta. É aí que entra o voo de
  Lévy."
- 3 → 4 (João → Gabriel): "Com o artigo se contradizendo, precisamos decidir o que implementar.
  Como fizemos isso, e como garantimos que o código está certo."
- 4 → 5 (Gabriel → Anthony): "Com o código validado, inclusive contra o dos autores, o que os
  resultados mostram?"

## 5. Lista de verificação antes da defesa

- [ ] Todos leram a seção 1 inteira e sabem a tabela de números (1.5) e a resposta curta da 1.6.
- [ ] Cada um estudou a sua parte e leu as outras por cima.
- [ ] Cada um sabe responder as perguntas da própria parte sem ler.
- [ ] Ensaio cronometrado: 15 minutos no total, com as passagens da seção 4.
- [ ] Slides prontos. `[EQUIPE: responsável]`
- [ ] Print do CiteScore da revista (bônus). `[EQUIPE: responsável]`
- [ ] Itens de validação da equipe marcados no notebook (seção 1) e "Conferido por" assinado em
      `docs/lacunas.md`.
- [ ] Notebook reexecutado depois da última edição (todas as células em ordem, com saídas salvas).
