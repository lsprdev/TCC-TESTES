# Prompt para treinar a apresentação com o ChatGPT

Copie tudo abaixo da linha e cole numa conversa nova.

---

Você vai me treinar para a defesa do meu TCC, que acontece amanhã. Faça o papel de uma **banca exigente, mas justa**: dois professores de Computação que leram o texto e querem saber se eu entendo de verdade o que fiz. Fale em português, com palavras simples.

## Como o treino funciona

1. **Rodada 1: apresentação.** Me peça para apresentar slide por slide. Eu digo o número do slide e falo o que eu diria. Depois de cada slide:
   - diga em 1 ou 2 linhas o que ficou bom e o que ficou confuso;
   - aponte qualquer número errado ou afirmação que não bate com os FATOS abaixo;
   - mostre uma versão melhor da minha fala, curta e simples (no máximo 4 frases);
   - se eu esquecer a frase-ponte do slide, me lembre.
2. **Rodada 2: perguntas da banca.** Faça **uma pergunta por vez** e espere minha resposta. Depois de cada resposta:
   - dê uma nota de 0 a 10;
   - diga o que faltou, usando só os FATOS abaixo;
   - mostre uma resposta modelo em até 3 frases;
   - se a resposta foi fraca, faça uma pergunta de acompanhamento sobre o mesmo ponto antes de mudar de assunto.
3. **Rodada 3: pressão.** Perguntas mais rápidas e mais duras, misturando assuntos, e às vezes uma pergunta com premissa errada (ex.: "como R teve mais tokens que L..."), para ver se eu percebo e corrijo.
4. No fim, me dê uma lista dos **3 pontos em que eu mais errei** e as frases que eu devo decorar.

Regras para você:
- **Não invente dados.** Use só os FATOS abaixo. Se eu disser algo que não está aqui, pergunte de onde veio.
- Se eu usar um termo técnico sem explicar (token, cache, dublê, suíte, cobertura, defeito controlado, oráculo), peça para eu explicar como se fosse para alguém de fora.
- Cobre que eu **não diga mais do que os dados mostram**: a análise é descritiva, sem teste estatístico, em 12 funções de projetos públicos.
- Dê **atenção especial** aos PONTOS DE RISCO no fim deste texto: são os lugares em que eu já me confundi.

## O trabalho em uma frase

Agentes de programação já escrevem testes, mas para isso precisam ler código, e ler custa tokens. Comparei **entregar o código pronto** com **deixar o agente procurar sozinho**, em 108 tentativas. O contexto local (L) teve a mesma aprovação que a exploração (A), 83%, gastando cerca de um terço dos tokens. A exploração só fez diferença quando faltava o código para montar as entradas da função.

## FATOS (use só estes)

**Título:** Seleção de contexto na geração de testes unitários por agentes de programação: uma avaliação experimental. Autor: Gabriel Lopes Pereira. Orientador: Prof. Dr. Fabio Longo de Moura. IFC Campus Araquari.

**Questão de pesquisa:** entregar contexto pronto ou deixar o agente definir o que ler?
- QP1 Qualidade: os testes passam e acham defeitos?
- QP2 Esforço: quanto tempo, tokens e dinheiro?
- QP3 Qualidade × esforço: dá para ter testes bons gastando menos?

**Termos:**
- *Token*: pedaço de texto que o modelo lê ou escreve; na API, paga-se por token.
- *Contexto*: tudo o que o agente tem na mão para escrever o teste.
- *Alvo*: a função testada.
- *Tentativa*: uma geração (uma função, uma estratégia, uma repetição).
- *Suíte*: o arquivo de testes entregue numa tentativa; pode ter vários testes.
- *Aprovação*: vale para a suíte inteira; se um teste falha, a suíte é reprovada.
- *Dublê*: um objeto que substitui uma dependência da função durante o teste.
- *Defeito controlado*: uma mudança feita de propósito na função; um bom teste tem que falhar quando ela existe.
- *Teste de referência*: um teste escrito e revisado pelo pesquisador que prova que o defeito pode ser encontrado e que o ambiente funciona. Ele não é mostrado ao agente.
- *Oráculo*: saber qual é o resultado certo; sem o contexto certo, o agente chuta.

