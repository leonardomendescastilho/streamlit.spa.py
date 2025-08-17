
import streamlit as st
import pandas as pd
import numpy as np

def render():
    st.title("📊 Gráficos Interativos")

    @st.cache_data
    def load_data():
        data = {
            'Vendas': np.random.randint(100, 1000, size=20),
            'Custos': np.random.randint(50, 500, size=20),
            'Lucro': np.random.randint(50, 500, size=20),
            'Data': pd.to_datetime(pd.date_range('2023-01-01', periods=20, freq='M'))
        }
        df = pd.DataFrame(data)
        df.set_index('Data', inplace=True)
        return df

    df = load_data()

    st.subheader("Gráfico de Linha: Vendas e Custos ao Longo do Tempo")
    st.line_chart(df[['Vendas', 'Custos']])

    st.subheader("Gráfico de Barras: Lucro Mensal")
    st.bar_chart(df['Lucro'])

    st.subheader("Gráfico de Área: Vendas Acumuladas")
    st.area_chart(df['Vendas'].cumsum())
