import os
import requests
import streamlit as st
import plotly.express as px

from src.data_prep import load_sales_data
from src.metrics import compute_kpis, revenue_by_category, revenue_by_month
from src.llm_tools import get_sales_summary, get_category_breakdown, get_monthly_trend

st.set_page_config(page_title="Data Pilot", layout="wide")
st.title("Data Pilot — Análise Inteligente de Dados com Agentes de IA")

df = load_sales_data()
kpis = compute_kpis(df)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Receita Total", f"R$ {kpis['receita_total']:,.2f}")
c2.metric("Unidades Vendidas", kpis["unidades_vendidas"])
c3.metric("Nº de Vendas", kpis["numero_vendas"])
c4.metric("Ticket Médio", f"R$ {kpis['ticket_medio']:,.2f}")

col_esq, col_dir = st.columns(2)
with col_esq:
    df_cat = revenue_by_category(df)
    fig_cat = px.bar(df_cat, x="categoria", y="receita", title="Receita por Categoria")
    st.plotly_chart(fig_cat, use_container_width=True)

with col_dir:
    df_mes = revenue_by_month(df)
    fig_mes = px.line(df_mes, x="mes", y="receita", markers=True, title="Evolução Mensal")
    st.plotly_chart(fig_mes, use_container_width=True)

st.subheader("Chat com Agente (dados calculados em Python)")
pergunta = st.text_input("Faz uma pergunta sobre as vendas:")

if pergunta:
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    contexto = {
        "resumo": get_sales_summary(),
        "por_categoria": get_category_breakdown(),
        "mensal": get_monthly_trend(),
    }
    if not api_key:
        st.info("Sem OPENROUTER_API_KEY configurada. Resumo direto do Python:")
        st.json(contexto)
    else:
        resp = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": "openrouter/auto",
                "messages": [
                    {
                        "role": "system",
                        "content": "Responde em português usando apenas os números fornecidos.",
                    },
                    {
                        "role": "user",
                        "content": f"Dados: {contexto}\n\nPergunta: {pergunta}",
                    },
                ],
            },
            timeout=30,
        )
        if resp.ok:
            st.write(resp.json()["choices"][0]["message"]["content"])
        else:
            st.error(f"Erro na API: {resp.status_code}")