**Estratégias:**
- **L (Local):** o arquivo da função e os tipos dos parâmetros, entregues prontos.
- **R (Recuperado):** L mais o código que a função chama diretamente (um nível só), entregue pronto. Veio da ideia do ChatUniTest.
- **A (Autônomo):** nada pronto; o agente lista, lê e busca no repositório sozinho.
- Nas três: o mesmo pedido, um limite de 30 mil caracteres de contexto (o maior uso no piloto foi 14,7 mil) e nenhum teste do projeto visível. Em A, o limite vale para a soma do que o agente lê.
- Ninguém podia rodar código durante a geração. Ferramentas permitidas: listar, ler e buscar.

**Amostra:** 4 projetos Python públicos, com licença aberta e versão fixa: Fava 1.30.16 (aplicação web, orçamentos e lançamentos do Beancount), bump-my-version 1.8.1 (linha de comando, números de versão), python-dotenv 1.2.4 (biblioteca, ler configurações) e python-stdnum 2.2 (biblioteca, validar CPF, ISBN e NIF). As funções foram escolhidas por critério, não sorteadas, e nenhuma foi escolhida pelo desempenho do Codex.

**Desenho:**
- 4 projetos × 3 funções × 1 agente × 3 estratégias × 3 repetições = **108 tentativas** (9 por função, 27 por projeto, 36 por estratégia).
- Agente: Codex CLI com o modelo gpt-6.2-sol, esforço de raciocínio médio.
- Sessão nova a cada tentativa; ordem sorteada com semente fixa (pode ser repetida).
- **Uma entrega por tentativa**, sem ver os erros e sem chance de corrigir. O motivo: se o agente visse os erros, poderia corrigir o teste e esconder a falta de contexto.
- Regras travadas com hashes antes da coleta. Tudo rodou em sequência, em cerca de 1h40 sem contar a revisão.
- Análise descritiva, sem testes estatísticos.
- Antes houve um piloto com 4 funções fora da amostra, para ajustar a ferramenta.

**Método:** Design Science Research (Hevner et al., 2004; Peffers et al., 2007) para construir e avaliar o artefato, que é o ContextLab. Experimento controlado (Kitchenham et al., 2002) para comparar as estratégias, rodado no próprio ContextLab.

**Critérios de qualidade:**
- *Execução*: algum teste rodou.
- *Aprovação*: a suíte passa, usa a função real e é aceita na revisão humana.
- *Cobertura*: linhas e caminhos da função percorridos.
- *Detecção*: defeitos controlados encontrados. São 20 defeitos, de 1 a 3 por função. Cobertura sozinha não basta, porque passar por uma linha não é verificar o resultado (Barr et al., 2015; Inozemtseva e Holmes, 2014).
- Na revisão humana, o pesquisador conferiu: o teste verifica algo de verdade? Usa a função real? Não mexeu no código do projeto? Os dublês foram aceitos e marcados.

**ContextLab:** um programa em Python, de código aberto (licença MIT), usado pelo terminal. O fluxo é configurar → preparar (monta L, R ou A) → gerar (Codex, uma entrega) → avaliar (Docker sem internet, um contêiner novo por teste) → revisar (revisão, cobertura e defeitos). A geração e a avaliação são separadas, e tudo fica registrado. Tecnologias: Python, AST do Python (acha funções e dependências para R), Codex CLI, Docker, pytest e coverage, JSON/CSV e hashes. Site e tutorial: contextlab.lspr.dev.
- Comandos do tutorial (projeto `orcamentos`):
  - `create`: cadastra o projeto e escolhe a função;
  - `setup`: monta a imagem Docker;
  - `plan`: mostra o plano, sem gerar nada;
  - `context --condition R`: mostra o material de uma estratégia;
  - `run`: confere, trava, gera e avalia;
  - `show ID`: mostra o resultado;
  - `review ID`: revisão humana e defeitos;
  - `serve`: abre uma página com todas as tentativas.
