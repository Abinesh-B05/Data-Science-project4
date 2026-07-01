import pandas as pd

def load_data(path: str):
    df = pd.read_csv(path, header=None)  # no header row in dataset
    print("Dataset loaded successfully with shape:", df.shape)
    return df

def clean_data(df):
    # Assign proper column names
    df.columns = ["id", "topic", "label", "text"]

    # Drop missing text
    df = df.dropna(subset=["text"])
    df["text"] = df["text"].astype(str).str.lower()
    return df
