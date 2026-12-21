import streamlit as st

st.title("Il mio primo Gestionale")
ricavi = st.number_input("Inserisci i ricavi del mese (€)", min_value=0)
costi = st.number_input("Inserisci i costi del mese (€)", min_value=0)

if st.button("Calcola Guadagno"):
    utile = ricavi - costi
    st.success(f"Il guadagno netto è di {utile} €")