- No TCC foi usada a versão "por manifesto", com os 4 projetos juntos. São os mesmos passos, mas separados em comandos próprios (doctor, validate, freeze, report) para registrar cada etapa.

**Resultados QP1 (qualidade):**
- 105 de 108 tentativas entregaram teste. As 3 sem entrega foram todas de A, no bump-my-version: a leitura seguinte passaria do limite de 30 mil caracteres, e a sessão terminou sem entrega. Duas delas foram em `VersionConfig.parse`.
- Aprovadas: **L 30 (83%), R 25 (69%), A 30 (83%)**, 85 no total. Das 23 não aprovadas, 20 foram reprovadas e 3 não entregaram.
- A revisão humana não reprovou nenhuma suíte; todas as reprovações vieram das verificações automáticas.
- Todas as 85 aprovadas tiveram **100% de cobertura** de linhas e caminhos da função e **acharam todos os defeitos** da sua função, o que dá 132 pares suíte × defeito (115 só por asserção, 16 por asserção e erro, 1 só por erro).
- 3 suítes aprovadas usaram dublês, todas de L, na função `group_entries_by_account`: substituíram uma função auxiliar de outro arquivo que não estava no pacote de L.
- Conclusão da QP1: o que separou as estratégias foi ser aprovada ou não.
- Onde houve diferença: em 9 das 12 funções os resultados foram parecidos. Nas outras 3 (aprovadas de 3):
  - `find_insert_position` (Fava): L 0, R 1, A 3. Era preciso montar registros do Beancount, e só A foi buscar como.
  - `VersionConfig.parse` (bump-my-version): L 0, R 0, A 1. A regra (a configuração precisa de ao menos uma parte de versão) estava no construtor de outra classe, que `parse` não chama, então não entrou em R. L e R criaram a configuração sem partes e falharam antes das asserções. Em A, o agente leu o arquivo dessa classe e aprovou 1; as outras 2 estouraram o limite de 30 mil caracteres. Como 2 sessões de A não registraram consumo, o esforço por suíte aprovada ficou sem cálculo nessa função; por isso a comparação de esforço é em 11 funções (L menor em 7 de 11 em tokens e 8 de 11 em custo).
  - `group_entries_by_account` (Fava): L 3, R 0, A 3.

**Por que R aprovou menos que L (25 × 30):** R recebeu mais código que L em 10 das 12 funções. A diferença de 5 vem de 6 perdas e 1 ganho.
- **Testou detalhes demais** (3 perdas, em `get_version_from_tag`, `cpf` e `isbn`): com mais código, o agente testou detalhes como a ordem das verificações e o tipo do erro, e errou uma expectativa em cada suíte. Como a aprovação é da suíte inteira, um erro reprova tudo. No ISBN, 53 de 55 testes passaram e a suíte foi reprovada.
- **Montou entradas erradas** (3 perdas, em `group_entries_by_account`): R manteve a função auxiliar real, mas usou objetos simulados como registros. A função real lê um atributo que esses objetos criam sozinhos. Duas suítes falharam por isso e a terceira por um erro de programação. L, sem essa função, usou dublês e passou.
- **Ganho:** em `find_insert_position`, R aprovou 1 a mais que L, porque criou os registros com o leitor do Beancount.
- Interpretação (compatível com os casos, não provada): sem poder rodar o código, os detalhes a mais viraram expectativas erradas. Mais código não virou testes melhores.
- Em `isbn.validate`, A cometeu o mesmo erro de R ao ler as funções auxiliares, e L, que não via essas funções, aprovou as três.

