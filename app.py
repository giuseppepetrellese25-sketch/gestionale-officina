import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Gestionale Officina", page_icon="🔧", layout="wide")

CODICE_DB = "wevwhkxdwczyijegmezb"
URL_TABELLA = "https://" + CODICE_DB + ".supabase.co/rest/v1/lavori"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Indldndoa3hkd2N6eWlqZWdtZXpiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTc5NTM5NDUsImV4cCI6MjExMzUyOTk0NX0.eWgt4lsWTIxLEwS2Qwzu0QTjb04Lzel-lD_hAQfn3Yw"

HEADERS = {
    "apikey": API_KEY,
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=representation"
}

st.title("🔧 Gestionale Officina Smart")
st.markdown("Registra i lavori dell'officina in tempo reale. Tutti i dati sono salvati nel cloud.")

negozio_attivo = st.sidebar.text_input("Nome Officina / Negozio", value="Officina Demo")

st.subheader("➕ Registra Nuovo Lavoro")
with st.form("nuovo_lavoro", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        targa = st.text_input("Targa Veicolo (es. AB123CD)").upper()
        cliente = st.text_input("Nome Cliente")
    with col2:
        lavoro = st.text_input("Descrizione Lavoro (es. Tagliando completo)")
        prezzo = st.number_input("Prezzo (€)", min_value=0.0, step=10.0)
    
    inviato = st.form_submit_button("💾 Salva Lavoro nel Database")
    if inviato:
        if targa and cliente and lavoro:
            nuovo_dato = {
                "negozio": negozio_attivo,
                "targa": targa,
                "cliente": cliente,
                "lavoro": lavoro,
                "prezzo": float(prezzo)
                 if res.status_code == 201:

            res = requests.post(URL_TABELLA, headers=HEADERS, json=nuovo_dato)
            if res.status_code in:
                st.success(f"✅ Lavoro per {targa} salvato per sempre!")
                st.rerun()
            else:
                st.error(f"Dettaglio tecnico: {res.status_code} - {res.text}")
        else:
            st.warning("⚠️ Compila almeno Targa, Cliente e Lavoro prima di salvare.")

st.divider()
st.subheader(f"📋 Storico Lavori - {negozio_attivo}")

risposta = requests.get(f"{URL_TABELLA}?negozio=eq.{negozio_attivo}&order=id.desc", headers=HEADERS)

if risposta.status_code == 200:
    dati = risposta.json()
    if dati:
        df = pd.DataFrame(dati)
        totale_incassi = df["prezzo"].sum()
        st.metric("💰 Incasso Totale Registrato", f"€ {totale_incassi:,.2f}")
        
        colonne_da_mostrare = ["created_at", "targa", "cliente", "lavoro", "prezzo"]
        df_pulito = df[colonne_da_mostrare].copy()
        df_pulito.columns = ["Data", "Targa", "Cliente", "Lavoro", "Prezzo (€)"]
        st.dataframe(df_pulito, use_container_width=True, hide_index=True)
    else:
        st.info("Nessun lavoro ancora registrato per questa officina. Inserisci il primo qui sopra!")
else:
    st.error(f"Risposta server ({risposta.status_code}): {risposta.text}")
