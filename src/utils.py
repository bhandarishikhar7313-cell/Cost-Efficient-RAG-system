from pathlib import Path
from pypdf import PdfReader
from bs4 import BeautifulSoup
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
from config import splitter
import hashlib
from docx import Document as DocxDocument

def get_file_hash(file_path):

    with open(file_path, "rb") as f:

        return hashlib.sha256(
            f.read()
        ).hexdigest()

def load_text(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as f:

        return f.read()
    

def load_docx(file_path):

    doc = DocxDocument(file_path)

    text = []

    for para in doc.paragraphs:

        if para.text.strip():

            text.append(para.text)

    return "\n".join(text)


def load_pdf(file_path):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text

def load_html(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as f:

        soup = BeautifulSoup(
            f.read(),
            "html.parser"
        )

    return soup.get_text(
        separator="\n"
    )

def load_documents(folder):

    docs = []

    for file in Path(folder).iterdir():

        suffix = file.suffix.lower()

        if suffix in [".txt", ".md"]:

            text = load_text(file)

        elif suffix == ".pdf":

            text = load_pdf(file)

        elif suffix == ".html":

            text = load_html(file)
            
        elif suffix in [".docx", ".doc"]:
            text = load_docx(file)

        else:
            continue

        docs.append({
            "source": file.name,
            "path": str(file),
            "text": text
        })

    return docs

def chunk_text(text):
    return splitter.split_text(text)