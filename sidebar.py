
import streamlit as st


def render_sidebar():
    with st.sidebar:

        st.markdown("---")

        # Botões de navegação
        if st.button("🏠 Início", key="inicio", type="secondary", width="stretch"):
            st.session_state.current_page = "inicio"
            st.rerun()

        if st.button("📊 Gráficos", key="graficos", type="secondary", width="stretch"):
            st.session_state.current_page = "graficos"
            st.rerun()

        if st.button("📈 Tabelas", key="tabelas", type="secondary", width="stretch"):
            st.session_state.current_page = "tabelas"
            st.rerun()

        # Espaçador para empurrar o botão de sair para baixo
        st.markdown("<div style='margin-top: 300px;'></div>",
                    unsafe_allow_html=True)
        st.markdown("---")
        if st.button("Sair", key="sair", type="primary", width="stretch"):
            # Limpa todo o session_state para um logout completo
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
