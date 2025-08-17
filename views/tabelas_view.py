
import streamlit as st
import pandas as pd
import numpy as np

def render():
    st.title("📈 Tabelas e Análise de Dados")

    @st.cache_data
    def load_data():
        data = {
            'Produto': [f'Produto {i}' for i in range(1, 21)],
            'Categoria': np.random.choice(['Eletrônicos', 'Móveis', 'Roupas', 'Livros'], 20),
            'Vendas': np.random.randint(100, 1000, size=20),
            'Estoque': np.random.randint(0, 50, size=20),
        }
        return pd.DataFrame(data)

    df = load_data()

    st.subheader("Tabela de Dados Completa")
    st.dataframe(df, use_container_width=True)

    st.subheader("Filtro por Categoria")
    categorias = df['Categoria'].unique()
    cat_selecionada = st.selectbox("Selecione uma categoria para filtrar:", categorias)

    df_filtrado = df[df['Categoria'] == cat_selecionada]
    st.write(f"Exibindo produtos da categoria: **{cat_selecionada}**")
    st.dataframe(df_filtrado, use_container_width=True)
