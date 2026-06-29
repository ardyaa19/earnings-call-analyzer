from keybert import KeyBERT
kw_model = KeyBERT()

def extract_topics(text):
    topics = kw_model.extract_keywords(text, keyphrase_ngram_range = (2,3), stop_words = "english", top_n = 5, use_mmr = True, diversity = 0.7)

    return [topic[0] for topic in topics]