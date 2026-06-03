from google_play_scraper import reviews
import pandas as pd

# Fetch Google Play Reviews
result, _ = reviews(
    'com.whatsapp',   # App package name
    lang='en',
    country='us',
    count=20
)

google_data = []

for review in result:
    google_data.append({
        "date": review["at"],
        "review": review["content"],
        "rating": review["score"],
        "source": "Google Play"
    })

google_df = pd.DataFrame(google_data)

# Load Survey Data
survey_df = pd.read_csv("data/survey.csv")

survey_df["source"] = "Survey"

# Combine Both Sources
combined_df = pd.concat(
    [google_df, survey_df],
    ignore_index=True
)

# Save Combined Data
combined_df.to_csv(
    "combined_reviews.csv",
    index=False
)

# Display Summary
print("\n=== Data Summary ===")
print(f"Google Reviews: {len(google_df)}")
print(f"Survey Reviews: {len(survey_df)}")
print(f"Total Reviews: {len(combined_df)}")

print("\nSample Data:")
print(combined_df.head())

print("\ncombined_reviews.csv created successfully!")