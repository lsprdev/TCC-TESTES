# TCC — contexto preparado ou exploração autônoma

Gabriel Lopes Pereira · Sistemas de Informação · IFC Araquari
Projeto e protocolo revisados em **27 de setembro de 2026**.

**Pergunta central:** preparar o contexto melhora os testes ou reduz o esforço, em comparação com deixar o agente procurar as informações no repositório?

Comece por [OBJETIVO_E_FONTES.md](OBJETIVO_E_FONTES.md): ele explica o objetivo, o artefato, as decisões de escopo e o papel de **cada uma das 25 fontes anteriores e das duas novas fontes técnicas**, inclusive as retiradas.

## Recorte atual

| Condição | O agente recebe ou pode consultar |
|---|---|
| **Local (L)** | Arquivo focal e declarações de tipos diretamente necessários à assinatura. |
| **Recuperado (R)** | L + definições de dependências diretas identificadas por análise estática. |
| **Autônomo (A)** | Produção e documentação sanitizadas; o próprio agente escolhe onde ler e buscar. |

A condição autônoma é parte central da comparação. “Autônomo” refere-se à escolha do contexto: todos os braços continuam sujeitos ao mesmo controle de ferramentas e avaliação.

**2 projetos × 6 funções por projeto × 2 agentes × 3 condições × 3 repetições = 216 tentativas de geração.**

- Codex e Claude Code recebem **as mesmas 12 funções** em todas as condições; não se dividem as funções entre os agentes.
- São 18 gerações por função, 108 por projeto e 72 por condição.
- Uma geração pode produzir muitos casos de teste. As execuções posteriores de pytest e dos defeitos selecionados são trabalho adicional, não outras gerações do agente.
- Cada tentativa usa sessão nova e uma entrega, sem execução ou reparo durante a geração. O programa recolhe o teste na resposta final e o avalia depois, em outro ambiente.
- O piloto fica fora das 216 gerações e usa outros alvos. Os números da matriz são escolhas de viabilidade, não uma amostra determinada por poder estatístico.

## O que foi retirado

Saíram a condição mínima C0, a curadoria manual de exemplos da antiga C2, reparos com feedback, busca transitiva e lexical em C3, integração obrigatória de duas ferramentas de mutação e análises estatísticas extensas. C1/C3/C4 foram reformulados como L/R/A: **R não é a antiga C3 apenas renomeada**.

Os tetos anteriores de caracteres e o número fixo de mutantes foram removidos por não terem base empírica suficiente. O piloto definirá orçamento de leitura, tempos e inventário de defeitos; tudo será congelado antes da coleta. Recuperar somente dependências diretas é outra escolha explícita de escopo.

Permanecem execução/aprovação, cobertura focal, detecção de poucas alterações defeituosas previamente validadas e esforço de preparação/geração. As falhas entram nos resultados. Qualidade apenas das saídas aprovadas terá denominadores explícitos para não esconder saídas inutilizáveis.

## Situação e próximos marcos

O instrumento está implementado em [contextlab/](contextlab/README.md), com CLI Python, condições L/R/A, adaptadores para os clientes nativos, avaliação separada e exportação de resultados. Essa pasta inclui dois projetos didáticos e instruções para experimentar o fluxo sem chamadas de IA. A interface real é `contextlab`; os comandos de `experimento.py` no texto são ilustrativos.

**O experimento principal ainda não foi executado.** A demonstração autoral verifica componentes do instrumento. A operação dos clientes reais e do avaliador Docker precisa ser validada no piloto antes da coleta; os exemplos não constituem evidência de desempenho de agentes. A demonstração anterior em `exemplos/loja/` permanece disponível.

1. Validar o fluxo e demonstrar as restrições dos dois agentes na configuração real do piloto.
2. Selecionar projetos e funções elegíveis; congelar revisões e configurações após piloto.
3. Executar a matriz, conservar falhas, analisar e escrever resultados reais.

Django e Sphinx foram candidatos anteriores, não escolhas confirmadas. Os projetos deverão permitir instalação e avaliação local simples. O planejamento organiza etapas e critérios de conclusão; a duração será estimada a partir do piloto. Título, orientadores preservados do modelo anterior e requisitos institucionais ainda devem ser conferidos pelo autor.

## Editar e compilar

No terminal, dentro da pasta:

```bash
make pdf
```

A saída é `TCC-IFC.pdf`; `make clean` remove auxiliares. O Makefile usa `latexmk` do sistema ou a cópia versionada. As dependências locais de compilação foram preservadas. É necessário ter os pacotes do preâmbulo e hifenização em português instalados.

No Overleaf, envie o ZIP da **branch revisada**, selecione `TCC-IFC.tex` como principal e use pdfLaTeX. Sem `latexmk`:

```bash
pdflatex TCC-IFC.tex
bibtex TCC-IFC
pdflatex TCC-IFC.tex
pdflatex TCC-IFC.tex
```

## Organização

| Arquivo | Conteúdo |
|---|---|
| `contextlab/` | Artefato executável, exemplos, testes automatizados e guia de uso |
| `introducao.tex` | Tema, delimitação, problema, justificativa e objetivos |
| `referencial.tex` | Conceitos de contexto, execução, oráculo e qualidade |
| `trabalhos_relacionados.tex` | Seis estudos: abordagem, relação com o TCC, diferenças e quadro comparativo |
| `metodologia.tex` | DSR, matriz, seleção e piloto |
| `artefato.tex` | O programa, L/R/A, recuperação e isolamento |
| `experimentos.tex` | Execução, métricas e análise exploratória |
| `planejamento.tex` | Etapas de execução, critérios de conclusão e limites de interpretação |
| `conclusao.tex` | Expectativas, sem resultados inventados |
| `apendices.tex` | Registro mínimo por tentativa |
| `referencias.bib` | 19 referências ativas, todas citadas |
| `OBJETIVO_E_FONTES.md` | Objetivo direto, justificativas e revisão das 27 fontes |
| `documentacao/REVISAO_PROTOCOLO.md` | Decisões operacionais e pontos a congelar |
| `documentacao/VERIFICACAO_TECNICA.md` | O que foi verificado e o que continua pendente |

O modelo mantém abnTeX2, capítulos separados e citações autor–data do projeto anterior `lsprdev/TCC`. As licenças e dependências de compilação permanecem preservadas em [VENDOR.md](VENDOR.md). A revisão não constitui certificação das normas institucionais.

A bibliografia foi reavaliada por registros editoriais, textos dos autores e documentação oficial. O mapa distingue texto integral, resumo e metadados; **não afirma leitura integral ou reprodução de todos os estudos**. O histórico Git conserva o protocolo anterior; a presente versão o substitui.
