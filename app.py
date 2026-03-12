import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Binatone Jumia Tracker", layout="wide")

st.title("🏆 Binatone CS Sales Challenge")

# Connexion à Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# Lecture des données
df = conn.read(ttl=0)

# Barème simple
bareme = {"Ventilateur": 10, "Mixeur": 15, "Stabilisateur": 25, "Fer": 5}

# Sidebar pour les ventes
with st.sidebar:
    st.header("Saisie d'une vente")
    agent = st.selectbox("Agent", ["Aman", "Binta", "Cédric", "Diarra", "Fatou"])
    prod = st.selectbox("Produit", list(bareme.keys()))
    qte = st.number_input("Quantité", min_value=1, step=1)
    
    if st.button("Valider la vente"):
        new_row = pd.DataFrame([{
            "Date": datetime.now().strftime("%Y-%m-%d"),
            "Agent": agent, "Produit": prod, "Quantité": qte,
            "Points": bareme[prod] * qte
        }])
        updated_df = pd.concat([df, new_row], ignore_index=True)
        conn.update(data=updated_df)
        st.success("Vente enregistrée !")
        st.rerun()

# Dashboard
if not df.empty:
    st.subheader("🥇 Classement actuel")
    leaderboard = df.groupby("Agent")["Points"].sum().sort_values(ascending=False).reset_index()
    st.table(leaderboard)
else:
    st.info("Aucune vente. Soyez le premier !")
