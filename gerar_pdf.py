from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    Table,
    TableStyle,
    Preformatted
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
import os


PDF_PATH = "docs/SpaceAgro_Risk_AI.pdf"


def add_image_if_exists(elements, image_path, width=16 * cm):
    if os.path.exists(image_path):
        img = Image(image_path)
        img._restrictSize(width, 11 * cm)
        elements.append(img)
        elements.append(Spacer(1, 0.4 * cm))
    else:
        elements.append(Paragraph(f"<b>Imagem não encontrada:</b> {image_path}", styles["Normal"]))
        elements.append(Spacer(1, 0.3 * cm))


styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="TitleCenter",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=22,
    leading=28,
    textColor=colors.HexColor("#1F4E79"),
    spaceAfter=20
))

styles.add(ParagraphStyle(
    name="SubtitleCenter",
    parent=styles["Heading2"],
    alignment=TA_CENTER,
    fontSize=14,
    textColor=colors.HexColor("#333333"),
    spaceAfter=16
))

styles.add(ParagraphStyle(
    name="Justify",
    parent=styles["Normal"],
    alignment=TA_JUSTIFY,
    fontSize=10.5,
    leading=15,
    spaceAfter=10
))

styles.add(ParagraphStyle(
    name="Section",
    parent=styles["Heading1"],
    fontSize=16,
    leading=20,
    textColor=colors.HexColor("#1F4E79"),
    spaceBefore=14,
    spaceAfter=10
))

styles.add(ParagraphStyle(
    name="SubSection",
    parent=styles["Heading2"],
    fontSize=13,
    leading=16,
    textColor=colors.HexColor("#2F75B5"),
    spaceBefore=10,
    spaceAfter=8
))


doc = SimpleDocTemplate(
    PDF_PATH,
    pagesize=A4,
    rightMargin=2 * cm,
    leftMargin=2 * cm,
    topMargin=2 * cm,
    bottomMargin=2 * cm
)

elements = []

# Capa
elements.append(Spacer(1, 3 * cm))
elements.append(Paragraph("SpaceAgro Risk AI", styles["TitleCenter"]))
elements.append(Paragraph("Plataforma Inteligente para Previsão de Risco Agrícola e Climático com Dados Espaciais", styles["SubtitleCenter"]))
elements.append(Spacer(1, 1 * cm))
elements.append(Paragraph("<b>Sub Global Solution 2026.1 - FIAP</b>", styles["SubtitleCenter"]))
elements.append(Spacer(1, 2 * cm))

dados_aluno = [
    ["Aluno", "Gustavo Trindade Soares"],
    ["RM", "567848"],
    ["Curso", "Inteligência Artificial"],
    ["Projeto", "Prova de Conceito - MVP Funcional"]
]

table = Table(dados_aluno, colWidths=[5 * cm, 9 * cm])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#D9EAF7")),
    ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
    ("ALIGN", (0, 0), (-1, -1), "LEFT"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("PADDING", (0, 0), (-1, -1), 8),
]))
elements.append(table)
elements.append(PageBreak())

# Introdução
elements.append(Paragraph("1. Introdução", styles["Section"]))
elements.append(Paragraph(
    "A exploração espacial deixou de ser apenas um campo científico e passou a representar uma das principais "
    "frentes tecnológicas, econômicas e estratégicas do mundo atual. Satélites são utilizados para monitorar o clima, "
    "acompanhar o agronegócio, prevenir desastres, rastrear mudanças ambientais e gerar grandes volumes de dados "
    "para governos, empresas e centros de pesquisa.",
    styles["Justify"]
))
elements.append(Paragraph(
    "Dentro desse contexto, o projeto SpaceAgro Risk AI foi desenvolvido como uma prova de conceito para demonstrar "
    "como a Inteligência Artificial, a análise de dados, os dashboards inteligentes e a computação em nuvem podem "
    "transformar dados espaciais em decisões práticas para a Terra.",
    styles["Justify"]
))

