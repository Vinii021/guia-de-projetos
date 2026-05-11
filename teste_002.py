import streamlit as st 

st.set_page_config(
    page_title="GUIA DE PROJETOS",
    page_icon="📋",
    layout="wide",
)

st.title("Guia de Projetos")
st.write("Escolha um Projeto")
st.divider()

escolha = st.selectbox(
    "Selecione um projeto:",
    ["Mezanino", "Ar-condicionado", "Estrutura metalica"]
)


if escolha == "Mezanino":
    st.write("você escolheu o projeto de mezanino")
    st.subheader("📋 NBRs necessárias")

    NBRs = [
        "NBR 6120 - cargas para cálculo",
        "NBR 8800 - Projeto de estruturas de aço",
        "NBR 14762 -  Dimensionamento de estruturas de aço"
    ]

    st.divider()
    st.subheader("📐 Etapas de Cálculo")

    # cada etapa tem 3 partes: número, título e explicação
    etapas = [
        ("1", "Definir carga de uso",
         "Consulte a NBR 6120. Depósito = 3 kN/m². Escritório = 2 kN/m². Caso for simular converter para KGF ou N "),

        ("2", "Calcular momento fletor",
         "Fórmula: M = q × L² dividido por 8. Onde q = carga e L = vão da viga"),

        ("3", "Dimensionar perfil W",
         "Calcule o Wx necessário. Depois escolha o perfil na tabela ABNT"),

        ("4", "Verificar flecha",
         "A flecha máxima permitida é L dividido por 300. Se passar, use perfil maior"),
    ]

    for numero, titulo, detalhe in etapas:
        with st.expander(f"Etapa {numero} — {titulo}"):
            st.write(detalhe)

    for nbr in NBRs:
        st.write("✅", nbr)

if escolha == "Ar-condicionado":
    st.write("você escolheu fazer um sistema de ar-condicionado")
    st.subheader("📋 NBRs necessárias")

    NBRs = [
        "NBR 16401 (parte 1 e 2) instalações e manutenção de sistemas centrais e unitários de ar-condicionado ",
        "NBR 16655-1 projeto e instalação",
        "NBR 12 Segurança do trabalho"
    ]

    for nbr in NBRs:
        st.write("✅", nbr)

if escolha == "Estrutura metalica":
    st.write("você escolheu estrutura metalica")

    NBRs = [
        "NBR 8800 Estrutura de Aço",
        "NBR 14762 dimensionamento em estrutura de aço"
    ]
