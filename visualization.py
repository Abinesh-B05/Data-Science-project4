import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import pandas as pd

def plot_distribution(df, output_path="outputs/sentiment_distribution.png"):
    plt.figure(figsize=(6,4))
    sns.countplot(x="sentiment_label", data=df, palette="coolwarm")
    plt.title("Sentiment Distribution")
    plt.savefig(output_path)
    plt.close()

def generate_wordcloud(df, sentiment, output_path):
    text = " ".join(df[df["sentiment_label"]==sentiment]["text"])
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.savefig(output_path)
    plt.close()

def sentiment_over_time(df, output_path="outputs/sentiment_over_time.png"):
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        trend = df.groupby([df["date"].dt.date, "sentiment_label"]).size().unstack().fillna(0)
        trend.plot(figsize=(10,6))
        plt.title("Sentiment Trend Over Time")
        plt.xlabel("Date")
        plt.ylabel("Count")
        plt.savefig(output_path)
        plt.close()
