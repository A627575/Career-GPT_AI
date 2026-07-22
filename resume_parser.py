import os
import docx2txt
from pypdf import PdfReader

def extract_text(file):

    text = ""

    if file.name.endswith(".pdf"):

        pdf = PdfReader(file)

        for page in pdf.pages:
            text += page.extract_text()

    elif file.name.endswith(".docx"):

        text = docx2txt.process(file)

    return text