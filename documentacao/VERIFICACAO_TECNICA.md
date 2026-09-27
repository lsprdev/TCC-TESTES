# Estado da verificação técnica

Revisão: 27/09/2026.

## Verificado nesta revisão

- Metadados e conteúdo pertinente das fontes conforme os graus de acesso descritos em [OBJETIVO_E_FONTES.md](../OBJETIVO_E_FONTES.md).
- Existência das opções documentadas de integração das CLIs; isso é verificação documental.
- Consistência da matriz: 2 × 6 × 2 × 3 × 3 = 216 gerações, com as mesmas funções em todos os braços.
- PDF compilado com pdfLaTeX/BibTeX/latexmk e hifenização em português: 24 páginas. Log final sem avisos de referências indefinidas, caixas excedidas ou erros de compilação.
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
