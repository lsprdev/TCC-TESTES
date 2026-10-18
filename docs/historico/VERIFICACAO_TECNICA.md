> Registro histórico de setembro de 2026. O protocolo vigente desde 18/10/2026 prevê **108 gerações, somente Codex e três repetições**; consulte [a revisão atual](../REVISAO_PROTOCOLO_2026-10-18.md) e [STATUS.md](../STATUS.md).

# Estado da verificação técnica

Revisão: 27/09/2026.

## Verificado nesta revisão

- Metadados e conteúdo pertinente das fontes conforme os graus de acesso descritos em [OBJETIVO_E_FONTES.md](OBJETIVO_E_FONTES.md).
- Existência das opções documentadas de integração das CLIs; isso é verificação documental.
- Consistência da matriz: 2 × 6 × 2 × 3 × 3 = 216 gerações, com as mesmas funções em todos os braços.
- PDF compilado com pdfLaTeX/BibTeX/latexmk e hifenização em português: 26 páginas. Log final sem avisos de referências indefinidas, caixas excedidas ou erros de compilação.
- As 19 entradas ativas estão citadas e as 27 fontes auditadas possuem seção no mapa.
- Revisão visual página a página do PDF final e conferência das tabelas, sumário e referências.
- `git diff --check` sem erros de whitespace. A demonstração Python não foi modificada; não foram criados testes que simulem resultados dos agentes.

## Não demonstrado ainda

- Não há implementação completa do executor experimental nem 216 resultados reais.
- As CLIs destinadas ao experimento não foram localizadas pelos comandos `command -v codex` e `command -v claude` neste ambiente de revisão. Não houve login, geração por esses clientes ou teste operacional das restrições propostas.
- Não foram validadas instalação, funções e avaliações dos dois projetos principais. Os snapshots antigos de Django/Sphinx existem, mas são candidatos anteriores.
- Orçamento de contexto, limites de duração, retentativas e inventário de defeitos dependem do piloto.

## Demonstração anterior preservada

`exemplos/loja/` é um exemplo autoral sem agentes. Seu README e JSON identificam a execução anteriormente registrada e seus limites. Ela não mede as condições L/R/A e não substitui o piloto. O código da demonstração não foi alterado nesta revisão.

Não confundir um PDF compilável ou uma opção documentada de CLI com uma infraestrutura experimental validada.

## Complemento: trabalhos relacionados

O capítulo `trabalhos_relacionados.tex` apresenta individualmente TestPilot, ChatUniTest, o estudo de Yang et al., CoverUp, MultiFileTest e CATGen: o que fazem, por que se relacionam ao TCC e diferenças de recorte. Inclui quadro comparativo e posicionamento da contribuição. A fundamentação teórica permanece em capítulo separado. Foram reconhecidas as ablações de CoverUp/CATGen sem confundi-las com a comparação L/R/A. A matriz e os controles experimentais permanecem os mesmos.

O planejamento foi organizado por etapas e critérios de conclusão, retirando a data pessoal de entrega e os intervalos de calendário do texto e da documentação de apoio.

