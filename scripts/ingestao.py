import pandas as pd
import random
from datetime import datetime, timedelta

def gerar_dados():
    categorias = ["Alimentação", "Transporte", "Lazer", "Salário"]
    dados = []

    for _ in range(100):
        dados.append({
            "data": datetime.now() - timedelta(days=random.randint(0, 30)),
            "categoria": random.choice(categorias),
            "valor": round(random.uniform(10, 500), 2),
            "tipo": random.choice(["Receita", "Despesa"])
        })

    df = pd.DataFrame(dados)
    df.to_excel("data/raw/dados_brutos.xlsx", index=False)
    print("Dados gerados com sucesso!")

if __name__ == "__main__":
    gerar_dados()