import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Carregar dados
df = pd.read_csv("data/dados_spaceagro.csv")

# Separar entradas e saída
X = df[["temperatura", "umidade", "chuva_mm", "ndvi", "focos_calor"]]
y = df["risco"]

# Dividir treino e teste
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Criar modelo
modelo = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Treinar modelo
modelo.fit(X_train, y_train)

# Avaliar modelo
y_pred = modelo.predict(X_test)
acuracia = accuracy_score(y_test, y_pred)

print("Modelo treinado com sucesso!")
print(f"Acurácia do modelo: {acuracia:.2%}")
print("\nRelatório de classificação:")
print(classification_report(y_test, y_pred))

# Salvar modelo
os.makedirs("models", exist_ok=True)
joblib.dump(modelo, "models/modelo_risco_spaceagro.pkl")
print("\nModelo salvo em: models/modelo_risco_spaceagro.pkl")
