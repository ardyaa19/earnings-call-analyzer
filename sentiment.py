from transformers import pipeline

from text_utils import chunk_text_by_sentence

classifier = pipeline("sentiment-analysis", model = "ProsusAI/finbert")


def chunk_text(text, max_chars = 1200):
    return chunk_text_by_sentence(text, max_chars)


def get_sentiment(text):
    chunks = chunk_text(text)
    results = []
    for chunk in chunks:
        result = classifier(chunk)[0]
        results.append(result)

    return results
