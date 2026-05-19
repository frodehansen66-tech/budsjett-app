import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.title("💰 Min Budsjett App")

FIL = "budsjett.csv"

if not os.path.exists(FIL):
    df = pd.DataFrame(columns=["Dato", "Type", "Kategori", "Beløp", "Kommentar"])
    df.to_csv(FIL, index=False)

df = pd.read_csv(FIL)

st.header("➕ Legg til")

dato = st.date_input("Dato", datetime.today())
type_valg = st.selectbox("Type", ["Utgift", "Inntekt"])
kategori = st.selectbox("Kategori", ["Mat", "Transport", "Bolig", "Underholdning", "Sparing", "Annet"])
belop = st.number_input("Beløp", min_value=0.0)
kommentar = st.text_input("Kommentar")

if st.button("Lagre"):
    ny = pd.DataFrame([{
        "Dato": dato,
        "Type": type_valg,
        "Kategori": kategori,
        "Beløp": belop,
        "Kommentar": kommentar
    }])
    df = pd.concat([df, ny], ignore_index=True)
    df.to_csv(FIL, index=False)
    st.success("Lagret ✅")

st.header("📊 Oversikt")

if not df.empty:
    df["Beløp"] = pd.to_numeric(df["Beløp"], errors='coerce')

    inntekt = df[df["Type"] == "Inntekt"]["Beløp"].sum()
    utgift = df[df["Type"] == "Utgift"]["Beløp"].sum()

    saldo = inntekt - utgift

    st.metric("💰 Inntekt", f"{inntekt:.0f} kr")
    st.metric("💸 Utgifter", f"{utgift:.0f} kr")
    st.metric("📊 Saldo", f"{saldo:.0f} kr")

    st.subheader("Utgifter per kategori")
    utgift_df = df[df["Type"] == "Utgift"]

    if not utgift_df.empty:
        kategori_sum = utgift_df.groupby("Kategori")["Beløp"].sum()
        st.bar_chart(kategori_sum)

st.header("📄 Historikk")
st.dataframe(df)
