import pandas as pd

DATA_PATH = "data/processed/cleaned_posts.csv"

def check_negative_alert(threshold=0.35):
    df = pd.read_csv(DATA_PATH)

    total = len(df)
    negative_count = len(df[df["sentiment"] == "negative"])

    negative_ratio = negative_count / total

    if negative_ratio >= threshold:
        print(f"🚨 ALERT! Negative sentiment too high: {negative_ratio:.2f}")
    else:
        print(f"✅ Sentiment normal: {negative_ratio:.2f}")

    return negative_ratio


if __name__ == "__main__":
    check_negative_alert()
