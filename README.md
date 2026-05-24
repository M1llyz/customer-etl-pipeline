# Customer ETL Pipeline

Projeto desenvolvido durante o bootcamp de Fundamentos de Engenharia de Dados e Machine Learning da DIO.

## Objetivo

Simular um processo ETL (Extract, Transform, Load) utilizando Python e pandas para processar dados de clientes e gerar mensagens personalizadas com base em regras de negócio.

## Estrutura do Projeto

```bash
customer-etl-pipeline/
│
├── data/
│   ├── clientes.csv
│   └── clientes_processados.csv
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Tecnologias Utilizadas

- Python
- Pandas
- CSV
- VS Code

## Fluxo ETL

### Extract
Leitura dos dados dos clientes a partir de um arquivo CSV.

### Transform
Aplicação de regras de negócio para geração de mensagens personalizadas conforme o saldo do cliente.

### Load
Exportação dos dados processados para um novo arquivo CSV.

## Como Executar

```bash
python -m pip install -r requirements.txt
python main.py
```

## Resultado

O pipeline gera automaticamente um novo arquivo:

```bash
data/clientes_processados.csv
```