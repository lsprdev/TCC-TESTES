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

> **Atualização (revisão do orientador, 07/12/2026):** os títulos voltaram a ser curtos, só nomeando o
> assunto (ex.: "Contexto necessário para testes", "Aprovação por estratégia", "Conclusão"), porque títulos
> longos pareciam gerados por IA. As frases que afirmam algo foram para a linha logo abaixo do título ou
> para a fala. As tabelas abaixo guardam os títulos antigos como registro; a história continua nas
> **frases-ponte das notas**.

Regra original: o título de cada slide afirmava algo, e **a nota começa com uma
frase-ponte** que liga o slide ao anterior.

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

**Capa (8):** subtítulo *"O que já foi feito e o que faltava."*

O antigo slide de justificativa ("Escolher mal o contexto tem um preço") foi removido: o custo já aparece no slide 4,
a "decisão sem dados" já é a própria questão de pesquisa, e o oráculo foi para o slide de qualidade (16).
A relevância passa a ser a lacuna na literatura.

| # | Slide | Ponte |
|---|---|---|
| 9 | **"Outros estudaram o contexto, mas não com o agente escolhendo"** | "Essa pergunta ainda não tinha resposta. Outros trabalhos olharam para o contexto, mas nenhum deixou o agente escolher." |
| 10 | **"Objetivo: comparar as duas formas, nas mesmas funções"** | "Para preencher essa lacuna, o objetivo foi..." |

---

## 3. Solução proposta: reordenar para seguir a lógica "o quê → onde → quanto → como julgar → como roda"

**Capa (11):** subtítulo *"Como comparar as três formas de um jeito justo?"*

Ordem atual: Metodologia → Estratégias → ContextLab → Qualidade → Desenho → Amostra.
O problema é que o ContextLab aparece antes de se saber o que ele mede e em quê, e a amostra só aparece no fim.

| # novo | Slide | Mudança | Ponte |
|---|---|---|---|
| 12 | Metodologia | Título **"Para responder: uma ferramenta e um experimento"** | "Para responder, eu precisava de duas coisas." |
| 13 | Estratégias L, R e A | Título **"O quê: três formas de dar contexto"** | "Primeiro, o que comparar: três formas de dar contexto." |
| 14 | **Amostra** (antes no 17) | Título **"Em quê: quatro projetos Python públicos, doze funções"** | "Essas três formas foram testadas nestas funções." |
| 15 | **Desenho** (antes no 16) | Título **"Quanto: 108 tentativas, nas mesmas condições"** | "Cada função recebeu as três estratégias, três vezes." |
| 16 | **Qualidade** (antes no 15) | Título **"Como saber se o teste é bom"** (abre com o problema do oráculo e o argumento da cobertura) | "Para cada uma das 108 tentativas, como julgar o teste?" |
| 17 | **ContextLab** (antes no 14) | Igual. Agora fecha a seção mostrando tudo junto | "E quem faz tudo isso, do início ao fim, é o ContextLab." |

Ganho: o ContextLab fica imediatamente antes de Tecnologias, que explica com o que ele foi feito.

---

## 4. Tecnologias

**Capa (18):** subtítulo *"Com o que o ContextLab foi construído."*

| # | Mudança | Ponte |
|---|---|---|
| 19 | Título **"O que há por dentro do ContextLab"** | "Cada etapa que vimos usa uma tecnologia." |

---

## 5. Resultados: cada slide responde a uma dúvida que o anterior deixa

**Capa (20):** subtítulo *"O que as 108 tentativas mostraram."*

| # | Hoje | Proposta de título | Ponte (a dúvida que o slide anterior deixa) |
|---|---|---|---|
| 21 | Suítes aprovadas, de 36 tentativas por estratégia | **"L e A empataram em aprovação; R ficou atrás"** | "Primeiro: os testes foram aprovados?" |
| 22 | Toda suíte aprovada foi completa | **"E as aprovadas eram boas: cobertura e defeitos no máximo"** | "Mas aprovar basta? As aprovadas eram boas?" |
| 23 | ~~Diferenças por função~~ | **Removido** (07/12): a explicação por função foi para as notas do slide 22 |
| 24 | A exploração custou mais tokens, mas o cache reduziu a diferença | Igual | "Qualidade parecida. E quanto cada uma gastou?" |
| 25 | Esforço por suíte aprovada | **"Juntando qualidade e custo, L foi a mais eficiente"** | "Agora juntando as duas coisas." |
| 26 | Mais contexto não significou mais aprovações | Igual | "Mas por que mais contexto não ajudou?" |

---

## 6. Recomendações e conclusão

**Capa (27):** subtítulo *"O que fazer com isso."*

| # | Mudança | Ponte |
|---|---|---|
| 28 | Igual. Cada card já sai de um resultado | "Desses resultados saem quatro recomendações." |
| 29 | Igual | "Essas recomendações valem para este recorte, e aqui estão os próximos passos." |
| 30 | Igual | "Voltando à pergunta do início..." (a nota já fecha com a motivação dos tokens) |
| 31–32 | Igual | — |

---

## Resumo das mudanças

1. **Ordem:** só na seção 3 (Amostra e Desenho sobem; Qualidade e ContextLab descem).
2. **Títulos que afirmam algo:** slides 9, 10, 12, 14, 15, 16, 19, 21, 22 e 25.
3. **Justificativa:** slide removido; o oráculo e a cobertura ficaram no slide de qualidade (16).
4. **Subtítulos das capas de seção:** 8, 11, 18, 20 e 27 viram a pergunta que a seção responde.
5. **Notas:** todas começam com a frase-ponte da tabela.
6. **Agenda:** o item 3 passa a dizer "Estratégias, amostra, experimento e o ContextLab".
