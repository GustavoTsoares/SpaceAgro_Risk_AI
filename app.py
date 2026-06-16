import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="SpaceAgro Risk AI",
    page_icon="🛰️",
    layout="wide"
)

DATA_PATH = Path("data/dados_spaceagro.csv")
MODEL_PATH = Path("models/modelo_risco_spaceagro.pkl")

if not DATA_PATH.exists() or not MODEL_PATH.exists():
    st.error("Antes de abrir o dashboard, rode: python src/gerar_dados.py e depois python src/treinar_modelo.py")
    st.stop()

df = pd.read_csv(DATA_PATH)
modelo = joblib.load(MODEL_PATH)

st.sidebar.title("🛰️ SpaceAgro Risk AI")
pagina = st.sidebar.radio(
    "Navegação",
    ["Visão Geral", "Dashboard de Dados", "Previsão com IA", "Arquitetura da Solução"]
)

if pagina == "Visão Geral":
    st.title("🛰️ SpaceAgro Risk AI")
    st.subheader("Plataforma inteligente para previsão de risco agrícola e climático com dados espaciais")
    st.write("""
    O SpaceAgro Risk AI é uma prova de conceito desenvolvida para demonstrar como a Inteligência Artificial
    e as tecnologias digitais podem transformar a nova economia espacial e gerar impacto positivo na Terra.

    A solução utiliza dados simulados inspirados em satélites, sensores remotos e APIs climáticas para prever
    o nível de risco agrícola e climático de diferentes regiões brasileiras.
    """)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Regiões monitoradas", df["regiao"].nunique())
    col2.metric("Registros analisados", len(df))
    col3.metric("Temperatura média", f"{df['temperatura'].mean():.1f} °C")
    col4.metric("NDVI médio", f"{df['ndvi'].mean():.2f}")

    st.info("Objetivo: apoiar agricultores, empresas e órgãos públicos na tomada de decisão preventiva contra seca, baixa vegetação, focos de calor e riscos climáticos.")

elif pagina == "Dashboard de Dados":
    st.title("📊 Dashboard de Dados Espaciais e Climáticos")
    st.write("""
    Esta seção apresenta uma análise dos dados utilizados pelo modelo de IA. Os indicadores simulam informações
    que poderiam ser obtidas por satélites, sensores remotos e sistemas de monitoramento climático.
    """)

    col1, col2 = st.columns(2)
    with col1:
        fig_temp = px.bar(df.groupby("regiao", as_index=False)["temperatura"].mean(), x="regiao", y="temperatura", title="Temperatura média por região")
        st.plotly_chart(fig_temp, use_container_width=True)
    with col2:
        fig_ndvi = px.bar(df.groupby("regiao", as_index=False)["ndvi"].mean(), x="regiao", y="ndvi", title="NDVI médio por região")
        st.plotly_chart(fig_ndvi, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        fig_chuva = px.bar(df.groupby("regiao", as_index=False)["chuva_mm"].mean(), x="regiao", y="chuva_mm", title="Chuva média por região")
        st.plotly_chart(fig_chuva, use_container_width=True)
    with col4:
        fig_risco = px.pie(df, names="risco", title="Distribuição dos níveis de risco")
        st.plotly_chart(fig_risco, use_container_width=True)

    st.dataframe(df, use_container_width=True)

elif pagina == "Previsão com IA":
    st.title("🤖 Previsão de Risco com Inteligência Artificial")
    st.write("""
    Nesta tela, o usuário pode inserir indicadores climáticos e ambientais para que o modelo de Machine Learning
    classifique o risco da região como Baixo, Médio ou Alto.
    """)

    col1, col2 = st.columns(2)
    with col1:
        temperatura = st.slider("Temperatura (°C)", 15.0, 45.0, 32.0)
        umidade = st.slider("Umidade (%)", 10.0, 100.0, 45.0)
        chuva_mm = st.slider("Chuva acumulada (mm)", 0.0, 150.0, 25.0)
    with col2:
        ndvi = st.slider("NDVI - Índice de vegetação", 0.10, 0.90, 0.45)
        focos_calor = st.slider("Focos de calor detectados", 0, 20, 5)

    if st.button("Prever risco"):
        entrada = pd.DataFrame([{
            "temperatura": temperatura,
            "umidade": umidade,
            "chuva_mm": chuva_mm,
            "ndvi": ndvi,
            "focos_calor": focos_calor
        }])
        previsao = modelo.predict(entrada)[0]

        if previsao == "Alto":
            st.error("🔴 Risco previsto: ALTO")
            st.write("Recomendação: acionar alerta preventivo, priorizar irrigação, monitorar focos de calor e intensificar a análise da área.")
        elif previsao == "Médio":
            st.warning("🟠 Risco previsto: MÉDIO")
            st.write("Recomendação: acompanhar a evolução dos indicadores e preparar ações preventivas.")
        else:
            st.success("🟢 Risco previsto: BAIXO")
            st.write("Recomendação: manter o monitoramento regular da região.")

elif pagina == "Arquitetura da Solução":
    st.title("☁️ Arquitetura da Solução")
    st.write("""
    A arquitetura proposta conecta dados espaciais, sensores, APIs climáticas, processamento em nuvem e um modelo
    de Inteligência Artificial para gerar alertas e apoiar a tomada de decisão.
    """)

    st.markdown("""
    ```text
    Satélites / Sensores / APIs Climáticas
                    ↓
          AWS S3 - Armazenamento dos dados
                    ↓
          AWS Lambda - Processamento automático
                    ↓
          Modelo de Machine Learning
                    ↓
          Dashboard Streamlit / API Gateway
                    ↓
      Agricultores, Defesa Civil e Empresas
    ```
    """)

    st.write("""
    Em uma versão real, os dados poderiam ser recebidos de satélites, sensores IoT e APIs meteorológicas.
    A AWS seria utilizada para armazenar, processar e disponibilizar os dados de forma escalável.
    """)
    st.success("Essa arquitetura demonstra como a computação em nuvem e a IA podem transformar dados espaciais em decisões práticas para a Terra.")
