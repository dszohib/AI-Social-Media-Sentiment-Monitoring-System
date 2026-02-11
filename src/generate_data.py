import os
import pandas as pd
import random
from datetime import datetime, timedelta

def generate_social_media_dataset(output_path="data/raw/social_posts.csv", n_samples=5000):
    os.makedirs("data/raw", exist_ok=True)

    brands = ["Amazon", "Netflix", "Tesla", "Google", "OpenAI", "Flipkart", "Apple"]
    sentiments = ["positive", "negative", "neutral"]

    positive_templates = [
        "I love the service of {brand}",
        "{brand} customer support is amazing",
        "Best experience ever with {brand}",
        "{brand} is improving day by day",
        "{brand} is the best company"
    ]

    negative_templates = [
        "{brand} service is horrible",
        "Worst experience with {brand}",
        "{brand} delivery is delayed again",
        "{brand} support is not responding",
        "{brand} is a scam company"
    ]

    neutral_templates = [
        "I purchased a product from {brand}",
        "{brand} released a new update",
        "Just subscribed to {brand}",
        "I am testing {brand} service",
        "Looking for reviews about {brand}"
    ]

    rows = []
    start_date = datetime.now() - timedelta(days=30)

    for _ in range(n_samples):
        brand = random.choice(brands)
        sentiment = random.choice(sentiments)

        if sentiment == "positive":
            text = random.choice(positive_templates).format(brand=brand)
        elif sentiment == "negative":
            text = random.choice(negative_templates).format(brand=brand)
        else:
            text = random.choice(neutral_templates).format(brand=brand)

        random_date = start_date + timedelta(days=random.randint(0, 30))
        rows.append({
            "date": random_date.strftime("%Y-%m-%d"),
            "brand": brand,
            "post": text,
            "sentiment": sentiment
        })

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)

    print(f"✅ Dataset generated successfully: {output_path}")
    print(df.head())


if __name__ == "__main__":
    generate_social_media_dataset()
