import re 
def clean_text(text: str) -> str:
    # Remove extra spaces
    text = " ".join(text.split())

    # Remove special characters (keep basic punctuation)
    text = re.sub(r"[^\w\s.,\-]", "", text)

    return text