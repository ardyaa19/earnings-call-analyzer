import re

def preprocess_text(text):
    text = " ".join(text.split())
    REMOVE_WORDS = ["Operator", "Good morning", "Good afternoon", "Thank you", "Conference call", "earnings call"]
    for word in REMOVE_WORDS:
        text = text.replace(word, "")
    text = re.sub(r"\n+", "\n", text)
    text = text.strip()
    return text