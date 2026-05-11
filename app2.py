import streamlit as st

st.set_page_config(
    page_title="Guia de Projetos ",
    page_icon="⚙️",
    layout="wide"
)

# CSS customizado
st.markdown("""
<style>
    .main { background-color: #0f1117; }
    .stSelectbox label { font-size: 18px; font-weight: bold; }
    .card {
        background: #1e2130;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        border-left: 4px solid #4f8bf9;
    }
    .card-green { border-left: 4px solid #21c55d; }
    .card-orange { border-left: 4px solid #f97316; }
    .card-purple { border-left: 4px solid #a855f7; }
    .titulo-projeto {
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 8px;
    }
    .tag {
        display: inline-block;
        background: #2d3148;
        border-radius: 6px;
        padding: 4px 10px;
        margin: 4px;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ---- DADOS DOS PROJETOS ----
projetos = {
    "🏗️ Mezanino": {
        "descricao": "Estrutura elevada intermediária em aço, usada para ampliar área útil sem construção civil.",
        "nbrs": [
            ("NBR 6120:2019", "Cargas para o cálculo de estruturas"),
            ("NBR 6355:2012", "Perfis estruturais de aço formados a frio"),
            ("NBR 8800:2008", "Projeto de estruturas de aço e mistas"),
            ("NBR 14762:2010", "Dimensionamento de estruturas de aço formadas a frio"),
            ("NBR 6118:2014", "Projeto de estruturas de concreto (pilares/fundação)"),
        ],
        "materiais": [
            "Perfil W (viga principal e secundária)",
            "Steel deck (forro do piso)",
            "Concreto sobre steel deck",
            "Parafusos de alta resistência (A325 ou A490)",
            "Chumbadores químicos (fixação nos pilares)",
            "Guarda-corpo e escada de acesso",
            "Tinta anticorrosiva (primer + acabamento)",
        ],
        "etapas": [
            ("1", "Definir carga de uso", "Carga acidental conforme NBR 6120 (ex: depósito = 3 kN/m², escritório = 2 kN/m²)"),
            ("2", "Calcular carga total", "Carga permanente (peso próprio) + carga acidental × fator de majoração (γf = 1,4)"),
            ("3", "Dimensionar laje", "Escolher espessura do steel deck e verificar momento resistente"),
            ("4", "Dimensionar vigas secundárias", "M = q × L² / 8 → verificar perfil W pelo Wx necessário"),
            ("5", "Dimensionar vigas principais", "Recebem reação das vigas secundárias → maior esforço"),
            ("6", "Verificar flecha", "δ ≤ L/300 (vigas com revestimento) ou L/250"),
            ("7", "Dimensionar pilares", "Flambagem: λ = kL/r → verificar perfil por compressão"),
            ("8", "Detalhar ligações", "Parafusos ou solda → calcular resistência ao cisalhamento"),
            ("9", "Fundação", "Calcular carga total → dimensionar sapata ou chumbador"),
        ],
        "dica": "No Maranhão, o perfil W é mais acessível e econômico. Prefira fornecedores como Açotubo ou distribuidoras locais. Solicite orçamento com o peso total em kg calculado no projeto.",
        "cor": "#4f8bf9"
    },

    "❄️ Ar-condicionado": {
        "descricao": "Sistema de climatização para controle de temperatura, umidade e qualidade do ar em ambientes.",
        "nbrs": [
            ("NBR 16401:2008", "Instalações de ar-condicionado — partes 1, 2 e 3"),
            ("NBR 6401:1980", "Instalações centrais de ar-condicionado (antiga, ainda usada)"),
            ("ASHRAE 62.1", "Ventilação e qualidade do ar interior"),
            ("NBR 5410:2004", "Instalações elétricas de baixa tensão (parte elétrica)"),
            ("RDC 50 (ANVISA)", "Para ambientes de saúde"),
        ],
        "materiais": [
            "Unidade evaporadora (fan coil ou split)",
            "Unidade condensadora (externa)",
            "Dutos retangulares ou circulares (chapa galvanizada)",
            "Isolamento térmico (elastômero ou lã de vidro)",
            "Difusores e grelhas de insuflamento/retorno",
            "Tubulação de cobre (líquido e gás)",
            "Dreno condensado (PVC)",
            "Quadro elétrico dedicado",
        ],
        "etapas": [
            ("1", "Calcular carga térmica", "Método ASHRAE ou simplificado: área × fator climático (em São Luís: ~800 BTU/m²)"),
            ("2", "Definir tipo de sistema", "Split hi-wall, VRF, fan coil + chiller — depende do porte"),
            ("3", "Selecionar equipamentos", "Capacidade em BTU/h ou TR (1 TR = 12.000 BTU/h)"),
            ("4", "Dimensionar dutos", "Método da perda de carga: velocidade ≤ 5 m/s em ambientes silenciosos"),
            ("5", "Calcular renovação de ar", "NBR 16401: mínimo de ar externo por pessoa e por m²"),
            ("6", "Definir pontos de insuflamento", "Distribuição uniforme, evitar jato direto nas pessoas"),
            ("7", "Dimensionar tubulação de cobre", "Conforme capacidade do equipamento e comprimento equivalente"),
            ("8", "Parte elétrica", "Calcular corrente, disjuntor e fio para cada equipamento"),
            ("9", "Memorial de cálculo", "Documentar todos os critérios e resultados para aprovação"),
        ],
        "dica": "Em São Luís, por ser cidade litorânea e quente, use fator de carga mínimo de 800 BTU/m² para ambientes comerciais. Para residências bem sombreadas pode usar 600 BTU/m².",
        "cor": "#21c55d"
    },

    "🔩 Estrutura Metálica": {
        "descricao": "Estrutura em aço para galpões, coberturas, passarelas e edificações industriais.",
        "nbrs": [
            ("NBR 8800:2008", "Projeto de estruturas de aço e mistas de aço e concreto"),
            ("NBR 6120:2019", "Cargas para o cálculo de estruturas"),
            ("NBR 6123:1988", "Forças devidas ao vento em edificações"),
            ("NBR 6355:2012", "Perfis estruturais de aço formados a frio"),
            ("NBR 7190:1997", "Projeto de estruturas de madeira (telhas e fechamento)"),
            ("NBR 14762:2010", "Estruturas de aço formadas a frio"),
        ],
        "materiais": [
            "Perfis laminados (W, H, U, L, T)",
            "Perfis formados a frio (calha, ômega, Z)",
            "Chapas e eletrodos de solda",
            "Parafusos de alta resistência",
            "Telhas metálicas (trapezoidal ou termoacústica)",
            "Contraventamento (diagonal ou X)",
            "Tinta anticorrosiva e esmalte sintético",
            "Chumbadores e placas de base",
        ],
        "etapas": [
            ("1", "Definir geometria", "Vão, altura, inclinação do telhado, modulação entre pórticos"),
            ("2", "Levantar cargas", "Peso próprio + telha + vento (NBR 6123) + carga de uso + sobrecarga de neve (se aplicável)"),
            ("3", "Modelar estrutura", "Software como FTOOL, SAP2000, Mastan2 (gratuito) ou cálculo manual"),
            ("4", "Dimensionar tesouras/pórticos", "Verificar esforços normais, cortantes e momentos"),
            ("5", "Dimensionar pilares", "Verificar flambagem — comprimento efetivo kL"),
            ("6", "Dimensionar terças", "Perfis frios (Z ou ômega) apoiados nas tesouras"),
            ("7", "Verificar contraventamento", "Estabilidade lateral e longitudinal do galpão"),
            ("8", "Detalhar ligações", "Ligações parafusadas ou soldadas — calcular resistência"),
            ("9", "Fundações", "Sapatas isoladas ou blocos — verificar recalque e capacidade do solo"),
        ],
        "dica": "Para galpões simples, o software FTOOL (gratuito, da PUC-Rio) é excelente para análise estrutural 2D. Para projetos maiores, o Mastan2 é uma boa opção gratuita.",
        "cor": "#f97316"
    },

    "💧 Instalações Hidráulicas": {
        "descricao": "Dimensionamento de sistemas de água fria, água quente, esgoto e águas pluviais.",
        "nbrs": [
            ("NBR 5626:2020", "Sistemas prediais de água fria e água quente"),
            ("NBR 8160:1999", "Sistemas prediais de esgoto sanitário"),
            ("NBR 10844:1989", "Instalações prediais de águas pluviais"),
            ("NBR 7229:1993", "Projeto, construção e operação de sistemas de tanques sépticos"),
        ],
        "materiais": [
            "Tubos e conexões de PVC (esgoto e pluvial)",
            "Tubos de CPVC ou PPR (água quente)",
            "Tubos de PVC soldável (água fria)",
            "Caixas d'água (fibra ou polietileno)",
            "Registros e válvulas",
            "Sifões, ralos e caixas de inspeção",
            "Bomba de pressurização (se necessário)",
        ],
        "etapas": [
            ("1", "Levantar pontos de consumo", "Quantificar louças, torneiras, chuveiros — pesos de cada ponto (NBR 5626)"),
            ("2", "Calcular vazão total", "Método dos pesos: Σ pesos → tabela NBR 5626 → vazão em L/s"),
            ("3", "Dimensionar tubulações", "Diâmetro mínimo por trecho — velocidade entre 0,5 e 3 m/s"),
            ("4", "Calcular reservatório", "Volume = consumo diário × dias de reserva (mínimo 1 dia)"),
            ("5", "Dimensionar esgoto", "Declividade mínima 2% para tubos até 75mm, 1% acima disso"),
            ("6", "Águas pluviais", "Calcular área de contribuição × intensidade de chuva local"),
            ("7", "Memorial descritivo", "Documentar todos os critérios e especificações de materiais"),
        ],
        "dica": "Em São Luís, use a curva IDF do INMET/MA para cálculo de águas pluviais. A intensidade de chuva é alta — não subestime as calhas e condutores.",
        "cor": "#a855f7"
    },
}

# ---- INTERFACE ----
st.markdown("# ⚙️ Guia de Projetos")
st.markdown("**Empresa Júnior — Roteiro técnico para projetos **")
st.divider()

col1, col2 = st.columns([1, 2])

with col1:
    escolha = st.selectbox(
        "Selecione o tipo de projeto:",
        list(projetos.keys()),
        index=0
    )

dados = projetos[escolha]

st.markdown(f"### {escolha}")
st.info(dados["descricao"])

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["📋 NBRs", "🔩 Materiais", "📐 Etapas de Cálculo", "💡 Dica Regional"])

with tab1:
    st.subheader("Normas Técnicas Necessárias")
    for codigo, descricao in dados["nbrs"]:
        col_a, col_b = st.columns([1, 3])
        with col_a:
            st.markdown(f"**{codigo}**")
        with col_b:
            st.markdown(descricao)
        st.divider()

with tab2:
    st.subheader("Materiais Principais")
    for i, material in enumerate(dados["materiais"]):
        st.markdown(f"✅ {material}")

with tab3:
    st.subheader("Roteiro de Cálculo")
    for num, titulo, detalhe in dados["etapas"]:
        with st.expander(f"Etapa {num} — {titulo}"):
            st.write(detalhe)

with tab4:
    st.subheader("💡 Dica para sua região")
    st.success(dados["dica"])

st.divider()
st.caption("Desenvolvido para uso interno da Empresa Júnior. Sempre consulte as normas vigentes completas.")