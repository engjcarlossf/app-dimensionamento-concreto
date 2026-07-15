import streamlit as st
import pandas as pd
import os

@st.cache_data
def load_data():
    # Lista dos arquivos esperados na raiz do repositório
    files = {
        "cargas": "00 - Dimensionamento Cálice de Fundação.xlsx - Tab_Planta_de_Carga.csv",
        "consolo_db": "00 - Dimensionamento Cálice de Fundação.xlsx - bd_consolo.csv"
    }
    
    # Verifica se os arquivos existem antes de tentar ler
    data = {}
    for key, filename in files.items():
        if os.path.exists(filename):
            data[key] = pd.read_csv(filename)
        else:
            st.error(f"Erro: O arquivo {filename} não foi encontrado na raiz do projeto.")
            data[key] = None
    return data

# Uso
data = load_data()
df_cargas = data["cargas"]
