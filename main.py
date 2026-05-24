from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

# EXTRACT
dados_clientes = extract_data("data/clientes.csv")

# TRANSFORM
dados_transformados = transform_data(dados_clientes)

# LOAD
load_data(dados_transformados, "data/clientes_processados.csv")

print("Pipeline ETL executado com sucesso!")