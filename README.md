# Estudo de Caso: Single-Page Application (SPA) com Streamlit

Este projeto é um caso de estudo que demonstra como estruturar uma aplicação web de análise de dados em Python usando o padrão de Single-Page Application (SPA) com a biblioteca Streamlit.

A aplicação inclui:
- Sistema de login.
- Navegação customizada em uma barra lateral (sidebar), com o botão de sair posicionado no final.
- Roteamento de páginas controlado via `st.session_state`, desabilitando o mecanismo padrão do Streamlit para controle total da navegação.
- Múltiplas "views" (Início, Gráficos, Tabelas) carregadas dinamicamente em uma única página.

## Como Executar

1.  **Crie e ative um ambiente virtual:**
    ```bash
    # Crie o ambiente (se ainda não existir)
    python -m venv venv

    # Ative o ambiente (Windows)
    .\venv\Scripts\activate
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Execute a aplicação:**
    ```bash
    streamlit run app.py
    ```

### Credenciais para Login

-   **Usuário:** `admin`
-   **Senha:** `admin`
