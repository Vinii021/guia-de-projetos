import streamlit as st

st.title("Meu Guia de Projetos")
st.write("Escolha um projeto e veja o roteiro técnico completo.")
st.divider()

escolha = st.selectbox(
    "Selecione o tipo de projeto:",
    ["Mezanino", "Ar-condicionado", "Estrutura Metálica"]
)

if escolha == "Mezanino":
    st.write("Você quer fazer um Mezanino!")

if escolha == "Ar-condicionado":
    st.write("Você quer fazer um sistema de Ar-condicionado!")

if escolha == "Estrutura Metálica":
    st.write("Você quer fazer uma estrutura metálica")
    

