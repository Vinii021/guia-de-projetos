import streamlit as st 

st.title('guia de projetos')
st.write("Escolha um projeto e veja o roteiro técnico completo.")
st.divider()

escolha = st.selectbox(
    "selecione o tipo de projeto:",
    ["Mezanino", "AR-CONDICIONADO", "ESTRUTURA METÁLICA"]
)

if escolha == "Mezanino":
    st.write("você quer fazer um mezanino")

if escolha == "AR-CONDICIONADO":
    st.write("você quer fazer um sistema de ar-condicionado")

if escolha == "ESTRUTURA METÁLICA":
    st.write("você escolheu Estrutura Metálica")
