# Aplicações candidatas: complemento ao catálogo de bibliotecas

Pesquisa de **18/10/2026**, com **dez aplicações Python** para apoiar a escolha de duas. O autor escolheu **Fava e wger para preparação**. A composição acordada é **duas bibliotecas e duas aplicações**, com três funções por projeto. Permanecem Codex, L/R/A, três repetições e **108 tentativas de geração**. As aplicações ainda não foram aprovadas no piloto; funções e revisões não estão congeladas.

O [catálogo anterior](PROJETOS_CANDIDATOS.md) mantém 26 opções, predominantemente bibliotecas, frameworks e ferramentas. Esta ampliação procura regras de domínio em produtos: finanças, alimentação, monitoramento, ingressos, conferências, comércio, redes, documentos, produção e gestão de projetos.

## Evidências e limites desta pesquisa

Foram consultados repositórios oficiais, tags, commits, documentação, requisitos de instalação e arquivos de produção. Os 30 símbolos indicados foram localizados e seus corpos inspecionados; os links apontam para as revisões consultadas. Também foi conferida a presença de testes, com leitura de exemplos nos candidatos iniciais.

**Não foram instaladas as aplicações nem executados testes, gerações ou pilotos.** As avaliações de esforço e prioridade são inferências da inspeção. Um corpo sem SQL não garante importação sem configuração do framework, acesso indireto a relações ou ausência de efeitos colaterais.

Os alvos incluem funções e métodos. Métodos mantêm o formato `Classe.metodo` e exigem objetos coerentes; a elegibilidade final depende da instrumentação, cobertura e recuperação de contexto. Os testes vinculados são pontos de investigação, não suítes de referência já aprovadas, e devem permanecer reservados durante a geração.

## Comparação inicial

