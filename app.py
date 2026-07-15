import streamlit as st
import pandas as pd
import os

# Função para carregar os dados de forma segura
@st.cache_data
def load_data():
    # O caminho base é onde o app.py está localizado
    base_path = os.path.dirname(__file__)
    
    # Nome dos arquivos conforme estão no seu GitHub
    arquivos = {
        "cargas": "00 - Dimensionamento Cálice de Fundação.xlsx - Tab_Planta_de_Carga.csv",
        "consolo": "00 - Dimensionamento Cálice de Fundação.xlsx - Consolo.csv",
        "bd_consolo": "00 - Dimensionamento Cálice de Fundação.xlsx - bd_consolo.csv",
        "tabela_aco": "00 - Dimensionamento Cálice de Fundação.xlsx - tabela_aço.csv"
    }
    
    data = {}
    for key, filename in arquivos.items():
        caminho_completo = os.path.join(base_path, filename)
        if os.path.exists(caminho_completo):
            data[key] = pd.read_csv(caminho_completo)
        else:
            st.error(f"Arquivo não encontrado: {filename}. Verifique se o nome no GitHub está idêntico.")
            data[key] = None
    return data

# Carrega os dados
data = load_data()
df_cargas = data["cargas"]

# Verificação simples para ver se funcionou
if df_cargas is not None:
    st.success("Arquivos carregados com sucesso!")
    st.write(df_cargas.head())
else:
    st.warning("Verifique se todos os arquivos .csv estão na pasta raiz do seu repositório GitHub.")
