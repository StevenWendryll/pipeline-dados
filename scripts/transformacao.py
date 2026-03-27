import pandas as pd
import os

def transformar_dados():
    df = pd.read_excel("data/raw/dados_brutos.xlsx")

    # Garantir pasta
    os.makedirs("data/processed", exist_ok=True)

    # Garantir que data é datetime
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df = df.dropna(subset=["data"])

    # 🔥 GARANTIR QUE VALOR É NUMÉRICO
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df = df.dropna(subset=["valor"])

    # Criar colunas
    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month

    # Criar data do mês
    df["data_mes"] = pd.to_datetime(
        df["ano"].astype(str) + "-" + df["mes"].astype(str) + "-01"
    )

    # Agregação
    resumo = df.groupby(["data_mes", "tipo"])["valor"].sum().reset_index()

    # GARANTIR FORMATAÇÃO FINAL
    resumo["valor"] = resumo["valor"].round(2)
    resumo["data_mes"] = pd.to_datetime(resumo["data_mes"]).dt.date

    # EXPORTAÇÃO 
    resumo.to_excel(
        "data/processed/dados_tratados.xlsx",
        index=False
    )

    print("Dados transformados com sucesso!")

if __name__ == "__main__":
    transformar_dados()