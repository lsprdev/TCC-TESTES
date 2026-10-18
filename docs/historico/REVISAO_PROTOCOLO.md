> Registro histórico de setembro de 2026. O protocolo vigente desde 18/10/2026 prevê **108 gerações, somente Codex e três repetições**; consulte [a revisão atual](../REVISAO_PROTOCOLO_2026-10-18.md) e [STATUS.md](../STATUS.md).

# Protocolo reduzido — decisões e pendências

Versão de 27/09/2026. Substitui a matriz e o fluxo anteriores. É uma especificação: o executor completo ainda será implementado.

## Comparação e matriz

Preparar contexto versus permitir a seleção pelo agente, com contrastes principais **L–A e R–A** dentro de cada agente e função; R–L é complementar. Dois projetos, seis funções por projeto, dois agentes, três condições e três repetições geram **216 tentativas**, não 216 funções independentes. Ambos os agentes trabalham nas mesmas doze funções. O piloto usa alvos externos e não integra esse total.

## Regra mínima de seleção

- **L:** arquivo focal completo + definições de tipos explicitamente referenciados na assinatura e resolvidos em módulos locais. A definição do tipo é extraída como unidade íntegra; não se segue recursivamente sua hierarquia. Referências ambíguas ficam registradas. O conjunto exato de nós sintáticos elegíveis será congelado no piloto.
- **R:** preservar L; localizar referências no corpo da função; resolver nomes locais e imports explícitos com aliases; acrescentar definições diretas de funções, classes ou constantes que possam ser extraídas sem executar o projeto. Não seguir dependências das definições adicionadas. Ordenar por caminho e linha, deduplicar e incluir trechos inteiros; se um não cabe, registrar omissão e continuar. Se nada novo for encontrado, registrar **R = L**, sem fabricar diferença.
- **A:** disponibilizar produção e documentação sanitizadas para o agente selecionar leituras e buscas. O agente não recebe todo o repositório automaticamente na janela do modelo. Registrar conteúdo efetivamente entregue pelas ferramentas.

L/R entram integralmente no contexto inicial. A começa apenas com o enunciado comum e o identificador do alvo, e recebe código conforme suas consultas. Os pacotes L/R também podem ser relidos pelas ferramentas.

Uma dependência pode ser uma aresta em um grafo dirigido, mas não há busca transitiva, embeddings ou banco de grafos. A condição R é uma regra de escopo, não um algoritmo cuja superioridade foi demonstrada. Comparar os braços não isola o efeito da quantidade de texto.

## Mesmos controles de geração

O enunciado identifica alvo/import, linguagem, executor, formato e restrições. As condições não incluem resultados esperados prontos. Todos os testes existentes, históricos, instruções locais dos agentes, saídas prévias e documentação que reproduza testes reservados ficam excluídos. Registrar a lista de exclusões e os hashes.

Os dois agentes recebem ferramentas equivalentes de listagem, leitura e busca, confinadas à área permitida. Não há execução do projeto, testes, shell geral, busca externa ou consulta ao avaliador. O agente devolve o teste na resposta final; o orquestrador o grava. A extração deve seguir uma regra sintática congelada, sem alterar o conteúdo do teste, consertar imports ou escolher entre várias respostas após avaliá-las.

O cliente pode estar dentro ou fora do contêiner, desde que todos os acessos sejam mediados. Um contêiner somente leitura não impede a execução de código legível. Configurações documentadas de CLI são candidatas e dependem de validação prática; ver [mapa de fontes](OBJETIVO_E_FONTES.md). O estudo é de autonomia de seleção de contexto, não de uma CLI irrestrita de uso cotidiano.

Sessão nova é histórico novo, não conta nova. Credenciais ficam fora dos materiais de contexto; sua persistência é separada do estado de conversa. Os modos de autenticação, limites de uso e telemetria serão registrados no piloto.

## Parâmetros a congelar antes da coleta

