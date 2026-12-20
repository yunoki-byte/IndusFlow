
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="IndusFlow", layout="wide")

st.title("IndusFlow")
st.caption("Industrial Performance & Optimization")

st.sidebar.header("Paramètres de production")

temps = st.sidebar.number_input(
    "Temps planifié (min)", min_value=1, value=480
)

cadence = st.sidebar.number_input(
    "Cadence idéale (pièces/min)", min_value=0.1, value=35.0
)

production = st.sidebar.number_input(
    "Quantité produite", min_value=1, value=12000
)

conformes = st.sidebar.number_input(
    "Quantité conforme", min_value=0,
    max_value=production, value=min(11800, production)
)

st.header("Analyse des arrêts")

df = pd.DataFrame({
    "Cause": [
        "Changement de lot",
        "Blocage convoyeur",
        "Défaut capteur",
        "Manque de produit"
    ],
    "Durée (min)": [45, 20, 15, 10]
})

df = st.data_editor(df, num_rows="dynamic")
df = df.dropna()

arrets = df["Durée (min)"].sum()

if (df["Durée (min)"] < 0).any() or arrets >= temps:
    st.error("Vérifiez les durées des arrêts.")
    st.stop()

fonctionnement = temps - arrets

disponibilite = fonctionnement / temps
performance = production / (fonctionnement * cadence)
qualite = conformes / production

trs = disponibilite * performance * qualite

if performance > 1:
    st.warning("Performance supérieure à 100 % : vérifiez la cadence idéale.")

st.header("Indicateurs de performance")

c1, c2, c3, c4 = st.columns(4)

c1.metric("TRS", f"{trs:.1%}")
c2.metric("Disponibilité", f"{disponibilite:.1%}")
c3.metric("Performance", f"{performance:.1%}")
c4.metric("Qualité", f"{qualite:.1%}")

st.header("Diagramme de Pareto")

if arrets > 0:
    df = df.groupby("Cause", as_index=False)["Durée (min)"].sum()
    df = df.sort_values("Durée (min)", ascending=False)
    df["Cumul (%)"] = df["Durée (min)"].cumsum() / arrets * 100

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=df["Cause"],
        y=df["Durée (min)"],
        name="Durée des arrêts"
    ))

    fig.add_trace(go.Scatter(
        x=df["Cause"],
        y=df["Cumul (%)"],
        name="Pourcentage cumulé",
        yaxis="y2",
        mode="lines+markers"
    ))

    fig.update_layout(
        yaxis=dict(title="Durée (min)"),
        yaxis2=dict(
            title="Cumul (%)",
            overlaying="y",
            side="right",
            range=[0, 100]
        )
    )

    st.plotly_chart(fig)
else:
    st.info("Aucun arrêt enregistré.")