# Problema
elements.append(Paragraph("2. Problema", styles["Section"]))
elements.append(Paragraph(
    "O agronegócio depende diretamente de variáveis ambientais como temperatura, umidade, chuva, vegetação e focos "
    "de calor. Quando essas informações não são analisadas de forma integrada, produtores, empresas e órgãos públicos "
    "podem tomar decisões tarde demais, aumentando prejuízos causados por seca, queimadas, baixa produtividade e "
    "degradação ambiental.",
    styles["Justify"]
))
elements.append(Paragraph(
    "O problema escolhido para este projeto é a dificuldade de transformar dados climáticos e espaciais em uma "
    "classificação simples, visual e útil de risco agrícola e climático.",
    styles["Justify"]
))

# Solução
elements.append(Paragraph("3. Solução Proposta", styles["Section"]))
elements.append(Paragraph(
    "O SpaceAgro Risk AI é uma plataforma inteligente que utiliza dados simulados inspirados em satélites, sensores "
    "remotos e APIs climáticas para prever o nível de risco agrícola e climático de diferentes regiões brasileiras.",
    styles["Justify"]
))
elements.append(Paragraph(
    "A solução analisa temperatura, umidade, chuva acumulada, NDVI e focos de calor. A partir desses dados, um modelo "
    "de Machine Learning classifica o risco como Baixo, Médio ou Alto. Os resultados são apresentados em um dashboard "
    "interativo desenvolvido com Streamlit.",
    styles["Justify"]
))

# Desenvolvimento
elements.append(Paragraph("4. Desenvolvimento do MVP", styles["Section"]))
elements.append(Paragraph(
    "O MVP foi desenvolvido em Python e organizado em módulos. Primeiro, foi gerado um dataset simulado com dados "
    "ambientais e climáticos. Em seguida, foi treinado um modelo de classificação utilizando Random Forest. Por fim, "
    "foi criada uma aplicação em Streamlit para exibir os dados, permitir previsões e apresentar a arquitetura proposta.",
    styles["Justify"]
))

tech_data = [
    ["Tecnologia", "Uso no Projeto"],
    ["Python", "Linguagem principal do sistema"],
    ["Pandas e NumPy", "Manipulação e geração de dados"],
    ["Scikit-learn", "Treinamento do modelo de Machine Learning"],
    ["Random Forest", "Classificação do risco agrícola/climático"],
    ["Streamlit", "Criação do dashboard interativo"],
    ["Plotly", "Visualização dos gráficos"],
    ["Joblib", "Salvamento do modelo treinado"],
    ["AWS", "Arquitetura conceitual de nuvem"]
]

tech_table = Table(tech_data, colWidths=[5 * cm, 10 * cm])
tech_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("PADDING", (0, 0), (-1, -1), 6),
]))
elements.append(tech_table)
elements.append(Spacer(1, 0.4 * cm))

# Dataset
elements.append(Paragraph("5. Dataset", styles["Section"]))
elements.append(Paragraph(
    "O dataset utilizado foi gerado de forma simulada para representar dados que poderiam ser obtidos por satélites, "
    "sensores remotos e APIs climáticas. Os campos utilizados foram: região, temperatura, umidade, chuva acumulada, "
    "NDVI, focos de calor e nível de risco.",
    styles["Justify"]
))
elements.append(Paragraph(
    "O NDVI foi utilizado como indicador de vegetação. Valores mais baixos indicam menor vigor da vegetação e maior "
    "possibilidade de risco ambiental ou agrícola.",
    styles["Justify"]
))

# Modelo
elements.append(Paragraph("6. Modelo de Inteligência Artificial", styles["Section"]))
elements.append(Paragraph(
    "O modelo utilizado foi o Random Forest Classifier, algoritmo supervisionado de Machine Learning adequado para "
    "tarefas de classificação. Ele recebe como entrada os indicadores ambientais e retorna a classe de risco prevista.",
    styles["Justify"]
))
elements.append(Paragraph("<b>Entradas do modelo:</b> temperatura, umidade, chuva acumulada, NDVI e focos de calor.", styles["Justify"]))
elements.append(Paragraph("<b>Saída do modelo:</b> Baixo risco, Médio risco ou Alto risco.", styles["Justify"]))

