import pandas as pd
from textblob import TextBlob

df = pd.read_csv("combined_reviews.csv")


def analyze_sentiment(text):

    polarity = TextBlob(str(text)).sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    confidence = abs(polarity)

    return sentiment, confidence


df[["sentiment", "confidence"]] = df["review"].apply(
    lambda x: pd.Series(
        analyze_sentiment(x)
    )
)

df.to_csv(
    "analyzed_reviews.csv",
    index=False
)

print(df.head())