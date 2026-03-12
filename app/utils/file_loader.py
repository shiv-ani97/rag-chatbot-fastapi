from pypdf import PdfReader
import os

def load_pdfs(folder="data"):
    documents = []

    for filename in os.listdir(folder):
        if filename.endswith(".pdf"):
            file_path = os.path.join(folder, filename)
            reader = PdfReader(file_path)
            text = ""

            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"

            if text.strip():
                documents.append(text)

    return documents