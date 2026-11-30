# PDF Editor

A lightweight PDF preview and annotation app built with **Streamlit** and **PyMuPDF**. Upload a PDF, preview its pages, add text, cover a selected area, and download the edited file.

## Features

- Upload PDF files through the Streamlit interface
- Preview individual pages
- Add text at a selected page position
- Cover a rectangular area with a white overlay
- Download the updated PDF
- Preserve edits across Streamlit widget reruns during the current session

## Tech Stack

- Python
- Streamlit
- PyMuPDF
- Pillow

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/kehkasha18/PDF-Editor.git
   cd PDF-Editor
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

The app will open in your browser. Upload a PDF to get started.

## How It Works

1. The uploaded PDF is opened in memory with PyMuPDF.
2. The selected page is rendered as an image for preview.
3. Text or a white rectangle overlay is applied to the selected page.
4. The updated PDF bytes are retained in Streamlit session state so subsequent widget reruns do not discard edits.
5. Download the latest edited PDF from the app.

## Important Limitations

- **This is an annotation utility, not a full PDF editor.** It does not edit existing text, rearrange pages, merge documents, or perform OCR.
- **Cover Area is not secure redaction.** It visually places a white rectangle over page content; underlying text or information may remain in the PDF. Do not use it to conceal confidential or sensitive information.
- Text placement uses PDF-point coordinates measured from the page's top-left corner. It does not provide drag-and-drop positioning.
- The current version processes files in memory and does not provide persistent file storage or user accounts.
- Password-protected PDFs are not supported.

## Repository Structure

```
PDF-Editor/
├── app.py
├── requirements.txt
└── README.md
```

## Future Improvements

- Secure redaction using PyMuPDF's redaction annotations
- Drag-and-drop text placement
- Page rotation, deletion, reordering, and merging
- More annotation options and configurable text styling
- File-size limits and clearer validation for large or unusual PDFs

---

*Built as a practical Python and Streamlit application.*
