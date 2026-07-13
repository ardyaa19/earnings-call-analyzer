import re

def preprocess_text(text):
    text = normalize_text(text)
    text = remove_disclaimer(text)
    text = remove_speaker_labels(text)
    text = remove_company_name(text)
    text = remove_boilerplate(text)
    text = clean_whitespace(text)

    return text

def normalize_text(text):
    text = text.replace("\r", "\n")
    text = text.replace("\t", " ")

    return text

def remove_disclaimer(text):
    pattern = r"forward-looking statements.*?turn the call over to"
    text = re.sub(pattern, "", text, flags = re.IGNORECASE | re.DOTALL)

    return text

def remove_speaker_labels(text):
    pattern = r"^[A-Z][a-z]+(?:\s[A-Z][a-z]+)*:"
    text = re.sub(pattern, "", text, flags = re.MULTILINE)

    return text

def detect_company_name(text):
    first_lines = text.split("\n")[:10]

    for line in first_lines:
        if "earnings" in line.lower():
            words = line.split()

            if len(words) > 0:
                return words[0]

    return None

def remove_company_name(text):
    company = detect_company_name(text)

    if company:
        text = re.sub(rf"\b{re.escape(company)}\b", "", text, flags = re.IGNORECASE)
    
    return text

def remove_boilerplate(text):
    phrases = ["good morning", "good afternoon", "conference call", "operator", "thank you", "welcome everyone", "joining us today", "question and answer session"]
    for phrase in phrases:
        text = re.sub(phrase, "", text, flags = re.IGNORECASE)
    
    return text

def clean_whitespace(text):
    text = re.sub(r"\n+", "\n", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()

