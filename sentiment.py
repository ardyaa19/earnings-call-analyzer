from transformers import pipeline
classifier = pipeline("sentiment-analysis", model = "ProsusAI/finbert")

def chunk_text(text, chunk_size = 500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


def get_sentiment(text):
    chunks = chunk_text(text)
    results = []
    for chunk in chunks:
        result = classifier(chunk)[0]
        results.append(result)

    return results