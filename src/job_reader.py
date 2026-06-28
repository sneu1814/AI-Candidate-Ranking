from docx import Document


def read_job_description(path):

    doc = Document(path)

    text = ""

    for para in doc.paragraphs:
        if para.text.strip():
            text += para.text + "\n"

    return text