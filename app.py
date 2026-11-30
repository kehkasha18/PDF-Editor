import io

import fitz  # PyMuPDF
import streamlit as st
from PIL import Image


st.set_page_config(page_title="PDF Editor", page_icon="📄", layout="centered")
st.title("📄 PDF Editor")
st.caption("A simple browser-based PDF annotation tool built with Streamlit and PyMuPDF.")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is None:
    st.info("Upload a PDF to preview pages and add text or cover a selected area.")
    st.stop()

uploaded_bytes = uploaded_file.getvalue()
file_signature = (uploaded_file.name, len(uploaded_bytes), hash(uploaded_bytes))

# Keep the latest edited PDF in the Streamlit session. This prevents ordinary
# widget reruns from silently reopening the original upload and losing edits.
if st.session_state.get("pdf_signature") != file_signature:
    st.session_state["pdf_signature"] = file_signature
    st.session_state["pdf_bytes"] = uploaded_bytes

try:
    doc = fitz.open(stream=st.session_state["pdf_bytes"], filetype="pdf")
except (fitz.FileDataError, RuntimeError, ValueError) as exc:
    st.error(f"Unable to open this PDF. It may be damaged or password-protected. Details: {exc}")
    st.stop()

if doc.needs_pass:
    st.error("This PDF is password-protected. Please upload an unlocked PDF.")
    doc.close()
    st.stop()

st.success(f"PDF ready · {len(doc)} page(s)")

page_num = st.number_input(
    "Page number",
    min_value=1,
    max_value=len(doc),
    value=1,
    step=1,
) - 1
page = doc[page_num]

pix = page.get_pixmap(matrix=fitz.Matrix(1.3, 1.3), colorspace=fitz.csRGB, alpha=False)
preview = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
st.image(preview, caption=f"Page {page_num + 1}", use_container_width=True)

st.subheader("Edit tools")
tool = st.radio("Choose an action", ["Add Text", "Cover Area"], horizontal=True)

page_width = page.rect.width
page_height = page.rect.height
st.caption(
    f"Coordinates are measured in PDF points from the top-left corner. "
    f"This page is approximately {page_width:.0f} × {page_height:.0f} points."
)

x = st.number_input("X position", min_value=0, max_value=max(0, int(page_width)), value=50, step=1)
y = st.number_input("Y position", min_value=0, max_value=max(0, int(page_height)), value=50, step=1)

if tool == "Add Text":
    text_to_add = st.text_input("Text to add")
    font_size = st.slider("Font size", min_value=8, max_value=48, value=14)

    if st.button("Apply text", type="primary"):
        if not text_to_add.strip():
            st.warning("Enter some text before applying the edit.")
        else:
            page.insert_text(
                (x, y),
                text_to_add,
                fontsize=font_size,
                color=(0, 0, 0),
            )
            output_pdf = io.BytesIO()
            doc.save(output_pdf, garbage=4, deflate=True)
            st.session_state["pdf_bytes"] = output_pdf.getvalue()
            doc.close()
            st.rerun()

else:
    st.warning(
        "Cover Area places a white rectangle over visible content. "
        "It is not secure redaction and does not remove the underlying text or data."
    )
    width = st.number_input("Rectangle width", min_value=1, max_value=2000, value=100, step=1)
    height = st.number_input("Rectangle height", min_value=1, max_value=2000, value=30, step=1)

    if st.button("Cover selected area", type="primary"):
        rect = fitz.Rect(x, y, x + width, y + height)
        page.draw_rect(rect, color=(1, 1, 1), fill=(1, 1, 1), overlay=True)
        output_pdf = io.BytesIO()
        doc.save(output_pdf, garbage=4, deflate=True)
        st.session_state["pdf_bytes"] = output_pdf.getvalue()
        doc.close()
        st.rerun()

st.divider()
st.download_button(
    "⬇️ Download edited PDF",
    data=st.session_state["pdf_bytes"],
    file_name="edited_output.pdf",
    mime="application/pdf",
    use_container_width=True,
)
doc.close()
