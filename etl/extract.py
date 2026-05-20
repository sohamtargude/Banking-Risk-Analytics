import pandas as pd

def extract_data():

    df = pd.read_csv("data/raw/fraud.csv")

    print("\n Dataset Loaded Successfully\n")

    print(df.head())

    print("\n Dataset Shape:")
    print(df.shape)

    print("\n Dataset Columns:")
    print(df.columns)

    return df


if __name__ == "__main__":
    extract_data()