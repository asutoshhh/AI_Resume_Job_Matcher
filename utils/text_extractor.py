from pypdf import PdfReader
def exctract_pdf_text(file):
    reader=PdfReader(file)
    text=""
    for page in reader.pages:
        text+= page.extract_text() or ""
    return text
from  docx import Document
def exctract_docx_text(file):
    document=Document(file)
    text=""
    for paragraph in document.paragraphs:
        text+=paragraph.text+"\n"
    return text