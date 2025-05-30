import streamlit as st
import fitz  # PyMuPDF
import io
from PIL import Image
from PyPDF2 import PdfWriter

st.set_page_config(page_title="PDF Editor App", layout="centered")
st.title("📝 PDF Editor App")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file:
    # Load the PDF
    pdf_bytes = uploaded_file.read()
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    st.success(f"Uploaded PDF with {len(doc)} pages.")

    # Page selector
    page_num = st.number_input("Select Page Number", min_value=0, max_value=len(doc)-1, value=0)

    page = doc[page_num]
    pix = page.get_pixmap()
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    st.image(img, caption=f"Page {page_num + 1}", use_column_width=True)

    # Tools
    st.subheader("Edit Tools")
    tool = st.radio("Choose a tool", ["Add Text", "Erase Area"])

    x = st.number_input("X Position", value=50)
    y = st.number_input("Y Position", value=50)

    if tool == "Add Text":
        text = st.text_input("Text to Add")
        font_size = st.slider("Font Size", 10, 30, 14)
        if st.button("Apply Text"):
            page.insert_text((x, y), text, fontsize=font_size, color=(0, 0, 0))
            st.success("✅ Text added to the page!")

    elif tool == "Erase Area":
        width = st.number_input("Width", value=100)
        height = st.number_input("Height", value=30)
        if st.button("Erase"):
            rect = fitz.Rect(x, y, x + width, y + height)
            page.draw_rect(rect, color=(1, 1, 1), fill=(1, 1, 1))
            st.success("🧽 Area erased!")

    # Download edited PDF
    if st.button("Download Edited PDF"):
        output_pdf = io.BytesIO()
        doc.save(output_pdf)
        output_pdf.seek(0)
        st.download_button("📥 Download PDF", data=output_pdf, file_name="edited_output.pdf", mime="application/pdf")
