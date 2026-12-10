# Pipeline ETL — E-commerce

Projeto desenvolvido para a disciplina de Linguagens de Programação da pós-graduação em Engenharia de Dados da Universidade de Fortaleza (UNIFOR).

## Objetivo

Desenvolver um pipeline ETL (Extract, Transform, Load) em Python para simular o processamento de dados de um e-commerce, desde a geração de dados brutos até a produção de relatórios analíticos.

O projeto aplica conceitos de modularização, programação orientada a objetos, tratamento de exceções, decorators, validação de dados e logging.

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Faker
- Git e GitHub

## Etapas do pipeline

### 1. Extração (Extract)

Geração de dados sintéticos utilizando a biblioteca Faker:

- 1.000 registros de clientes.
- 10.000 registros de vendas.
- 100 registros duplicados introduzidos propositalmente.
- Valores ausentes simulados para posterior tratamento.

Total de 11.100 registros brutos.

### 2. Transformação (Transform)

Processamento dos dados extraídos utilizando Pandas:

- Tratamento de valores ausentes.
- Remoção de registros duplicados.
- Conversão de tipos de dados.
- Integração das tabelas de clientes e vendas.
- Criação de novas colunas, como valor total, ano e mês.
- Validação da qualidade dos dados.

### 3. Carga (Load)

Produção de relatórios analíticos considerando as vendas concluídas:

- Faturamento mensal.
- Quantidade de vendas.
- Unidades vendidas.
- Ticket médio.
- Clientes únicos por mês.
- Faturamento e desempenho por produto.

## Arquitetura

O projeto utiliza programação orientada a objetos para organizar e orquestrar as etapas do pipeline.

- **Task:** classe abstrata que define o contrato das tarefas.
- **Extrair, Transformar e Carregar:** classes concretas responsáveis pelas etapas do ETL.
- **Pipeline:** classe responsável pela execução sequencial das tarefas.
- **PipelineError:** exceção personalizada para contextualização de falhas.
- **registrar_execucao:** decorator responsável pelo registro de status e tempo de execução.

Em caso de falha, o pipeline interrompe sua execução, impedindo que etapas dependentes sejam executadas.

## Estrutura do projeto

```
pipeline/
├── src/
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
├── logs/
├── .gitignore
├── README.md
└── requirements.txt
```

Os diretórios de dados e logs são criados automaticamente durante a execução.

## Instalação e execução

Clone o repositório e acesse a pasta do projeto.

Crie um ambiente virtual:

```
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```
.\.venv\Scripts\Activate.ps1
```

Ou, no Linux/macOS:

```
source .venv/bin/activate
```

Instale as dependências:

```
pip install -r requirements.txt
```

Execute o pipeline a partir da raiz do projeto:

```
python src/main.py
```

## Arquivos gerados

| Arquivo | Descrição |
|---|---|
| data/clientes.csv | Dados brutos de clientes |
| data/vendas.csv | Dados brutos de vendas |
| data/stage.csv | Dados tratados, integrados e enriquecidos |
| data/output.csv | Relatório de desempenho mensal |
| data/output_produtos.csv | Relatório de desempenho por produto |
| logs/execucao.log | Histórico de execução das tarefas |

## Logging

Cada tarefa registra seu status e tempo de execução em um arquivo de log.

Exemplo ilustrativo:

```
[2026-12-10 10:00:00] Extrair: OK - 0.325s
[2026-12-10 10:00:00] Transformar: OK - 0.048s
[2026-12-10 10:00:00] Carregar: OK - 0.021s
```

## Reprodutibilidade

O projeto utiliza sementes de aleatoriedade para permitir a reprodução dos dados sintéticos, mantendo as mesmas versões das dependências.

Os arquivos de dados e logs são gerados localmente durante a execução do pipeline.

## Contexto acadêmico

- Instituição: Universidade de Fortaleza — UNIFOR
- Curso: Pós-graduação em Engenharia de Dados
- Disciplina: Linguagens de Programação
- Professor: Ms. Alex Lima