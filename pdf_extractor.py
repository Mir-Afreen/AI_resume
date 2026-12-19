import pdfplumber
import io

def extract_text_from_pdf(pdf_file):
    extracted_text = ""
    # Support Streamlit uploaded files and file paths
    if isinstance(pdf_file, bytes):
        pdf_file = io.BytesIO(pdf_file)

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                extracted_text += text + "\n"

    return extracted_text


def extract_text_from_txt(txt_file):

    if hasattr(txt_file, "read"):
        extracted_text = txt_file.read()

        if isinstance(extracted_text, bytes):
            extracted_text = extracted_text.decode("utf-8")

        return extracted_text

    with open(txt_file, "r", encoding="utf-8") as file:
        return file.read()


def parse_resume(file_path):

    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)

    elif file_path.endswith(".txt"):
        return extract_text_from_txt(file_path)

    else:
        raise ValueError("Unsupported file format")