code_model = """modelo = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

modelo.fit(X_train, y_train)
y_pred = modelo.predict(X_test)

acuracia = accuracy_score(y_test, y_pred)
joblib.dump(modelo, "models/modelo_risco_spaceagro.pkl")"""

elements.append(Paragraph("Trecho principal do treinamento do modelo:", styles["SubSection"]))
elements.append(Preformatted(code_model, styles["Code"]))
elements.append(PageBreak())

# Prints do sistema
elements.append(Paragraph("7. Interface e Resultados do Dashboard", styles["Section"]))

elements.append(Paragraph("7.1 Visão Geral", styles["SubSection"]))
add_image_if_exists(elements, "assets/dashboard_visao_geral.png")

elements.append(Paragraph("7.2 Dashboard de Dados", styles["SubSection"]))
add_image_if_exists(elements, "assets/dashboard_dados.png")

elements.append(Paragraph("7.3 Previsão com IA", styles["SubSection"]))
add_image_if_exists(elements, "assets/previsao_ia.png")

elements.append(Paragraph("7.4 Arquitetura da Solução", styles["SubSection"]))
add_image_if_exists(elements, "assets/arquitetura_solucao.png")

elements.append(Paragraph("7.5 Terminal com Modelo Treinado", styles["SubSection"]))
add_image_if_exists(elements, "assets/terminal_modelo.png")

# Arquitetura
elements.append(PageBreak())
elements.append(Paragraph("8. Arquitetura da Solução", styles["Section"]))
elements.append(Paragraph(
    "A arquitetura proposta conecta dados espaciais, sensores, APIs climáticas, processamento em nuvem e um modelo "
    "de Inteligência Artificial para gerar alertas e apoiar a tomada de decisão.",
    styles["Justify"]
))

architecture = """Satélites / Sensores / APIs Climáticas
                ↓
AWS S3 - Armazenamento dos dados
                ↓
AWS Lambda - Processamento automático
                ↓
Modelo de Machine Learning
                ↓
Dashboard Streamlit / API Gateway
                ↓
Agricultores, Defesa Civil e Empresas"""

elements.append(Preformatted(architecture, styles["Code"]))
elements.append(Paragraph(
    "Em uma versão real, os dados poderiam ser recebidos por satélites, sensores IoT e APIs meteorológicas. A AWS "
    "seria utilizada para armazenamento, processamento serverless, disponibilização por API e integração com o dashboard.",
    styles["Justify"]
))

# Resultados esperados
elements.append(Paragraph("9. Resultados Esperados", styles["Section"]))
elements.append(Paragraph(
    "Com a solução, espera-se apoiar a tomada de decisão no agronegócio, antecipar riscos climáticos e ambientais, "
    "reduzir impactos causados por seca e focos de calor, transformar dados espaciais em informações acessíveis e "
    "demonstrar o uso prático da Inteligência Artificial na nova economia espacial.",
    styles["Justify"]
))

# Conclusão
elements.append(Paragraph("10. Conclusão", styles["Section"]))
elements.append(Paragraph(
    "O SpaceAgro Risk AI demonstra como tecnologias espaciais, Inteligência Artificial, análise de dados e computação "
    "em nuvem podem ser combinadas para gerar impacto positivo na Terra. A solução mostra que dados originados por "
    "satélites, sensores e sistemas digitais podem ser transformados em alertas, previsões e dashboards inteligentes "
    "para apoiar setores estratégicos como agronegócio, meio ambiente e defesa civil.",
    styles["Justify"]
))

# Links
elements.append(Paragraph("11. Links da Entrega", styles["Section"]))
elements.append(Paragraph("<b>Link do repositório GitHub:</b> https://github.com/GustavoTsoares/SpaceAgro_Risk_AI", styles["Justify"]))
elements.append(Paragraph("<b>Link do vídeo demonstrativo:</b> https://youtu.be/lzdVsWnOpPY?is=OimrdZaAw-_1f0FP", styles["Justify"]))
os.makedirs("docs", exist_ok=True)
doc.build(elements)

print(f"PDF gerado com sucesso em: {PDF_PATH}")
