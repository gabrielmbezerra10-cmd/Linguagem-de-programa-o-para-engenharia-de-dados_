# Pipeline ETL de Análise de Vendas

Projeto acadêmico da disciplina de Linguagens de Programação da pós-graduação em Engenharia de Dados — Universidade de Fortaleza (UNIFOR).

**Autor:** Gabriel Maia Bezerra  
**Professor:** Ms. Alex Lima

## 1. Sobre o projeto

Este projeto tem como objetivo desenvolver um pipeline de dados em Python para extrair, transformar e carregar informações de vendas de uma loja fictícia de roupas e acessórios. A proposta aplica conceitos de programação orientada a objetos, modularização, construção de pacotes, tratamento de exceções, decorators e registro de logs.

Os dados processados permitem analisar faturamento, descontos, custos, lucro bruto e desempenho comercial por mês, produto e canal de venda.

## 2. Tecnologias utilizadas

- Python 3
- Pandas: leitura, tratamento, agregação e exportação de dados.
- `abc`: definição de classes e métodos abstratos.
- `pathlib`: gerenciamento de caminhos de arquivos.
- `logging`: registro de status e erros.
- `time`: medição do tempo de execução.
- `functools`: preservação dos metadados dos métodos decorados.
- Git e GitHub: versionamento e disponibilização do código.

## 3. Arquitetura do pipeline

O pipeline segue o modelo ETL (Extract, Transform, Load), no qual a saída de cada etapa é utilizada como entrada da etapa seguinte.

```mermaid
flowchart TD
    A[input.csv] --> B[Extrair]
    B --> C[Transformar]
    C --> D[Carregar]
    C --> E[stage.csv]
    D --> F[output.csv]
    B -.-> G[execucao.log]
    C -.-> G
    D -.-> G
```

A classe `Pipeline` organiza a sequência de execução e repassa os DataFrames entre as tarefas. O arquivo `stage.csv` registra os dados intermediários, enquanto `output.csv` disponibiliza os indicadores consolidados.

## 4. Estrutura de diretórios

```text
pipeline/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── task.py
│   ├── pipeline.py
│   ├── tasks/
│   │   ├── __init__.py
│   │   ├── extrair.py
│   │   ├── transformar.py
│   │   └── carregar.py
│   └── utils/
│       ├── __init__.py
│       └── logger.py
├── data/
│   ├── input.csv
│   ├── stage.csv
│   └── output.csv
├── logs/
│   └── execucao.log
├── .gitignore
├── requirements.txt
└── README.md
```

Os arquivos `stage.csv`, `output.csv` e `execucao.log` são gerados durante a execução.

## 5. Fonte de dados

O arquivo `data/input.csv` contém 15.000 registros sintéticos de vendas e 15 colunas, superando o requisito acadêmico mínimo de 10.000 registros na extração. Os dados não representam transações ou clientes reais.

| Coluna | Descrição |
|---|---|
| id_venda | Identificador da venda |
| data_venda | Data da venda |
| id_cliente | Identificador do cliente |
| id_produto | Identificador do produto |
| produto | Nome do produto |
| categoria | Categoria do produto |
| canal_venda | Canal de comercialização |
| cidade | Cidade da venda |
| uf | Unidade federativa |
| quantidade | Quantidade vendida |
| preco_unitario | Preço unitário de venda |
| custo_unitario | Custo unitário do produto |
| percentual_desconto | Desconto em formato decimal (0,10 corresponde a 10%) |
| forma_pagamento | Forma de pagamento |
| status_venda | Situação da venda |

## 6. Etapas do ETL

### 6.1. Extração

A classe `Extrair` realiza a leitura do CSV com Pandas, valida a presença das colunas obrigatórias e verifica se o arquivo contém pelo menos 10.000 registros. O DataFrame resultante é encaminhado à transformação.

### 6.2. Transformação

A classe `Transformar` realiza as seguintes operações:

- Conversão de datas e campos numéricos.
- Remoção de registros com valores nulos em campos essenciais.
- Seleção de vendas com status `concluida`.
- Validação de quantidades, preços, custos e descontos.
- Remoção de duplicidades pelo identificador da venda (a base possui uma linha por venda).
- Criação de indicadores financeiros e da competência mensal (`ano_mes`).
- Exportação dos dados tratados para `data/stage.csv`.