| Aplicação | Domínio | Tag consultada | Esforço estimado |
|---|---|---|---|
| [Fava](#aplicacao-01) | Finanças e contabilidade | `v1.30.16` | Moderado; primeira triagem |
| [wger](#aplicacao-02) | Treinos e alimentação | `2.7` | Moderado; primeira triagem |
| [Healthchecks](#aplicacao-03) | Monitoramento de tarefas | `v4.4` | Moderado |
| [pretix](#aplicacao-04) | Venda de ingressos | `v2026.8.0` | Moderado a alto |
| [pretalx](#aplicacao-05) | Programação de conferências | `v2026.2.1` | Moderado a alto |
| [Saleor](#aplicacao-06) | Comércio eletrônico | `3.23.42` | Alto para preparar o pacote |
| [NetBox](#aplicacao-07) | Redes e infraestrutura | `v4.7.3` | Moderado a alto; depende do alvo |
| [Paperless-ngx](#aplicacao-08) | Gestão de documentos | `v3.3.2` | Moderado a alto; evitar OCR |
| [InvenTree](#aplicacao-09) | Estoque e produção | `1.6.0` | Alto; opção de reserva |
| [Taiga](#aplicacao-10) | Gestão ágil de projetos | `6.10.2` | Alto; opção de reserva |

**Aplicações escolhidas pelo autor: Fava e wger.** Ambos oferecem regras de domínio em módulos relativamente pequenos, com cálculos e objetos em memória. A aprovação técnica depende da triagem e do piloto; os demais nomes permanecem como alternativas caso surjam impedimentos documentados. Dois projetos continuam sendo insuficientes para representar backends em geral.

## Fichas das aplicações

<a id="aplicacao-01"></a>

### 01. Fava

[Repositório](https://github.com/beancount/fava) · [Documentação/produto](https://beancount.github.io/fava/) · [Revisão v1.30.16](https://github.com/beancount/fava/commit/d8d426f9cbf08ace852a4a319adb4b9dda853b69)

Aplicação web em Flask para explorar registros contábeis do Beancount. O recorte proposto inclui orçamentos por período, hierarquia de contas e agregação de posições monetárias.

**Python e configuração consultados:** ≥ 3.10. Fonte: [pyproject.toml](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/pyproject.toml).

**Alvos para inspeção:**

- [src/fava/core/budgets.py::calculate_budget](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/core/budgets.py#L150) — calcula o orçamento de uma conta no período.
- [src/fava/core/budgets.py::calculate_budget_children](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/core/budgets.py#L182) — agrega os orçamentos das contas descendentes.
- [src/fava/core/inventory.py::CounterInventory.reduce](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/core/inventory.py#L122) — reduz posições contábeis para valores por moeda.

**Possibilidade de preparação:** As funções inspecionadas trabalham com datas, valores decimais e objetos em memória, sem consultas SQL ou chamadas HTTP explícitas nesses corpos. Há dependências locais em `fava.util.date` e tipos do próprio projeto. Isso torna Fava um bom candidato para começar a validação.

**Pontos de atenção:** Preparar Flask, Beancount e seus requisitos de instalação. Fixar períodos, moedas e redutores; não depender de cotações remotas. Os dois alvos de orçamento compartilham arquivo, portanto será necessário medir o acréscimo real de R. O resultado representará esse núcleo contábil, não toda a interface web.

**Testes existentes para consultar:** [tests/test_core_budgets.py](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/tests/test_core_budgets.py). Presença verificada; execução pendente.

<a id="aplicacao-02"></a>

### 02. wger

[Repositório](https://github.com/wger-project/wger) · [Documentação/produto](https://wger.de/) · [Revisão 2.7](https://github.com/wger-project/wger/commit/65a1d40595a632984f016d9e9de0c103c004d9c4)

Aplicação Django para acompanhar treinos, alimentação e peso. Os alvos sugeridos representam regras implementadas de consistência de ingredientes e composição de refeições.

**Python e configuração consultados:** ≥ 3.12. Fonte: [pyproject.toml](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/pyproject.toml).

**Alvos para inspeção:**

- [wger/nutrition/dataclasses.py::IngredientData.sanity_checks](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/dataclasses.py#L74) — valida limites e relações entre atributos do ingrediente.
- [wger/nutrition/helpers.py::BaseMealItem.get_nutritional_values](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/helpers.py#L42) — calcula os valores de uma porção conforme quantidade e unidade.
- [wger/nutrition/helpers.py::NutritionalValues.__add__](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/helpers.py#L93) — combina valores nutricionais, incluindo campos opcionais.

**Possibilidade de preparação:** O recorte usa dataclasses e uma classe auxiliar, com constantes de domínio em outros módulos. Os corpos inspecionados não consultam banco diretamente. É possível avaliar lógica da aplicação sem escolher endpoints ou a sincronização com catálogos externos.

**Pontos de atenção:** Conferir a criação dos objetos e a importação do pacote completo. Preservar as constantes e os cálculos originais; não substituir a regra por mocks. Os critérios avaliados são os do software, não uma validação científica ou clínica das regras nutricionais.

**Testes existentes para consultar:** [wger/nutrition/tests/test_dataclass.py](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/tests/test_dataclass.py). Presença verificada; execução pendente.

<a id="aplicacao-03"></a>

### 03. Healthchecks

[Repositório](https://github.com/healthchecks/healthchecks) · [Documentação/produto](https://healthchecks.io/docs/self_hosted/) · [Revisão v4.4](https://github.com/healthchecks/healthchecks/commit/49924faadf0f24a846abc3acf3014b396fdc1f29)

Serviço Django que acompanha execuções periódicas e identifica tarefas atrasadas. A lógica de prazo, tolerância e estados oferece um domínio diferente de processamento de texto.

**Python e configuração consultados:** 3.12+ no README. Fonte: [README.md](https://github.com/healthchecks/healthchecks/blob/49924faadf0f24a846abc3acf3014b396fdc1f29/README.md).

**Alvos para inspeção:**

- [hc/api/models.py::Check.get_grace_start](https://github.com/healthchecks/healthchecks/blob/49924faadf0f24a846abc3acf3014b396fdc1f29/hc/api/models.py#L300) — determina quando começa o prazo de tolerância.
- [hc/api/models.py::Check.get_status](https://github.com/healthchecks/healthchecks/blob/49924faadf0f24a846abc3acf3014b396fdc1f29/hc/api/models.py#L355) — calcula o estado exibido para a tarefa.
- [hc/api/models.py::prepare_durations](https://github.com/healthchecks/healthchecks/blob/49924faadf0f24a846abc3acf3014b396fdc1f29/hc/api/models.py#L835) — associa eventos de início e término para calcular durações.

**Possibilidade de preparação:** Esses corpos operam principalmente sobre atributos e eventos já carregados. A hipótese de preparação é usar objetos controlados sem enviar alertas ou receber pings reais. `get_status` exige controle do relógio; cron e calendários envolvem bibliotecas e fusos.

**Pontos de atenção:** Inicializar Django e impedir carregamentos implícitos do banco. Os três alvos ficam em `models.py`, com cerca de 57 mil caracteres brutos: L pode ser grande e R pode acrescentar pouco. O README apresenta SQLite como configuração local padrão, mas isso não comprova compatibilidade com o avaliador.

**Testes existentes para consultar:** [hc/api/tests/test_check_model.py](https://github.com/healthchecks/healthchecks/blob/49924faadf0f24a846abc3acf3014b396fdc1f29/hc/api/tests/test_check_model.py). Presença verificada; execução pendente.

<a id="aplicacao-04"></a>

### 04. pretix

[Repositório](https://github.com/pretix/pretix) · [Documentação/produto](https://docs.pretix.eu/dev/development/setup.html) · [Revisão v2026.8.0](https://github.com/pretix/pretix/commit/f7863c9feea1d366acb6e215aee2425582f56656)

Aplicação de venda de ingressos com preços, descontos, tributos e pedidos. Há regras financeiras que dependem de classes e políticas locais do próprio sistema.

**Python e configuração consultados:** ≥ 3.11. Fonte: [pyproject.toml](https://github.com/pretix/pretix/blob/f7863c9feea1d366acb6e215aee2425582f56656/pyproject.toml).

**Alvos para inspeção:**

- [src/pretix/base/services/pricing.py::get_line_price](https://github.com/pretix/pretix/blob/f7863c9feea1d366acb6e215aee2425582f56656/src/pretix/base/services/pricing.py#L140) — calcula preço de linha considerando preço personalizado e tributo.
- [src/pretix/base/services/pricing.py::apply_rounding](https://github.com/pretix/pretix/blob/f7863c9feea1d366acb6e215aee2425582f56656/src/pretix/base/services/pricing.py#L214) — distribui ajustes de arredondamento entre linhas.
- [src/pretix/base/models/tax.py::TaxRule.tax](https://github.com/pretix/pretix/blob/f7863c9feea1d366acb6e215aee2425582f56656/src/pretix/base/models/tax.py#L463) — calcula valores líquido, bruto e de tributo.

**Possibilidade de preparação:** O código separa serviços de precificação e modelos tributários. Existem cenários candidatos com objetos não persistidos, valores decimais e configurações explícitas. A relação entre os módulos é relevante para investigar contexto.

**Pontos de atenção:** O sistema completo usa Django e componentes como Celery/Redis; não presumir que todo o módulo importe sem preparo. Relações do ORM podem carregar dados. Manter fora dos alvos consultas externas de documentos fiscais e pagamentos. Tipos já incluídos em L podem reduzir o contraste com R. Conferir os termos de licença da revisão antes do congelamento.

**Testes existentes para consultar:** [src/tests/base/test_pricing_rounding.py](https://github.com/pretix/pretix/blob/f7863c9feea1d366acb6e215aee2425582f56656/src/tests/base/test_pricing_rounding.py). Presença verificada; execução pendente.

<a id="aplicacao-05"></a>

### 05. pretalx

[Repositório](https://github.com/pretalx/pretalx) · [Documentação/produto](https://docs.pretalx.org/developer/setup/) · [Revisão v2026.2.1](https://github.com/pretalx/pretalx/commit/454da44223dcb2ff1a366bb9dfc58b81ba972a24)

Aplicação para submissão de palestras, revisão e organização da programação. O recorte mais promissor está em disponibilidade de pessoas/salas e consistência das etapas de revisão.

**Python e configuração consultados:** ≥ 3.13 no pyproject.toml. Fonte: [pyproject.toml](https://github.com/pretalx/pretalx/blob/454da44223dcb2ff1a366bb9dfc58b81ba972a24/pyproject.toml).

**Alvos para inspeção:**

- [src/pretalx/schedule/models/availability.py::Availability.union](https://github.com/pretalx/pretalx/blob/454da44223dcb2ff1a366bb9dfc58b81ba972a24/src/pretalx/schedule/models/availability.py#L153) — combina intervalos de disponibilidade.
- [src/pretalx/schedule/models/availability.py::Availability.intersection](https://github.com/pretalx/pretalx/blob/454da44223dcb2ff1a366bb9dfc58b81ba972a24/src/pretalx/schedule/models/availability.py#L194) — encontra disponibilidade compartilhada.
- [src/pretalx/submission/domain/review.py::validate_review_phases](https://github.com/pretalx/pretalx/blob/454da44223dcb2ff1a366bb9dfc58b81ba972a24/src/pretalx/submission/domain/review.py#L48) — valida limites e sobreposição das etapas de revisão.

**Possibilidade de preparação:** União e interseção recebem coleções de objetos e fazem operações de intervalo; a validação de fases consulta uma relação do evento. As funções de alteração de estado também foram examinadas, mas persistem dados, emitem sinais e geram mensagens, aumentando o custo.

**Pontos de atenção:** A versão consultada exige Python 3.13+, embora o README mencione 3.12+: usar a restrição do pacote como referência de instalação. Não cabe no mesmo interpretador 3.12 exigido pela versão consultada do Saleor. Objetos de disponibilidade continuam sendo modelos Django; a preparação precisa controlar relações. Conferir os termos de licença da revisão.

**Testes existentes para consultar:** [src/tests/schedule/models/test_availability.py](https://github.com/pretalx/pretalx/blob/454da44223dcb2ff1a366bb9dfc58b81ba972a24/src/tests/schedule/models/test_availability.py). Presença verificada; execução pendente.

<a id="aplicacao-06"></a>

### 06. Saleor

[Repositório](https://github.com/saleor/saleor) · [Documentação/produto](https://docs.saleor.io/) · [Revisão 3.23.42](https://github.com/saleor/saleor/commit/cb24c741ccb79e343e6bf50d87ac532721ce2d98)

Backend de comércio eletrônico com API GraphQL. O recorte sugerido trabalha com descontos, frete e validade de preços de pedidos em rascunho.

**Python e configuração consultados:** ≥ 3.12 e < 3.13. Fonte: [pyproject.toml](https://github.com/saleor/saleor/blob/cb24c741ccb79e343e6bf50d87ac532721ce2d98/pyproject.toml).

**Alvos para inspeção:**

- [saleor/discount/utils/manual_discount.py::apply_discount_to_value](https://github.com/saleor/saleor/blob/cb24c741ccb79e343e6bf50d87ac532721ce2d98/saleor/discount/utils/manual_discount.py#L15) — aplica desconto percentual ou de valor fixo.
- [saleor/discount/utils/manual_discount.py::split_manual_discount](https://github.com/saleor/saleor/blob/cb24c741ccb79e343e6bf50d87ac532721ce2d98/saleor/discount/utils/manual_discount.py#L35) — distribui o desconto entre produtos e frete.
- [saleor/order/calculations.py::get_expired_line_ids](https://github.com/saleor/saleor/blob/cb24c741ccb79e343e6bf50d87ac532721ce2d98/saleor/order/calculations.py#L264) — identifica linhas cujo preço de rascunho expirou.

**Possibilidade de preparação:** Os dois primeiros corpos operam sobre valores monetários e atributos. O terceiro permite receber as linhas explicitamente, mas consulta o ORM quando recebe `None` e usa o relógio atual. A preparação pode explorar entradas já carregadas sem acionar checkout completo.

**Pontos de atenção:** Imports e configuração envolvem um sistema Django extenso, plugins e integrações. Não escolher pagamentos, webhooks ou cálculo remoto de impostos nesta etapa. `calculations.py` tem cerca de 41 mil caracteres brutos. Os testes próprios usam fixtures e plugins; não podem ser simplesmente herdados pelo ContextLab.

**Testes existentes para consultar:** [saleor/order/tests](https://github.com/saleor/saleor/tree/cb24c741ccb79e343e6bf50d87ac532721ce2d98/saleor/order/tests). Presença verificada; execução pendente.

<a id="aplicacao-07"></a>

### 07. NetBox

[Repositório](https://github.com/netbox-community/netbox) · [Documentação/produto](https://netbox.readthedocs.io/) · [Revisão v4.7.3](https://github.com/netbox-community/netbox/commit/3cd2c1d6469caed6c50e80eddd4cde863e0e2cf5)

Aplicação para inventário de infraestrutura, endereços IP e recursos de rede. Oferece regras de disponibilidade e alocação com significado específico do domínio.

**Python e configuração consultados:** ≥ 3.12. Fonte: [pyproject.toml](https://github.com/netbox-community/netbox/blob/3cd2c1d6469caed6c50e80eddd4cde863e0e2cf5/pyproject.toml).

**Alvos para inspeção:**

- [netbox/ipam/utils.py::available_vlans_from_range](https://github.com/netbox-community/netbox/blob/3cd2c1d6469caed6c50e80eddd4cde863e0e2cf5/netbox/ipam/utils.py#L156) — identifica lacunas de VLANs dentro de um intervalo.
- [netbox/ipam/utils.py::get_next_available_prefix](https://github.com/netbox-community/netbox/blob/3cd2c1d6469caed6c50e80eddd4cde863e0e2cf5/netbox/ipam/utils.py#L277) — retira do conjunto de IPs o próximo prefixo disponível.
- [netbox/dcim/models/racks.py::Rack.get_available_units](https://github.com/netbox-community/netbox/blob/3cd2c1d6469caed6c50e80eddd4cde863e0e2cf5/netbox/dcim/models/racks.py#L573) — calcula posições de rack capazes de acomodar um equipamento.

**Possibilidade de preparação:** Os dois primeiros corpos podem receber coleções em memória, preservando os tipos apropriados. O terceiro consulta dispositivos relacionados pelo ORM. É um exemplo concreto de como funções do mesmo backend têm custos de isolamento diferentes.

**Pontos de atenção:** A aplicação completa tem infraestrutura de banco/cache; os imports ainda exigem preparação. Não chamar de teste unitário isolado uma avaliação que dependa da implantação completa. Para o alvo de rack, avaliar se a referência e o isolamento são viáveis sem substituir a própria regra de ocupação por um mock.

**Testes existentes para consultar:** [netbox/ipam/tests](https://github.com/netbox-community/netbox/tree/3cd2c1d6469caed6c50e80eddd4cde863e0e2cf5/netbox/ipam/tests). Presença verificada; execução pendente.

<a id="aplicacao-08"></a>

### 08. Paperless-ngx

[Repositório](https://github.com/paperless-ngx/paperless-ngx) · [Documentação de desenvolvimento](https://github.com/paperless-ngx/paperless-ngx/blob/04a927c25f116facd1821a3bec30e5c58780f7c0/docs/development.md) · [Revisão v3.3.2](https://github.com/paperless-ngx/paperless-ngx/commit/04a927c25f116facd1821a3bec30e5c58780f7c0)

Aplicação que organiza documentos e aplica regras de classificação e automação. O interesse está nas decisões do fluxo documental, mantendo OCR e serviços externos fora dos alvos iniciais.

**Python e configuração consultados:** ≥ 3.11. Fonte: [pyproject.toml](https://github.com/paperless-ngx/paperless-ngx/blob/04a927c25f116facd1821a3bec30e5c58780f7c0/pyproject.toml).

**Alvos para inspeção:**

- [src/documents/matching.py::matches](https://github.com/paperless-ngx/paperless-ngx/blob/04a927c25f116facd1821a3bec30e5c58780f7c0/src/documents/matching.py#L165) — aplica a política de correspondência de um classificador.
- [src/documents/matching.py::consumable_document_matches_workflow](https://github.com/paperless-ngx/paperless-ngx/blob/04a927c25f116facd1821a3bec30e5c58780f7c0/src/documents/matching.py#L281) — verifica se origem e atributos atendem ao gatilho de um fluxo.
- [src/documents/matching.py::document_matches_workflow](https://github.com/paperless-ngx/paperless-ngx/blob/04a927c25f116facd1821a3bec30e5c58780f7c0/src/documents/matching.py#L637) — seleciona e avalia os gatilhos configurados para o documento.

**Possibilidade de preparação:** O segundo alvo permite começar por objetos com atributos definidos. O primeiro combina regras de domínio com algoritmos de texto; o terceiro faz consultas explícitas ao ORM e é uma opção mais difícil. A documentação de desenvolvimento descreve a suíte em pytest.

**Pontos de atenção:** A instalação completa envolve Django, processamento de documentos e componentes assíncronos. Não assumir que OCR é necessário para testar as regras acima. Os três alvos compartilham arquivo; escolher somente correspondência textual também pode manter parte da concentração de domínio que motivou esta ampliação.

**Testes existentes para consultar:** [src/documents/tests/test_workflows.py](https://github.com/paperless-ngx/paperless-ngx/blob/04a927c25f116facd1821a3bec30e5c58780f7c0/src/documents/tests/test_workflows.py). Presença verificada; execução pendente.

<a id="aplicacao-09"></a>

### 09. InvenTree

[Repositório](https://github.com/inventree/InvenTree) · [Documentação/produto](https://docs.inventree.org/en/stable/develop/contributing/) · [Revisão 1.6.0](https://github.com/inventree/InvenTree/commit/4d05a10ade57554883e26cc2cc10b962934b8c31)

Aplicação de controle de estoque, componentes e ordens de produção. Os alvos identificados expressam restrições de conclusão e alocação de materiais.

**Python e configuração consultados:** Confirmar na configuração de construção da revisão. Fonte: [src/backend/requirements.txt](https://github.com/inventree/InvenTree/blob/4d05a10ade57554883e26cc2cc10b962934b8c31/src/backend/requirements.txt).

**Alvos para inspeção:**

- [src/backend/InvenTree/build/models.py::Build.can_complete](https://github.com/inventree/InvenTree/blob/4d05a10ade57554883e26cc2cc10b962934b8c31/src/backend/InvenTree/build/models.py#L640) — verifica condições para concluir uma ordem de produção.
- [src/backend/InvenTree/build/models.py::Build.is_overallocated](https://github.com/inventree/InvenTree/blob/4d05a10ade57554883e26cc2cc10b962934b8c31/src/backend/InvenTree/build/models.py#L2065) — verifica alocação acima da quantidade necessária.
- [src/backend/InvenTree/build/models.py::BuildItem.check_allocated_quantity](https://github.com/inventree/InvenTree/blob/4d05a10ade57554883e26cc2cc10b962934b8c31/src/backend/InvenTree/build/models.py#L2434) — valida quantidade positiva, serialização e disponibilidade.

**Possibilidade de preparação:** É um candidato com regras de negócio claras, mas os métodos consultam relações, configurações e quantidades derivadas do banco. A inspeção não identificou nesses três alvos um caminho simples equivalente ao núcleo em memória de Fava ou wger.

**Pontos de atenção:** Os três ficam em um arquivo com cerca de 95 mil caracteres brutos. A preparação de ORM, plugins e referências, além do tamanho de L, pode tornar o recorte inviável. Não escolher apenas um utilitário genérico de strings para contornar isso e depois apresentar o resultado como avaliação das regras de estoque.

**Testes existentes para consultar:** [src/backend/InvenTree/build/test_build.py](https://github.com/inventree/InvenTree/blob/4d05a10ade57554883e26cc2cc10b962934b8c31/src/backend/InvenTree/build/test_build.py). Presença verificada; execução pendente.

<a id="aplicacao-10"></a>

### 10. Taiga

[Repositório](https://github.com/taigaio/taiga-back) · [Documentação/produto](https://docs.taiga.io/) · [Revisão 6.10.2](https://github.com/taigaio/taiga-back/commit/4b023d8414fc675780c6aae9d541b538c5c71369)

Backend de gestão de projetos com papéis, membros e permissões. A composição dos direitos de acesso oferece decisões condicionais próprias de uma aplicação.

**Python e configuração consultados:** Compatibilidade a validar; requirements gerado com Python 3.10. Fonte: [requirements.txt](https://github.com/taigaio/taiga-back/blob/4b023d8414fc675780c6aae9d541b538c5c71369/requirements.txt).

**Alvos para inspeção:**

- [taiga/permissions/services.py::calculate_permissions](https://github.com/taigaio/taiga-back/blob/4b023d8414fc675780c6aae9d541b538c5c71369/taiga/permissions/services.py#L81) — combina permissões conforme autenticação, papel e participação.
- [taiga/permissions/services.py::user_has_perm](https://github.com/taigaio/taiga-back/blob/4b023d8414fc675780c6aae9d541b538c5c71369/taiga/permissions/services.py#L63) — decide se uma permissão está disponível no projeto.
- [taiga/permissions/services.py::is_project_admin](https://github.com/taigaio/taiga-back/blob/4b023d8414fc675780c6aae9d541b538c5c71369/taiga/permissions/services.py#L48) — verifica privilégios administrativos sobre um recurso.

**Possibilidade de preparação:** `calculate_permissions` recebe valores e listas e usa constantes locais de permissões. Os outros alvos percorrem helpers e relações de participação, com possível consulta ao ORM. O primeiro é um ponto de entrada mais simples, mas ainda precisamos de três alvos elegíveis.

**Pontos de atenção:** A revisão consultada fixa Django 3.2.25 e traz dependências de outra geração em relação aos demais candidatos. Compatibilidade de Python, instalação e avaliador precisam ser verificadas antes de priorizá-la. Os alvos compartilham arquivo; a análise estática deve mostrar se R acrescenta informação relevante.

**Testes existentes para consultar:** [tests/integration/test_permissions.py](https://github.com/taigaio/taiga-back/blob/4b023d8414fc675780c6aae9d541b538c5c71369/tests/integration/test_permissions.py). Presença verificada; execução pendente.

## Condições para manter o experimento viável

1. **Avaliar regras da aplicação.** Selecionar regras de orçamento, permissões, disponibilidade, prazo ou alocação. Escolher somente utilitários genéricos de um backend não amplia automaticamente o alcance do estudo.
2. **Preservar a implementação.** Não copiar a função para um projeto artificial nem trocar sua lógica por mocks. Dublês podem representar limites de infraestrutura quando justificáveis, com a mesma configuração para L/R/A; não devem antecipar a resposta da regra avaliada.
3. **Confirmar execução e imports.** O [ContextLab atual](https://github.com/lsprdev/contextlab/blob/main/docs/NOVOS_PROJETOS.md) não inicia banco, Redis ou APIs, usa configuração própria de pytest e desativa a descoberta automática de plugins. Dependências instaladas e testes que passam no executor nativo da aplicação não bastam.
4. **Conferir a versão do Python.** A revisão consultada do pretalx pede 3.13+, e a do Saleor restringe a 3.12. A escolha das revisões e imagens precisa resolver isso antes do congelamento, mantendo o ambiente de cada alvo idêntico entre estratégias. Nenhuma imagem foi alterada nesta pesquisa.
5. **Conferir L e R.** O arquivo focal inteiro e os tipos obrigatórios podem conter grande parte das dependências. Medir os contextos preparados e as dependências não resolvidas. Os tamanhos citados são caracteres brutos, não tokens nem o volume final preparado.
6. **Limitar as conclusões.** Duas bibliotecas e duas aplicações diversificam os casos, mas não formam uma amostra representativa nem um experimento com poder para isolar o efeito da categoria. O fator comparado continua sendo L/R/A; a seleção não usará o desempenho observado do Codex.

## O TCC já trata dessa ameaça à validade?

**Sim, após a atualização de redação de 18/10/2026:**

- [Metodologia — seleção dos projetos e funções](../../texto/capitulos/metodologia.tex) apresenta Fava, wger, python-dotenv e python-stdnum, suas versões consultadas e os doze alvos previstos. Explica a composição de duas aplicações e duas bibliotecas e sua justificativa.
- [Ameaças à validade — alcance dos resultados](../../texto/capitulos/planejamento.tex) explicita que regras de domínio ampliam o recorte, mas a amostra e a escolha de funções isoláveis não representam backends ou aplicações completas.
- O fator comparado continua sendo L/R/A. A composição não autoriza inferências causais sobre a categoria aplicação ou biblioteca.
- **Runeson e Höst (2009) constam em [referencias.bib](../../bibliografia/referencias.bib)**, com a chave `runeson2009`, e são citados na discussão de validade externa.
- A redação apresenta os projetos e as funções selecionadas, com seus comportamentos e critérios metodológicos. As pendências de validação e o estado da implementação ficam em [STATUS.md](../STATUS.md), conforme a regra editorial do autor; a atualização do texto não constitui aprovação no piloto nem verificação de execução.

### Fonte verificada e uso no texto

Runeson, Per; Höst, Martin. *Guidelines for conducting and reporting case study research in software engineering*. Empirical Software Engineering, v. 14, p. 131–164, **2009**. Publicado online em 19/12/2008. [Artigo e DOI: 10.1007/s10664-008-9102-8](https://link.springer.com/article/10.1007/s10664-008-9102-8).

A seção **5.2.3, Validity**, caracteriza validade externa em termos do alcance dos resultados além dos casos investigados. O artigo é sobre estudos de caso; pode apoiar esse conceito, mas não deve substituir a fundamentação do experimento controlado adotado pelo TCC. Ele **não prescreve duas bibliotecas e duas aplicações nem demonstra especificamente um viés de bibliotecas**. Essa é uma aplicação do conceito ao nosso desenho.

**Aplicação na redação:** a metodologia descreve a composição planejada e os comportamentos de interesse. As ameaças registram que o recorte unitário, a necessidade de isolamento e a pequena amostra restringem a transferência para aplicações completas. A referência fundamenta o conceito de validade externa, mantendo explícito que a composição 2+2 foi escolhida neste trabalho.

## Próximo passo

Com os quatro projetos e os doze alvos previstos descritos na monografia, a escrita pode continuar antes de clonar ou instalar os projetos. Na preparação experimental, a triagem técnica deverá confirmar elegibilidade, ambiente reproduzível, referências, defeitos e contraste de contexto. O piloto de geração usará outros alvos e continuará fora das 108 tentativas principais. A seleção e suas pendências estão em [STATUS.md](../STATUS.md).
