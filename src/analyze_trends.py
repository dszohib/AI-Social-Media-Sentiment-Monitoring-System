import pandas as pd
from collections import Counter

DATA_PATH = "data/processed/cleaned_posts.csv"

def find_trending_keywords(top_n=15):
    df = pd.read_csv(DATA_PATH)

    all_words = " ".join(df["post_clean"]).split()
    common_words = Counter(all_words).most_common(top_n)

    with open("reports/trending_keywords.txt", "w", encoding="utf-8") as f:
        for word, count in common_words:
            f.write(f"{word}: {count}\n")

    print("✅ Trending keywords saved in reports/trending_keywords.txt")
    return common_words


if __name__ == "__main__":
    print(find_trending_keywords())