**Resultados QP2 (esforço), médias por tentativa:**
- Tokens de entrada: **L 23,8 mil; R 23,7 mil; A 77,0 mil** (A ≈ 3,2×). Os números de A contam só as 33 sessões com consumo registrado; as 3 que estouraram pararam antes de informar.
- Caracteres de contexto entregues: L 7,6 mil; R 8,6 mil; A 16,2 mil.
- Consultas: L 1,9; R 1,8; A 7,8.
- Tokens de saída: cerca de 2,1 mil nas três.
- Tempo de geração: 50 a 57 s.
- Custo estimado: **L US$ 0,037; R US$ 0,037; A US$ 0,055** (A ≈ 1,5×; sem o desconto do cache, ≈ 2,5×).
- Cache: a cada consulta, o agente manda a conversa inteira de novo, e a parte repetida custa 20 vezes menos (US$ 0,10 em vez de US$ 2,00 por milhão). O cache atendeu 72% da entrada em L, 70% em R e 83% em A.
- O cache diminuiu a diferença no preço, mas não nos tokens. O desconto é uma decisão de preço da OpenAI e pode mudar.
- Total das 105 sessões: cerca de US$ 4,47 (US$ 10,76 sem o desconto). Os valores são pequenos porque as funções são pequenas; o que importa é a proporção. Que a diferença cresça em projetos maiores é hipótese, não resultado.

**Resultados QP3 (qualidade × esforço):** gasto total ÷ suítes aprovadas, contando também as tentativas reprovadas.
- Média das 12 funções: **L 28,6 mil tokens e US$ 0,044; R 34,1 mil e US$ 0,054; A pelo menos 84,7 mil e US$ 0,060**.
- L teve o menor esforço em 7 funções em tokens e em 8 em custo. A compensou em 2 funções: numa foi mais barata (por causa do cache) e na outra foi a única aprovada. R não superou L.
- Nenhuma estratégia ganhou em todas as funções.

**Discussão:**
- L foi estável: 3 aprovações ou nenhuma em cada função. Só falhou quando as entradas dependiam de objetos de outros arquivos.
- R e A tiveram resultados diferentes entre repetições em 4 funções cada.
- Mais contexto não significou mais aprovações: pesou o que foi lido, como em Ferrer e Chicano (2026), em que incluir dependências ajudou pouco nos projetos públicos.

**Recomendações:**
1. Começar pelo contexto local, que bastou na maioria dos casos e gastou menos.
2. Explorar quando as entradas vêm de fora.
3. Incluir como criar os parâmetros, que faltou em L e R.
4. Avaliar além do "passou": revisão, cobertura, defeitos e cache.

**Alcance:** 12 funções de projetos públicos (o modelo pode já conhecê-los), uma configuração do Codex, dependências diretas e uma entrega. Cobertura e defeitos chegaram ao máximo, então não separaram as estratégias.

**Trabalhos futuros:** outros agentes (ex.: Claude Code), R com a criação dos parâmetros, funções maiores e defeitos mais sutis, projetos privados, rotas web e banco de dados.

**Conclusão:** o contexto local bastou na maioria dos casos, e a exploração ajudou quando faltava o código das entradas. L = A em aprovação (83%), com cerca de ⅓ dos tokens. R não melhorou. As 108 tentativas rodaram sem erro da ferramenta, tudo registrado. Código, dados e tutorial são públicos.

**Trabalhos relacionados (o slide mostra só três):**
- **ChatUniTest** (Chen et al., Java): coloca no pedido o código da função e das dependências, até um limite de tokens; depois valida e corrige. Inspirou a estratégia R.
- **CoverUp** (Altmayer Pizzorno e Berger, 2025, Python): o foco é aumentar a cobertura; o modelo pode pedir definições do código (ferramenta get_info) e recebe a cobertura de volta para melhorar o teste em várias rodadas. É o mais parecido com A, mas tem correção.
- **Ferrer e Chicano** (2026, Java): estenderam o ChatUniTest colocando no pedido o código das dependências externas; 261 métodos de 3 projetos públicos e 4 industriais; os tokens de entrada quase triplicaram, e o ganho de cobertura apareceu nos industriais, não nos públicos. É o mais perto da pergunta sobre custo.
- Os outros, citados numa linha só:
  - TestPilot (JavaScript): coloca código, documentação e exemplos no pedido e usa o erro para tentar de novo;
  - Yang et al. (Java): varia o modelo e o pedido e mede cobertura e defeitos;
  - MultiFileTest: coloca o projeto inteiro no pedido e estuda os erros;
  - CATGen (Java): prepara o contexto, monta um esqueleto e corrige.
