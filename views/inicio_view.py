
import streamlit as st

def render():
    st.title("🏠 Página Inicial")
    st.write(f"Bem-vindo à página inicial, {st.session_state.get('username', 'usuário')}!")
    st.markdown("""
    Este é o ponto de partida do seu dashboard. 

    Use a barra de navegação à esquerda para explorar as diferentes seções:
    - **Gráficos**: Para visualizações interativas dos dados.
    - **Tabelas**: Para uma análise detalhada e tabular.
    """)
