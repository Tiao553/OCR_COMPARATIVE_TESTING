import streamlit as st

st.set_page_config(page_title="OCR Comparative Testing", layout="wide")

st.title("🔎 OCR Comparative Testing")
st.write("Faça upload de um PDF/Imagem e compare resultados entre múltiplos OCRs.")

uploaded = st.file_uploader("Envie um arquivo", type=["png", "jpg", "jpeg", "pdf"])
engines = st.multiselect("Engines", ["paddle","easy","tesseract","deepseek","chandra"], default=["paddle","tesseract"])

if uploaded and st.button("Processar"):
    st.info("Stub de processamento — conecte com o backend para resultados reais.")
