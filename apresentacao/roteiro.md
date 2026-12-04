# Roteiro da apresentação: fio da história

## A história em uma frase

> Agentes já escrevem testes, mas para isso precisam ler código, e ler custa.
> **Entregar o código pronto ou deixar o agente procurar?** Construí uma ferramenta
> para comparar as duas formas de um jeito justo, rodei 108 tentativas e descobri que
> **o contexto local chegou à mesma aprovação gastando um terço dos tokens**.
> A exploração só valeu quando faltava código para montar as entradas.

Cada seção responde a uma pergunta, e a resposta de uma leva à pergunta da próxima:

| Seção | Pergunta que ela responde | Leva para... |
|---|---|---|
| 1. Problema | O que está em jogo? | "Isso importa?" |
| 2. Relevância e objetivos | Por que vale estudar e o que eu me propus? | "Como fazer?" |
| 3. Solução proposta | Como comparar de forma justa? | "Com o que foi construído?" |
| 4. Tecnologias | Com o que o ContextLab foi feito? | "E o que aconteceu?" |
| 5. Resultados | O que as 108 tentativas mostraram? | "O que fazer com isso?" |
| 6. Recomendações e conclusão | O que fazer e qual a resposta? | Volta à pergunta do início |

Regra usada abaixo: **o título de cada slide afirma algo**, e **a nota começa com uma
frase-ponte** que liga o slide ao anterior. Quem só ler os títulos entende a história.

---

## 1. Problema (já aprovado, sem mudança de conteúdo)

| # | Slide | Ponte falada (início da nota) |
|---|---|---|
| 3 | Capa: *Quanto código o agente precisa ler para testar uma função, e quanto isso custa?* | — |
| 4 | E quando os tokens deixarem de ser baratos? | "Comecei com uma pergunta simples sobre custo." |
| 5 | Para testar uma função, o agente precisa de contexto | "Mas o que exatamente o agente lê? É o que chamamos de contexto." |
| 6 | Duas formas de dar contexto ao agente | "E existem duas formas de entregar esse contexto." |
| 7 | Questão de pesquisa | "Então a pergunta do trabalho é..." |

Mudança: só acrescentar as pontes nas notas.

---

## 2. Relevância e objetivos

**Capa (8):** trocar o subtítulo por *"Por que essa escolha importa e o que o trabalho se propôs a fazer."*

| # | Hoje | Proposta | Ponte |
|---|---|---|---|
| 9 | "Por que esse problema importa". Os dois primeiros cards falam de como medir, sem ligar ao contexto | **"Por que a escolha do contexto importa"**: (1) *Saber o resultado certo*: o agente precisa saber o que a função deve devolver (oráculo); sem o contexto certo, ele chuta. (2) *Passar não basta*: cobrir todo o código não garante achar defeitos. (3) *Uma escolha sem dados*: fica igual. | "Essa pergunta importa porque o contexto afeta a qualidade do teste, e não só o custo." |
| 10 | "O que já foi feito e o que faltava" | **"Outros estudaram o contexto, mas não com o agente escolhendo"**. O conteúdo fica igual. | "Outros trabalhos já olharam para o contexto. O que eles não fizeram?" |
| 11 | Objetivos (sem título) | Ganha o título **"Objetivo: comparar as duas formas, nas mesmas funções"**. O conteúdo fica igual. | "Para preencher essa lacuna, o objetivo foi..." |

---

## 3. Solução proposta: reordenar para seguir a lógica "o quê → onde → quanto → como julgar → como roda"

**Capa (12):** subtítulo *"Como comparar as três formas de um jeito justo?"*

Ordem atual: Metodologia → Estratégias → ContextLab → Qualidade → Desenho → Amostra.
O problema é que o ContextLab aparece antes de se saber o que ele mede e em quê, e a amostra só aparece no fim.

| # novo | Slide | Mudança | Ponte |
|---|---|---|---|
| 13 | Metodologia | Título **"Para responder: uma ferramenta e um experimento"** | "Para responder, eu precisava de duas coisas." |
| 14 | Estratégias L, R e A | Título **"O quê: três formas de dar contexto"** | "Primeiro, o que comparar: três formas de dar contexto." |
| 15 | **Amostra** (antes no 18) | Título **"Em quê: quatro projetos Python públicos, doze funções"** | "Essas três formas foram testadas nestas funções." |
| 16 | **Desenho** (antes no 17) | Título **"Quanto: 108 tentativas, nas mesmas condições"** | "Cada função recebeu as três estratégias, três vezes." |
| 17 | **Qualidade** (antes no 16) | Título **"Como saber se o teste é bom"** (retoma o oráculo do slide 9) | "Para cada uma das 108 tentativas, como julgar o teste?" |
| 18 | **ContextLab** (antes no 15) | Igual. Agora fecha a seção mostrando tudo junto | "E quem faz tudo isso, do início ao fim, é o ContextLab." |

Ganho: o ContextLab fica imediatamente antes de Tecnologias, que explica com o que ele foi feito.

---

## 4. Tecnologias

**Capa (19):** subtítulo *"Com o que o ContextLab foi construído."*

| # | Mudança | Ponte |
|---|---|---|
| 20 | Título **"O que há por dentro do ContextLab"** | "Cada etapa que vimos usa uma tecnologia." |

---

## 5. Resultados: cada slide responde a uma dúvida que o anterior deixa

**Capa (21):** subtítulo *"O que as 108 tentativas mostraram."*

| # | Hoje | Proposta de título | Ponte (a dúvida que o slide anterior deixa) |
|---|---|---|---|
| 22 | Suítes aprovadas, de 36 tentativas por estratégia | **"L e A empataram em aprovação; R ficou atrás"** | "Primeiro: os testes foram aprovados?" |
| 23 | Toda suíte aprovada foi completa | **"E as aprovadas eram boas: cobertura e defeitos no máximo"** | "Mas aprovar basta? As aprovadas eram boas?" |
| 24 | As diferenças se concentraram em três funções | Igual | "Se as aprovadas eram todas completas, de onde veio a diferença?" |
| 25 | A exploração custou mais tokens, mas o cache reduziu a diferença | Igual | "Qualidade parecida. E quanto cada uma gastou?" |
| 26 | Esforço por suíte aprovada | **"Juntando qualidade e custo, L foi a mais eficiente"** | "Agora juntando as duas coisas." |
| 27 | Mais contexto não significou mais aprovações | Igual | "Mas por que mais contexto não ajudou?" |

---

## 6. Recomendações e conclusão

**Capa (28):** subtítulo *"O que fazer com isso."*

| # | Mudança | Ponte |
|---|---|---|
| 29 | Igual. Cada card já sai de um resultado | "Desses resultados saem quatro recomendações." |
| 30 | Igual | "Essas recomendações valem para este recorte, e aqui estão os próximos passos." |
| 31 | Igual | "Voltando à pergunta do início..." (a nota já fecha com a motivação dos tokens) |
| 32–33 | Igual | — |

---

## Resumo das mudanças

1. **Ordem:** só na seção 3 (Amostra e Desenho sobem; Qualidade e ContextLab descem).
2. **Títulos que afirmam algo:** slides 10, 11, 13, 15, 16, 17, 20, 22, 23 e 26.
3. **Slide 9:** cards reescritos para ligar oráculo e cobertura ao contexto.
4. **Subtítulos das capas de seção:** 8, 12, 19, 21 e 28 viram a pergunta que a seção responde.
5. **Notas:** todas começam com a frase-ponte da tabela.
6. **Agenda:** o item 3 passa a dizer "Estratégias, amostra, experimento e o ContextLab".
