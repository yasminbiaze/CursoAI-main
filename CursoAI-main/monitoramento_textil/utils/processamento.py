import pandas as pd

def carregar_e_processar(arquivo):

    df = pd.read_csv(arquivo)

    df = df.dropna()

    total = df["placas_produzidas"].sum()

    producao_maquina = (
        df.groupby("id_maquinas")
        ["placas_produzidas"]
        .sum()
        .sort_values(ascending=False)
    )

    melhor_maquina = producao_maquina.idxmax()

    producao_turno = (
        df.groupby("turno")
        ["placas_produzidas"]
        .sum()
    )

    melhor_turno = producao_turno.idxmax()

    media_turno = (
        df.groupby("turno")
        ["placas_produzidas"]
        .mean()
        .round(2)
        .to_dict()
    )

    ranking = producao_maquina.to_dict()

    return {
        "total": total,
        "melhor_maquina": melhor_maquina,
        "melhor_turno": melhor_turno,
        "media_turno": media_turno,
        "ranking": ranking
    }