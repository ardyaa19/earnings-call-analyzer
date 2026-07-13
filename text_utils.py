import re


def split_sentences(text):
    return [sentence.strip() for sentence in re.split(r"(?<=[.!?])\s+", text) if sentence.strip()]


def chunk_text_by_sentence(text, max_chars):
    chunks = []
    current_chunk = []
    current_length = 0

    for sentence in split_sentences(text):
        sentence_length = len(sentence)

        if sentence_length > max_chars:
            if current_chunk:
                chunks.append(" ".join(current_chunk))
                current_chunk = []
                current_length = 0

            for i in range(0, sentence_length, max_chars):
                chunks.append(sentence[i:i + max_chars])
            continue

        if current_chunk and current_length + sentence_length + 1 > max_chars:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_length = 0

        current_chunk.append(sentence)
        current_length += sentence_length + 1

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks
