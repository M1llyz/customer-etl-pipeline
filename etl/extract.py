import pandas as pd

def extract_data(caminho_arquivo):
    dados = pd.read_csv(caminho_arquivo)
    return dados