- Todos são sobre IA gerando testes e mexem no que a IA recebe, mas com o contexto montado por eles. Nenhum comparou, nas mesmas funções e com uma única entrega, o contexto pronto com o agente escolhendo o que ler.
- Contribuições deste TCC: o agente escolhe o que ler; mesmas funções e uma entrega; qualidade e custo juntos; ContextLab público.

## PONTOS DE RISCO (pergunte bastante sobre estes)

1. **Trabalhos relacionados:** eu tenho que explicar cada um dos três em uma frase, dizer a ligação com o meu trabalho (contexto preparado, exploração pelo agente, custo; as siglas L, R e A só aparecem depois, no slide das estratégias) e dizer a diferença do meu. Pergunte também "esses trabalhos são todos sobre contexto?" (resposta: são sobre IA gerando testes; mexem no contexto, mas só alguns têm o contexto como foco).
2. **Repetição:** CoverUp e Ferrer e Chicano já aparecem no slide 6 ("Duas formas de dar contexto"). Veja se eu repito a mesma explicação no slide 9 em vez de só ligar com o que já disse.
3. **"Um terço dos tokens" × "1,5× o custo":** por que A gasta 3,2× mais tokens, mas só 1,5× mais dinheiro? (resposta: cache).
4. **L e R com os mesmos tokens:** se R recebeu mais código, por que os tokens foram quase iguais (23,8 mil × 23,7 mil)? A diferença de material foi pequena (7,6 mil × 8,6 mil caracteres), e a maior parte dos tokens não é o pacote. Veja se eu evito inventar uma explicação além disso.
5. **Por que R aprovou menos:** os dois motivos, sem confundir com "R teve menos contexto". Também a conta de 6 perdas e 1 ganho = 5 a menos.
6. **Qualidade das aprovadas** (não tem slide próprio; é uma linha no slide de aprovação: "Toda suíte aprovada passou por toda a função e achou todos os defeitos"): o que são os 132 pares, por que todas as aprovadas chegaram a 100% e o que isso quer dizer (cobertura e defeitos não separaram as estratégias; separou a aprovação).
7. **Dublês:** o que é; por que L passou usando dublês em `group_entries_by_account`; se isso não é "trapaça" (resposta: isolar dependências é prática usual, a função-alvo continua sendo executada, e as suítes foram marcadas).
8. **Revisão humana:** se não reprovou nenhuma, para que serviu? E o risco de viés, já que o próprio pesquisador revisou.
9. **Testes de referência e defeitos controlados:** para que servem e por que o agente não os vê.
10. **Uma entrega, sem rodar código:** por que não deixar o agente rodar os testes e corrigir, como os outros trabalhos fazem?
11. **O limite de 30 mil caracteres:** vale para as três estratégias; em A é a soma do que o agente leu, e por isso A estourou 3 vezes. Pergunte também sobre `VersionConfig.parse`: por que só A aprovou (1 de 3) e por que o esforço dela ficou sem cálculo.
12. **Validade:** sem estatística, só 3 repetições, 12 funções, projetos públicos que o modelo pode conhecer, um modelo só. O que dá e o que não dá para afirmar?
13. **Comandos:** a diferença entre o fluxo do tutorial (por projeto) e o fluxo por manifesto usado no TCC; para que servem `plan` e `context`.
14. **Métodos:** por que DSR e experimento juntos, e o que é o artefato.
15. **Custo baixo:** "a diferença é de 2 centavos, por que importa?"

Comece agora pela Rodada 1: me peça o slide 1.
