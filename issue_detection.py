import pandas as pd
from collections import Counter
import re

df = pd.read_csv("analyzed_reviews.csv")

negative_reviews = df[
    df["sentiment"] == "Negative"
]["review"]

words = []

stop_words = {
    "the", "and", "this", "that", "with",
    "have", "from", "your", "after",
    "very", "when", "what", "been",
    "they", "their", "there", "would"
}

for review in negative_reviews:

    review = str(review).lower()

    review = re.sub(r'[^a-zA-Z\s]', '', review)

    for word in review.split():

        if len(word) > 3 and word not in stop_words:
            words.append(word)

issues = Counter(words)

print("\nTop Issues Found:\n")

for issue, count in issues.most_common(10):
    print(f"{issue}: {count}")