import pdfplumber

file_location = r"C:\Users\DELL\Downloads\Resume_Md.pdf"



def extract_text_from_pdf(file_path: str) -> str:
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

op = extract_text_from_pdf(file_location)
# print(op)