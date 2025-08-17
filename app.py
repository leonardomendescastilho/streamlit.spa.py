
import streamlit as st
from sidebar import render_sidebar
from views import inicio_view, graficos_view, tabelas_view

def login():
    st.title("Página de Login")
    with st.form("login_form"):
        username = st.text_input("Usuário")
        password = st.text_input("Senha", type="password")
        submitted = st.form_submit_button("Entrar")

        if submitted:
            if username == "admin" and password == "admin":
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.current_page = "inicio"  # Página padrão após login
                st.rerun()
            else:
                st.error("Usuário ou senha incorretos.")

def main_app():
    # Renderiza a barra lateral e a navegação
    render_sidebar()

    # Renderiza a view selecionada
    page = st.session_state.get("current_page", "inicio")
    if page == "inicio":
        inicio_view.render()
    elif page == "graficos":
        graficos_view.render()
    elif page == "tabelas":
        tabelas_view.render()

# --- Lógica Principal de Roteamento ---
st.set_page_config(page_title="Dashboard Dinâmico", layout="wide")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    login()
else:
    main_app()
