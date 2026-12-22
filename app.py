import streamlit as st

st.set_page_config(
    page_title="GoldBot",
    page_icon="🥇",
    layout="wide"
)

st.title("🥇 GoldBot")
st.subheader("XAUUSDc - Exness")

st.info("Dashboard GoldBot berhasil dijalankan.")

st.metric("Timeframe M5", "WAIT")
st.metric("Timeframe M15", "WAIT")

st.warning("Belum terhubung ke data harga MT5.")
