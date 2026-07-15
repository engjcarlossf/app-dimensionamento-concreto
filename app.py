import streamlit as st
import pandas as pd

# ==========================================
# CONFIGURAÇÃO GERAL DA PÁGINA
# ==========================================
st.set_page_config(
    page_title="Dimensionamento de Estruturas Pré-Moldadas",
    page_icon="🏗️",
    layout="wide"
)

# Título Principal
st.title("🏗️ Web App - Dimensionamento de Pré-Moldados & Fundações")
st.markdown("Plataforma web para análise de Cálices, Consolos e Dentes Gerber com base na **NBR 9062:2017**.")

# ==========================================
# BARRA LATERAL (CONFIGURAÇÕES)
# ==========================================
st.sidebar.header("⚙️ Parâmetros Globais")
fck = st.sidebar.selectbox("Resistência do Concreto (fck)", [25, 30, 35, 40, 50], index=2, format_func=lambda x: f"{x} MPa")
fyk = st.sidebar.selectbox("Tipo de Aço", [500], format_func=lambda x: f"CA-50 (fyk = {x} MPa)")

# Conversão de unidades para o cálculo (kN/cm²)
fyd = (fyk / 10) / 1.15  

# ==========================================
# ABAS DE NAVEGAÇÃO
# ==========================================
tab_cargas, tab_calice, tab_consolo, tab_gerber = st.tabs([
    "📊 Planta de Cargas", 
    "🧱 Cálice de Fundação", 
    "📐 Consolo Curto", 
    "🦷 Dente Gerber"
])

# ==========================================
# ABA 1: PLANTA DE CARGAS
# ==========================================
with tab_cargas:
    st.header("📊 Consulta da Planta de Cargas")
    
    # Dados simulados baseados na sua planilha Tab_Planta_de_Carga.csv
    dados_cargas = {
        "Nome": ["PP-101", "PP-102", "PP-103", "PP-104", "PP-105", "PP-116"],
        "Seção (cm)": ["15x30", "15x30", "15x30", "15x30", "15x30", "15x40"],
        "Carga Máx (tf)": [2.9, 6.2, 5.5, 5.6, 7.1, 30.0],
        "Mx Máx (kgf.m)": [300, 300, 200, 900, 700, 1500],
        "My Máx (kgf.m)": [900, 900, 900, 300, 300, 2000]
    }
    df_cargas = pd.DataFrame(dados_cargas)
    
    pilar_selecionado = st.selectbox("Selecione o Pilar:", df_cargas["Nome"])
    pilar_info = df_cargas[df_cargas["Nome"] == pilar_selecionado].iloc[0]
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Carga Vertical (Nsd)", f"{pilar_info['Carga Máx (tf)']} tf")
    col2.metric("Momento Mx", f"{pilar_info['Mx Máx (kgf.m)']} kgf.m")
    col3.metric("Momento My", f"{pilar_info['My Máx (kgf.m)']} kgf.m")
    col4.metric("Seção", pilar_info["Seção (cm)"])

# ==========================================
# ABA 2: CÁLICE DE FUNDAÇÃO
# ==========================================
with tab_calice:
    st.header("🧱 Dimensionamento do Cálice de Fundação")
    col_input, col_output = st.columns([1, 1])
    
    with col_input:
        st.subheader("Geometria")
        secao_pilar = pilar_info["Seção (cm)"].split("x")
        hp_input = st.number_input("Dimensão do pilar H (cm)", value=float(secao_pilar[1]))
        u_rugosidade = st.selectbox("Rugosidade da Interface", ["Lisa", "Rugosa (Chaveada)"])
    
    with col_output:
        st.subheader("Resultados - Embutimento")
        # Regra prática da NBR 9062 baseada na rugosidade
        le_min = 1.5 * hp_input if u_rugosidade == "Rugosa (Chaveada)" else 2.0 * hp_input
        st.success(f"**Profundidade de Embutimento (le):** {le_min:.1f} cm")
        
        t_superior = max(10.0, hp_input * 0.1)
        st.info(f"**Espessura mínima da parede do colarinho:** {t_superior:.1f} cm")

# ==========================================
# ABA 3: CONSOLO CURTO
# ==========================================
with tab_consolo:
    st.header("📐 Dimensionamento do Consolo Curto")
    col_con1, col_con2 = st.columns(2)
    
    with col_con1:
        largura_consolo = st.number_input("Largura (b) em cm", value=30.0)
        altura_consolo = st.number_input("Altura (h) em cm", value=32.0)
        cobrimento = st.number_input("Cobrimento (c) em cm", value=2.5)
        carga_consolo = st.number_input("Força Vertical (kN)", value=300.0)
        dist_carga = st.number_input("Distância da carga à face do pilar (a