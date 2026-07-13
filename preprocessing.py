import re

def preprocess_text(text):
    text = normalize_text(text)
    text = extract_management_discussion(text)
    text = remove_speaker_labels(text)
    text = clean_whitespace(text)

    return text

def normalize_text(text):
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")
    text = text.replace("\t", " ")

    return text

def extract_management_discussion(text):
    start_markers = ["Timothy Donald Cook -- Chief Executive Officer", "Tim Cook -- Chief Executive Officer",]
    end_markers = ["With that, let's open",
        "Question-and-Answer Session",
        "Questions and Answers",
    ]

    start = -1
    for marker in start_markers:
        start = text.find(marker)
        if start != -1:
            break
    if start == -1:
        return text
    
    end = len(text)
    for marker in end_markers:
        pos = text.find(marker, start)
        if pos != -1:
            end = pos
            break
    
    return text[start:end].strip()

def remove_speaker_labels(text):
    pattern = r"^.*?--.*?$"

    text = re.sub(
        pattern,
        "",
        text,
        flags=re.MULTILINE
    )

    return text

def clean_whitespace(text):
    text = re.sub(r"\n+", "\n", text)
    text = re.sub(r"[ ]{2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

