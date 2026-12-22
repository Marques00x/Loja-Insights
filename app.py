import pandas as pd
import streamlit as st

from banco import conectar
from relatorios import (
    CLIENTES_INATIVOS, ESTOQUE_BAIXO, FATURAMENTO_MENSAL, TOP_PRODUTOS_POR_CATEGORIA,
)

st.set_page_config(page_title="Loja Insights", layout="wide")
st.title("Loja Insights")

con = conectar()
mensal = pd.read_sql_query(FATURAMENTO_MENSAL, con)
top = pd.read_sql_query(TOP_PRODUTOS_POR_CATEGORIA, con)
inativos = pd.read_sql_query(CLIENTES_INATIVOS, con)
estoque = pd.read_sql_query(ESTOQUE_BAIXO, con)
con.close()

if mensal.empty:
    st.warning("Banco vazio. Rode: python seed.py")
    st.stop()

a, b, c = st.columns(3)
a.metric("Faturamento total", f"R$ {mensal['faturamento'].sum():,.2f}")
b.metric("Clientes inativos", len(inativos))
c.metric("Produtos com estoque baixo", len(estoque))

st.subheader("Faturamento mensal")
st.bar_chart(mensal, x="mes", y="faturamento")

st.subheader("Top produtos por categoria")
st.dataframe(top)

st.subheader("Clientes para reativar")
st.dataframe(inativos)

st.subheader("Reposição de estoque")
st.dataframe(estoque)
