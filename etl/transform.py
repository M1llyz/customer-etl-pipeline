def gerar_mensagem(nome, saldo):
    if saldo >= 10000:
        return f"Olá {nome}, conheça nossas opções premium de investimento."

    elif saldo >= 5000:
        return f"Olá {nome}, seu perfil é ideal para novos investimentos."

    else:
        return f"Olá {nome}, comece hoje sua reserva financeira!"


def transform_data(df):
    df["mensagem"] = df.apply(
        lambda linha: gerar_mensagem(
            linha["nome"],
            linha["saldo"]
        ),
        axis=1
    )

    return df