| Indicador | Cálculo |
|---|---|
| faturamento_bruto | Quantidade × preço unitário |
| valor_desconto | Faturamento bruto × percentual de desconto |
| faturamento_liquido | Faturamento bruto − valor do desconto |
| custo_total | Quantidade × custo unitário |
| lucro_bruto | Faturamento líquido − custo total |
| ano_mes | Data da venda no formato AAAA-MM |

### 6.3. Carga

A classe `Carregar` recebe os dados tratados e consolida os indicadores por mês, identificador do produto, produto, categoria e canal de venda. O resultado é exportado para `data/output.csv`.

Além dos totais de vendas, quantidades, faturamento, descontos, custos e lucro, são calculados:

- Ticket médio: faturamento líquido dividido pela quantidade de vendas distintas do grupo.
- Margem bruta percentual: lucro bruto dividido pelo faturamento líquido, multiplicado por 100. Quando o faturamento é zero, a margem fica indefinida.

O arquivo final pode ser consumido por ferramentas analíticas, como o Power BI. Para consolidações em níveis superiores, ticket médio e margem devem ser recalculados a partir dos totais, e não pela média simples dos indicadores dos grupos.

## 7. Orientação a objetos e modularização

| Componente | Responsabilidade |
|---|---|
| Task | Classe abstrata que define o contrato do método `executar()` |
| Extrair | Leitura e validação da fonte |
| Transformar | Tratamento e enriquecimento dos dados |
| Carregar | Agregação e exportação dos resultados |
| Pipeline | Orquestração das tarefas e passagem de dados |
| main.py | Instanciação das classes e configuração da ordem de execução |
| logger.py | Monitoramento e registro da execução |

A abstração é aplicada por meio da classe `Task`. A herança permite que as três tarefas compartilhem seu contrato, enquanto o polimorfismo permite que cada classe implemente o método `executar()` de maneira diferente. A separação de responsabilidades facilita a manutenção e a expansão do pipeline.

## 8. Tratamento de exceções e logs

O decorator `@monitorar_execucao` registra o status e o tempo de execução de cada tarefa, centralizando o monitoramento e evitando repetição de código. Em caso de falha, a exceção é registrada e propagada, interrompendo o pipeline para impedir que dados inválidos avancem.

Exemplo ilustrativo de `logs/execucao.log`:

```text
[2026-12-10 14:00:00] Extrair: OK - 0.042s
[2026-12-10 14:00:00] Transformar: OK - 0.081s
[2026-12-10 14:00:00] Carregar: OK - 0.023s
```

## 9. Instalação e execução

Baixe ou clone este repositório e abra um terminal na pasta raiz do projeto. Certifique-se de que Python 3 esteja instalado.

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Verifique se o arquivo `input.csv` está na pasta `data/` e execute:

```bash
python src/main.py
```

A saída esperada inclui a confirmação de sucesso das tarefas Extrair, Transformar e Carregar. Consulte os arquivos gerados em `data/` e `logs/`.

## 10. Validação e resultados

A inspeção da base de entrada confirmou:

| Indicador | Valor |
|---|---:|
| Registros de entrada | 15.000 |
| Colunas | 15 |
| Identificadores de venda distintos | 15.000 |
| Vendas concluídas | 13.954 |
| Vendas canceladas | 620 |
| Vendas pendentes | 426 |

Os resultados acima correspondem à inspeção do CSV original, não a uma execução registrada do projeto completo. Após executar o pipeline, verifique as quantidades efetivas de registros nos arquivos gerados e os tempos registrados no log.

Para validar a solução, recomenda-se testar a ausência do arquivo de entrada, a falta de colunas obrigatórias, um volume inferior a 10.000 registros e a presença de valores inválidos ou duplicados. Também é importante reconciliar os totais financeiros do `stage.csv` com os do `output.csv`, garantindo que a agregação preserve os valores.

## 11. Conclusão

O projeto demonstra como os conceitos de linguagens de programação podem ser aplicados à construção de um pipeline de engenharia de dados. A separação das etapas de extração, transformação e carga, associada à orientação a objetos, ao tratamento de exceções e ao monitoramento por logs, favorece a organização, a manutenção e a rastreabilidade do processamento. A solução proposta transforma dados brutos de vendas em informações estruturadas para análises comerciais e constitui uma base para futuras evoluções, como testes automatizados e integração com ferramentas de visualização.
