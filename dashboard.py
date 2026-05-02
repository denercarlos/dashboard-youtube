# 🎬 DASHBOARD YOUTUBE - VERSÃO 1.0
# Criado por: Dener

import streamlit as st
import pandas as pd
import plotly.express as px

# 🎨 Configuração da página
st.set_page_config(
    page_title="Dashboard YouTube",
    page_icon="🎬",
    layout="wide"
)

# 🚀 Título principal
st.title("🎬 Dashboard YouTube - Análise de Canais")
st.markdown("### 👨‍💻 Desenvolvido por: **Dener**")
st.markdown("---")

# 📊 Dados de exemplo (depois vamos puxar da API real do YouTube)
dados_canais = {
    'Canal': ['Canal A', 'Canal B', 'Canal C', 'Canal D', 'Canal E'],
    'Inscritos': [150000, 89000, 245000, 320000, 75000],
    'Views_Mes': [1200000, 750000, 2100000, 2800000, 580000],
    'Videos_Mes': [12, 8, 15, 20, 6],
    'Engajamento': [8.5, 6.2, 9.1, 7.8, 5.5]
}

df = pd.DataFrame(dados_canais)

# 📈 KPIs principais (cards do topo)
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📺 Total de Canais", len(df))

with col2:
    st.metric("👥 Total Inscritos", f"{df['Inscritos'].sum():,}")

with col3:
    st.metric("👀 Total Views/Mês", f"{df['Views_Mes'].sum():,}")

with col4:
    st.metric("⭐ Engajamento Médio", f"{df['Engajamento'].mean():.1f}%")

st.markdown("---")

# 📊 Gráficos lado a lado
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("👥 Inscritos por Canal")
    fig1 = px.bar(df, x='Canal', y='Inscritos', 
                  color='Canal', text='Inscritos')
    st.plotly_chart(fig1, use_container_width=True)

with col_b:
    st.subheader("👀 Views no Mês")
    fig2 = px.pie(df, names='Canal', values='Views_Mes',
                  title='Distribuição de Views')
    st.plotly_chart(fig2, use_container_width=True)

# 📋 Tabela completa
st.markdown("---")
st.subheader("📋 Dados Completos dos Canais")
st.dataframe(df, use_container_width=True)

# 💡 Insights automáticos
st.markdown("---")
st.subheader("💡 Insights Estratégicos")

canal_top_inscritos = df.loc[df['Inscritos'].idxmax(), 'Canal']
canal_top_engajamento = df.loc[df['Engajamento'].idxmax(), 'Canal']

st.success(f"🏆 **Canal com mais inscritos:** {canal_top_inscritos}")
st.info(f"⭐ **Canal com melhor engajamento:** {canal_top_engajamento}")
st.warning("📌 **Dica:** Engajamento alto + poucos inscritos = oportunidade de crescimento!")

