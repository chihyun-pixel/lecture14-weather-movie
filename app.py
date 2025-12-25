import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="中央氣象局天氣資料", layout="wide")

st.title("🌤 中央氣象局一週天氣資料（SQLite）")

# 連接 SQLite
conn = sqlite3.connect("data.db")
df = pd.read_sql_query("SELECT * FROM weather", conn)
conn.close()

st.dataframe(df)

st.caption("資料來源：中央氣象署 Open Data（F-A0010-001）")