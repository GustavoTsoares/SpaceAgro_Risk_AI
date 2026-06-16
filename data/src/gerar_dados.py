import pandas as pd
import numpy as np
import os

np.random.seed(42)

n = 180
regioes = ["Mato Grosso", "Goiás", "São Paulo", "Paraná", "Bahia", "Minas Gerais"]
dados = []

for i in range(n):
    regiao = np.random.choice(regioes)
    temperatura = np.random.uniform(20, 42)
    umidade = np.random.uniform(15, 90)
    chuva_mm = np.random.uniform(0, 120)
    ndvi = np.random.uniform(0.15, 0.85)
    focos_calor = np.random.randint(0, 15)

    pontuacao_risco = 0
    if temperatura > 34:
        pontuacao_risco += 2
    elif temperatura > 29:
        pontuacao_risco += 1

    if umidade < 35:
        pontuacao_risco += 2
    elif umidade < 50:
        pontuacao_risco += 1

    if chuva_mm < 20:
        pontuacao_risco += 2
    elif chuva_mm < 50:
        pontuacao_risco += 1

    if ndvi < 0.35:
        pontuacao_risco += 2
    elif ndvi < 0.55:
        pontuacao_risco += 1

    if focos_calor > 8:
        pontuacao_risco += 2
    elif focos_calor > 4:
        pontuacao_risco += 1

    if pontuacao_risco <= 3:
        risco = "Baixo"
    elif pontuacao_risco <= 6:
        risco = "Médio"
    else:
        risco = "Alto"

    dados.append({
        "regiao": regiao,
        "temperatura": round(temperatura, 2),
        "umidade": round(umidade, 2),
        "chuva_mm": round(chuva_mm, 2),
        "ndvi": round(ndvi, 2),
        "focos_calor": focos_calor,
        "risco": risco
    })

df = pd.DataFrame(dados)
os.makedirs("data", exist_ok=True)
df.to_csv("data/dados_spaceagro.csv", index=False, encoding="utf-8")

print("Dataset criado com sucesso em: data/dados_spaceagro.csv")
print(df.head())
