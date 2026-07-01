from data_loader import load_data, clean_data
from sentiment_analysis import map_labels
from visualization import plot_distribution, generate_wordcloud, sentiment_over_time

def main():
    # Step 1: Load dataset
    df = load_data("data/twitter_training.csv")

    # Step 2: Clean dataset
    df = clean_data(df)

    # Step 3: Map sentiment labels
    df = map_labels(df)

    # Step 4: Save cleaned data
    df.to_csv("outputs/cleaned_data.csv", index=False)

    # Step 5: Visualizations
    plot_distribution(df)
    generate_wordcloud(df, "positive", "outputs/wordcloud_positive.png")
    generate_wordcloud(df, "negative", "outputs/wordcloud_negative.png")
    sentiment_over_time(df)

    print("Analysis complete. Check outputs folder for results.")

if __name__ == "__main__":
    main()