| Parâmetro | Como justificar a decisão |
|---|---|
| Dois projetos e 12 funções | Elegibilidade, instalação local, comportamento verificável, diversidade de dependências e viabilidade. Registrar critérios e seleção intencional. |
| Três repetições | Compromisso para observar variação dentro da janela disponível, sem alegar poder estatístico ou suficiência universal. |
| Expansão direta em R | Redução de implementação e regras auditáveis; sem alegação de profundidade ótima. |
| Orçamento de leitura B | Medir tamanhos; acomodar L completo; reservar instruções e saída nas configurações dos dois agentes; validar custo no piloto. |
| Contagem e bloqueio de B | Mesma regra de caracteres de material inicial e de todas as respostas de listagem/busca/leitura, inclusive repetidas, para todos os braços; registrar contadores, tentativas recusadas e tokens reais. |
| Tempo e passos de geração | Medir custo do fluxo e respeitar recursos disponíveis; fixar antes da matriz. |
| Defeitos por função | Pequeno inventário validado com testemunho independente; mesmo inventário em todos os braços; nenhum número atribuído à literatura. |
| Retentativa por infraestrutura | Distinguir falha externa de saída inválida; preservar tentativas e limites; não regenerar até aprovar. |

O orçamento B não deve ser adaptado durante a coleta para favorecer um braço. Não truncar o arquivo focal. Se L não couber, revisar a seleção/configuração antes do congelamento. Em A, orçamento de leitura limita material entregue, e não o tamanho do repositório exposto. Mesmo texto não implica mesmos tokens nos dois agentes.

## Avaliação e denominadores

Avaliar a entrega, sem reparo, em ambiente separado com o projeto completo e dependências fixadas. Suítes existentes validam o ambiente e os defeitos, mas não se somam à suíte gerada nas métricas.

1. Registrar entrega, coleta, erros de preparação, execução, asserções e testes ignorados.
2. Aprovação exige testes ativos que exercitem o alvo e atendam ao contrato, sem mock da própria função ou alteração da produção. Passar na referência não prova correção do oráculo; falhas suspeitas exigem triagem.
3. Medir cobertura de linhas e ramos **da função**, com mapeamento validado; percentual geral do arquivo não substitui esse cálculo. Excluir definições/corpos aninhados fora do alvo e não contar mera importação como execução do corpo. Sem ramos ou sem suíte aprovada: não aplicável na dimensão correspondente.
4. Avaliar uma alteração defeituosa por vez; exigir testemunho prévio que distingue original/alterado. Timeout não é detecção automática; inventário sem item elegível é não aplicável.
5. Relatar todas as tentativas: planejadas, observáveis, inválidas e ausentes por infraestrutura. Mostrar qualidade condicionada à aprovação com denominador; mostrar também produção de testes que detectam cada defeito sobre todas as gerações observáveis. Isso evita esconder as gerações inutilizáveis.
6. Comparar por função dentro do agente/projeto; dar pesos iguais às funções na síntese, sem tratar 216 linhas como 216 alvos independentes. Não exigir significância ou modelos estatísticos complexos.

Registrar tempos de preparação, geração e avaliação separadamente, inclusive construção/reutilização do recuperador. Tokens ausentes não são zero; assinatura não é uma cobrança fictícia de API. A análise pode encontrar resultados mistos ou insuficientes.

## Saída do piloto e planejamento

O piloto deve demonstrar o fluxo nos dois agentes e nas três condições, inclusive recusas de acesso proibido e registro de falhas. Fixar versões, configurações, manifesto, limites, extração da resposta e inventário antes da coleta. Sem controle equivalente das ferramentas ou métricas confiáveis, a coleta não está pronta.

O planejamento é organizado por etapas e critérios de conclusão. A duração deverá ser estimada com medidas reais do piloto. Se houver bloqueio, renegociar o recorte antes da coleta, preservando comparação pareada e a condição autônoma. Não há redução automática da matriz.

