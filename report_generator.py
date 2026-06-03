from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

import pandas as pd

df = pd.read_csv("analyzed_reviews.csv")

total_reviews = len(df)

positive = len(
    df[df["sentiment"] == "Positive"]
)

negative = len(
    df[df["sentiment"] == "Negative"]
)

neutral = len(
    df[df["sentiment"] == "Neutral"]
)

doc = SimpleDocTemplate(
    "Weekly_Report.pdf"
)

styles = getSampleStyleSheet()

elements = []

elements.append(
    Paragraph(
        "Feedback Intelligence Report",
        styles["Title"]
    )
)

elements.append(
    Spacer(1, 20)
)

elements.append(
    Paragraph(
        f"Total Reviews: {total_reviews}",
        styles["Normal"]
    )
)

elements.append(
    Paragraph(
        f"Positive Reviews: {positive}",
        styles["Normal"]
    )
)

elements.append(
    Paragraph(
        f"Negative Reviews: {negative}",
        styles["Normal"]
    )
)

elements.append(
    Paragraph(
        f"Neutral Reviews: {neutral}",
        styles["Normal"]
    )
)

elements.append(
    Spacer(1, 20)
)

elements.append(
    Paragraph(
        "Summary:",
        styles["Heading2"]
    )
)

elements.append(
    Paragraph(
        "This report summarizes customer feedback collected from Google Play reviews and survey responses.",
        styles["Normal"]
    )
)

doc.build(elements)

print("PDF Report Generated Successfully!")