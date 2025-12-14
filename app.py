import streamlit as st
import tempfile
from ocr_engine import pdf_to_excel

st.set_page_config(page_title="PDF to Excel OCR")

st.title("📄 PDF → Excel (OCR)")
st.write("Upload scanned financial PDFs and get Excel")

uploaded_pdf = st.file_uploader("Upload PDF", type="pdf")

if uploaded_pdf:
    if uploaded_pdf.size > 10 * 1024 * 1024:
        st.error("File too large (Max 10MB)")
    else:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_pdf.read())
            pdf_path = tmp.name

        with st.spinner("Processing PDF..."):
            excel_file = pdf_to_excel(pdf_path)

        with open(excel_file, "rb") as f:
            st.download_button(
                "Download Excel",
                f,
                file_name="financials.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
