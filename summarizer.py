from transformers import pipeline

from text_utils import chunk_text_by_sentence

summarizer = pipeline("summarization", model = "facebook/bart-large-cnn")


def chunk_text(text, max_chars = 3000):
    return chunk_text_by_sentence(text, max_chars)


def summarize_chunk(text, max_length = 150, min_length = 40):
    summary = summarizer(text, max_length = max_length, min_length = min_length, do_sample = False)

    return summary[0]["summary_text"]


def generate_summary(text):
    chunks = chunk_text(text)

    if not chunks:
        return ""

    chunk_summaries = [summarize_chunk(chunk) for chunk in chunks]

    if len(chunk_summaries) == 1:
        return chunk_summaries[0]

    combined_summary = " ".join(chunk_summaries)

    if len(combined_summary) <= 3000:
        return summarize_chunk(combined_summary, max_length = 180, min_length = 60)

    final_summaries = [summarize_chunk(chunk, max_length = 120, min_length = 40) for chunk in chunk_text(combined_summary)]

    return summarize_chunk(" ".join(final_summaries), max_length = 180, min_length = 60)
