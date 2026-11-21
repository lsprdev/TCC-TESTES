# OrçaAPI: preparação do segundo exercício

Registro de 02/11/2026. Aplicação autoral em `projects/orcamentos/`, fora dos
quatro projetos e das 108 gerações da coleta principal. O [guia de uso](https://github.com/lsprdev/contextlab/blob/main/projects/orcamentos/README.md)
explica como iniciar a API, enviar um orçamento e usar o ContextLab.

## Decisões

- FastAPI e Pydantic para HTTP/validação; Uvicorn para uso manual.
- SQLite pela biblioteca padrão, sem ORM. Cada operação abre sua conexão;
  orçamento e itens são salvos na mesma transação.
- Cálculos em `Decimal`, persistência em centavos inteiros e valores monetários
  em texto decimal no JSON. Desconto vem antes do critério de frete gratuito.
- Cupom omitido, `null`, vazio ou somente espaços é normalizado para `None`
  na entrada e persistido como ausência de cupom. Códigos preenchidos seguem
  comparação exata; códigos desconhecidos retornam 400.
- Testes HTTP usam a aplicação real e um arquivo SQLite em `tmp_path`. Os dados
  são fictícios, mas as regras e a persistência não são mockadas.
- Dois alvos separados: `calcular_orcamento` (`unit`) e `criar_orcamento`
  (`http`). Este último deve ser exercitado por requisições via TestClient.
- Piloto inicial configurado com Codex `gpt-6-luna`, L/R/A, uma repetição e os mesmos
  limites usados no câmbio: 30.000 caracteres, 20 consultas, 120 segundos para
  geração e 20 para avaliação. O plano tem seis tentativas embaralhadas.
- Não há defeitos artificiais cadastrados. Este exercício verifica operação,
  contexto, entrega, aprovação e cobertura focal; não mede detecção de defeitos.

## Alteração do instrumento

O campo opcional `targets[].test_kind` distingue `unit` (padrão) de `http`.
O contrato HTTP deste exercício especifica FastAPI e SQLite. Ele muda o prompt
comum às estratégias e acrescenta a confirmação humana `http_requests` à
revisão. Não autoriza alterações no código de produção pelo gerador.

Executar o corpo do handler não prova, sozinho, que o teste passou pelo HTTP.
Por isso, a revisão deve conferir TestClient, status, respostas, regras e banco
reais. A opção `--http-requests yes|no` registra essa decisão; a interface por
nome pergunta quando ela falta. Aprovação HTTP exige os quatro critérios.
`main` recusa esse tipo; o protocolo unitário e o prompt unitário foram mantidos.

## Verificações realizadas

| Verificação | Resultado |
|---|---|
| Suíte do ContextLab | 158 testes passando, incluindo contrato HTTP, restrição de `main` e revisão adicional. |
| Suíte do OrçaAPI | 44 testes passando localmente e no Docker; inclui cupom vazio, persistência, isolamento e rollback. |
| Referências de `calcular_orcamento` pelo avaliador | 29 casos passando; função focal executada. |
| Referências de `criar_orcamento` pelo avaliador | 14 casos passando; handler executado via HTTP. |
| Duas entregas autorais de `tutorial/` pelo avaliador, na preparação inicial | Um caso passando por entrega; ambas em `pending_review`, sem aprovação automática. |
| Servidor Uvicorn real | `/health`, criação 201, consulta do registro e `/docs` 200 conferidos com banco temporário. |
| Dependências instaladas | `pip check` sem incompatibilidades. |
| Resultados antigos | 148 arquivos de `projects/cambio/runs/` conferidos por SHA-256 e preservados. |

As referências são executadas separadamente das entregas. Os 29 casos de
cálculo e os 14 de HTTP, mais um teste de transação fora dos alvos, compõem
os 44 testes da aplicação. Eles foram escritos durante a implementação, e
**não são resultados de gerações do Codex no experimento**.

As duas entregas de tutorial servem para conferir o avaliador; não foram
inseridas na listagem de pilotos nem receberam revisão em nome do autor.
Registros locais ficam em `.build/orcaapi/`: `validation/`, `authored/`,
`docker-validation-summary.json`, `contexts.json`, `contextlab-tests.log`,
`docker-app-tests.log`, `server-smoke.log` e `docker-build.log`.

Após o autor encontrar HTTP 400 ao deixar o cupom vazio, a entrada foi ajustada
para tratar esse preenchimento como ausência de cupom. As verificações foram
repetidas: 44 testes da aplicação, 158 do instrumento e referências dos dois
alvos passando. Os registros dessa correção estão em
`.build/orcaapi/cupom-vazio/`, preservando os logs iniciais de 38 testes.
A imagem é reutilizada: contém dependências; o avaliador fornece as fontes
atuais em cada execução. Não havia lotes do OrçaAPI para alterar.

Na primeira tentativa manual, o lote `20261102-173752-113b1a` parou durante
a preparação: o Docker estava ligado, mas não localizava o nome
`contextlab-orcamentos:local`. A imagem original ainda existia pelo ID abaixo;
seu nome foi restaurado, sem reconstrução ou troca de dependências. `setup`
confirmou a reutilização, e as referências passaram novamente (29 e 14 casos).
O lote interrompido foi preservado, sem lock nem gerações. A retomada usa um
novo `run --max-runs 1`, sem `--resume`. A verificação ficou em
`.build/orcaapi/restauracao-imagem-20261102/validation/`.

A imagem preparada é `contextlab-orcamentos:local`; seu ID no Docker é
`sha256:2b148ad5f83840315b6a5837d38c2ee4da9d2dd08df0a45532815e8f3f05b4ac`.
Usa Python 3.12.11, pytest 8.4.2 e coverage 7.10.7. Dependências diretas e
transitivas estão fixadas em `requirements-evaluator.txt`. A imagem de câmbio
foi mantida. As execuções de avaliação usam rede desabilitada e entradas
somente leitura; o banco temporário fica na área gravável de testes.

O Starlette 1.10.0 emite aviso de depreciação do uso de HTTPX no TestClient,
sugerindo HTTPX2. A combinação fixada com HTTPX 0.28.1 passou nas verificações;
o aviso é registrado, não suprimido. Uma atualização de dependências exige
nova validação e nova imagem, antes de congelar futuros lotes.

## Diferença observada nos contextos

| Alvo | L: caracteres | R: caracteres | Definições acrescentadas por R |
|---|---:|---:|---|
| `calcular_orcamento` | 2.515 | 3.865 | `calcular_desconto` e `calcular_frete`. |
| `criar_orcamento` | 3.611 | 5.736 | `calcular_orcamento` e `salvar_orcamento`. |

Contagens atualizadas após a correção do cupom vazio, que acrescentou validação
e documentação ao tipo `Pedido`, presente em L e R.

A começa sem material inicial e pode consultar sete arquivos de produção.
Testes, tutorial, banco e resultados não entram nessa lista. R recupera
dependências diretas; por exemplo, o alvo HTTP não recebe automaticamente
todas as dependências do cálculo ou do repositório. O exemplo permite estudar
essa diferença, sem pressupor que mais contexto produzirá melhores testes.

Ambos os alvos têm zero saídas de ramificação segundo o coverage.py nesta
versão: `branch_rate` fica `null`. As decisões de desconto/frete ficam nos
helpers, fora da cobertura focal do cálculo. Cobertura de linhas do alvo
também não representa cobertura de toda a API.

## Exercício executado e próxima etapa

O autor utilizou a API e executou as seis gerações no lote
`20261102-174143-7c4081`. A [inspeção de todas as entregas](EXERCICIO_ORCAAPI_LRA.md)
registra as duas reprovações, as quatro suítes passando, as ressalvas na leitura
e a conferência por reexecução. Nenhuma entrega foi corrigida e os estados
oficiais continuam aguardando as revisões humanas aplicáveis.

O próximo passo é usar `show --code` e `review` nas tentativas 03, 04, 05 e 06,
conferindo cada uma. A análise separa cálculo e HTTP e mantém este piloto fora
da amostra principal. Esse exercício não libera a coleta dos quatro projetos
reais, cuja preparação e validação permanecem pendentes.

Depois dessa inspeção, o autor solicitou repetir o exercício com um modelo
mais capaz. O [segundo piloto, com GPT-6.1 Sol](COMPARACAO_MODELOS_ORCAAPI.md),
concluiu no lote `20261102-181902-a473e6`, com seis suítes passando e aguardando
revisão. O JSON atual do OrçaAPI usa Sol; o primeiro lote conserva Luna em seu
lock. A revisão das seis novas entregas também fica como próximo passo.

## Preservação do piloto anterior

A alteração do instrumento muda seu hash, portanto novos lotes usam novos
locks. As consultas `show`/`runs` dos lotes antigos continuam disponíveis.
A implementação anterior foi copiada para
`.build/contextlab-antes-orcaapi/src/contextlab/`, junto de `pyproject.toml`
e do inventário de hashes das runs. Para revisar o lote L/R/A do câmbio com
seu código original, a partir da raiz, usando o mesmo ambiente e imagem:

```bash
PYTHONPATH=.build/contextlab-antes-orcaapi/src \
  contextlab/.venv/bin/python -m contextlab cambio review 20261102-020722-a321cd/02
```

Esse comando é uma orientação de retomada; nenhuma revisão antiga foi feita
nesta etapa. Não edite locks ou resultados para contornar a conferência de
compatibilidade.
