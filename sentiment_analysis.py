def map_labels(df):
    # Adjust mapping based on dataset
    # Example: 0 = negative, 1 = neutral, 2 = positive
    label_map = {0: "negative", 1: "neutral", 2: "positive"}
    if "label" not in df.columns:
        raise ValueError("No 'label' column found in dataset.")
    df["sentiment_label"] = df["label"].map(label_map)
    return df
