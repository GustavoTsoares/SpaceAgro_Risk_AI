# SpaceAgro Risk AI

## Sub Global Solution 2026.1 - FIAP

### Autor

Nome: Gustavo Trindade Soares
RM: 567848

---

## 1. Descrição do Projeto

O **SpaceAgro Risk AI** é uma prova de conceito desenvolvida para demonstrar como a Inteligência Artificial e as tecnologias digitais podem transformar a nova economia espacial e gerar impacto positivo na Terra.

A solução utiliza dados simulados inspirados em satélites, sensores remotos e APIs climáticas para prever o nível de risco agrícola e climático de diferentes regiões brasileiras.

O sistema analisa indicadores como temperatura, umidade, chuva acumulada, NDVI e focos de calor para classificar o risco de uma região como **Baixo**, **Médio** ou **Alto**.

---

## 2. Problema

Satélites e tecnologias espaciais são cada vez mais importantes para monitorar a Terra. No agronegócio, essas tecnologias podem ajudar na identificação de áreas sob risco de seca, baixa vegetação, focos de calor e perdas de produtividade.

O problema abordado por este projeto é a necessidade de transformar dados espaciais e climáticos em informações simples, visuais e úteis para tomada de decisão.

---

## 3. Solução Proposta

A solução proposta é uma plataforma inteligente capaz de:

* analisar dados climáticos e ambientais;
* simular informações obtidas por satélites e sensores remotos;
* treinar um modelo de Machine Learning;
* prever o nível de risco agrícola/climático;
* apresentar os resultados em um dashboard interativo;
* propor uma arquitetura em nuvem com AWS.

---

## 4. Tecnologias Utilizadas

* Python
* Pandas
* NumPy
* Scikit-learn
* Random Forest Classifier
* Streamlit
* Plotly
* Joblib
* AWS S3
* AWS Lambda
* API Gateway
* Machine Learning
* Análise de Dados

---

## 5. Funcionalidades do MVP

O MVP desenvolvido possui as seguintes telas:

### Visão Geral

Apresenta a proposta do projeto, métricas gerais e o objetivo da solução.

### Dashboard de Dados

Exibe gráficos sobre temperatura, chuva, NDVI, focos de calor e distribuição dos níveis de risco.

### Previsão com IA

Permite inserir indicadores ambientais e climáticos para que o modelo de Machine Learning classifique o risco como Baixo, Médio ou Alto.

### Arquitetura da Solução

Mostra como a solução poderia funcionar em uma arquitetura em nuvem utilizando serviços AWS.

---

## 6. Dataset

O dataset utilizado foi gerado de forma simulada para representar dados que poderiam ser obtidos por satélites, sensores remotos e APIs climáticas.

Campos utilizados:

* região;
* temperatura;
* umidade;
* chuva acumulada em milímetros;
* NDVI;
* focos de calor;
* nível de risco.

O NDVI é utilizado como um indicador de vegetação. Valores mais baixos indicam menor vigor da vegetação e maior possibilidade de risco ambiental ou agrícola.

---

## 7. Modelo de Inteligência Artificial

O modelo utilizado foi o **Random Forest Classifier**, um algoritmo de Machine Learning supervisionado utilizado para classificação.

Entradas do modelo:

* temperatura;
* umidade;
* chuva acumulada;
* NDVI;
* focos de calor.

Saída do modelo:

* Baixo risco;
* Médio risco;
* Alto risco.

---

## 8. Arquitetura Proposta

A arquitetura proposta conecta dados espaciais, sensores, APIs climáticas, processamento em nuvem e um modelo de Inteligência Artificial.

Fluxo da solução:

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

Em uma versão real, os dados poderiam ser coletados de satélites, sensores IoT e APIs meteorológicas. A AWS seria utilizada para armazenar, processar e disponibilizar as informações de forma escalável.

---

## 9. Como Executar o Projeto

### 1. Clonar o repositório

```bash
git clone link-do-repositorio
```

### 2. Entrar na pasta do projeto

```bash
cd SpaceAgro_Risk_AI
```

### 3. Criar o ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

No Windows:

```bash
venv\Scripts\activate
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 6. Gerar o dataset

```bash
python src/gerar_dados.py
```

### 7. Treinar o modelo

```bash
python src/treinar_modelo.py
```

### 8. Executar o dashboard

```bash
streamlit run app.py
```

---

## 10. Resultados Esperados

Com a solução, espera-se:

* apoiar a tomada de decisão no agronegócio;
* antecipar riscos climáticos e ambientais;
* reduzir impactos causados por seca e focos de calor;
* transformar dados espaciais em informações acessíveis;
* demonstrar o uso prático da Inteligência Artificial na nova economia espacial.

---

## 11. Conclusão

O SpaceAgro Risk AI demonstra como tecnologias espaciais, Inteligência Artificial, análise de dados e computação em nuvem podem ser combinadas para gerar impacto positivo na Terra.

A solução mostra que dados originados por satélites, sensores e sistemas digitais podem ser transformados em alertas, previsões e dashboards inteligentes para apoiar decisões em setores estratégicos como o agronegócio, meio ambiente e defesa civil.

---

## 12. Links

Link do repositório GitHub: https://github.com/GustavoTsoares/SpaceAgro_Risk_AI  
Link do vídeo demonstrativo: https://youtu.be/lzdVsWnOpPY?is=OimrdZaAw-_1f0FP  
