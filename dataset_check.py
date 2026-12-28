import pandas as pd

data = pd.read_csv("phishing_url_dataset_unique.csv")

print(data.head())

print("\nDataset Information:")
data.info()

print("\nLabel Distribution:")
print(data["label"].value_counts())

print("\nMissing Values:")
print(data.isnull().sum())