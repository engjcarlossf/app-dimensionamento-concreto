import streamlit as st
import pandas as pd
import os

# Função otimizada para carregar a Tabela de Cargas
@st.cache_data
def load_cargas():
    # Caminho do arquivo (garanta que o nome esteja exato conforme o seu GitHub)
    file_path = "00 - Dimensionamento Cálice de Fundação.xlsx - Tab_Planta_de_Carga.csv"
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        # Limpeza básica: remover linhas vazias que costumam vir em exportações de Excel
        df = df.dropna(how='all') 
        return df
    else:
        st.error(f"Arquivo {file_path} não encontrado no servidor.")
        return None

# --- Interface do Usuário ---
st.header("📊 Importação da Planta de Cargas")
df_cargas = load_cargas()

if df_cargas is not None:
    # Seleção de pilar baseada na coluna 'Nome' da planilha
    pilares = df_cargas["Nome"].dropna().unique()
    pilar_escolhido = st.selectbox("Selecione o pilar para dimensionar:", pilares)
    
    # Filtra os dados do pilar selecionado
    dados_pilar = df_cargas[df_cargas["Nome"] == pilar_escolhido].iloc[0]
    
    # Exibe os esforços recuperados
    st.write(f"### Dados do Pilar {pilar_escolhido}")
    col1, col2, col3 = st.columns(3)
    col1.metric("Carga Vertical", f"{dados_pilar['Carga Máx. (tf)']} tf")
    col2.metric("Momento Mx", f"{dados_pilar['Mx Máx (kgf.m)']} kgf.m")
    col3.metric("Momento My", f"{dados_pilar['My Máx  (kgf.m)']} kgf.m")
