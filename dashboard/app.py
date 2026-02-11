import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = "data/processed/cleaned_posts.csv"

st.set_page_config(page_title="Social Media Sentiment Monitor", layout="wide")

st.title("📊 AI Social Media Sentiment Monitoring Dashboard")

df = pd.read_csv(DATA_PATH)

st.subheader("📌 Dataset Preview")
st.dataframe(df.head(20))

st.subheader("📌 Sentiment Distribution")
sentiment_counts = df["sentiment"].value_counts()

fig, ax = plt.subplots()
ax.bar(sentiment_counts.index, sentiment_counts.values)
st.pyplot(fig)

st.subheader("📌 Brand-wise Sentiment")
brand_sentiment = df.groupby(["brand", "sentiment"]).size().unstack(fill_value=0)
st.dataframe(brand_sentiment)

st.subheader("📌 Daily Sentiment Trend")
daily_sentiment = df.groupby(["date", "sentiment"]).size().unstack(fill_value=0)

fig2, ax2 = plt.subplots()
daily_sentiment.plot(ax=ax2)
st.pyplot(fig2)
