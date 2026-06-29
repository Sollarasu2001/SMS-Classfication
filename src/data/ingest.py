import pandas as pd

def ingest_data(path, sep="\t", names =["label", "message"], encoding = "utf-8"):
    df = pd.read_csv(path, sep=sep, names=names, encoding=encoding)
    csv = df.copy()
    csv.to_csv(r"E:\GEN AI\PROJECT_ML\PROJECT_1\data\interim\sms_dataset.csv", index=False)
    return df


if __name__ == "__main__":
    df = ingest_data(r"E:\GEN AI\PROJECT_ML\PROJECT_1\data\raw\SMSSpamCollection")
    print(df.head())
    print(df.info())
    print(df.describe())
    print(df["label"].value_counts())