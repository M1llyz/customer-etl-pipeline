def load_data(df, caminho_saida):
    df.to_csv(caminho_saida, index=False)