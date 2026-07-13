from sentiment import get_sentiment
from topics import extract_topics
from preprocessing import preprocess_text
from summarizer import generate_summary

with open("data/transcript.txt", "r", encoding = "utf-8") as file:
    transcript = preprocess_text(file.read())

print("=" * 80)
print(transcript[:2000])
print("=" * 80)

results = get_sentiment(transcript)
summary = generate_summary(transcript)

positive = 0
negative = 0
neutral = 0

for r in results:
    if r["label"] == "positive" :
        positive += 1
    elif r["label"] == "negative" :
        negative += 1
    else:
        neutral += 1

total = positive + negative + neutral

print("Overall Sentiment")
print("-------------------")
print(f"Positive chunks : {positive/total * 100}%")
print(f"Negative chunks : {negative/total * 100}%")
print(f"Neutral chunks : {neutral/total * 100}%")

topics = extract_topics(transcript)

print("\nKey Topics: ")
for topic in topics:
    print(f"- {topic}")

print("\nExecutive Summary")
print("-----------------")
print(summary)